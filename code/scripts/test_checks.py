"""Test check_plan and calculate on case_01.

Reads case_01's worked plan from dataset/sample_output.csv. TEST ONLY:
the agent itself never reads sample_output.csv.
Run: python code/scripts/test_checks.py
"""
import copy
import csv
import json
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))

from agent.checks import check_plan  # noqa: E402
from agent.config import DEPARTURE  # noqa: E402
from agent.recommend import departures, recommend  # noqa: E402
from agent.evidence import build_pack  # noqa: E402
from agent.tools import calculate as calc  # noqa: E402
from agent.tools.db import DATASET  # noqa: E402
from agent.tools.reports import precedence  # noqa: E402
from agent.fallback import choose_fallback
from agent.departure import unbacked_reason  # noqa: E402
from agent.value_terms import question_values  # noqa: E402
from agent.toolbox import Toolbox, parse_plan  # noqa: E402

COLUMNS = {
    "allocations_json": "allocations",
    "decision_metrics_json": "decision_metrics",
    "creative_recommendations_json": "creative_recommendations",
    "comparisons_json": "comparisons",
    "evidence_refs_json": "evidence_refs",
}


def load_worked_plan(case_id):
    with open(DATASET / "sample_output.csv", encoding="utf-8-sig", newline="") as handle:
        for row in csv.DictReader(handle):
            if row["case_id"] == case_id:
                plan = {key: json.loads(row[col]) for col, key in COLUMNS.items()}
                plan["unallocated_budget_usd"] = float(row["unallocated_budget_usd"])
                plan["rationale"] = row["rationale"]
                return plan
    raise ValueError(case_id)


def expect(name, condition):
    print(("PASS " if condition else "FAIL ") + name)
    return condition


def main():
    ok = True
    # calculate.py sanity checks (numbers from case_01)
    ok &= expect("cost_per_outcome(72, 12) == 6.0", calc.cost_per_outcome(72, 12) == 6.0)
    ok &= expect("rate_pct(3, 25) == 12.0", calc.rate_pct(3, 25) == 12.0)
    ok &= expect("rate_pct(1, 30) == 3.33", calc.rate_pct(1, 30) == 3.33)
    ok &= expect("12% fails <= 10", calc.meets_limit(12.0, "<=", 10) is False)
    ok &= expect("10% passes <= 10 (equality)", calc.meets_limit(10.0, "<=", 10) is True)
    ok &= expect("94% passes >= 94 (equality)", calc.meets_limit(94, ">=", 94) is True)
    ok &= expect("zero denominator -> None", calc.rate_pct(1, 0) is None)
    ok &= expect("project_outcomes(60, 90, 15) == 10", calc.project_outcomes(60, 90, 15) == 10)

    pack = build_pack("case_01")
    plan = load_worked_plan("case_01")

    result = check_plan(plan, pack)
    ok &= expect(f"worked plan passes (errors: {result['errors']})", result["ok"])
    if result["warnings"]:
        print("  warnings:", result["warnings"])

    suggested = {(a["ad_variant_id"], s["scope_id"], a["allocation_usd"])
                 for s in pack["recommendation"]["fill_order"] for a in s["suggested_allocations"]}
    worked = {(a["ad_variant_id"], a["scope"]["scope_id"], a["allocation_usd"]) for a in plan["allocations"]}
    ok &= expect("recommendation reproduces case_01's allocation", suggested == worked)

    broken = copy.deepcopy(plan)
    broken["unallocated_budget_usd"] += 10
    r = check_plan(broken, pack)
    ok &= expect("budget off by $10 is caught", any("reconcile" in e for e in r["errors"]))

    # case_01 has no ineligible scope, so mark Seattle ineligible in a copy of the pack.
    pack_ineligible = copy.deepcopy(pack)
    for scope in pack_ineligible["scopes"]:
        if scope["scope_id"] == "scope_29":
            scope["eligible"] = 0
    r = check_plan(plan, pack_ineligible)
    ok &= expect("ineligible scope is caught", any("not eligible" in e for e in r["errors"]))

    broken = copy.deepcopy(plan)
    broken["allocations"][0]["ad_variant_id"] = "ad_99"
    r = check_plan(broken, pack)
    ok &= expect("unknown ad is caught", any("not an ad of this campaign" in e for e in r["errors"]))

    broken = copy.deepcopy(plan)
    broken["allocations"][0]["allocation_usd"] = 60
    broken["unallocated_budget_usd"] -= 5
    r = check_plan(broken, pack)
    ok &= expect("ad limit ($55) exceeded is caught", any("exceeds ad limit" in e for e in r["errors"]))

    broken = copy.deepcopy(plan)
    broken["allocations"][0] = {"ad_variant_id": "ad_13", "scope": {"scope_id": "scope_110"}, "allocation_usd": 55}
    r = check_plan(broken, pack)
    ok &= expect("Boston ad_13 (12% uninstalls) is caught", any("fails" in e for e in r["errors"]))

    broken = copy.deepcopy(plan)
    for metric in broken["decision_metrics"]:
        metric["secondary"]["value"] = 92.0
    r = check_plan(broken, pack)
    ok &= expect("misreported secondary value is caught", any("don't match" in e for e in r["errors"]))

    ok &= expect("worked plan doesn't depart from the ranking", departures(plan, pack) == [])
    two_ads = [a["ad_variant_id"] for a in plan["allocations"]]
    for name, constraint in (
        ("shared cap", {"type": "shared_cap", "ads": two_ads, "max_usd": 100}),
        ("single block", {"type": "single_block"}),
        ("minimum outcomes", {"type": "min_outcomes", "value": 1000}),
    ):
        r = check_plan(dict(plan, constraints=[constraint]), pack)
        ok &= expect(f"{name} constraint is enforced", not r["ok"])
    one_ad = {"type": "shared_cap", "ads": [two_ads[0]], "max_usd": 1}
    ok &= expect("one-ad shared cap is left to the ad limits",
                 check_plan(dict(plan, constraints=[one_ad]), pack)["ok"])
    r = check_plan(dict(plan, rationale=f"{DEPARTURE} nothing."), pack)
    ok &= expect("false departure sentence is caught", any("remove the sentence" in e for e in r["errors"]))

    for phrase in ("No partial blocks.", "These are full-budget alternatives."):
        worded = dict(pack, request=dict(pack["request"], question=phrase))
        r = check_plan(dict(plan, constraints=[]), worded)
        ok &= expect(f"'{phrase}' allows one allocation without a listed constraint",
                     any("At most one allocation" in e for e in r["errors"]))
    peer_pack = dict(pack, ads=pack["ads"] + [{"ad_id": "ad_peer", "ad_source": "peer", "media_path": None}])
    advice = [{"ad_variant_id": "ad_peer", "element": "headline", "proposed_change": "x"}]
    r = check_plan(dict(plan, creative_recommendations=advice), peer_pack)
    ok &= expect("creative advice aimed at a peer ad is caught", any("not a campaign ad" in e for e in r["errors"]))
    idea = [dict(advice[0], ad_variant_id=None)]
    ok &= expect("creative advice for a new idea is allowed",
                 check_plan(dict(plan, creative_recommendations=idea), pack)["ok"])
    # The worked plan cites a video segment, which only a tool call makes citable.
    plan_cited = dict(plan, constraints=[], evidence_refs=[])
    cited = dict(plan_cited, evidence_refs=[{"source_id": "campaign_brief", "detail": "x"}])
    ok &= expect("an unknown cited ID is rejected at submit",
                 "neither in the pack" in str(Toolbox(pack).run("submit_plan", {"plan_json": json.dumps(cited)})))
    analyzed = dict(plan_cited, comparisons=[{"status": "analyzed", "comparison_id": "delivery_1"}])
    ok &= expect("an analyzed comparison without get_ab_test is rejected at submit",
                 "get_ab_test" in str(Toolbox(pack).run("submit_plan", {"plan_json": json.dumps(analyzed)})))

    # One-booking ranking: two ads, one scope, built from case_01's pack shape.
    delivery = lambda ad, count: {"ad_id": ad, "computed": {
        "cost_per_outcome": {"value_usd": 100 / count, "spend_usd": 100, "outcomes": count},
        "secondary": {"rate_percent": 1.0, "numerator": 1, "denominator": 100}}}
    term = lambda ad, usd, value: {"ad_id": ad, "latest": True, "max_spend_usd": usd,
                                   "reason": f"Contribution is ${value} per qualifying order."}
    one = {"scopes": [{"scope_id": "scope_1", "region": "x", "eligible": 1, "max_spend_usd": 100,
                       "deliveries": [delivery("ad_1", 20), delivery("ad_2", 40)],
                       "ad_limits": [term("ad_1", 100, 9.0), term("ad_2", 40, 1.0)]}],
           "ads": [{"ad_id": "ad_1", "ad_source": "campaign"}, {"ad_id": "ad_2", "ad_source": "campaign"}],
           "request": {"question": "No partial blocks.", "objective": "max_confirmed_outcomes",
                       "budget_usd": 100, "secondary_operator": "<=", "secondary_limit_pct": 10}}
    chosen = lambda request: [s for s in recommend(dict(one, request=dict(one["request"], **request)))
                              ["fill_order"][0]["suggested_allocations"]]
    ok &= expect("one booking: most projected outcomes, nothing added",
                 chosen({}) == [{"ad_variant_id": "ad_1", "allocation_usd": 100}])
    ok &= expect("one booking: highest positive net value from the signed terms",
                 chosen({"objective": "net_value", "incentive_cost_usd": 0.5})
                 == [{"ad_variant_id": "ad_1", "allocation_usd": 100}])
    ok &= expect("one booking: none when no net value is positive",
                 chosen({"objective": "net_value", "incentive_cost_usd": 20}) == [])

    notes = []
    parsed, error = parse_plan(json.dumps(dict(plan, constraints=[])) + "}antara", notes)
    ok &= expect("text after the plan JSON is ignored and noted", error is None and parsed and len(notes) == 1)

    ranked, kind = choose_fallback(pack, None, [])
    ok &= expect("fallback uses the ranking's plan when it passes",
                 kind == "ranking" and ranked["allocations"] and check_plan(ranked, pack)["ok"])
    ok &= expect("fallback prefers a clean submission",
                 choose_fallback(pack, dict(plan, constraints=[]), [])[1] == "last_clean_submission")
    blocked = choose_fallback(pack, None, [{"type": "single_block"}])
    ok &= expect("ranking plan that breaks a listed constraint gives the empty plan",
                 blocked[1] == "empty" and not blocked[0]["allocations"])

    short = calc.test_budget(24, 2, 0, 27)
    ok &= expect("test_budget reports the shortfall",
                 short["shortfall_usd"] == 21 and short["fits_budget"] is False)
    net_box = Toolbox(dict(pack, request=dict(pack["request"], objective="net_value")))
    past = {"outcomes": 280, "value_per_outcome": 22, "incentive": 0, "spend": 1340.64}
    ok &= expect("net value from past totals is refused",
                 "error" in net_box.run("calculate", {"operation": "net_value", "args": past}))
    reports = [
        {"report_id": "r_1", "reported_on": "2026-01-02", "measurement_definition": "Signed reconciliation."},
        {"report_id": "r_2", "reported_on": "2026-01-05", "measurement_definition": "Operational dashboard export."},
    ]
    ok &= expect("signed report outranks a later export", max(reports, key=precedence)["report_id"] == "r_1")

    empty = dict(plan, constraints=[{"type": "other", "text": "client asked to hold"}], evidence_refs=[], comparisons=[], creative_recommendations=[], allocations=[], unallocated_budget_usd=pack["request"]["budget_usd"])
    explained = dict(empty, rationale=f"{DEPARTURE} the client asked to hold.")
    box = Toolbox(pack)
    submit = lambda p: box.run("submit_plan", {"plan_json": json.dumps(p)})
    first = submit(explained)
    same_turn = submit(explained)
    box.round = 2
    unexplained = submit(empty)
    accepted = submit(explained)
    ok &= expect("departure is sent back, then accepted only with a stated reason",
                 "error" in first and "error" in same_turn and "error" in unexplained
                 and accepted.get("ok") is True)

    listed = {"constraints": [{"type": "other", "text": "x"}]}
    why = lambda text: unbacked_reason(dict(listed, rationale=f"{DEPARTURE} {text}"))
    ok &= expect("a deck credit is not a reason to depart",
                 why("the latest performance deck explicitly credits ad_1.") is not None)
    ok &= expect("a cap on one ad is not a reason to depart", why("ad_2 is capped at 70 USD.") is not None)
    ok &= expect("a pending result is not a reason to depart", why("the edit's result is pending.") is not None)
    ok &= expect("a placement condition is a reason to depart",
                 why("the placement requires a storefront. A report is pending.") is None)
    ok &= expect("a departure needs a listed constraint",
                 unbacked_reason({"constraints": [], "rationale": f"{DEPARTURE} the client asked."}) is not None)

    stated = {"question": "Signed contribution terms published and effective on 2026-12-15 are $22 per "
                          "qualifying unit for ad_1 and $25 for ad_2.", "as_of": "2026-12-16"}
    ok &= expect("value terms are read from the question", question_values(stated) == {"ad_1": 22.0, "ad_2": 25.0})
    ok &= expect("value terms after as_of are ignored", question_values(dict(stated, as_of="2026-12-14")) == {})

    print("\nALL PASS" if ok else "\nSOME TESTS FAILED")
    sys.exit(0 if ok else 1)


if __name__ == "__main__":
    main()