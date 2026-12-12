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
from agent.evidence import build_pack  # noqa: E402
from agent.tools import calculate as calc  # noqa: E402
from agent.tools.db import DATASET  # noqa: E402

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

    print("\nALL PASS" if ok else "\nSOME TESTS FAILED")
    sys.exit(0 if ok else 1)


if __name__ == "__main__":
    main()