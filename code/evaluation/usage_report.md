# Token usage and cost

- Provider: Google Gemini API. Model (every step): `gemini-3.5-flash-lite`.
- Requests in the run: 500.
- Prices per million tokens: $0.30 input, $0.03 cached input, $2.50 output (thinking billed as output). Costs are estimates from token counts, not a bill.
- Cached input is part of the input count and is charged at the cached price.

## Agent: the scored run that produced output.csv

From the usage saved in the 500 scored traces (successful calls).

| | Calls | Input | Cached input | Output | Thinking | Est. cost |
|---|---|---|---|---|---|---|
| Total | 1,794 | 15,852,747 | 7,711,177 | 966,010 | 0 | $5.0888 |
| Average per request | 3.59 | 31,705 | 15,422 | 1,932 | 0 | $0.010178 |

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
| Total | 500 | 1,597,330 | 0 | 68,672 | 0 | $0.6509 |
| Average per request | 1.00 | 3,195 | 0 | 137 | 0 | $0.001302 |

## Overall

| Part | Calls | Input | Cached input | Output | Thinking | Est. cost |
|---|---|---|---|---|---|---|
| Agent | 1,794 | 15,852,747 | 7,711,177 | 966,010 | 0 | $5.0888 |
| Media descriptions | 88 | 136,587 | 0 | 53,698 | 0 | $0.1752 |
| Judge | 500 | 1,597,330 | 0 | 68,672 | 0 | $0.6509 |
| **All** | 2,382 | 17,586,664 | 7,711,177 | 1,088,380 | 0 | $5.9149 |

Overall average per request: $0.011830.

## Not included

Development and tuning runs: the worked samples, smoke-test cases, single-case tests, two earlier full scored runs and their evaluations (replaced by this one), and the two earlier prompt tests of the Starbucks video description (about 2 calls).
