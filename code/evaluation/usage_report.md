# Token usage and cost

- Provider: Google Gemini API. Model (every step): `gemini-3.5-flash-lite`.
- Requests in the run: 500.
- Prices per million tokens: $0.30 input, $0.03 cached input, $2.50 output (thinking billed as output). Costs are estimates from token counts, not a bill.
- Cached input is part of the input count and is charged at the cached price.

## Agent: the scored run that produced output.csv

From the usage saved in the 500 scored traces (successful calls).

| | Calls | Input | Cached input | Output | Thinking | Est. cost |
|---|---|---|---|---|---|---|
| Total | 1,360 | 11,192,881 | 4,959,568 | 898,124 | 0 | $4.2641 |
| Average per request | 2.72 | 22,386 | 9,919 | 1,796 | 0 | $0.008528 |

## Media descriptions (one-off)

88 calls made once, before the run, and cached in `code/cache/media/`; the scored run reused the cache. Figures are the totals printed by `describe_all_media.py` (87 calls, plus 1 retry call).

| | Calls | Input | Cached input | Output | Thinking | Est. cost |
|---|---|---|---|---|---|---|
| Total | 88 | 136,587 | 0 | 53,698 | 0 | $0.1752 |
| Average per request | 0.18 | 273 | 0 | 107 | 0 | $0.000350 |

## Evaluator: AI judge

From the usage saved with the judgements in `code/evaluation/judgements/`, including repeat calls for cases judged again after an evaluator check changed.

| | Calls | Input | Cached input | Output | Thinking | Est. cost |
|---|---|---|---|---|---|---|
| Total | 506 | 1,390,105 | 0 | 69,764 | 0 | $0.5914 |
| Average per request | 1.01 | 2,780 | 0 | 140 | 0 | $0.001183 |

## Overall

| Part | Calls | Input | Cached input | Output | Thinking | Est. cost |
|---|---|---|---|---|---|---|
| Agent | 1,360 | 11,192,881 | 4,959,568 | 898,124 | 0 | $4.2641 |
| Media descriptions | 88 | 136,587 | 0 | 53,698 | 0 | $0.1752 |
| Judge | 506 | 1,390,105 | 0 | 69,764 | 0 | $0.5914 |
| **All** | 1,954 | 12,719,573 | 4,959,568 | 1,021,586 | 0 | $5.0308 |

Overall average per request: $0.010062.

## Not included

Development and tuning runs: the worked samples, smoke-test cases, single-case tests and the two earlier prompt tests of the Starbucks video description (about 2 calls).
