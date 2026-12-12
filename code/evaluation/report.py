"""Render evaluation.md from the case reviews."""
import collections
import re
from pathlib import Path

from compare_samples import OURS, WORKED, compare, load

HAND_CHECKS = Path(__file__).resolve().parent / "hand_checks.md"
VERDICTS = ("PASS", "PASS WITH NOTES", "FAIL")
AREAS = ("evidence", "reasoning", "decision")
# Grouping only: keyword labels on the question, first match wins.
QUESTION_TYPES = (
    ("shared cap", r"shared cap"),
    ("one complete block", r"complete block"),
    ("full-budget alternatives / net value", r"full-budget"),
    ("signed contribution value", r"contribution"),
    ("placement approval", r"placement approval|placement review"),
    ("creative go-live with timestamp", r"go live"),
    ("fixed booking options", r"booking options"),
    ("test design", r"a/b test|design a test|per arm"),
    ("peer benchmark", r"benchmark|reference extract"),
    ("claimed lift or A/B readout", r"a/b report|credit|experiment|challenger|reported caption|pilot"),
    ("audit floor", r"audit"),
    ("commit the remaining budget", r"commit the last|commit today|additional spend"),
    ("pick a creative and split", r"which (creative|version|ad)|split|where"),
)


def question_type(question):
    text = question.lower()
    return next((name for name, pattern in QUESTION_TYPES if re.search(pattern, text)), "other")


def verdict(review, grades):
    if review["errors"] or "fail" in grades.values():
        return "FAIL"
    if review["notes"] or "note" in grades.values():
        return "PASS WITH NOTES"
    return "PASS"


def case_section(case_id, name, review, grades, trace):
    lines = [f"### {case_id}: {name}", ""]
    for area in AREAS:
        lines.append(f"- **{area.title()}** ({grades[area]['grade']}): {_line(grades[area]['reason'])}")
    for label, items in (("Code error", review["errors"]), ("Code note", review["notes"])):
        lines += [f"- {label}: {_line(item)}" for item in items]
    tools = ", ".join(f"{t} x{n}" for t, n in review["tools"].items()) or "none"
    lines.append(f"- Steps: {len(trace['rounds'])} rounds; tools: {tools}; {'; '.join(review['checks'])}; "
                 f"fallback: {'yes' if trace['fallback'] else 'no'}")
    return "\n".join(lines) + "\n"


def _line(text):
    return " ".join(str(text).split())


def _table(title, key, results):
    rows = collections.defaultdict(collections.Counter)
    for item in results:
        rows[item[key]][item["verdict"]] += 1
    lines = [f"| {title} | Cases | " + " | ".join(VERDICTS) + " |", "|---|---|---|---|---|"]
    for name, counts in sorted(rows.items(), key=lambda kv: -sum(kv[1].values())):
        lines.append(f"| {name} | {sum(counts.values())} | " + " | ".join(str(counts[v]) for v in VERDICTS) + " |")
    return "\n".join(lines)


def sample_accuracy():
    if not OURS.is_file():
        return "Not computed: run `python code/main.py --cases sample` first."
    ours, worked = load(OURS), load(WORKED)
    results = {c: compare(ours[c], worked[c]) for c in worked if c in ours}
    exact = sum(r["exact"] for r in results.values())
    missed = [c for c, r in results.items() if not r["exact"]]
    return (f"Exact allocation matches on the {len(worked)} worked samples: **{exact} / {len(worked)}**"
            + (f" (differs: {', '.join(missed)})." if missed else ".")
            + " This is an optimistic figure: the agent's prompt and ranking rules were tuned on these"
              " samples. It covers allocations only, not the other output columns.")


def render(results, sections):
    """`results`: dicts with verdict, objective, type, errors, grades; `sections`: case text, in order."""
    counts = collections.Counter(r["verdict"] for r in results)
    code_errors = sum(bool(r["errors"]) for r in results)
    graded = [f"| {a} | " + " | ".join(str(sum(r["grades"][a] == g for r in results))
                                       for g in ("pass", "note", "fail")) + " |" for a in AREAS]
    return "\n".join([
        "# Evaluation of the scored run", "",
        "Each case is reviewed twice: by code (output contract, rule check, constraints, citations, "
        "reported metrics, tool use) and by an AI judge (gemini-3.5-flash-lite, temperature 0) on a "
        "compact evidence summary. **FAIL**: any code error or a judge fail. **PASS WITH NOTES**: any "
        "note. **PASS**: neither.", "",
        "Limits: the judge is the same model as the agent and can share its mistakes, it sees a summary "
        "rather than the whole pack, and its grades were not all checked by hand. There are no worked "
        "answers for the scored cases.", "",
        "## Summary", "",
        f"{len(results)} cases: " + ", ".join(f"{counts[v]} {v}" for v in VERDICTS)
        + f". Cases with a code error: {code_errors}.", "",
        "| Judge grade | pass | note | fail |", "|---|---|---|---|", *graded, "",
        "### By objective", "", _table("Objective", "objective", results), "",
        "### By question type", "", _table("Question type", "type", results), "",
        "## Sample accuracy", "", sample_accuracy(), "",
        *([HAND_CHECKS.read_text(encoding="utf-8")] if HAND_CHECKS.is_file() else []),
        "## Cases", "", *sections,
    ])
