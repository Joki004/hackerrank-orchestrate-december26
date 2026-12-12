"""TEST ONLY: compare code/output_sample.csv with the worked plans. The agent never imports this.

Run: python code/evaluation/compare_samples.py [our.csv]   (no model calls)
With a CSV argument, only the cases in that file are scored.
"""
import csv
import json
import sys
from pathlib import Path

CODE = Path(__file__).resolve().parents[1]
OURS = CODE / "output_sample.csv"
WORKED = CODE.parent / "dataset" / "sample_output.csv"
TOLERANCE = 0.01


def load(path):
    """case_id -> {"funded": {(ad, scope): usd}, "unallocated": usd, "meets": {(ad, scope): bool|None}}"""
    plans = {}
    with open(path, encoding="utf-8-sig", newline="") as handle:
        for row in csv.DictReader(handle):
            funded = {}
            for item in json.loads(row["allocations_json"]):
                amount = float(item["allocation_usd"])
                if amount > TOLERANCE:
                    funded[_pair(item)] = funded.get(_pair(item), 0.0) + amount
            meets = {
                _pair(item): (item.get("secondary") or {}).get("meets_limit")
                for item in json.loads(row["decision_metrics_json"])
            }
            plans[row["case_id"]] = {
                "funded": funded,
                "unallocated": float(row["unallocated_budget_usd"]),
                "meets": meets,
            }
    return plans


def _pair(item):
    return (item.get("ad_variant_id"), (item.get("scope") or {}).get("scope_id"))


def compare(ours, worked):
    mine, theirs = ours["funded"], worked["funded"]
    pairs = sorted(set(mine) | set(theirs), key=str)
    deltas = {p: round(mine.get(p, 0.0) - theirs.get(p, 0.0), 2) for p in pairs}

    meets = {}  # funded pair -> "agree", "differ" or "missing" (one side reports no metric)
    for pair in pairs:
        if pair not in ours["meets"] or pair not in worked["meets"]:
            meets[pair] = "missing"
        else:
            meets[pair] = "agree" if ours["meets"][pair] == worked["meets"][pair] else "differ"

    same_pairs = set(mine) == set(theirs)
    return {
        "same_pairs": same_pairs,
        "exact": same_pairs and all(abs(d) <= TOLERANCE for d in deltas.values()),
        "deltas": deltas,
        "unallocated_delta": round(ours["unallocated"] - worked["unallocated"], 2),
        "meets": meets,
        "we_empty": not mine and bool(theirs),
        "they_empty": bool(mine) and not theirs,
    }


def kinds(result, mine, theirs):
    """Mistake labels for one case. A case can carry more than one."""
    found = []
    extra, missing = set(mine) - set(theirs), set(theirs) - set(mine)
    if result["we_empty"]:
        found.append("we spend nothing, worked plan funds")
    elif result["they_empty"]:
        found.append("we fund, worked plan spends nothing")
    elif extra and missing:
        if {s for _, s in extra} & {s for _, s in missing}:
            found.append("right scope, wrong ad")
        if {a for a, _ in extra} & {a for a, _ in missing}:
            found.append("right ad, wrong scope")
        if not found:
            found.append("different ad and scope")
    elif extra:
        found.append("extra pair funded")
    elif missing:
        found.append("pair left unfunded")
    elif not result["exact"]:
        found.append("right pairs, wrong amounts")
    if "differ" in result["meets"].values():
        found.append("meets_limit differs on a funded pair")
    return found


def show(pair):
    return f"{pair[0]}@{pair[1]}"


def main():
    sys.stdout.reconfigure(encoding="utf-8")
    ours, worked = load(Path(sys.argv[1]) if len(sys.argv) > 1 else OURS), load(WORKED)
    if len(sys.argv) > 1:
        worked = {case_id: plan for case_id, plan in worked.items() if case_id in ours}
    groups, exact, same_pairs, agreement = {}, 0, 0, {"agree": 0, "differ": 0, "missing": 0}

    print("| case | exact | same pairs | amount diff (ours - worked) | unalloc diff | meets_limit | empty |")
    print("|---|---|---|---|---|---|---|")
    for case_id, theirs in worked.items():
        if case_id not in ours:
            groups.setdefault("missing from our output", []).append(case_id)
            print(f"| {case_id} | NO | NO | not in our output | | | |")
            continue
        result = compare(ours[case_id], theirs)
        exact += result["exact"]
        same_pairs += result["same_pairs"]
        for verdict in result["meets"].values():
            agreement[verdict] += 1
        for kind in kinds(result, ours[case_id]["funded"], theirs["funded"]):
            groups.setdefault(kind, []).append(case_id)

        diffs = "; ".join(f"{show(p)} {d:+g}" for p, d in result["deltas"].items() if d) or "-"
        bad = [f"{show(p)} {v}" for p, v in result["meets"].items() if v != "agree"]
        meets = "; ".join(bad) if bad else ("agree" if result["meets"] else "-")
        empty = "ours" if result["we_empty"] else "worked" if result["they_empty"] else "-"
        print(f"| {case_id} | {'yes' if result['exact'] else 'NO'} | {'yes' if result['same_pairs'] else 'NO'} "
              f"| {diffs} | {result['unallocated_delta']:+g} | {meets} | {empty} |")

    total = len(worked)
    print(f"\nExact allocation matches: {exact} / {total}")
    print(f"Same funded pairs:        {same_pairs} / {total}")
    print(f"meets_limit on funded pairs: {agreement['agree']} agree, {agreement['differ']} differ, "
          f"{agreement['missing']} not reported by one side")
    print("\nBy kind of mistake:")
    for kind, cases in sorted(groups.items(), key=lambda item: -len(item[1])):
        print(f"- {kind} ({len(cases)}): {', '.join(cases)}")


if __name__ == "__main__":
    main()
