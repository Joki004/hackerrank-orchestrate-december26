"""AI review of one case, cached by the exact input it judged."""
import hashlib
import json
from pathlib import Path

from google.genai import types

from agent import llm
from agent.tools.ab_tests import get_ab_test
from agent.tools.db import DATASET
from agent.tools.media import cache_file
from agent.tools.video import get_video_segments

JUDGEMENTS = Path(__file__).resolve().parent / "judgements"
AREAS = ("evidence", "reasoning", "decision")

SYSTEM = """You review one advertising budget recommendation. Grade three things:
- evidence: did it use the right scope and records, available at the cutoff, and cite them?
- reasoning: do the stated numbers and claims follow from those records? Where a test is proposed,
  does it answer the question and cover cost and timing when the question gives them?
- decision: does the plan follow the client's objective and the question's conditions, and respect
  eligibility, budget, caps and the secondary metric limit?

You see a summary of the evidence, not all of it. Use "fail" only for a concrete contradiction with
the evidence or the question that you can point to; use "note" for a weakness or for something you
cannot verify; otherwise "pass". The recommendation in the evidence ranks numbers only: departing
from it is right when the question or booking terms require it. Money left unallocated is correct
when no eligible ad or capacity remains. One sentence per grade."""

_GRADE = {"type": "object", "required": ["grade", "reason"], "properties": {
    "grade": {"type": "string", "enum": ["pass", "note", "fail"]}, "reason": {"type": "string"}}}
SCHEMA = {"type": "object", "required": list(AREAS), "properties": {a: _GRADE for a in AREAS}}


def judge(case_id, review, trace):
    """{"evidence": {grade, reason}, ..., "usage": [...]}. Raises if the model call fails."""
    text = json.dumps(_judge_input(review, trace), ensure_ascii=False, separators=(",", ":"))
    key = hashlib.sha256((SYSTEM + text).encode("utf-8")).hexdigest()
    path = JUDGEMENTS / f"{case_id}.json"
    stored = json.loads(path.read_text(encoding="utf-8")) if path.is_file() else {}
    if stored.get("input_sha256") == key:
        return stored

    llm.start_thread_usage()
    response = llm.generate(text, config=types.GenerateContentConfig(
        system_instruction=SYSTEM, temperature=0,
        response_mime_type="application/json", response_json_schema=SCHEMA))
    grades = json.loads(response.text)
    result = {"case_id": case_id, "input_sha256": key,
              **{a: grades[a] for a in AREAS}, "usage": stored.get("usage", []) + llm.thread_usage()}  # earlier calls still cost
    JUDGEMENTS.mkdir(parents=True, exist_ok=True)
    temporary = path.with_suffix(".tmp")
    temporary.write_text(json.dumps(result, ensure_ascii=False, indent=2), encoding="utf-8")
    temporary.replace(path)
    return result


def _judge_input(review, trace):
    pack = review["pack"]
    request = pack["request"]
    fields = ("question", "as_of", "decision_deadline", "budget_usd", "objective", "success_event",
              "outcome_value_usd", "incentive_cost_usd", "secondary_metric", "secondary_operator",
              "secondary_limit_pct")
    return {
        "request": {f: request.get(f) for f in fields},
        "plan": review["plan"] or trace["final_plan"],
        "code_checks": {"errors": review["errors"], "notes": review["notes"]},
        "evidence": {
            "scopes": [_scope(s) for s in pack["scopes"]],
            "ads": [{"ad_id": a["ad_id"], "source": a["ad_source"], "copy": a["ad_copy"],
                     "cta": a["cta"], "media": a["media_path"]} for a in pack["ads"]],
            "peer_deliveries_named": [
                {k: d.get(k) for k in ("delivery_id", "ad_id", "region", "spend_usd", "computed")}
                for d in pack["peer_deliveries"] if d["delivery_id"] in request["question"]],
            "recommendation": pack["recommendation"],
            "ab_tests": [_ab_test(c, request["as_of"]) for c in pack["ab_tests_available"]],
            "creative_seen_by_agent": _seen(pack, trace),
        },
    }


def _scope(scope):
    return {
        **{k: scope.get(k) for k in ("scope_id", "region", "audience", "platform", "eligible", "max_spend_usd")},
        "ad_limits": [{k: l.get(k) for k in ("limit_id", "ad_id", "max_spend_usd", "reason")}
                      for l in scope["ad_limits"] if l["latest"]],
        "deliveries": [{"delivery_id": d["delivery_id"], "ad_id": d["ad_id"], "date": d["delivery_date"],
                        "spend_usd": d["spend_usd"], **d["computed"]} for d in scope["deliveries"]],
    }


def _ab_test(comparison_id, as_of):
    test = get_ab_test(comparison_id, as_of)
    return {"comparison_id": comparison_id, "arms": [
        {k: arm.get(k) for k in ("arm_id", "ad_id", "scope_id", "spend_usd", "changed_element",
                                 "held_fixed", "assignment_method", "summary")}
        for arm in test.get("arms", [])]}


def _seen(pack, trace):
    """The media descriptions and video segments the agent actually opened."""
    ads = {a["ad_id"]: a for a in pack["ads"]}
    seen = {}
    for call in (c for r in trace["rounds"] for c in r["calls"]):
        args = call["args"]
        if call["tool"] == "describe_media" and ads.get(args.get("ad_id"), {}).get("media_path"):
            path = DATASET / ads[args["ad_id"]]["media_path"]
            if cache_file(path).is_file():
                description = json.loads(cache_file(path).read_text(encoding="utf-8"))["description"]
                seen[args["ad_id"]] = json.dumps(description, ensure_ascii=False)[:1500]
        elif call["tool"] == "get_video_segments" and args.get("delivery_id") in pack["video_segments_available"]:
            result = get_video_segments(args["delivery_id"], pack["request"]["as_of"])
            seen[args["delivery_id"]] = [
                {k: s[k] for k in ("segment_report_id", "window", "retention_pct", "cta_clicks_per_100_playbacks")}
                for s in result.get("segments", [])]
    return seen
