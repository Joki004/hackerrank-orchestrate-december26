"""The agent's tools: declarations and manual dispatch for one case."""
import json

from google.genai import types

from agent.checks import check_plan, headroom
from agent.config import MAX_ROUNDS
from agent.tools import calculate as calc
from agent.tools.ab_tests import get_ab_test
from agent.tools.media import describe_media
from agent.tools.video import get_video_segments

LIST_KEYS = ("allocations", "decision_metrics", "creative_recommendations", "comparisons", "evidence_refs")
SIGNATURES = {
    "cost_per_outcome": ("spend", "outcomes"),
    "rate_pct": ("numerator", "denominator"),
    "meets_limit": ("value", "operator", "limit"),
    "project_outcomes": ("budget", "hist_spend", "hist_outcomes"),
    "net_value": ("outcomes", "value_per_outcome", "incentive", "spend"),
    "total": ("values",),
    "difference": ("a", "b"),
}
OPERATIONS = tuple(SIGNATURES)
NUMBERS = ("spend", "outcomes", "numerator", "denominator", "value", "limit", "budget",
           "hist_spend", "hist_outcomes", "value_per_outcome", "incentive", "a", "b")


def _declare(name, description, properties):
    return types.FunctionDeclaration(
        name=name,
        description=description,
        parameters_json_schema={"type": "object", "properties": properties, "required": list(properties)},
    )


_STRING = {"type": "string"}
_ARGS = {
    "type": "object",
    "properties": {
        **{name: {"type": "number"} for name in NUMBERS},
        "operator": {"type": "string", "enum": ["<=", ">="]},
        "values": {"type": "array", "items": {"type": "number"}},
    },
}

TOOLS = types.Tool(function_declarations=[
    _declare("describe_media", "What an ad's image or video shows.", {"ad_id": _STRING}),
    _declare("get_video_segments", "Retention and CTA clicks by timestamp for one delivery.",
             {"delivery_id": _STRING}),
    _declare("get_ab_test", "Both arms of one completed comparison.", {"comparison_id": _STRING}),
    _declare(
        "calculate",
        "Do one calculation. args per operation: cost_per_outcome(spend, outcomes); "
        "rate_pct(numerator, denominator); meets_limit(value, operator, limit); "
        "project_outcomes(budget, hist_spend, hist_outcomes); "
        "net_value(outcomes, value_per_outcome, incentive, spend); total(values); difference(a, b).",
        {"operation": {"type": "string", "enum": list(OPERATIONS)}, "args": _ARGS},
    ),
    _declare("check_plan", "Check a draft plan against the hard rules.", {"plan_json": _STRING}),
    _declare("submit_plan", "Submit the final plan. Accepted only if it passes the check.",
             {"plan_json": _STRING}),
])


def _error(error, hint):
    return {"error": error, "hint": hint}


def parse_plan(plan_json):
    """(plan, None) or (None, {error, hint}). Checks the shape check_plan relies on."""
    hint = "Send one JSON object with all the plan keys, as described in the instructions."
    try:
        plan = json.loads(plan_json)
    except (TypeError, ValueError) as error:
        return None, _error(f"plan_json is not valid JSON: {error}", hint)
    if not isinstance(plan, dict):
        return None, _error("plan_json must be a JSON object", hint)
    for key in LIST_KEYS:
        items = plan.get(key)
        if not isinstance(items, list) or not all(isinstance(item, dict) for item in items):
            return None, _error(f"{key} must be an array of objects", hint)
    for alloc in plan["allocations"]:
        scope = alloc.get("scope")
        if not (isinstance(alloc.get("ad_variant_id"), str) and isinstance(scope, dict)
                and isinstance(scope.get("scope_id"), str)):
            return None, _error(f"bad allocation: {alloc}", hint)
    if not all(isinstance(ref.get("source_id"), str) for ref in plan["evidence_refs"]):
        return None, _error("every evidence_refs item needs a string source_id", hint)
    if not isinstance(plan.get("rationale"), str):
        return None, _error("rationale must be a string", hint)
    return plan, None


class Toolbox:
    """Tools bound to one case's pack. `accepted` holds the plan once submit_plan passes."""

    def __init__(self, pack):
        self.pack = pack
        self.as_of = pack["request"]["as_of"]
        self.ads = {ad["ad_id"]: ad for ad in pack["ads"]}
        self.accepted = None
        self.check_result = None
        self.round = 1  # set by the loop
        self.held_back = None  # (round, plan, check) sent back once for leaving capacity unused

    def run(self, name, args):
        handler = getattr(self, f"_tool_{name}", None)
        if handler is None:
            return _error(f"unknown tool {name!r}", "Use one of the declared tools.")
        try:
            return handler(**args)
        except Exception as error:  # a tool must report failures to the model, not crash the case
            return _error(f"{type(error).__name__}: {error}", "Check the argument names and types.")

    def _tool_describe_media(self, ad_id):
        ad = self.ads.get(ad_id)
        if ad is None:
            return _error(f"{ad_id} is not an ad in this pack", "Use an ad_id from ads.")
        if not ad["media_path"]:
            return _error(f"{ad_id} has no image or video", "It is a text-only ad; use ad_copy and cta.")
        return describe_media(ad["media_path"])

    def _tool_get_video_segments(self, delivery_id):
        if delivery_id not in self.pack["video_segments_available"]:
            return _error(f"no segments for {delivery_id} in this case",
                          "Use a delivery from video_segments_available.")
        return get_video_segments(delivery_id, self.as_of)

    def _tool_get_ab_test(self, comparison_id):
        if comparison_id not in self.pack["ab_tests_available"]:
            return _error(f"{comparison_id} is not available in this case",
                          "Use an ID from ab_tests_available.")
        return get_ab_test(comparison_id, self.as_of)

    def _tool_calculate(self, operation, args):
        if operation not in OPERATIONS:
            return _error(f"unknown operation {operation!r}", f"Use one of {', '.join(OPERATIONS)}.")
        names = SIGNATURES[operation]
        if set(args) != set(names):
            return _error(f"wrong arguments for {operation}: got {sorted(args)}",
                          f"{operation} takes exactly: {', '.join(names)}.")
        result = getattr(calc, operation)(**args)
        if result is None:
            return _error("no result: missing value or zero denominator", "Report the value as null.")
        return {"result": result}

    def _tool_check_plan(self, plan_json):
        plan, error = parse_plan(plan_json)
        return error or check_plan(plan, self.pack)

    def _tool_submit_plan(self, plan_json):
        plan, error = parse_plan(plan_json)
        if error:
            return error
        result = check_plan(plan, self.pack)
        self.check_result = result
        if not result["ok"]:
            return _error("; ".join(result["errors"]), "Fix these and call submit_plan again.")
        unused = headroom(plan, self.pack)
        # Send back once, and never on the last round, where there's no turn to answer.
        # A second submission counts only from a later round, after the model has read the reply.
        answered = (self.held_back is not None and self.round > self.held_back[0]
                    and plan["rationale"].strip())
        if unused and not answered and self.round < MAX_ROUNDS:
            if self.held_back is None:
                self.held_back = (self.round, plan, result)
            listed = "; ".join(f"{scope}: up to USD {usd:g} ({', '.join(ads)})" for scope, usd, ads in unused)
            return _error(
                f"Budget and capacity remain for ads that pass the secondary limit: {listed}",
                "Fund them and submit again, or submit again with a rationale that justifies holding back.",
            )
        self.accepted = plan
        return result
