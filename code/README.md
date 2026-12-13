# Marketing budget agent

For each request in `dataset/marketing_requests.csv` the agent recommends which ads to fund, where,
and how to split the budget, using only reports published by the request's `as_of` date. It writes
one row per request to `output.csv`: allocations, unallocated money, the metrics behind the choice,
creative recommendations, A/B findings or proposed tests, evidence IDs and a short rationale.

Model: `gemini-3.5-flash-lite` (Google Gemini API), for the agent, the media descriptions and the
evaluator's judge.

## Design

A tool-using agent on a fixed starting pack, checked by code. The reasoning and the rejected
alternatives are in [DECISIONS.md](DECISIONS.md).

1. **Evidence pack** (code, `agent/evidence.py`): the request, campaign brief, scopes, deliveries,
   outcome and secondary reports, ad limits and peer deliveries. Reports published after `as_of`
   are excluded; a result not yet known is marked pending. Code computes cost per outcome,
   secondary rates and whether each meets the limit.
2. **Recommendation** (code, `agent/recommend.py`): ranks the passing ads for the client's
   objective, using contribution values stated in the question when present
   (`agent/value_terms.py`). The model may depart from it only for a listed constraint; a report
   that credits an ad, a cap the ranking already applies or a pending result is not one
   (`agent/departure.py`). When the question allows only one
   booking, it suggests only the best complete option (`agent/booking.py`), or none; when the
   question itself defines the options, it suggests nothing.
3. **Agent loop** (model, at most 8 rounds): tools `describe_media`, `get_video_segments`,
   `get_ab_test`, `calculate`, `check_plan`, `submit_plan`. All arithmetic goes through code.
4. **Rule check** (code, `agent/checks.py`): budget sum, eligible scopes, caps and ad limits, the
   secondary limit, reported values, the conditions the model listed from the question, one booking
   only where the question's wording requires it, and creative advice aimed at campaign ads. On
   submit, unknown cited IDs and A/B findings without a `get_ab_test` call are sent back. If no submission
   is accepted by the last round, the fallback is the last submitted plan with no rule errors, else
   the ranking's plan if it passes, else a plan that spends nothing (`agent/fallback.py`); the trace
   records which.
5. **Trace**: `traces/<case_id>.json` holds every tool call, the final plan and token usage.

## Setup

This folder must be named `code/` and sit next to the supplied `dataset/` folder. If you have
`code.zip`, extract it into a folder called `code`. Run every command from the folder above
`code/`. Developed with Python 3.12 on Windows.

```powershell
python -m venv .venv
.venv\Scripts\Activate.ps1          # macOS/Linux: source .venv/bin/activate
pip install -r code/requirements.txt
Copy-Item code/.env.example code/.env   # then put your GEMINI_API_KEY in code/.env
```

The key needs a paid-tier Gemini project: a full run makes about 1,700 calls.

code/cache/media/ is included on purpose: it holds the media descriptions the scored run used, so a rerun reads the same media descriptions without new vision calls; deleting it makes the first run regenerate them (~$0.18).

## Reproduce output.csv

```
python code/main.py --cases scored --workers 8 --force
```

It takes about 6 minutes and writes `output.csv` next to `code/`. `--force` reruns every case even
though `traces/` already holds the submitted run, and **overwrites those traces**; copy the folder
first if you want to keep them.

If a case fails (for example, the API stays unavailable), the run exits with an error and lists the
failed cases. Their rows spend nothing and their old traces are left in place, so rerun them by ID
with `--force`, then run `--cases scored` without `--force` to rewrite `output.csv`.

Other case sets: `--cases sample` (writes `code/output_sample.csv`) or `--cases case_01,case_02`
(writes `code/output_cases.csv`).

## Evaluator and usage report

```
python code/evaluation/main.py          # -> code/evaluation/evaluation.md
python code/evaluation/usage_report.py  # -> code/evaluation/usage_report.md (no model calls)
```

The evaluator reads `output.csv` and the traces; it changes neither. `--cases case_36,case_37`
prints those verdicts without rewriting the report. To include the sample accuracy figure, run
`--cases sample` first.

## How comparisons are used

- **Completed A/B tests.** The pack lists the tests reported by `as_of`, and `get_ab_test` returns
  both arms with their delivery, outcomes, secondary results, what changed and what was held fixed.
  An element (a line of copy, an image detail) gets credit only if the test changed that element
  alone; otherwise the plan says only that one ad beat the other. A finding goes into
  `comparisons_json` as `analyzed`.
- **Proposed tests.** When a question needs new evidence, the plan proposes arms, what varies, what
  stays fixed and a decision rule on both the primary and secondary results. If the question gives
  prices, the cost comes from `calculate test_budget` with whether it fits the money left, and the
  deadline when a result date is given. Test money is never counted as an allocation.
- **Peer deliveries** are benchmarks or idea sources only, and are never funded.

## How the evaluator reviews decisions

Each scored case is reviewed twice.

- **Code checks** (`evaluation/code_checks.py`): output contract, row equal to the traced plan, the
  rule check against a freshly built pack, a departure from the ranking with no listed constraint
  behind it, signed indivisible bookings funded in full or not at
  all, every cited ID existing at `as_of`, reported metrics matching the records, and notes on tool
  use (for example a video question with no media tool call).
- **AI judge** (`evaluation/judge.py`): grades evidence, reasoning and decision as pass, note or
  fail with one sentence each, from a compact evidence summary. Temperature 0.

**FAIL** is any code error or judge fail, **PASS WITH NOTES** any note, otherwise **PASS**.
Judgements are cached in `evaluation/judgements/` by a hash of their input, so rerunning on the
same run is free and a changed plan is judged again.

Limits: the judge is the same model as the agent and can share its mistakes, and it sees a summary
rather than the whole pack. A PASS is not proof: a plan that spends nothing, or departs from the
ranking for a weak reason, can pass. `evaluation/hand_checks.md` records a manual check of the
submitted run, including errors the evaluator passed; after a new run it no longer applies.

## Results of the submitted run

| | |
|---|---|
| Evaluator verdicts (500 cases) | 481 PASS, 15 PASS WITH NOTES, 4 FAIL |
| FAIL verdicts confirmed by hand | 0 of 4 (all judge or code-check false alarms) |
| Wrong plans found by hand among passing cases | 5 (see `evaluation/hand_checks.md`) |
| Fallbacks | 1 (the code ranking's plan) |
| Exact allocation matches on the 37 worked samples | 36 (the rules were tuned on these) |

## Cost

Submitted run (500 requests), estimated from token counts at $0.30 input, $0.03 cached input and
$2.50 output per million tokens:

| Part | Cost |
|---|---|
| Agent, 500 cases | about $5.09 ($0.0102 per case) |
| Media descriptions, one-off (cached in `cache/media/`) | about $0.18 |
| Evaluator's judge | about $0.65 |

Token counts are in [evaluation/usage_report.md](evaluation/usage_report.md).

## Nondeterminism

- Temperature is 0, but the model can still answer differently between runs: a rerun may use other
  tool calls, wording and occasionally another allocation. A new `output.csv` will not be
  byte-identical to the submitted one.
- The code steps (pack, ranking, checks, output format) are deterministic for the same data.
- Media descriptions are cached, so every run reads the same ones. Deleting `cache/` regenerates
  them and can change what the agent sees.
- Gemini's prompt caching changes the cost from run to run, not the answers' inputs.
- Calls are retried up to 3 times on rate limits (429) and server errors (5xx). Other errors, such
  as exhausted credits (402), fail the case; see above for rerunning it.
