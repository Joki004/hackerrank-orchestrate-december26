# Decisions

## Problem in 3 lines
- **Input:** 500 requests in `dataset/marketing_requests.csv` (case_id, campaign_id, question, as_of, budget, objective, success event, secondary metric + operator + limit), 8 SQLite databases, 30 campaign briefs, ~70 images and videos.
- **Output:** `output.csv` at the repository root, 500 rows x 8 columns: allocations (ad, scope, USD), unallocated budget, decision metrics with the limit check, creative recommendations, completed or proposed A/B comparisons, evidence references, rationale.
- **Success:** eligible ads and scopes only, budget reconciles, the client's objective is met within the secondary limit, and every claim is backed by evidence available by `as_of`. Plus an evaluator (one verdict per case) and a token usage report.

**In one sentence:** for each request, fund eligible ads within the client's limits using only evidence available by the decision date, and explain why.

## What the agent does
An advisor that recommends, for each request:
- which ad to fund
- where to run it
- how to split the budget
- optionally, a creative edit and a test

It leaves unsupported spending unallocated and explains what would change the plan.

**Flow**
1. Retrieve the client brief
2. Query performance
3. Inspect creative details that could change the decision
4. When a comparison is relevant: use the completed results, or propose what to test next
5. Turn the evidence into a campaign plan

**Two kinds of evidence**
- Delivery dimensions (market, audience, placement, platform) decide **where to invest**.
- Creative tags (image detail, video opening, headline, offer, CTA) decide **what to keep or test next**.

## Rules that cost points if missed
1. **`as_of` cutoff:** only reports published by the decision date count. Anything later is `pending`.
2. **A/B credit:** credit a specific element only if the test changed only that element. Otherwise only "ad A beat ad B". A proposed test states the arms, what changes, what stays fixed, and which primary/secondary result would change the plan. Include test cost (both arms + fees) and timing when the request gives them.
3. **Hard constraints:** only eligible ads and scopes; respect scope caps, ad limits and shared caps; allocations + unallocated = budget; check the secondary limit with the request's operator (`<=` or `>=`, a value exactly at the limit passes).
4. **Peer ads:** benchmarks or idea sources only, never funded. Use as a benchmark only if goal, audience and measurement window are comparable.

## Evaluator
- Runs on the agent's full scored run and its traces.
- Checks per case:
  - **Evidence:** right brief, right scope, only evidence available by `as_of`.
  - **Reasoning:** metrics computed from the right records; creative claims follow from evidence; proposed tests answer the question and cover cost and timing when asked.
  - **Decision:** follows the objective; respects eligibility, budget and the secondary limit.
- Writes one verdict per `case_id` to `code/evaluation/evaluation.md`.
- `code/evaluation/usage_report.md`: providers and models, number of calls, input/output tokens, totals, average per request, estimated total cost and cost per request (from the final full run).

## Key observation
The 500 requests follow about 20 repeating question templates (e.g. "Which creative earns the next $X", "Book at most one complete block", "A past campaign report looks stronger", "Which existing ad can we fund under the placement review"). Some are pure formulas, some need creative inspection (image/video), some need A/B reasoning.

## Tests (sample cases with known answers in `dataset/sample_output.csv`)
| Case | What it tests |
|---|---|
| case_01 | A pending result after `as_of` must not change today's booking |
| case_04 | Tomorrow's report has to be ignored |
| case_02 | The city name alone gives the wrong delivery (eligibility trap) |
| case_15 | An archived scope and inventory that looks eligible but isn't |
| case_25 | A result exactly at a `>=` floor must pass |
| case_11 | A `>=` operator and a percentage-point gap |
| case_08 | Stress test: add one return and recompute the rate |
| case_12 | `net_value` objective |
| case_16 | Spending order with caps, then reconcile the remainder |
| case_32 | Completed A/B test: what can actually be credited |
| case_33 | A peer benchmark that isn't comparable |
| case_34 | Budget = 0 |
| case_637 | Test cost versus remaining budget, and the shortfall |

## Design (draft, to confirm in phase 2 after reading the database schemas)
- **Pattern:** routing by question template, then a short chain per family: gather evidence (code) → plan (LLM) → check (code) → one retry with the error if the check fails.
- **Code does:** SQL retrieval with the `as_of` filter, formulas (block projection, net value), budget/cap/eligibility/limit checks, CSV writing.
- **LLM does:** reasoning over the evidence, creative judgement, comparisons and test proposals, rationale.
- **Media:** describe each image/video once, cache the result.

## Architecture (draft)
```
code/
├── main.py                 # runs all requests -> ../output.csv
├── README.md               # setup, run commands, design, nondeterminism
├── DECISIONS.md            # this file
├── requirements.txt
├── .env.example            # GEMINI_API_KEY=  (real .env is git-ignored)
├── agent/
│   ├── config.py           # paths, model ids, limits
│   ├── llm.py              # model client + token usage tracking
│   ├── router.py           # question -> template family
│   ├── planner.py          # builds the prompt, calls the LLM, parses the plan
│   ├── checker.py          # budget, caps, eligibility, secondary limit
│   ├── formulas.py         # block projection, net value, rates
│   ├── output.py           # 8-column CSV writer, JSON cell formatting
│   ├── trace.py            # per-case trace: tools called, evidence, plan, checks
│   ├── prompts/            # one prompt per template family
│   └── tools/
│       ├── db.py           # SQLite access, always filtered by as_of
│       ├── requests.py     # request + brief
│       ├── scopes.py       # eligibility, caps
│       ├── performance.py  # deliveries, outcomes, secondary reports
│       ├── limits.py       # ad limits, shared caps
│       ├── ab_tests.py     # completed comparisons and arms
│       └── media.py        # image/video descriptions (cached)
├── evaluation/
│   ├── main.py             # runs the checks on output.csv + traces
│   ├── checks.py
│   ├── evaluation.md       # one verdict per case_id (generated)
│   └── usage_report.md     # token usage and cost (generated)
├── traces/                 # one JSON per case (included in code.zip)
└── cache/                  # media descriptions
```

## Log
- 16:30 Phase 1 done: problem understood, test cases chosen, draft design and architecture written.