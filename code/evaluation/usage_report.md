# Token usage and cost

- Provider: Google Gemini API. Model (every step): `gemini-3.5-flash-lite`.
- Requests in the run: 500.
- Prices per million tokens: $0.30 input, $0.03 cached input, $2.50 output (thinking billed as output). Costs are estimates from token counts, not a bill.
- Cached input is part of the input count and is charged at the cached price.

## Agent: the scored run that produced output.csv

From the usage saved in the 500 scored traces (successful calls).

| | Calls | Input | Cached input | Output | Thinking | Est. cost |
|---|---|---|---|---|---|---|
| Total | 1,719 | 14,814,607 | 7,104,161 | 943,966 | 0 | $4.8862 |
| Average per request | 3.44 | 29,629 | 14,208 | 1,888 | 0 | $0.009772 |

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
| Total | 500 | 1,600,644 | 0 | 69,107 | 0 | $0.6530 |
| Average per request | 1.00 | 3,201 | 0 | 138 | 0 | $0.001306 |

## Overall

| Part | Calls | Input | Cached input | Output | Thinking | Est. cost |
|---|---|---|---|---|---|---|
| Agent | 1,719 | 14,814,607 | 7,104,161 | 943,966 | 0 | $4.8862 |
| Media descriptions | 88 | 136,587 | 0 | 53,698 | 0 | $0.1752 |
| Judge | 500 | 1,600,644 | 0 | 69,107 | 0 | $0.6530 |
| **All** | 2,307 | 16,551,838 | 7,104,161 | 1,066,771 | 0 | $5.7144 |

Overall average per request: $0.011429.

## Not included

Development and tuning runs: the worked samples, smoke-test cases, single-case tests, an earlier full scored run and its evaluation (replaced by this one), and the two earlier prompt tests of the Starbucks video description (about 2 calls).
