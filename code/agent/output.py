"""Write output.csv in the published format."""
import csv
import json

HEADER = ("case_id", "allocations_json", "unallocated_budget_usd", "decision_metrics_json",
          "creative_recommendations_json", "comparisons_json", "evidence_refs_json", "rationale")


def write_output(path, plans):
    """`plans` is a list of (case_id, plan) pairs, written in that order."""
    with open(path, "w", encoding="utf-8", newline="") as handle:
        writer = csv.writer(handle, lineterminator="\n")
        writer.writerow(HEADER)
        for case_id, plan in plans:
            writer.writerow(_row(case_id, plan))


def _row(case_id, plan):
    row = [case_id]
    for column in HEADER[1:]:
        if column.endswith("_json"):
            value = plan[column.removesuffix("_json")]
            row.append(json.dumps(value, separators=(",", ":"), ensure_ascii=False))
        elif column == "rationale":
            row.append(" ".join(plan["rationale"].split()))
        else:
            amount = round(float(plan[column]), 2)
            row.append(int(amount) if amount.is_integer() else amount)
    return row
