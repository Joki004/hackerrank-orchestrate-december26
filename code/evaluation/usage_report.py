"""Write usage_report.md from the saved usage of the scored run: no model calls."""
import csv
import json
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parent))

from agent.config import MODEL_ID, PRICE_CACHED_INPUT, PRICE_INPUT, PRICE_OUTPUT  # noqa: E402
from agent.tools.db import DATASET  # noqa: E402
from agent.trace import load_trace  # noqa: E402

FIELDS = ("input_tokens", "cached_tokens", "output_tokens", "thinking_tokens")
# The one-off describe_media runs did not save usage; these are the totals they printed.
MEDIA_RUNS = (
    {"calls": 87, "input_tokens": 135305, "cached_tokens": 0, "output_tokens": 53573, "thinking_tokens": 0},
    {"calls": 1, "input_tokens": 1282, "cached_tokens": 0, "output_tokens": 125, "thinking_tokens": 0},
)


def total(entries):
    sums = {f: sum(e.get(f, 0) for e in entries) for f in FIELDS}
    sums["calls"] = sum(e.get("calls", 1) for e in entries)
    sums["cost_usd"] = ((sums["input_tokens"] - sums["cached_tokens"]) * PRICE_INPUT
                        + sums["cached_tokens"] * PRICE_CACHED_INPUT
                        + (sums["output_tokens"] + sums["thinking_tokens"]) * PRICE_OUTPUT) / 1_000_000
    return sums


def row(name, sums):
    return (f"| {name} | {sums['calls']:,} | {sums['input_tokens']:,} | {sums['cached_tokens']:,} | "
            f"{sums['output_tokens']:,} | {sums['thinking_tokens']:,} | ${sums['cost_usd']:.4f} |")


def section(title, sums, requests, note):
    per = {f: sums[f] / requests for f in ("calls",) + FIELDS}
    return [
        f"## {title}", "", note, "",
        "| | Calls | Input | Cached input | Output | Thinking | Est. cost |", "|---|---|---|---|---|---|---|",
        row("Total", sums),
        f"| Average per request | {per['calls']:.2f} | {per['input_tokens']:,.0f} | {per['cached_tokens']:,.0f} | "
        f"{per['output_tokens']:,.0f} | {per['thinking_tokens']:,.0f} | ${sums['cost_usd'] / requests:.6f} |",
        "",
    ]


def main():
    with open(DATASET / "marketing_requests.csv", encoding="utf-8-sig", newline="") as handle:
        cases = [r["case_id"] for r in csv.DictReader(handle)]
    n = len(cases)
    agent = total([e for c in cases for e in load_trace(c)["usage"]])
    media = total(MEDIA_RUNS)
    judged = [HERE / "judgements" / f"{c}.json" for c in cases]
    missing = [p.stem for p in judged if not p.is_file()]
    if missing:
        sys.exit(f"{len(missing)} cases have no judgement; run code/evaluation/main.py first")
    judge = total([e for p in judged for e in json.loads(p.read_text(encoding="utf-8"))["usage"]])
    overall = total([agent, media, judge])

    lines = [
        "# Token usage and cost", "",
        f"- Provider: Google Gemini API. Model (every step): `{MODEL_ID}`.",
        f"- Requests in the run: {n}.",
        f"- Prices per million tokens: ${PRICE_INPUT:.2f} input, ${PRICE_CACHED_INPUT:.2f} cached input, "
        f"${PRICE_OUTPUT:.2f} output (thinking billed as output). Costs are estimates from token counts, "
        "not a bill.",
        "- Cached input is part of the input count and is charged at the cached price.", "",
        *section("Agent: the scored run that produced output.csv", agent, n,
                 f"From the usage saved in the {n} scored traces (successful calls)."),
        *section("Media descriptions (one-off)", media, n,
                 "88 calls made once, before the run, and cached in `code/cache/media/`; the scored run "
                 "reused the cache. Figures are the totals printed by `describe_all_media.py` (87 calls, "
                 "plus 1 retry call)."),
        *section("Evaluator: AI judge", judge, n,
                 "From the usage saved with the judgements in `code/evaluation/judgements/`, including repeat calls "
                 "for cases judged again after an evaluator check changed."),
        "## Overall", "",
        "| Part | Calls | Input | Cached input | Output | Thinking | Est. cost |", "|---|---|---|---|---|---|---|",
        row("Agent", agent), row("Media descriptions", media), row("Judge", judge), row("**All**", overall), "",
        f"Overall average per request: ${overall['cost_usd'] / n:.6f}.", "",
        "## Not included", "",
        "Development and tuning runs: the worked samples, smoke-test cases, single-case tests, two earlier "
        "full scored runs and their evaluations (replaced by this one), and the two earlier prompt tests of the Starbucks video description (about 2 calls).", "",
    ]
    (HERE / "usage_report.md").write_text("\n".join(lines), encoding="utf-8", newline="\n")
    print(row("agent", agent), row("media", media), row("judge", judge), row("all", overall), sep="\n")


if __name__ == "__main__":
    main()
