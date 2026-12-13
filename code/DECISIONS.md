# Decisions

## 1. The problem

**In one sentence:** for each request, fund eligible ads within the client's limits using only evidence available by the decision date, and explain why.

| | |
|---|---|
| **Input** | 500 requests in `dataset/marketing_requests.csv` (case_id, campaign_id, question, as_of, budget, objective, success event, secondary metric + operator + limit), 8 SQLite databases, 30 campaign briefs, ~70 images and videos |
| **Output** | `output.csv` at the repository root: 500 rows × 8 columns (allocations, unallocated budget, decision metrics, creative recommendations, comparisons, evidence references, rationale) |
| **Also required** | An evaluator (one verdict per case in `evaluation/evaluation.md`) and a token usage report (`evaluation/usage_report.md`) |
| **Success** | Eligible ads and scopes only, budget reconciles, objective met within the secondary limit, every claim backed by evidence available by `as_of` |

### What the agent recommends
- which ad to fund
- where to run it
- how to split the budget
- optionally, a creative edit and an A/B test

It leaves unsupported spending unallocated and explains what would change the plan.

### Two kinds of evidence
- **Delivery dimensions** (market, audience, placement, platform) decide **where to invest**.
- **Creative tags** (image detail, video opening, headline, offer, CTA) decide **what to keep or test next**.

### Rules that cost points if missed
1. **`as_of` cutoff:** only reports published by the decision date count. Anything later is ignored or pending.
2. **A/B credit:** credit a specific element only if the test changed only that element; otherwise only "ad A beat ad B". A proposed test states the arms, what changes, what stays fixed, and which primary/secondary result would change the plan, plus cost and timing when the request gives them.
3. **Hard constraints:** eligible ads and scopes only; respect scope caps, ad limits and shared caps; allocations + unallocated = budget; check the secondary limit with the request's operator (`<=` or `>=`; a value exactly at the limit passes).
4. **Peer ads:** benchmarks or idea sources only, never funded. Benchmark only if goal, audience and measurement window are comparable.

### Key observation
The 500 requests follow about 20 repeating question templates (e.g. "Which creative earns the next $X", "Book at most one complete block", "A past campaign report looks stronger", "Which existing ad can we fund under the placement review"). Some are formulas, some need creative inspection (image/video), some need A/B reasoning.

## 2. Data rules (verified on case_01)
- A report is **usable** only if `reported_on <= as_of`. Reports with `reported_on > as_of` are excluded entirely.
- A usable row with an empty count/numerator and a `settles_on` date is **pending** (value not known yet).
- Ad limits apply only if `effective_on <= as_of`.
- Join path: `case_id` → case_scopes → delivery_report (`scope_id`) → outcome / secondary / video segment reports (`delivery_id`); ad_limits by `scope_id` + `ad_id`; ab_tests by `delivery_id`; ads by `ad_id`; brief by `campaign_id`.
- Check on case_01 (as_of 2026-06-05): Boston video $6/order with 12% uninstalls (fails the 10% limit), Boston text $9/order with 4% (passes, capped at $55 by ad-limit_01), Seattle video 3.33% (passes, scope cap $110), Seattle text uninstall report pending (secondary-report_05 is dated Jun 8, after the cutoff). This matches the worked answer.

## 3. Design (locked)

**Pattern:** evaluator-optimizer with a tool-using agent at its core (Anthropic, "Building effective agents"), on a fixed starting pack.

**Why not a fully autonomous agent:** the challenge asks for an agent with retrieval tools whose evidence trail can be evaluated, and explicitly encourages deterministic verification, caching and token efficiency. Every case needs the same core data, and the evidence per case is small (~10–40 rows). So code prepares it precisely and the model spends its effort on judgement.

### Flow per case
| # | Step | Who | Why |
|---|---|---|---|
| 1 | Load request + brief | Code | Simple lookup |
| 2 | Build the starting evidence pack (scopes, deliveries, outcomes, secondary reports, ad limits), with the `as_of` rules applied | Code | Must be exact every time |
| 3 | Agent loop, max 8 rounds: reads the pack, calls tools when needed, must pass `check_plan` before answering | LLM | Judgement: which ads, creative, comparisons, rationale |
| 4 | Final check: budget sum, eligible scopes, caps, limit operator, cited IDs available by `as_of`; one more agent turn on failure | Code | Rules that must never break |
| 5 | Write the CSV row + `traces/<case_id>.json` with every tool call and result | Code | Exact format; evidence trail for the evaluator |

**Agent tools:** `describe_media` (cached once per file), `get_video_segments`, `get_ab_test`, `calculate`, `check_plan`.

### Rejected alternatives
| Option | Why not |
|---|---|
| Fully autonomous agent | 5–10 calls per case × 500; less predictable; can skip data or ignore `as_of` |
| Pure rules | Penalised by the challenge; creative and A/B judgement needs a model |
| Single call without checks | No safety net for budget and limit errors |
| Routing by question template | Reserved for phase 5, only if specific families fail on the sample tests |

## 4. Architecture
```
code/
├── main.py              # runs all requests -> ../output.csv
├── README.md            # setup, run command, design, nondeterminism
├── DECISIONS.md         # this file
├── requirements.txt
├── .env.example         # GEMINI_API_KEY=  (real .env is git-ignored)
├── agent/
│   ├── config.py        # paths, model id, max rounds
│   ├── llm.py           # Gemini client + token usage tracking
│   ├── loop.py          # the agent loop
│   ├── prompts.py       # system prompt + output schema
│   ├── evidence.py      # starting pack, as_of rules
│   ├── checks.py        # check_plan + final check (shared with the evaluator)
│   ├── output.py        # CSV row writer
│   ├── trace.py         # per-case trace JSON
│   └── tools/
│       ├── db.py        # SQLite access (read-only)
│       ├── media.py     # describe_media (cached)
│       ├── video.py     # get_video_segments
│       ├── ab_tests.py  # get_ab_test
│       └── calculate.py # rates, cost per outcome, projections
├── evaluation/          # main.py, evaluation.md, usage_report.md
├── traces/              # one JSON per case (included in code.zip)
└── cache/               # media descriptions
```

## 5. Model and cost
- **Model:** `gemini-3.5-flash-lite` (`gemini-2.5-flash` is no longer available to new users).
- **Free tier was too small:** ~15 requests/min and 500 requests/day; a full run needs ~1,500 calls plus testing.
- **Paid tier enabled** (Tier 1). Listed price: $0.30 per 1M input tokens, $2.50 per 1M output tokens. Estimate ~$0.02 per case, ~$10 per full run.
- **Hard monthly spending cap: 150 PLN** on the Gemini project (usage is suspended when reached).
- **Media descriptions:** one-off cost ~$0.17 for 88 files (60 images, 28 videos), cached in `code/cache/media/`.

## 6. Tests
Sample cases with known answers in `dataset/sample_output.csv`:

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

## 7. Evaluator
- Runs on the agent's full scored run and its traces.
- Checks per case:
  - **Evidence:** right brief, right scope, only evidence available by `as_of`.
  - **Reasoning:** metrics computed from the right records; creative claims follow from evidence; proposed tests answer the question and cover cost and timing when asked.
  - **Decision:** follows the objective; respects eligibility, budget and the secondary limit.
- Writes one verdict per `case_id` to `evaluation/evaluation.md`.
- `evaluation/usage_report.md`: providers and models, number of calls, input/output tokens, totals, average per request, estimated total and per-request cost (from the final full run).

## 8. Log
| Time (Sat 12 Dec) | Decision or event |
|-------------------|---|
| 13:30             | Challenge started. Repo cloned to `C:\dev` (outside OneDrive). |
| 16:30             | Phase 1 done: problem understood, 13 sample test cases chosen. `CLAUDE.md` imports `AGENTS.md` so `log.txt` is kept. |
| 16:50             | Data explored: small dataset, ~10–40 rows per case; join path and `as_of` fields identified. |
| 17:20             | Design locked: tool-using agent on a fixed starting pack, with code checks (evaluator-optimizer). Compared 7 options (single call, chaining, chaining + evaluator, routing, orchestrator-workers, parallelization, autonomous agent). |
| 17:25             | Re-read the challenge text: a fully autonomous agent is not required; tools + traces + code verification are. Design confirmed. |
| 17:40             | Free Gemini tier too small (500 req/day vs ~1,500 per run). Enabled paid tier, hard monthly cap 150 PLN. |
| 17:45             | Data rules verified on case_01: the as_of filter reproduces the worked answer. Phase 3 (tools) started. |
| 17:50             | Schedule adjusted: phase 3 (tools) 17:45–19:00, phase 4 (end to end) 19:00–22:00, phase 5 (testing) 22:00–00:30. |
| 18:05             | Evidence pack built (db.py, evidence.py): as_of rules applied, superseded reports kept with the newest marked "latest", request numbers converted. Builds for all 537 cases. |
| 18:15             | Build order: calculator and check_plan before media tools, because they're on the critical path to a safe answer. |
| 18:25             | calculate.py and check_plan built. All 37 worked sample plans pass check_plan with zero errors (checks aren't too strict); 6 kinds of broken plan are all caught. Written in the claude.ai planning chat. |
| 18:35             | get_ab_test and get_video_segments built, reproducing case_01's worked numbers (arms $6/12% vs $9/4%; best CTA segment 00:03–00:04). The pack lists the available A/B tests and video segments. |
| 18:50             | Gemini API verified (paid tier, gemini-3.5-flash-lite). llm.py: one shared client, retries on 429/5xx, input/output/thinking tokens logged for the usage report. |
| 19:10             | describe_media prompt enriched (framing, verbatim text with positions, audio separate, sound-off readability, 2-second opening steps) because several question types depend on them. Timestamps in answers come from video segment reports; descriptions explain what is shown. |
| 19:15             | Phase 3 done: all 88 media described and cached (~$0.17). requirements.txt added. |
| 19:20             | Agent loop working (prompts, toolbox, loop, output, trace, main); tool declarations and dispatch live in agent/toolbox.py to keep loop.py small; calculate gained total and difference. case_01 matches the worked allocation ($110 / $55 / $15 unallocated); check_plan rejected 2 bad drafts before acceptance. Peer deliveries added to the pack (17 questions name one): benchmarks only, never funded. The field guide is loaded from output_json.md without its worked examples (they are one case's answer). ~$0.036/case. |
| 19:31             | First full sample run: 5 of 37 fell back because rounds ran out. Code now computes each delivery's cost per outcome and secondary rate (with meets_limit) in the pack, so calculate is only for totals, differences and projections; from round 6 only submit_plan is allowed; calculate errors name the expected arguments. Rerun: 36/37 pass, 1 fallback, $0.75 (~$0.020/case). Found: 8 accepted plans allocate nothing, so score against the worked samples before further fixes. |
| 19:37             | Scoring baseline: 12/37 exact allocation matches, mostly under-spending (20 cases); 50/59 worked allocations sit exactly at the scope cap or ad limit, the rest mostly at the remaining budget. Prompt now states the funding rule (best passing ad up to min(scope cap, ad limit, budget)); submit_plan sends a plan with unused capacity back once; check_plan rejects funded pairs whose reported secondary result differs from the pack. |
| 19:44             | 19/37 exact; most misses: a dearer passing ad, a split, or less than the cap. agent/recommend.py ranks each scope's passing ads per objective (lowest cost per outcome, most projected outcomes, highest net value) and suggests amounts, best (ad, scope) pairs first. It is a recommendation in the pack: the model follows it unless the question or evidence says otherwise, and explains why. |
| 19:49             | 36/37 exact; the miss was an unexplained departure. submit_plan now sends back a plan whose allocations differ from the recommendation (replaces the unused-capacity check, which it covers) and accepts it on a later round only if the rationale states the reason in a fixed sentence. |
| 19:56             | 20 scored cases showed misses the samples didn't: shared cap, whole block, a dashboard export replacing a signed reconciliation, a false departure reason. Reports now rank signed > ordinary > export; the model lists typed constraints first and check_plan verifies shared_cap (two or more ads), single_block/full_budget_alternatives and min_outcomes; a departure sentence without a departure is rejected; net values must come from calculate (available until the last round). What-if calculations never change the allocation. The question is not parsed in code. |
| 19:59             | Last tuning round: test money is never an allocation (it goes in the proposed comparison with cost and fit); calculate gained test_budget; net values must use a projected outcome count and a spend within the budget, not past totals. |
| 19:59             | Gemini prepayment credits ran out mid-run (402); topped up, unfinished cases rerun (done 20:03). |
| 20:10             | Agent frozen for scored run 1. |
| 20:20             | Evaluator built (code checks plus a cached AI judge) and usage report. Scored run: 471 PASS, 19 PASS WITH NOTES, 10 FAIL. Six fails are partial blocks: single_block was not extracted, so check_plan never saw the rule. The evaluator reads it from the booking terms. Agent and output.csv unchanged. |
| 20:25             | Evaluator found a real agent gap: 6/10 "one complete block" cases funded a partial second block because the model didn't list the constraint. Fix deferred to phase 5, batched with the other fixes, followed by one final full run + evaluation (~$5), so output.csv and usage_report.md come from the same run. |
| 20:38             | Phase 5 fixes, all general: one allocation when the question says "No partial blocks" or "full-budget alternatives"; creative conditions need describe_media on each candidate; creative advice only targets campaign ads; submit_plan rejects unbacked citations and analyzed comparisons not read with get_ab_test (not on the last round). 10 failing/flagged cases rerun: all pass the evaluator; 13 section 6 samples 13/13. Open: the ranking still suggests a split under block wording, and case_307 and case_440 pick the block with fewer projected orders. Rerun traces set aside; output.csv unchanged. |
| 21:10             | Where one booking is allowed, the ranking now suggests only the best complete option (agent/booking.py; contribution read from the signed terms) and the evaluator checks the choice; for "fixed booking options" (defined only in the question) it suggests nothing. 29 cases rerun: all 20 ranked ones pick the best; case_442 fell back, case_131 failed. Samples 35/37 (was 36/37): case_09 as before, case_26 fell back. output.csv unchanged. |
| 21:14             | Plan JSON followed by stray text is now accepted (first object used, noted in the trace). Fallback when nothing is accepted: last clean submission, else the ranking's plan if it passes check_plan, else empty; fallback stays true and its kind is recorded (agent/fallback.py). case_26, case_131, case_442 rerun: PASS, PASS, PASS WITH NOTES. Samples 36/37 (case_09), no fallbacks. output.csv unchanged. |
| 21:25             | Final run 2 (run 1 backed up in backup/run1/): 480 PASS, 12 PASS WITH NOTES, 8 FAIL (run 1: 471/19/10), 0 fallbacks, $4.89. Hand check: 4 FAILs real, 4 false alarms; 6 more wrong or likely wrong plans passed the evaluator (case_36, 156, 266, 585, 421, 200), so run 2 is not clearly better than run 1 on allocations. Code unchanged; choice of run left open. |
| Sun 09:59 | Run 3 (run 2 backed up in backup/run2/). A report that credits an ad is checked against delivery results, never a reason to depart; a departure needs a listed constraint, and a credit claim, a cap the ranking already applies or a pending result doesn't count (agent/departure.py: sent back at submit, FAIL in the evaluator). The ranking reads value terms stated in the question (agent/value_terms.py). The 7 test cases pass, samples 36/37. Full run: 481 PASS, 15 PASS WITH NOTES, 4 FAIL, 1 fallback, $5.09. Of 19 changed allocations run 3 is right in 14, run 2 in 5 (case_643, 388, 157, 451, 333 are wrong in run 3 and passed the evaluator). Run 3 kept. |
| Sun 10:08 | Run 4 not run. Planned fix: check_plan rejects funding a pair the plan itself reports as failing the secondary limit. It would not have fired on any run 3 plan (case_643 reports its secondary as pending; the failure is only in the rationale). The Gemini prepayment credits ran out (402) before any test case ran, so the change was reverted. Run 3 is final. |
