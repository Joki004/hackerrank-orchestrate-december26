"""Evaluate the scored run: python code/evaluation/main.py [--cases case_36,case_37] [--workers 8]"""
import argparse
import csv
import sys
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

CODE = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(CODE))

from agent.tools.db import DATASET  # noqa: E402
from agent.trace import load_trace  # noqa: E402
from code_checks import check  # noqa: E402
from judge import AREAS, judge  # noqa: E402
from report import case_section, question_type, render, verdict  # noqa: E402

OUTPUT = CODE.parent / "output.csv"
REPORT = Path(__file__).resolve().parent / "evaluation.md"


def evaluate(case_id, row):
    trace = load_trace(case_id)
    review = check(case_id, row, trace)
    grades = judge(case_id, review, trace)
    request = review["pack"]["request"]
    levels = {a: grades[a]["grade"] for a in AREAS}
    name = verdict(review, levels)
    summary = {
        "verdict": name,
        "objective": request["objective"],
        "type": question_type(request["question"]),
        "errors": review["errors"],
        "grades": levels,
    }
    return summary, case_section(case_id, name, review, grades, trace)


def main():
    parser = argparse.ArgumentParser(description="Evaluate the agent's scored run.")
    parser.add_argument("--cases", help="comma-separated case IDs; prints instead of writing evaluation.md")
    parser.add_argument("--workers", type=int, default=8)
    parser.add_argument("--output", type=Path, default=OUTPUT, help="CSV to review (with --cases)")
    options = parser.parse_args()
    if options.output != OUTPUT and not options.cases:
        parser.error("--output needs --cases: evaluation.md is always about output.csv")
    sys.stdout.reconfigure(encoding="utf-8")

    with open(DATASET / "marketing_requests.csv", encoding="utf-8-sig", newline="") as handle:
        scored = [row["case_id"] for row in csv.DictReader(handle)]
    with open(options.output, encoding="utf-8-sig", newline="") as handle:
        rows = {row["case_id"]: row for row in csv.DictReader(handle)}
    cases = options.cases.split(",") if options.cases else scored

    results, sections, failed = [], [], []
    with ThreadPoolExecutor(max_workers=options.workers) as pool:
        futures = [(case_id, pool.submit(evaluate, case_id, rows.get(case_id))) for case_id in cases]
        for case_id, future in futures:
            try:
                summary, section = future.result()
            except Exception as error:  # one failure must not lose the other judgements
                failed.append(f"{case_id}: {type(error).__name__}: {str(error)[:200]}")
                continue
            results.append(summary)
            sections.append(section)

    if options.cases:
        print("\n".join(sections))
    elif not failed:
        REPORT.write_text(render(results, sections), encoding="utf-8", newline="\n")
        print(f"wrote {len(results)} verdicts to {REPORT}")
    print({v: sum(r["verdict"] == v for r in results) for v in ("PASS", "PASS WITH NOTES", "FAIL")})
    if failed:
        sys.exit(f"{len(failed)} case(s) not evaluated; rerun to retry:\n" + "\n".join(failed[:5]))


if __name__ == "__main__":
    main()
