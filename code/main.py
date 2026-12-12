"""Run the agent: python code/main.py --cases sample|scored|case_01,case_02 --workers 4"""
import argparse
import csv
import sys
from concurrent.futures import ThreadPoolExecutor, as_completed

from agent import llm
from agent.config import CODE
from agent.evidence import build_pack
from agent.fallback import fallback_plan
from agent.loop import run_case
from agent.output import write_output
from agent.tools.db import DATASET
from agent.trace import load_trace, save_trace, trace_file

SETS = {
    "sample": ("sample_marketing_requests.csv", CODE / "output_sample.csv"),
    "scored": ("marketing_requests.csv", CODE.parent / "output.csv"),
}


def select_cases(name):
    """(case IDs, output path). An explicit list never overwrites the sample or scored file."""
    if name in SETS:
        source, output = SETS[name]
        with open(DATASET / source, encoding="utf-8-sig", newline="") as handle:
            return [row["case_id"] for row in csv.DictReader(handle)], output
    return [c.strip() for c in name.split(",") if c.strip()], CODE / "output_cases.csv"


def solve(case_id):
    _, trace = run_case(case_id)
    save_trace(trace)
    return trace


def main():
    parser = argparse.ArgumentParser(description="Recommend ad budget allocations.")
    parser.add_argument("--cases", required=True, help="sample, scored, or comma-separated case IDs")
    parser.add_argument("--workers", type=int, default=4)
    parser.add_argument("--force", action="store_true", help="rerun cases that already have a trace")
    options = parser.parse_args()
    sys.stdout.reconfigure(encoding="utf-8")

    cases, output = select_cases(options.cases)
    todo = [c for c in cases if options.force or not trace_file(c).is_file()]
    print(f"{len(cases)} cases, {len(cases) - len(todo)} already traced, {len(todo)} to run")

    failed = {}
    with ThreadPoolExecutor(max_workers=options.workers) as pool:
        futures = {pool.submit(solve, case_id): case_id for case_id in todo}
        for done, future in enumerate(as_completed(futures), 1):
            case_id = futures[future]
            try:
                trace = future.result()
                status = f"fallback: {trace['fallback_kind']}" if trace["fallback"] else "ok"
                status += f" ({len(trace['rounds'])} rounds)"
            except Exception as error:  # one bad case must not stop the run
                failed[case_id] = f"{type(error).__name__}: {error}"
                status = f"FAILED {failed[case_id]}"
            print(f"[{done}/{len(todo)}] {case_id}: {status}", flush=True)

    plans = []
    for case_id in cases:
        if case_id in failed:
            # No trace is saved, so the next run retries it.
            try:
                request = build_pack(case_id)["request"]
            except ValueError:
                continue
            plan = fallback_plan(request, reason="The agent run failed for this case.")
        else:
            plan = load_trace(case_id)["final_plan"]
        plans.append((case_id, plan))
    write_output(output, plans)
    print(f"wrote {len(plans)} rows to {output}")

    usage = llm.usage_summary()
    totals = {k: sum(u[k] for u in usage) for k in ("input_tokens", "output_tokens", "thinking_tokens")}
    print(f"model calls this run: {len(usage)}, " + ", ".join(f"{k}: {v}" for k, v in totals.items()))
    if failed:
        sys.exit(f"{len(failed)} case(s) failed: {', '.join(failed)}")


if __name__ == "__main__":
    main()
