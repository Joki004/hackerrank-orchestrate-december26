"""The agent's tools: declarations and manual dispatch for one case."""
import json

from google.genai import types

from agent.checks import check_plan, collect_ids, known_ids
from agent.config import DEPARTURE, MAX_ROUNDS
from agent.departure import unbacked_reason
from agent.recommend import departures
from agent.tools import calculate as calc
from agent.tools.ab_tests import get_ab_test
from agent.tools.media import describe_media
from agent.tools.video import get_video_segments

LIST_KEYS = ("constraints", "allocations", "decision_metrics", "creative_recommendations", "comparisons", "evidence_refs")
SIGNATURES = {
    "cost_per_outcome": ("spend", "outcomes"),
    "rate_pct": ("numerator", "denominator"),
    "meets_limit": ("value", "operator", "limit"),
    "project_outcomes": ("budget", "hist_spend", "hist_outcomes"),
    "net_value": ("outcomes", "value_per_outcome", "incentive", "spend"),
    "total": ("values",),
    "difference": ("a", "b"),
    "test_budget": ("per_arm_usd", "arms", "one_time_fees_usd", "available_usd"),
}
OPERATIONS = tuple(SIGNATURES)
NUMBERS = ("spend", "outcomes", "numerator", "denominator", "value", "limit", "budget",
           "hist_spend", "hist_outcomes", "value_per_outcome", "incentive", "a", "b",
           "per_arm_usd", "arms", "one_time_fees_usd", "available_usd")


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
        "net_value(outcomes, value_per_outcome, incentive, spend) where outcomes is a "
        "project_outcomes result and spend the reservation price; total(values); difference(a, b); "
        "test_budget(per_arm_usd, arms, one_time_fees_usd, available_usd).",
        {"operation": {"type": "string", "enum": list(OPERATIONS)}, "args": _ARGS},
    ),
    _declare("check_plan", "Check a draft plan against the hard rules.", {"plan_json": _STRING}),
    _declare("submit_plan", "Submit the final plan. Accepted only if it passes the check.",
             {"plan_json": _STRING}),
])


def _error(error, hint):
    return {"error": error, "hint": hint}


def parse_plan(plan_json, notes=None):
    """(plan, None) or (None, {error, hint}). Checks the shape check_plan relies on.

    The first JSON object is used; anything after it is ignored and noted in `notes`.
    """
    hint = "Send one JSON object with all the plan keys, as described in the instructions."
    try:
        text = plan_json.strip()
        plan, end = json.JSONDecoder().raw_decode(text)
        if text[end:].strip() and notes is not None:
            notes.append(f"Ignored {len(text) - end} characters after the plan JSON: {text[end:][:60]!r}")
    except (AttributeError, TypeError, ValueError) as error:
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
        # Net values produced by code: the pack's ranking, plus this case's calculate calls.
        self.net_values = {
            item["projected_net_value_usd"]
            for scope in pack["recommendation"]["fill_order"]
            for item in scope["ranking"] if "projected_net_value_usd" in item
        }
        self.projections = {
            item["projected_outcomes"]
            for scope in pack["recommendation"]["fill_order"]
            for item in scope["ranking"] if "projected_outcomes" in item
        }
        self.test_costs = set()
        # Citable IDs: the pack's, plus whatever tools return for this case.
        self.source_ids = known_ids(pack) | collect_ids(pack)
        self.ab_tests_read = set()
        self.round = 1  # set by the loop
        self.held_back = None  # (round, plan, check) sent back for departing from the ranking
        self.last_clean = None  # last submitted plan with no check_plan errors
        self.last_constraints = []  # constraints of the last readable submission
        self.notes = []  # what the current call ignored, for the trace

    def run(self, name, args):
        self.notes = []
        handler = getattr(self, f"_tool_{name}", None)
        if handler is None:
            return _error(f"unknown tool {name!r}", "Use one of the declared tools.")
        try:
            result = handler(**args)
            if name not in ("check_plan", "submit_plan") and "error" not in result:
                collect_ids(result, self.source_ids)
            return result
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
        result = get_ab_test(comparison_id, self.as_of)
        if "error" not in result:
            self.ab_tests_read.add(comparison_id)
        return result

    def _tool_calculate(self, operation, args):
        if operation not in OPERATIONS:
            return _error(f"unknown operation {operation!r}", f"Use one of {', '.join(OPERATIONS)}.")
        names = SIGNATURES[operation]
        if set(args) != set(names):
            return _error(f"wrong arguments for {operation}: got {sorted(args)}",
                          f"{operation} takes exactly: {', '.join(names)}.")
        if operation == "net_value" and self.pack["request"]["objective"] == "net_value":
            error = self._historical_input(args)
            if error:
                return error
        result = getattr(calc, operation)(**args)
        if result is None:
            return _error("no result: missing value or zero denominator", "Report the value as null.")
        if operation == "net_value":
            self.net_values.add(result)
        elif operation == "project_outcomes":
            self.projections.add(result)
        elif operation == "test_budget":
            self.test_costs.add(result["estimated_cost_usd"])
        return {"result": result}

    def _tool_check_plan(self, plan_json):
        plan, error = parse_plan(plan_json, self.notes)
        return error or check_plan(plan, self.pack)

    def _tool_submit_plan(self, plan_json):
        plan, error = parse_plan(plan_json, self.notes)
        if error:
            return error
        result = check_plan(plan, self.pack)
        self.check_result = result
        self.last_constraints = plan["constraints"]
        differences = departures(plan, self.pack) if result["ok"] else []
        unbacked = unbacked_reason(plan) if differences else None
        if result["ok"] and not unbacked:
            self.last_clean = plan
        if not result["ok"]:
            return _error("; ".join(result["errors"]), "Fix these and call submit_plan again.")
        unverified = self._uncalculated_net_values(plan)
        if unverified and self.round < MAX_ROUNDS:
            return _error(
                f"These net values did not come from calculate: {unverified}",
                "Call calculate with net_value for each option, then report exactly those results.",
            )
        unpriced = [
            c["estimated_cost_usd"] for c in plan["comparisons"]
            if c.get("status") == "proposed" and isinstance(c.get("estimated_cost_usd"), (int, float))
            and not any(abs(c["estimated_cost_usd"] - known) <= 0.01 for known in self.test_costs)
        ]
        if unpriced and self.round < MAX_ROUNDS:
            return _error(f"These test costs did not come from calculate: {unpriced}",
                          "Call calculate with test_budget and report its figures.")
        unsupported = self._unsupported_sources(plan)
        if unsupported and self.round < MAX_ROUNDS:
            return unsupported
        # A departure is accepted only on a later round, once the model has read the reply
        # and states its reason. Never on the last round: there's no turn left to answer.
        explained = (self.held_back is not None and self.round > self.held_back[0]
                     and DEPARTURE.lower() in plan["rationale"].lower())
        if differences and not explained and self.round < MAX_ROUNDS:
            if self.held_back is None:
                self.held_back = (self.round, plan, result)
            return _error(
                "Your allocations differ from the recommendation: " + "; ".join(differences),
                "Either submit the recommended amounts, or keep yours and add to the rationale a "
                f"sentence starting '{DEPARTURE}' that cites the reason from the question or evidence.",
            )
        if differences and unbacked and self.round < MAX_ROUNDS:
            return _error(
                "Your reason for leaving the recommendation is not a constraint: " + unbacked,
                "Submit the recommended amounts and remove the departure sentence, unless another "
                "condition listed in constraints rules them out.",
            )
        self.accepted = plan
        return result

    def _unsupported_sources(self, plan):
        """An error for citations or analyzed comparisons nothing in this case backs, else None."""
        unknown = [r["source_id"] for r in plan["evidence_refs"] if r["source_id"] not in self.source_ids]
        if unknown:
            return _error(
                f"These cited source_id values are neither in the pack nor returned by a tool: {unknown}",
                "Cite exact IDs: case_, campaign_, ad_, scope_, delivery_, outcome-report_, "
                "secondary-report_, ad-limit_ from the pack; ab-test_, arm_, video-segment_ and media/ "
                "paths only after a tool returned them.",
            )
        unread = [c.get("comparison_id") for c in plan["comparisons"]
                  if c.get("status") == "analyzed" and c.get("comparison_id") not in self.ab_tests_read]
        if unread:
            return _error(
                f"These analyzed comparisons were not returned by get_ab_test: {unread}",
                "Only a completed test you fetched with get_ab_test is 'analyzed' (a peer delivery is "
                "not one). Fetch it, or remove the comparison and mention the benchmark in the rationale.",
            )
        return None

    def _historical_input(self, args):
        """A net value is projected for the booking, never built from past totals."""
        budget = self.pack["request"]["budget_usd"] or 0.0
        if args["spend"] > budget + 0.01:
            return _error(f"spend {args['spend']} is more than the budget {budget:g}: a past total",
                          "Use the reservation price as spend and projected outcomes for it.")
        if args["outcomes"] not in self.projections:
            return _error(f"outcomes {args['outcomes']} is not a projection",
                          "Call project_outcomes(reservation price, past spend, past outcomes) first.")
        return None

    def _uncalculated_net_values(self, plan):
        if self.pack["request"]["objective"] != "net_value":
            return []
        reported = [m.get("primary") or {} for m in plan["decision_metrics"]]
        return [
            p["value"] for p in reported
            if "net" in str(p.get("name", "")).lower() and isinstance(p.get("value"), (int, float))
            and not any(abs(p["value"] - known) <= 0.01 for known in self.net_values)
        ]
