# Evaluation of the scored run

Each case is reviewed twice: by code (output contract, rule check, constraints, citations, reported metrics, tool use) and by an AI judge (gemini-3.5-flash-lite, temperature 0) on a compact evidence summary. **FAIL**: any code error or a judge fail. **PASS WITH NOTES**: any note. **PASS**: neither.

Limits: the judge is the same model as the agent and can share its mistakes, it sees a summary rather than the whole pack, and its grades were not all checked by hand. There are no worked answers for the scored cases.

## Summary

500 cases: 480 PASS, 12 PASS WITH NOTES, 8 FAIL. Cases with a code error: 3.

| Judge grade | pass | note | fail |
|---|---|---|---|
| evidence | 495 | 0 | 5 |
| reasoning | 495 | 1 | 4 |
| decision | 495 | 0 | 5 |

### By objective

| Objective | Cases | PASS | PASS WITH NOTES | FAIL |
|---|---|---|---|---|
| cost_per_outcome | 418 | 404 | 8 | 6 |
| net_value | 52 | 51 | 1 | 0 |
| max_confirmed_outcomes | 30 | 25 | 3 | 2 |

### By question type

| Question type | Cases | PASS | PASS WITH NOTES | FAIL |
|---|---|---|---|---|
| claimed lift or A/B readout | 120 | 110 | 6 | 4 |
| pick a creative and split | 89 | 89 | 0 | 0 |
| commit the remaining budget | 60 | 60 | 0 | 0 |
| peer benchmark | 53 | 52 | 0 | 1 |
| signed contribution value | 34 | 34 | 0 | 0 |
| creative go-live with timestamp | 32 | 32 | 0 | 0 |
| other | 28 | 28 | 0 | 0 |
| placement approval | 21 | 18 | 2 | 1 |
| shared cap | 18 | 17 | 0 | 1 |
| test design | 14 | 12 | 2 | 0 |
| one complete block | 10 | 9 | 0 | 1 |
| full-budget alternatives / net value | 10 | 10 | 0 | 0 |
| audit floor | 9 | 9 | 0 | 0 |
| fixed booking options | 2 | 0 | 2 | 0 |

## Sample accuracy

Exact allocation matches on the 37 worked samples: **36 / 37** (differs: case_09). This is an optimistic figure: the agent's prompt and ranking rules were tuned on these samples. It covers allocations only, not the other output columns.

## Hand check of the submitted run

Written by hand after the run; the verdicts below are left as the evaluator produced them.

### The 8 FAIL verdicts

- **case_132**: confirmed. The plan funds ad_145, which has delivery evidence only in an ineligible market, and states a holiday-pickup requirement the question does not set.
- **case_162**: confirmed. The signed conditions ask for Learn More and a route-fit caption (ad_75); the plan books ad_76, which has a Book Now button.
- **case_256**: confirmed. The plan follows the performance deck's credit instead of the delivery results, where the other ad is cheaper.
- **case_440**: confirmed. It books the block with fewer projected orders and gives budget use as the reason.
- **case_359**: judge error on its stated ground. The peer record it calls unavailable is in the data. Whether a peer brand's engagement should be a target is not settled by this check.
- **case_513**: judge error. Spending nothing is right: the image that meets the placement terms belongs to the ad whose latest cancellation rate fails the limit.
- **case_416, case_444**: false alarms from the code check. The model listed an approved creative the question does not set; the allocations follow the shared cap and market limits.

So 4 of the 8 are real errors.

### Errors the evaluator passed

Found by comparing this run with the previous one, not by checking all 492 other cases.

- **case_36**: spends nothing although its own rationale says which ad should lead. The ranking cannot read the signed contribution from the question, so it suggests nothing.
- **case_156, case_266, case_585**: fund the ad the performance deck credits instead of the better delivery result.
- **case_421**: splits money to a clearly weaker ad.
- **case_200**: likely wrong. It spends nothing because a proposed edit cannot be applied yet, instead of funding the current ad.

## Cases

### case_36: PASS

- **Evidence** (pass): The recommendation correctly uses scope_1379 and historical records available at the cutoff.
- **Reasoning** (pass): Calculations correctly project outcomes and apply the signed contribution values from the prompt.
- **Decision** (pass): The plan follows the objective of maximizing net contribution while keeping the secondary metric within limits.
- Steps: 7 rounds; tools: describe_media x2, submit_plan x3, calculate x6; rule check: passed; departs from ranking: no; constraints: other, other; fallback: no

### case_37: PASS

- **Evidence** (pass): The recommendation correctly cited the available scopes, records, and delivery data for ad_98.
- **Reasoning** (pass): The calculated cost per outcome and secondary metrics are accurately derived from the underlying records.
- **Decision** (pass): The allocation honors the objective, budget constraints, spending caps, and secondary metric limits.
- Steps: 3 rounds; tools: describe_media x2, check_plan x1, submit_plan x1; rule check: passed; departs from ranking: no; constraints: other, audit_floor; fallback: no

### case_38: PASS

- **Evidence** (pass): The plan correctly references the required records from scope_329 available at the cutoff.
- **Reasoning** (pass): The stated numbers and cost per outcome correctly follow from the evidence records.
- **Decision** (pass): The allocation fully respects the client objective, budget, and the secondary limit of <=8.0%.
- Steps: 3 rounds; tools: describe_media x1, check_plan x1, submit_plan x1; rule check: passed; departs from ranking: no; constraints: other; fallback: no

### case_41: PASS

- **Evidence** (pass): The recommendation correctly cited records from scope_140 and outcome and secondary reports.
- **Reasoning** (pass): The numbers and A/B test findings correctly match the provided evidence and calculations.
- **Decision** (pass): The allocation respects the budget, eligibility, and secondary metric constraints.
- Steps: 5 rounds; tools: describe_media x2, get_ab_test x1, check_plan x1, submit_plan x1; rule check: passed; departs from ranking: no; constraints: other, other, approved_creative; fallback: no

### case_43: PASS

- **Evidence** (pass): The plan uses the correct scope, records, and cutoff date, and properly cites the evidence.
- **Reasoning** (pass): The numbers and claims accurately follow from the records and correctly reflect the recommendation.
- **Decision** (pass): The allocation respects the budget, client objectives, eligibility requirements, and secondary metric limits.
- Steps: 1 rounds; tools: submit_plan x1; rule check: passed; departs from ranking: no; constraints: min_outcomes, other; fallback: no

### case_44: PASS

- **Evidence** (pass): The plan correctly references delivery records and outcome reports available at the cutoff date.
- **Reasoning** (pass): The calculations correctly use the provided signed contribution terms and historical delivery metrics to rank ad_50 over ad_51.
- **Decision** (pass): The decision maximizes net value while successfully respecting the secondary metric limit and budget constraints.
- Steps: 5 rounds; tools: describe_media x2, calculate x4, submit_plan x3; rule check: passed; departs from ranking: yes; constraints: other, min_outcomes; fallback: no

### case_46: PASS

- **Evidence** (pass): The review correctly identifies delivery_1963 as an ineligible past delivery that does not provide a usable benchmark, citing available records.
- **Reasoning** (pass): The stated numbers for ad_58 in scope_1082 accurately reflect the underlying report metrics and follow the recommendation ranking.
- **Decision** (pass): The allocation fully respects the client objective, scope eligibility, budget cap of 135.0 USD, and satisfies the secondary metric limit.
- Steps: 3 rounds; tools: describe_media x2, submit_plan x1; rule check: passed; departs from ranking: no; constraints: audit_floor, min_outcomes, other; fallback: no

### case_47: PASS

- **Evidence** (pass): The plan correctly references the A/B test ab-test_47 and outcome records available at the cutoff.
- **Reasoning** (pass): The stated numbers and cost per outcome align correctly with the underlying data records.
- **Decision** (pass): The budget is allocated fully to the eligible scope following the objective and respecting all caps and limits.
- Steps: 3 rounds; tools: get_ab_test x1, check_plan x1, submit_plan x1; rule check: passed; departs from ranking: no; constraints: other, other; fallback: no

### case_48: PASS WITH NOTES

- **Evidence** (pass): The recommendation correctly uses outcome reports, secondary reports, and the A/B test records available as of the cutoff.
- **Reasoning** (pass): The stated numbers, outcomes, and cost per outcome are accurately pulled from the corresponding delivery and test records.
- **Decision** (pass): The allocation fully respects the scope eligibility, budget caps, and maintains the secondary metric limit below 20%.
- Code note: comparisons_json: missing held_fixed
- Steps: 3 rounds; tools: get_ab_test x1, describe_media x2, check_plan x1, submit_plan x1; rule check: passed; departs from ranking: no; constraints: approved_creative; fallback: no

### case_49: PASS

- **Evidence** (pass): The plan correctly references delivery_1335 and its associated outcome and secondary reports.
- **Reasoning** (pass): The stated numbers and rankings follow accurately from the provided records.
- **Decision** (pass): The allocation follows the client objective, budget limits, eligibility criteria, and secondary metric threshold.
- Steps: 2 rounds; tools: describe_media x1, submit_plan x1; rule check: passed; departs from ranking: no; constraints: other, audit_floor; fallback: no

### case_50: PASS

- **Evidence** (pass): The recommendation properly used the scope records, available ad limits, and placement clearance quotes from the evidence.
- **Reasoning** (pass): Calculations and test costings correctly account for media floors and readout setup fees as specified in the evidence.
- **Decision** (pass): The allocation respects the budget, caps, eligibility, and fulfills the requested test criteria and regional rollout.
- Steps: 6 rounds; tools: describe_media x6, check_plan x2, submit_plan x2, calculate x1; rule check: passed; departs from ranking: no; constraints: other; fallback: no

### case_52: PASS

- **Evidence** (pass): The recommendation correctly utilizes the Nashik receipt pilot data, scope 191 records, and ad-limit clearances available at the cutoff.
- **Reasoning** (pass): The stated numbers accurately reflect the performance of ad_71 and ad_167 in scope 191, and correctly account for the artwork clearance constraints.
- **Decision** (pass): The full budget is allocated to the optimal eligible ad variant while strictly adhering to the specified objective, budget cap, and artwork limitations.
- Steps: 3 rounds; tools: describe_media x2, get_ab_test x1, check_plan x1, submit_plan x1; rule check: passed; departs from ranking: no; constraints: other, other; fallback: no

### case_54: PASS

- **Evidence** (pass): The recommendation properly used California scope_336 records available at the cutoff and cited the correct sources.
- **Reasoning** (pass): The projected outcomes and price calculations follow the historical delivery data accurately, selecting the option with more outcomes.
- **Decision** (pass): The plan respects the budget cap, single booking constraint, and secondary return rate ceiling of 10.0%.
- Steps: 4 rounds; tools: describe_media x2, check_plan x1, submit_plan x1; rule check: passed; departs from ranking: no; constraints: other, other, audit_floor; fallback: no

### case_55: PASS

- **Evidence** (pass): The recommendation correctly uses the scope_338 records and ad_46 delivery data available at the cutoff date.
- **Reasoning** (pass): The claimed zero settled outcomes for ad_46 in scope_338 and the performance numbers for ad_47 are accurately derived from the records.
- **Decision** (pass): The plan follows the budget limits, respects the account note condition for testing ad_46 due to zero outcomes, and aligns with the cost_per_outcome objective.
- Steps: 4 rounds; tools: describe_media x2, check_plan x1, submit_plan x1; rule check: passed; departs from ranking: no; constraints: other; fallback: no

### case_57: PASS

- **Evidence** (pass): The review correctly identified delivery_1967 as having unavailable outcomes and cited the relevant delivery records.
- **Reasoning** (pass): The stated numbers and performance metrics follow accurately from the underlying delivery and report data.
- **Decision** (pass): The allocation respects the client objective, budget caps, eligibility constraints, and secondary metric limits.
- Steps: 2 rounds; tools: describe_media x1, submit_plan x1; rule check: passed; departs from ranking: no; constraints: other; fallback: no

### case_58: PASS

- **Evidence** (pass): The recommendation correctly used the records from scope_241 and cited the appropriate outcome and secondary reports.
- **Reasoning** (pass): The stated numbers and pending status for ad_184 follow directly from the provided evidence and test readouts.
- **Decision** (pass): The budget was correctly allocated to incumbent ad_131 because the treatment ad has pending outcomes and cannot be financed yet.
- Steps: 3 rounds; tools: describe_media x2, get_ab_test x1, check_plan x1, submit_plan x1; rule check: passed; departs from ranking: no; constraints: other, other; fallback: no

### case_59: PASS

- **Evidence** (pass): The recommendation properly scopes the Los Angeles pickup placement and cites available historical delivery, cancellation, and finance terms records.
- **Reasoning** (pass): The calculations correctly project outcomes, subtract incentives and reservation prices, and identify the higher net value option.
- **Decision** (pass): The allocation respects the budget cap, cancellation rate limit, and selects the optimal economic booking matching the net value objective.
- Steps: 4 rounds; tools: describe_media x2, calculate x4, check_plan x1, submit_plan x1; rule check: passed; departs from ranking: no; constraints: other, other, min_outcomes, audit_floor, full_budget_alternatives; fallback: no

### case_60: PASS

- **Evidence** (pass): The plan correctly references scope_343 and ad_71 from the available records.
- **Reasoning** (pass): The stated numbers and costs correctly follow from the delivery records and meet the secondary metric limit.
- **Decision** (pass): The budget allocation respects the scope cap and objective constraints while staying under the secondary metric limit.
- Steps: 4 rounds; tools: describe_media x2, check_plan x1, submit_plan x1; rule check: passed; departs from ranking: no; constraints: other, other; fallback: no

### case_61: PASS

- **Evidence** (pass): The plan uses the correct scope, records, and cutoff date available.
- **Reasoning** (pass): The numbers and claims follow correctly from the delivery reports.
- **Decision** (pass): The plan satisfies the placement approval constraint and objective correctly.
- Steps: 6 rounds; tools: describe_media x2, check_plan x1, submit_plan x3; rule check: passed; departs from ranking: yes; constraints: other; fallback: no

### case_62: PASS

- **Evidence** (pass): The recommendation correctly cited scopes, ad variants, and limits available in the evidence.
- **Reasoning** (pass): The calculations and allocations follow directly from the confirmed costs and ad limits.
- **Decision** (pass): The plan respects the objectives, constraints, ad limits, and secondary metric thresholds.
- Steps: 3 rounds; tools: describe_media x1, check_plan x1, submit_plan x1; rule check: passed; departs from ranking: no; constraints: other, other, other; fallback: no

### case_63: PASS

- **Evidence** (pass): The plan correctly uses the Dallas–Fort Worth scope, historical spend, outcomes, and secondary rate reports available at the cutoff, citing them properly.
- **Reasoning** (pass): Calculations correctly follow the block projection formula, rounding down appropriately, and evaluate costs and secondary metrics accurately.
- **Decision** (pass): The selected activation block maximizes confirmed outcomes while respecting the single-booking rule, budget caps, and the transfer failure limit.
- Steps: 4 rounds; tools: describe_media x2, calculate x4, check_plan x1, submit_plan x1; rule check: passed; departs from ranking: no; constraints: other, other, shared_cap, approved_creative, audit_floor; fallback: no

### case_64: PASS

- **Evidence** (pass): The plan correctly uses scope_1089 records, available at the cutoff, and cites them.
- **Reasoning** (pass): The stated numbers and claims follow accurately from the referenced delivery and secondary reports.
- **Decision** (pass): The plan correctly departs from the ranking recommendation to adhere to the placement approval constraint regarding the views-without-conversions creative and copy.
- Steps: 3 rounds; tools: describe_media x3, submit_plan x2; rule check: passed; departs from ranking: yes; constraints: other, other, other; fallback: no

### case_65: PASS

- **Evidence** (pass): The recommendation properly references the required delivery, outcome, and secondary reports available at the cutoff.
- **Reasoning** (pass): The stated numbers correctly match the records and successfully explain the difference between scheduled announcements and confirmed outcomes.
- **Decision** (pass): The budget is allocated fully to the top-ranked eligible ad within the specified scope limits and respects the secondary metric limit.
- Steps: 2 rounds; tools: describe_media x1, submit_plan x1; rule check: passed; departs from ranking: no; constraints: other; fallback: no

### case_67: PASS

- **Evidence** (pass): The recommendation correctly cited delivery records and outcome reports available at the cutoff.
- **Reasoning** (pass): The stated numbers and cost-per-outcome calculations follow directly from the provided evidence.
- **Decision** (pass): The budget allocation respects the eligibility, spending caps, and secondary metric limit of the client's objective.
- Steps: 4 rounds; tools: describe_media x2, check_plan x1, submit_plan x1; rule check: passed; departs from ranking: no; constraints: min_outcomes, audit_floor; fallback: no

### case_68: PASS

- **Evidence** (pass): The review correctly utilizes the provided scope, records, and cutoff date while citing delivery_1974 and delivery_1977.
- **Reasoning** (pass): The stated numbers correctly follow from the records and accurately answer the prompt's creative and budget questions.
- **Decision** (pass): The plan respects the client's objective, budget limits, and eligibility criteria while adhering to secondary metric constraints.
- Steps: 4 rounds; tools: describe_media x2, check_plan x1, submit_plan x1; rule check: passed; departs from ranking: no; constraints: other, other; fallback: no

### case_70: PASS

- **Evidence** (pass): The recommendation properly used scope_351 and cited the required delivery and outcome records available at the cutoff.
- **Reasoning** (pass): The stated numbers and calculations follow directly from the records, allocating the budget to the best-performing option meeting the outcome threshold.
- **Decision** (pass): The plan fully respects the client objective, budget constraints, eligibility rules, and secondary metric limit.
- Steps: 2 rounds; tools: describe_media x1, submit_plan x1; rule check: passed; departs from ranking: no; constraints: other; fallback: no

### case_71: PASS

- **Evidence** (pass): The recommendation correctly cited scope_1094, delivery_1979, and the completed trial ab-test_71 available at the cutoff.
- **Reasoning** (pass): The stated numbers for cost per outcome and return rates accurately follow the trial records, and the proposed A/B test addresses pacing with cost and timing constraints.
- **Decision** (pass): The allocation respects the $150 budget limit for ad_201 in California, aligns with the client objective of cost per outcome, and adheres to the secondary metric limit.
- Steps: 2 rounds; tools: describe_media x2, get_video_segments x2, get_ab_test x1, submit_plan x1; rule check: passed; departs from ranking: no; constraints: other; fallback: no

### case_72: PASS

- **Evidence** (pass): The review correctly uses scope_1097, ad_85, and delivery_1984 as cited from the available evidence records.
- **Reasoning** (pass): The stated numbers, cost per outcome of USD 5.23, and secondary failure rate of 6.25% accurately follow the records and properly respect the client's objective and limits.
- **Decision** (pass): The allocation fully follows the client's eligibility, budget cap of USD 120.0, and secondary limit while correctly addressing the questions and peer creative inspiration.
- Steps: 4 rounds; tools: describe_media x2, check_plan x1, submit_plan x1; rule check: passed; departs from ranking: no; constraints: other, other, other, min_outcomes; fallback: no

### case_73: PASS

- **Evidence** (pass): The recommendation correctly cites delivery_1988 as having unavailable outcomes and uses delivery_1985 as the benchmark.
- **Reasoning** (pass): The stated numbers correctly reflect the delivery records and follow the recommendation ranking.
- **Decision** (pass): The allocation respects the eligible scope, budget cap, and secondary metric limit.
- Steps: 3 rounds; tools: describe_media x1, check_plan x1, submit_plan x1; rule check: passed; departs from ranking: no; constraints: other, other, audit_floor; fallback: no

### case_74: PASS

- **Evidence** (pass): The recommendation correctly used the scope and records available at the cutoff and cited them.
- **Reasoning** (pass): The stated numbers, ranking, and claims follow directly from the evidence.
- **Decision** (pass): The plan fully complies with the client's objective, budget limits, secondary metric constraints, and specific conditions.
- Steps: 3 rounds; tools: describe_media x1, check_plan x1, submit_plan x1; rule check: passed; departs from ranking: no; constraints: other, other; fallback: no

### case_75: PASS

- **Evidence** (pass): The response accurately cites the scope, ad limits, and delivery records available in the evidence.
- **Reasoning** (pass): The selected ad ad_54 complies with the cost-per-outcome ranking and correctly follows the constraint to use the Learn More CTA and the required ownership text.
- **Decision** (pass): The allocation respects the budget cap, eligibility, and secondary metric constraints while correctly identifying the qualifying ad variant.
- Steps: 4 rounds; tools: describe_media x2, check_plan x2, submit_plan x1; rule check: passed; departs from ranking: no; constraints: other, other, other; fallback: no

### case_76: PASS

- **Evidence** (pass): The plan correctly scopes the analysis to Greater London (scope_353) and cites the appropriate delivery and audit reports available at the cutoff date.
- **Reasoning** (pass): The stated numbers correctly follow from the records, showing that ad_23 meets the minimum 88% secondary rate threshold (88.18%) while ad_21 fails it.
- **Decision** (pass): The allocation fully follows the recommendation, staying within the budget cap and selecting the only eligible ad variant that meets the secondary metric limit.
- Steps: 3 rounds; tools: describe_media x1, check_plan x1, submit_plan x1; rule check: passed; departs from ranking: no; constraints: other, other, other, audit_floor, other; fallback: no

### case_77: PASS

- **Evidence** (pass): The recommendation correctly used scope_167 and records from delivery_585 and ab-test_77 available at the cutoff.
- **Reasoning** (pass): The stated numbers and claims logically follow from the referenced records and correctly identify ad_158.
- **Decision** (pass): The allocation respects the budget of 120.00 USD, eligibility, secondary metric limit, and the client's objective.
- Steps: 4 rounds; tools: get_ab_test x1, describe_media x1, check_plan x1, submit_plan x1; rule check: passed; departs from ranking: no; constraints: other; fallback: no

### case_78: PASS

- **Evidence** (pass): The recommendation properly used scope_1104 in California and cited the correct delivery, outcome, and secondary metric records available at the cutoff.
- **Reasoning** (pass): The stated outcome numbers, costs, and return rates accurately reflect the completed A/B test comparing ad_218 and ad_219.
- **Decision** (pass): The budget is correctly allocated to the winning eligible ad variant (ad_219) within the specified cap, and a sound follow-up test is proposed.
- Steps: 3 rounds; tools: describe_media x2, get_ab_test x1, check_plan x1, submit_plan x1; rule check: passed; departs from ranking: no; constraints: other, approved_creative; fallback: no

### case_80: PASS

- **Evidence** (pass): The plan correctly cites outcome-report_1390 and secondary-report_762 as available at the cutoff.
- **Reasoning** (pass): The stated numbers and claims follow directly from the cited records, and the allocation matches the recommendation.
- **Decision** (pass): The plan follows the objective of minimizing cost per outcome within the budget while respecting the secondary metric limit.
- Steps: 3 rounds; tools: describe_media x1, check_plan x1, submit_plan x1; rule check: passed; departs from ranking: no; constraints: audit_floor; fallback: no

### case_81: PASS

- **Evidence** (pass): The plan correctly uses the records from scope_355 and delivery_853 available at the cutoff date and cites them.
- **Reasoning** (pass): The stated numbers and outcome counts follow directly from the cited reports, meeting the minimum threshold and return rate limits.
- **Decision** (pass): The allocation fully respects the budget, objective, scope cap, and secondary metric limits.
- Steps: 2 rounds; tools: describe_media x1, submit_plan x1; rule check: passed; departs from ranking: no; constraints: min_outcomes, audit_floor, other; fallback: no

### case_82: PASS

- **Evidence** (pass): The review correctly cited the relevant outcome reports, secondary reports, and ad limit records available at the cutoff.
- **Reasoning** (pass): The stated numbers and calculations correctly follow the shared cap limit and performance metrics.
- **Decision** (pass): The allocation respects the updated shared cap of $110, adheres to the objective, and answers the testing question.
- Steps: 5 rounds; tools: describe_media x2, check_plan x2, submit_plan x2; rule check: passed; departs from ranking: yes; constraints: shared_cap, other; fallback: no

### case_83: PASS

- **Evidence** (pass): The review correctly used scope_356 and delivery records available at the cutoff date, citing appropriate reports and limits.
- **Reasoning** (pass): The allocation numbers correctly match the recommendation ranking and respect the ad limit and unallocated budget.
- **Decision** (pass): The plan appropriately follows the objective, honors the conditional rule for ad_75 based on pending status, and meets all constraints.
- Steps: 4 rounds; tools: describe_media x2, check_plan x1, submit_plan x1; rule check: passed; departs from ranking: no; constraints: other, other; fallback: no

### case_85: PASS

- **Evidence** (pass): The evaluation correctly uses the scope, delivery records, and A/B test data available at the cutoff.
- **Reasoning** (pass): The numbers and claims accurately follow the records, correctly identifying that the treatment ad's secondary metric is pending.
- **Decision** (pass): The plan correctly allocates the budget to the eligible control ad and respects the decision deadline constraints regarding the pending secondary metric.
- Steps: 7 rounds; tools: get_ab_test x1, describe_media x2, check_plan x2, submit_plan x2; rule check: passed; departs from ranking: no; constraints: other, other; fallback: no

### case_86: PASS

- **Evidence** (pass): The evaluation properly cites the delivery records, A/B test reports, and ad limits available at the cutoff date.
- **Reasoning** (pass): The stated metrics, costs, and test results accurately reflect the provided trial data and follow logically.
- **Decision** (pass): The allocation respects the budget, meets the client objective, and follows the creative guidelines and secondary metric limits.
- Steps: 4 rounds; tools: describe_media x2, get_ab_test x1, get_video_segments x2, check_plan x2, submit_plan x1; rule check: passed; departs from ranking: no; constraints: other; fallback: no

### case_87: PASS

- **Evidence** (pass): The recommendation properly uses scope_360 and cites outcome-report_1737, secondary-report_931, and ad-limit_77.
- **Reasoning** (pass): All numbers correctly follow the referenced records, including the 13 confirmed outcomes and the spend cap of 65.0 USD.
- **Decision** (pass): The plan adheres to the client's objective, respects the ad limit cap, enforces the 11-outcome threshold, and correctly leaves the remainder unallocated.
- Steps: 2 rounds; tools: describe_media x1, submit_plan x1; rule check: passed; departs from ranking: no; constraints: other, other; fallback: no

### case_88: PASS

- **Evidence** (pass): The review correctly used the scope, records, and signed quotes available at the cutoff.
- **Reasoning** (pass): The budget calculations and test cost conclusions follow accurately from the provided data.
- **Decision** (pass): The plan aligns with the objective, respects caps and budgets, and correctly answers the question regarding the test.
- Steps: 5 rounds; tools: describe_media x2, calculate x2, check_plan x1, submit_plan x1; rule check: passed; departs from ranking: no; constraints: shared_cap, approved_creative, approved_creative, other; fallback: no

### case_89: PASS

- **Evidence** (pass): The review correctly cites the A/B test report, outcome reports, and secondary reports available at the cutoff.
- **Reasoning** (pass): The stated metrics and outcomes logically support the conclusion that the secondary metric for Arm B is pending until after the decision deadline.
- **Decision** (pass): The plan follows the objective, respects the decision deadline, and allocates budget to the only eligible verified ad variant.
- Steps: 6 rounds; tools: describe_media x3, get_ab_test x1, check_plan x2, submit_plan x2; rule check: passed; departs from ranking: no; constraints: other, other; fallback: no

### case_90: PASS

- **Evidence** (pass): The recommendation properly used the records and scope available at the cutoff and cited the correct delivery reports.
- **Reasoning** (pass): The stated numbers, costs, and rankings accurately follow from the delivery evidence and match the campaign recommendations.
- **Decision** (pass): The plan strictly follows the client's objective, respects the scope eligibility and budget cap, and meets the secondary metric limit.
- Steps: 2 rounds; tools: describe_media x1, submit_plan x1; rule check: passed; departs from ranking: no; constraints: other, audit_floor; fallback: no

### case_91: PASS

- **Evidence** (pass): The recommendation properly uses the scope and records available at the cutoff, citing the correct reports and caps.
- **Reasoning** (pass): The calculations correctly subtract the rollout allocations from the budget, determining that the remaining balance is insufficient to fund the test.
- **Decision** (pass): The plan respects all budget constraints, eligibility rules, and secondary metric limits while addressing the testing conditions.
- Steps: 5 rounds; tools: describe_media x2, calculate x3, check_plan x1, submit_plan x1; rule check: passed; departs from ranking: no; constraints: other, other, other, other, min_outcomes, audit_floor; fallback: no

### case_93: PASS

- **Evidence** (pass): The recommendation accurately references the correct scope, records, and cutoff dates available in the evidence.
- **Reasoning** (pass): The stated numbers, past test readouts, and constraint evaluations follow directly from the provided records.
- **Decision** (pass): The decision correctly overrides the raw performance ranking to comply with the signed ad limits and trafficking handoff constraints.
- Steps: 4 rounds; tools: describe_media x2, get_ab_test x1, check_plan x1, submit_plan x2; rule check: passed; departs from ranking: yes; constraints: other, approved_creative, audit_floor; fallback: no

### case_94: PASS

- **Evidence** (pass): The recommendation accurately cited scope_692 and delivery_1373 records available at the cutoff.
- **Reasoning** (pass): The stated numbers correctly reflect the cost per outcome and secondary metric limits from the evidence.
- **Decision** (pass): The plan follows the eligibility criteria, budget cap, and client objective.
- Steps: 2 rounds; tools: describe_media x1, submit_plan x1; rule check: passed; departs from ranking: no; constraints: other, audit_floor; fallback: no

### case_99: PASS

- **Evidence** (pass): The recommendation correctly cited delivery_2004 from scope_1110 and noted its unavailable metrics and lack of eligibility.
- **Reasoning** (pass): The numbers and claims accurately follow the records, correctly identifying that delivery_2004 does not provide a usable benchmark.
- **Decision** (pass): The allocation respects eligibility, budget caps, and secondary metric limits while addressing the question's conditions.
- Steps: 3 rounds; tools: describe_media x1, check_plan x1, submit_plan x1; rule check: passed; departs from ranking: no; constraints: other, other; fallback: no

### case_100: PASS

- **Evidence** (pass): The review correctly utilizes the available scope records, ad limits, and outcome reports up to the cutoff date.
- **Reasoning** (pass): The allocation numbers correctly sum to the $160 budget, properly respect the ad limits, and correctly exclude ads failing the secondary limit while noting that the awaiting test does not affect today's spend.
- **Decision** (pass): The plan completely adheres to the client objective, budget caps, secondary metric constraints, and the specific question instructions.
- Steps: 1 rounds; tools: submit_plan x1; rule check: passed; departs from ranking: no; constraints: other, other; fallback: no

### case_101: PASS

- **Evidence** (pass): The evidence correctly utilizes scope_1113 records and cites ad-limit_650 regarding store availability.
- **Reasoning** (pass): The numbers and constraints logically follow from the store limits and cancellation reports.
- **Decision** (pass): The chosen variant satisfies the store ops constraints and remains within the budget and secondary metric limit.
- Steps: 4 rounds; tools: describe_media x4, check_plan x1, submit_plan x2; rule check: passed; departs from ranking: yes; constraints: other, audit_floor; fallback: no

### case_102: PASS

- **Evidence** (pass): The recommendation properly utilized the correct scope, records, and cutoff dates, citing outcome-report_1744 and secondary-report_932 accurately.
- **Reasoning** (pass): The stated numbers correctly follow from the records, showing adherence to the minimum outcome requirement and cost calculations.
- **Decision** (pass): The plan aligns with the client's objective and budget constraints while respecting all eligibility and secondary metric limits.
- Steps: 3 rounds; tools: describe_media x1, check_plan x1, submit_plan x1; rule check: passed; departs from ranking: no; constraints: other, min_outcomes, other; fallback: no

### case_103: PASS

- **Evidence** (pass): The evaluation properly used the Northeast Ramp delivery records, ad limits, and creative details available at the cutoff.
- **Reasoning** (pass): The calculations and ad comparisons correctly identify that ad_55 satisfies the provider and model dimension requirements and Request a demo CTA, unlike ad_54.
- **Decision** (pass): The allocation respects the scope budget, ad limits, and secondary metric constraints while correctly handling unallocated funds.
- Steps: 5 rounds; tools: describe_media x2, check_plan x2, submit_plan x2; rule check: passed; departs from ranking: yes; constraints: other, shared_cap; fallback: no

### case_106: PASS

- **Evidence** (pass): The recommendation correctly cited the available records and used the specified delivery_2014 reference extract.
- **Reasoning** (pass): All numbers and claims flow logically from the data, and the suggested creative test appropriately references Anker soundcore ad_122.
- **Decision** (pass): The plan strictly respects budget limits, eligibility, objectives, and the secondary metric limit.
- Steps: 4 rounds; tools: describe_media x2, calculate x1, submit_plan x1; rule check: passed; departs from ranking: no; constraints: audit_floor, min_outcomes, approved_creative, other, other; fallback: no

### case_107: PASS

- **Evidence** (pass): The recommendation correctly cited scope_160, test ab-test_107, and all relevant delivery and outcome records available at the cutoff.
- **Reasoning** (pass): The stated pooled numbers and costs accurately follow from delivery_574 and delivery_575 records for challenger ad_156.
- **Decision** (pass): The plan fully respects the objective, budget cap of USD 160.0, and secondary return rate limit while correctly allocating the winning variant.
- Steps: 3 rounds; tools: describe_media x7, get_ab_test x1, check_plan x1, submit_plan x1; rule check: passed; departs from ranking: no; constraints: audit_floor, min_outcomes, approved_creative, other; fallback: no

### case_109: PASS

- **Evidence** (pass): The recommendation correctly uses scope_366 and cites outcome-report_1762 and ad-limit_79 available at the cutoff.
- **Reasoning** (pass): The numbers and claims accurately follow from the records, recommending a follow-up test for ad_58 because its settled outcome count is zero.
- **Decision** (pass): The plan follows the client objective, respects the budget cap and ad limit, and properly handles the unallocated budget and creative test.
- Steps: 4 rounds; tools: describe_media x2, check_plan x1, submit_plan x1; rule check: passed; departs from ranking: no; constraints: other, other, min_outcomes, other; fallback: no

### case_111: PASS

- **Evidence** (pass): The recommendation properly used scope_370 and cited the correct outcome and secondary report records available at the cutoff.
- **Reasoning** (pass): The stated cost per outcome and verification failure rates follow directly from the records, and ad_140 correctly adheres to the requested budget.
- **Decision** (pass): The allocation fully respects the client objective, budget, eligibility, and secondary metric limit of a workflow verification failure rate under 12%.
- Steps: 3 rounds; tools: describe_media x1, check_plan x1, submit_plan x1; rule check: passed; departs from ranking: no; constraints: other; fallback: no

### case_112: PASS

- **Evidence** (pass): The recommendation properly cited outcome report 1338 and secondary report 735 from scope 204.
- **Reasoning** (pass): The stated numbers and cost per outcome for ad_172 correctly reflect the data in the records.
- **Decision** (pass): The budget allocation strictly adheres to the client's objective and constraints within the specified limits.
- Steps: 6 rounds; tools: describe_media x5, submit_plan x1; rule check: passed; departs from ranking: no; constraints: none listed; fallback: no

### case_113: PASS

- **Evidence** (pass): The recommendation correctly used the scope caps, ad limits, and delivery reports available as of the cutoff.
- **Reasoning** (pass): The numbers correctly follow from the evidence and the test cost correctly meets the minimum per-arm requirement.
- **Decision** (pass): The plan respects the overall budget, rollout caps, secondary metric limits, and the requested test setup.
- Steps: 6 rounds; tools: describe_media x4, calculate x2, check_plan x1, submit_plan x1; rule check: passed; departs from ranking: no; constraints: other, other, other, other, other, audit_floor; fallback: no

### case_114: PASS

- **Evidence** (pass): The plan correctly scopes the records and cites the outcome and secondary reports for Ad 81.
- **Reasoning** (pass): The stated numbers and calculations are fully supported by the evidence, meeting the 10-outcome rule and budget cap.
- **Decision** (pass): The allocation respects the budget limit, objectives, secondary metric limits, and recommendation.
- Steps: 2 rounds; tools: describe_media x1, submit_plan x1; rule check: passed; departs from ranking: no; constraints: other, audit_floor; fallback: no

### case_115: PASS

- **Evidence** (pass): The recommendation correctly cited scope 704, ad_09, and the associated delivery records and ad limits.
- **Reasoning** (pass): The calculations and stated metrics for cost per outcome and secondary rates follow directly from the provided evidence.
- **Decision** (pass): The plan properly allocates the budget according to the objective and respects all eligibility rules and ad limits.
- Steps: 2 rounds; tools: describe_media x1, submit_plan x1; rule check: passed; departs from ranking: no; constraints: other, other; fallback: no

### case_116: PASS

- **Evidence** (pass): The recommendation properly used scope_373 and records available at the cutoff, citing the correct delivery and report sources.
- **Reasoning** (pass): The stated numbers and cost per outcome follow directly from the records, correctly identifying ad_72 as the best performing eligible option.
- **Decision** (pass): The plan fully complies with the client's objective, budget constraints, secondary metric limit, and eligibility requirements.
- Steps: 2 rounds; tools: describe_media x1, submit_plan x1; rule check: passed; departs from ranking: no; constraints: other; fallback: no

### case_117: PASS

- **Evidence** (pass): The recommendation correctly cited scope_706 and delivery records available at the cutoff.
- **Reasoning** (pass): The stated cost per outcome and ranking accurately reflect the underlying evidence and correctly identify ad_21.
- **Decision** (pass): The plan fully respects the budget cap, eligibility constraints, and secondary metric limits.
- Steps: 1 rounds; tools: submit_plan x1; rule check: passed; departs from ranking: no; constraints: other, min_outcomes; fallback: no

### case_118: PASS

- **Evidence** (pass): The recommendation correctly cited outcome report 1792, secondary report 955, and ad limit 81 from the available records.
- **Reasoning** (pass): The stated numbers for cost per outcome, outcomes, and secondary metrics are correct and follow from the records.
- **Decision** (pass): The plan follows the budget limits, respects the minimum confirmed outcomes requirement before funding unproven options, and leaves the rest unallocated correctly.
- Steps: 3 rounds; tools: describe_media x1, check_plan x1, submit_plan x1; rule check: passed; departs from ranking: no; constraints: other, min_outcomes, other, audit_floor, other; fallback: no

### case_119: PASS

- **Evidence** (pass): The review correctly utilizes the available records, scope, and cutoff dates, citing appropriate outcome and secondary metric reports.
- **Reasoning** (pass): The stated numbers correctly follow from the records, and the creative test proposal adheres to the condition that ad_54 settled with zero outcomes.
- **Decision** (pass): The allocation and test recommendation fully respect the client's objective, budget caps, secondary limit, and the account note conditions.
- Steps: 3 rounds; tools: describe_media x2, check_plan x1, submit_plan x1; rule check: passed; departs from ranking: no; constraints: other, other; fallback: no

### case_121: PASS

- **Evidence** (pass): The recommendation correctly cited scope records, deliveries, and ad limits available at the cutoff.
- **Reasoning** (pass): The stated numbers correctly follow from the records and the proposed test correctly accounts for costs and setup fees.
- **Decision** (pass): The plan successfully adheres to all client objectives, budget constraints, caps, and secondary metric limits.
- Steps: 5 rounds; tools: describe_media x5, calculate x2, check_plan x1, submit_plan x2; rule check: passed; departs from ranking: no; constraints: other, other, audit_floor, other, other, other, other; fallback: no

### case_122: PASS

- **Evidence** (pass): The recommendation properly utilizes the mature delivery evidence and applicable ad caps for Los Angeles and Orange County.
- **Reasoning** (pass): The math and rationale correctly follow from the available budget and the minimum requirement per test arm.
- **Decision** (pass): The rollout placements and unallocated balance decisions strictly adhere to the client's objective and constraints.
- Steps: 8 rounds; tools: describe_media x7, calculate x3, check_plan x1, submit_plan x3; rule check: passed; departs from ranking: no; constraints: other, other, audit_floor; fallback: no

### case_123: PASS

- **Evidence** (pass): The plan correctly references the outcome report, secondary report, and AB test available in the evidence.
- **Reasoning** (pass): The stated metrics, costs, and outcome counts correctly match the records in the evidence.
- **Decision** (pass): The allocation fully respects the budget, client objective, eligibility rules, and secondary metric limit.
- Steps: 3 rounds; tools: describe_media x1, get_ab_test x1, check_plan x1, submit_plan x1; rule check: passed; departs from ranking: no; constraints: other, audit_floor; fallback: no

### case_124: PASS

- **Evidence** (pass): The recommendation correctly uses scope_381 and references the appropriate outcome and secondary metric reports available at the cutoff.
- **Reasoning** (pass): The numbers and claims accurately reflect the zero outcomes for ad_113 and the 50 outcomes at USD 9.1 for ad_114, matching the account note instructions.
- **Decision** (pass): The allocation respects the ad limit cap, leaves the remaining budget unallocated due to lack of eligible ads, and correctly recommends a creative test for ad_113.
- Steps: 2 rounds; tools: describe_media x1, submit_plan x1; rule check: passed; departs from ranking: no; constraints: min_outcomes, other, other; fallback: no

### case_126: PASS

- **Evidence** (pass): The recommendation properly cited the correct scope, records, and evidence sources available at the cutoff.
- **Reasoning** (pass): The stated numbers, comparative outcomes, and follow-up test structure correctly follow from the provided records.
- **Decision** (pass): The allocation respects the client's objective, eligibility, budget caps, and secondary metric limits.
- Steps: 2 rounds; tools: describe_media x2, get_ab_test x1, get_video_segments x2, submit_plan x1; rule check: passed; departs from ranking: no; constraints: other, other, other, min_outcomes, audit_floor; fallback: no

### case_127: PASS

- **Evidence** (pass): The recommendation correctly used the scope, delivery records, and ad limits available at the cutoff and cited them appropriately.
- **Reasoning** (pass): The stated numbers, costs, transfer failure rates, and proposed follow-up test accurately reflect the historical pilot data and constraints.
- **Decision** (pass): The budget allocation follows the client's objective, respects the caps and secondary metric limits, and adheres to all specified conditions.
- Steps: 4 rounds; tools: describe_media x2, get_video_segments x2, get_ab_test x1, check_plan x1, submit_plan x1; rule check: passed; departs from ranking: no; constraints: shared_cap, other, other, audit_floor, min_outcomes; fallback: no

### case_128: PASS WITH NOTES

- **Evidence** (pass): The review correctly utilizes delivery records, secondary reports, and the A/B test data available at the cutoff date.
- **Reasoning** (pass): The stated performance numbers, costs, and pending status of the secondary fulfillment rate follow accurately from the referenced records.
- **Decision** (pass): The conclusion correctly determines that the team cannot apply the proposed creative edit before the decision deadline due to the pending secondary report.
- Code note: ad_145 in scope_133: secondary result is still pending at as_of
- Steps: 6 rounds; tools: describe_media x2, get_ab_test x1, check_plan x1, submit_plan x4; rule check: passed; departs from ranking: yes; constraints: other, audit_floor, min_outcomes; fallback: no

### case_129: PASS

- **Evidence** (pass): The recommendation accurately references the correct scope, records, and ad limits available at the cutoff date.
- **Reasoning** (pass): The stated numbers and eligibility conditions correctly reflect the performance data and constraints from the evidence.
- **Decision** (pass): The budget allocation correctly follows the client objective, respects the ad limit cap, meets the minimum outcome threshold, and leaves the remaining budget unallocated appropriately.
- Steps: 3 rounds; tools: describe_media x1, check_plan x1, submit_plan x1; rule check: passed; departs from ranking: no; constraints: other, other, other; fallback: no

### case_131: PASS

- **Evidence** (pass): The recommendation correctly uses the delivery_2024 extract and cites Best Buy's engagement metrics and peer creative details.
- **Reasoning** (pass): The stated numbers, costs, and calculations directly follow from the provided records and answer the prompt questions accurately.
- **Decision** (pass): The plan follows the objective of maximizing confirmed outcomes, stays within budget and scope caps, and satisfies the secondary limit.
- Steps: 3 rounds; tools: calculate x1, check_plan x1, submit_plan x1; rule check: passed; departs from ranking: no; constraints: other, other, other, other, other, audit_floor; fallback: no

### case_132: FAIL

- **Evidence** (fail): The plan cites delivery records from scope_1128 (delivery_2027) which is explicitly marked as ineligible for spending.
- **Reasoning** (fail): The plan allocates budget to ad_145 in scope_1127, but ad_145 has no delivery history or performance data in that scope.
- **Decision** (fail): The plan violates eligibility rules by allocating budget to an ineligible scope and selecting an ad variant not recommended or valid for that scope's target delivery.
- Code note: ad_145 in scope_1127: no secondary result available at as_of
- Code note: Metric for ad_145 in scope_1127: no delivery of that ad there
- Steps: 4 rounds; tools: describe_media x2, check_plan x1, submit_plan x2; rule check: passed; departs from ranking: yes; constraints: other, approved_creative, audit_floor; fallback: no

### case_133: PASS

- **Evidence** (pass): The review correctly cites delivery_2031 and confirms it lacks usable outcome metrics for the benchmark.
- **Reasoning** (pass): The stated numbers correctly follow from the records and match the recommendation ranking.
- **Decision** (pass): The allocation respects the budget limit and objective while satisfying the secondary metric threshold.
- Steps: 3 rounds; tools: describe_media x2, submit_plan x1; rule check: passed; departs from ranking: no; constraints: other, other, audit_floor; fallback: no

### case_134: PASS

- **Evidence** (pass): The recommendation properly references the A/B test ab-test_134 and delivery data available as of the cutoff date.
- **Reasoning** (pass): The stated numbers for outcomes, costs, and secondary metrics directly match the provided delivery and test reports.
- **Decision** (pass): The allocation correctly follows the client objective and budget constraints within the single eligible scope.
- Steps: 3 rounds; tools: describe_media x1, get_ab_test x1, check_plan x1, submit_plan x1; rule check: passed; departs from ranking: no; constraints: audit_floor, approved_creative; fallback: no

### case_135: PASS

- **Evidence** (pass): The plan correctly uses the scope and records available at the cutoff, citing the appropriate delivery and outcome reports.
- **Reasoning** (pass): The stated numbers and comparisons follow directly from the records, and the full budget is correctly allocated to the best performing eligible ad.
- **Decision** (pass): The allocation respects the client's objective, budget caps, and secondary metric limits while correctly identifying ineligible scopes.
- Steps: 3 rounds; tools: calculate x1, check_plan x1, submit_plan x1; rule check: passed; departs from ranking: no; constraints: other, other, other; fallback: no

### case_138: PASS

- **Evidence** (pass): The recommendation properly used the scope, records, and citation limits available at the cutoff.
- **Reasoning** (pass): The stated numbers correctly derive from the evidence and the calculations for timing and caps align with the constraints.
- **Decision** (pass): The plan successfully adheres to the objective, budget allocations, secondary metric limits, and eligibility requirements.
- Steps: 3 rounds; tools: describe_media x2, check_plan x1, submit_plan x1; rule check: passed; departs from ranking: no; constraints: other, other, approved_creative, approved_creative, other; fallback: no

### case_139: PASS

- **Evidence** (pass): The recommendation correctly uses the scope, records, and citation provided in the evidence.
- **Reasoning** (pass): The numbers and claims accurately follow from the records and correctly respect the ad spending limits and outcome requirements.
- **Decision** (pass): The plan fully adheres to the client's objective, budget caps, secondary metric limit, and eligibility constraints.
- Steps: 2 rounds; tools: describe_media x1, submit_plan x1; rule check: passed; departs from ranking: no; constraints: other; fallback: no

### case_140: PASS

- **Evidence** (pass): The review correctly identified the reference extract delivery_2035 and cited the available records.
- **Reasoning** (pass): The stated numbers correctly match the available records and properly follow the recommended allocation.
- **Decision** (pass): The plan complies with the objective, eligibility rules, budget caps, and secondary metric limit.
- Steps: 3 rounds; tools: describe_media x1, check_plan x1, submit_plan x1; rule check: passed; departs from ranking: no; constraints: other, other; fallback: no

### case_141: PASS

- **Evidence** (pass): The recommendation correctly used delivery and secondary report records for scope_387 available at the cutoff.
- **Reasoning** (pass): The numbers correctly follow the data, identifying ad_101 as meeting the cancellation rate limit of <=8.0% while ad_102 failed it.
- **Decision** (pass): The plan fully respects the client objective, budget of $135.0, eligibility, and secondary limit.
- Steps: 6 rounds; tools: describe_media x1, calculate x3, check_plan x1, submit_plan x1; rule check: passed; departs from ranking: no; constraints: other; fallback: no

### case_142: PASS

- **Evidence** (pass): The review correctly identified delivery_2039 as the reference extract and noted its unavailable outcome and substitution data.
- **Reasoning** (pass): The stated numbers and rankings follow accurately from the provided records.
- **Decision** (pass): The allocation fully adheres to the client objective, budget, eligibility constraints, and secondary metric limits.
- Steps: 3 rounds; tools: describe_media x1, check_plan x1, submit_plan x1; rule check: passed; departs from ranking: no; constraints: other, audit_floor; fallback: no

### case_143: PASS

- **Evidence** (pass): The recommendation properly utilizes the scopes, records, and cutoff dates available in the evidence.
- **Reasoning** (pass): The stated numbers, allocations, and test proposals accurately follow from the provided metrics and constraints.
- **Decision** (pass): The plan respects the client's budget, shared caps, secondary metric limits, and overall campaign objective.
- Steps: 4 rounds; tools: describe_media x2, calculate x1, check_plan x1, submit_plan x1; rule check: passed; departs from ranking: no; constraints: shared_cap, other; fallback: no

### case_145: PASS

- **Evidence** (pass): The recommendation properly used scope_389 records, delivery data, and ad limits available at the cutoff date.
- **Reasoning** (pass): The projected outcomes, contributions, incentives, and net value calculations correctly follow the provided formulas and historical records.
- **Decision** (pass): The plan follows the objective of maximizing net value, adheres to budget constraints, and respects eligibility and secondary limits.
- Steps: 6 rounds; tools: calculate x4, describe_media x1, submit_plan x1; rule check: passed; departs from ranking: no; constraints: other, single_block, full_budget_alternatives, audit_floor, min_outcomes; fallback: no

### case_147: PASS

- **Evidence** (pass): The review correctly used the records from scope_391, delivery_910, and associated reports.
- **Reasoning** (pass): The stated numbers correctly reflect ad_55 meeting the no-show rate limit of 18.0% compared to the 20% cap.
- **Decision** (pass): The allocation perfectly matches the recommendation, objective, budget, and secondary limit constraints.
- Steps: 3 rounds; tools: describe_media x1, submit_plan x2; rule check: passed; departs from ranking: no; constraints: audit_floor; fallback: no

### case_148: PASS

- **Evidence** (pass): The plan correctly used the provided records and scope information available at the cutoff.
- **Reasoning** (pass): The numbers and claims follow logically from the evidence, respecting the stated ad limits and costs.
- **Decision** (pass): The allocation follows the client's objective and constraints, properly leaving unallocated funds where no further capacity exists.
- Steps: 2 rounds; tools: describe_media x1, submit_plan x1; rule check: passed; departs from ranking: no; constraints: other, other, other; fallback: no

### case_149: PASS

- **Evidence** (pass): The plan correctly used the records from outcome-report_1857 and secondary-report_981 available at the cutoff.
- **Reasoning** (pass): The stated numbers and calculations properly follow from the underlying records and satisfy the threshold conditions.
- **Decision** (pass): The allocation follows the objective, respects the budget cap and secondary metric limits, and fulfills the minimum confirmed outcome constraint.
- Steps: 2 rounds; tools: describe_media x1, submit_plan x1; rule check: passed; departs from ranking: no; constraints: other; fallback: no

### case_150: PASS

- **Evidence** (pass): The plan correctly identifies and cites the appropriate outcome reports, secondary delivery reports, and ad limits available at the cutoff date.
- **Reasoning** (pass): The stated numbers, costs per outcome, and secondary metric rates strictly follow the provided delivery and recommendation records.
- **Decision** (pass): The allocations align with the client objective, respect the budget cap and secondary metric limit, and follow the recommendation strictly.
- Steps: 6 rounds; tools: describe_media x2, calculate x4, check_plan x2, submit_plan x2; rule check: passed; departs from ranking: no; constraints: other, audit_floor, min_outcomes; fallback: no

### case_151: PASS

- **Evidence** (pass): The recommendation correctly uses the scope, records, and cutoff dates available in the evidence and cites them properly.
- **Reasoning** (pass): The stated numbers and calculations follow directly from the records, correctly applying the secondary return rate limit.
- **Decision** (pass): The plan aligns with the client objective, respects the budget cap, eligibility, and successfully stays below the secondary metric limit.
- Steps: 4 rounds; tools: describe_media x2, check_plan x1, submit_plan x1; rule check: passed; departs from ranking: no; constraints: audit_floor; fallback: no

### case_152: PASS

- **Evidence** (pass): The review correctly identified delivery_2043 as having unavailable outcomes and cited the correct reports for scope_1139.
- **Reasoning** (pass): The stated numbers for cost per outcome and return rate accurately reflect the records from scope_1139.
- **Decision** (pass): The allocation respects eligibility, budget caps, and the secondary limit while following the objective.
- Steps: 6 rounds; tools: describe_media x5, check_plan x1, submit_plan x1; rule check: passed; departs from ranking: no; constraints: min_outcomes; fallback: no

### case_153: PASS

- **Evidence** (pass): The plan correctly cites the scope, ads, limits, and records available as of the cutoff date.
- **Reasoning** (pass): The stated calculations for allocations, remaining balance, and test costs follow logically from the provided records.
- **Decision** (pass): The rollout and test budget assessments respect all caps, constraints, and the secondary metric limit.
- Steps: 6 rounds; tools: describe_media x2, check_plan x2, submit_plan x2, calculate x1; rule check: passed; departs from ranking: no; constraints: other, other, other, other; fallback: no

### case_155: PASS

- **Evidence** (pass): The recommendation correctly used scope_398 and cited the available outcome and secondary reports.
- **Reasoning** (pass): All numbers, claims, and the cost per outcome match the underlying evidence records precisely.
- **Decision** (pass): The allocation follows the client's objective, respects the budget cap and eligibility, and answers the prompt fully.
- Steps: 2 rounds; tools: describe_media x2, submit_plan x1; rule check: passed; departs from ranking: no; constraints: other; fallback: no

### case_156: PASS

- **Evidence** (pass): The recommendation properly references the correct delivery records and scope details available at the cutoff.
- **Reasoning** (pass): The stated numbers and allocations accurately follow from the question constraints and available delivery data.
- **Decision** (pass): The plan correctly funds the specified creative according to the question and respects all budget caps and secondary metric limits.
- Steps: 4 rounds; tools: describe_media x2, submit_plan x2; rule check: passed; departs from ranking: yes; constraints: other, approved_creative, approved_creative; fallback: no

### case_157: PASS

- **Evidence** (pass): The plan accurately cites delivery and report records available as of the cutoff date.
- **Reasoning** (pass): The stated numbers correctly reflect the metrics from the cited records.
- **Decision** (pass): The allocation properly follows the placement constraints and respects the budget and secondary limit.
- Steps: 3 rounds; tools: describe_media x2, submit_plan x2; rule check: passed; departs from ranking: yes; constraints: other; fallback: no

### case_158: PASS

- **Evidence** (pass): The plan correctly references delivery records and outcome reports available as of the cutoff date.
- **Reasoning** (pass): The calculations accurately apply the signed contribution per qualifying unit ($22 for ad_123 and $25 for ad_124) against expected outcomes to determine net value.
- **Decision** (pass): The allocation successfully maximizes net value while adhering to the specified budget, service limit, and eligibility constraints.
- Steps: 6 rounds; tools: describe_media x2, calculate x8, check_plan x1, submit_plan x2; rule check: passed; departs from ranking: yes; constraints: other, audit_floor; fallback: no

### case_160: PASS

- **Evidence** (pass): The review correctly cites the delivery and campaign records available in the context.
- **Reasoning** (pass): The calculations and allocations follow the provided recommendation and data correctly.
- **Decision** (pass): The plan respects eligibility, budget caps, and objectives while addressing the prompt's requirements.
- Steps: 3 rounds; tools: describe_media x2, calculate x1, check_plan x1, submit_plan x1; rule check: passed; departs from ranking: no; constraints: other, audit_floor; fallback: no

### case_161: PASS

- **Evidence** (pass): The review correctly utilizes delivery and return records from scope_208 and cites the relevant IDs.
- **Reasoning** (pass): All stated metrics and claims accurately reflect the A/B test comparison and the return reconciliation report.
- **Decision** (pass): The plan respects the budget, objective, eligibility constraints, and secondary return rate limit by selecting ad_92.
- Steps: 4 rounds; tools: get_ab_test x1, describe_media x2, check_plan x1, submit_plan x1; rule check: passed; departs from ranking: no; constraints: other, audit_floor, approved_creative, other; fallback: no

### case_162: FAIL

- **Evidence** (fail): The plan selected ad_76, but ad_75 is the top-ranked recommendation with a lower secondary rate and matches the required consideration page conditions.
- **Reasoning** (fail): The rationale incorrectly claims ad_76 fulfills the consideration page conditions whereas ad_75 matches the required CTA and caption rules specified in the ad limits.
- **Decision** (fail): The decision failed to follow the recommendation ranking and allocated the budget to ad_76 instead of ad_75.
- Steps: 7 rounds; tools: describe_media x5, submit_plan x2; rule check: passed; departs from ranking: yes; constraints: other, other; fallback: no

### case_164: PASS

- **Evidence** (pass): The recommendation correctly used the New York City scope and cited the appropriate reconciliation and secondary reports available at the cutoff.
- **Reasoning** (pass): The stated costs, outcomes, and rejection rates correctly match the records, ranking ad_01 as the most cost-effective option meeting all criteria.
- **Decision** (pass): The budget was fully and properly allocated to ad_01 in New York City while satisfying the client objective and secondary metric limit.
- Steps: 3 rounds; tools: describe_media x2, submit_plan x1; rule check: passed; departs from ranking: no; constraints: other, other, other, min_outcomes; fallback: no

### case_165: PASS

- **Evidence** (pass): The recommendation properly references scopes, limits, and records available as of the cutoff date.
- **Reasoning** (pass): The calculations and cost-per-outcome rankings follow directly from the evidence, and the test parameters align with the question.
- **Decision** (pass): The allocation respects the $125 budget cap, secondary metric limits, and campaign objectives.
- Steps: 3 rounds; tools: describe_media x2, check_plan x1, submit_plan x1; rule check: passed; departs from ranking: no; constraints: shared_cap, other; fallback: no

### case_166: PASS

- **Evidence** (pass): The recommendation accurately references delivery, outcome, secondary metric, and A/B test reports from the provided evidence.
- **Reasoning** (pass): The claimed metrics, cost per outcome improvement, and creative changes follow directly from the cited A/B test and delivery data.
- **Decision** (pass): The allocation perfectly matches the system recommendation and adheres to the budget, eligibility, and secondary metric constraints.
- Steps: 3 rounds; tools: get_ab_test x1, describe_media x1, check_plan x1, submit_plan x1; rule check: passed; departs from ranking: no; constraints: other; fallback: no

### case_168: PASS

- **Evidence** (pass): The recommendation correctly used the scope and records available at the cutoff and cited them appropriately.
- **Reasoning** (pass): The stated numbers and claims follow directly from the records, and test budget constraints were correctly calculated.
- **Decision** (pass): The plan follows the client objective, respects the budget and caps, and correctly handles the unallocated funds.
- Steps: 6 rounds; tools: describe_media x1, check_plan x2, submit_plan x2, calculate x1; rule check: passed; departs from ranking: no; constraints: other, other; fallback: no

### case_169: PASS

- **Evidence** (pass): The recommendation correctly used available scope and delivery records from the cutoff date and cited them.
- **Reasoning** (pass): The numbers and cost per outcome calculations follow directly from the provided records.
- **Decision** (pass): The plan follows the objective of minimizing cost per outcome while respecting the budget, eligibility, and secondary metric limit.
- Steps: 2 rounds; tools: describe_media x1, submit_plan x1; rule check: passed; departs from ranking: no; constraints: other, other, audit_floor; fallback: no

### case_170: PASS

- **Evidence** (pass): The recommendation correctly cited scope_1149, ad_107, and delivery_2057 from the available records.
- **Reasoning** (pass): The calculations and cost-per-outcome rankings follow directly from the provided delivery data.
- **Decision** (pass): The budget allocation respects the caps and the objective while properly handling the secondary metric limits.
- Steps: 4 rounds; tools: describe_media x2, check_plan x1, submit_plan x1; rule check: passed; departs from ranking: no; constraints: other, other, other; fallback: no

### case_171: PASS

- **Evidence** (pass): The plan correctly references scope_1151 and the historical delivery records available at the cutoff.
- **Reasoning** (pass): Calculations and statements logically align with the available outcome and secondary metric delivery reports.
- **Decision** (pass): The budget allocation correctly switches to ad_68 to satisfy the prompt's requirement for weekend retailer availability multipack video while staying within the budget and scope limits.
- Steps: 4 rounds; tools: describe_media x2, check_plan x1, submit_plan x2; rule check: passed; departs from ranking: yes; constraints: other, min_outcomes; fallback: no

### case_172: PASS

- **Evidence** (pass): The recommendation properly cited the relevant outcome reports and ad limits available at the cutoff.
- **Reasoning** (pass): The figures and calculations for ad_76 and ad_75 correctly align with the underlying delivery records.
- **Decision** (pass): The plan complies with the budget, eligibility rules, secondary metrics, and the creative revision instruction.
- Steps: 3 rounds; tools: describe_media x2, check_plan x1, submit_plan x1; rule check: passed; departs from ranking: no; constraints: other; fallback: no

### case_173: PASS

- **Evidence** (pass): The review correctly used scope_736 and delivery records available at the cutoff, citing the appropriate outcome and secondary report IDs.
- **Reasoning** (pass): The stated numbers accurately reflect the delivery data for ad_68 in scope_736 with a cost per outcome of USD 4.43 and a valid secondary metric.
- **Decision** (pass): The allocation fully respects the eligible scope cap, the client objective, the secondary metric limit, and targets the most efficient qualified ad variant.
- Steps: 2 rounds; tools: describe_media x1, submit_plan x1; rule check: passed; departs from ranking: no; constraints: other, min_outcomes; fallback: no

### case_175: PASS

- **Evidence** (pass): The recommendation correctly used the records available in scope_742 and cited the outcomes and failure rates.
- **Reasoning** (pass): The stated numbers and rankings correctly follow the provided records, selecting the lowest cost per outcome that meets the secondary limit.
- **Decision** (pass): The plan strictly adheres to the client objective, eligibility constraints, budget cap, and secondary metric limit.
- Steps: 3 rounds; tools: describe_media x1, check_plan x1, submit_plan x1; rule check: passed; departs from ranking: no; constraints: audit_floor, min_outcomes, approved_creative, other; fallback: no

### case_176: PASS

- **Evidence** (pass): The recommendation accurately references delivery_2064 and the required scopes, records, and cutoff data.
- **Reasoning** (pass): The stated numbers, costs, and return rates properly align with the referenced reports and answer the prompt questions.
- **Decision** (pass): The allocation respects the budget limit, shared caps, secondary metrics, and client objectives.
- Steps: 4 rounds; tools: describe_media x2, check_plan x1, submit_plan x1; rule check: passed; departs from ranking: no; constraints: shared_cap, audit_floor, min_outcomes, approved_creative, other, other, other, other, other; fallback: no

### case_177: PASS

- **Evidence** (pass): The recommendation correctly cited outcome-report_1911 and secondary-report_1004 using the correct scope and records available at the cutoff.
- **Reasoning** (pass): The numbers and claims follow directly from the records, correctly identifying Ad 50 as having 22 confirmed outcomes and meeting the secondary metric limit.
- **Decision** (pass): The plan fully respects the client objective, the $125 budget cap, scope limits, and the secondary metric limit while funding the top-ranked eligible ad.
- Steps: 3 rounds; tools: describe_media x1, check_plan x1, submit_plan x1; rule check: passed; departs from ranking: no; constraints: other, other; fallback: no

### case_178: PASS

- **Evidence** (pass): The recommendation properly used the records and scope from the evidence available at the cutoff.
- **Reasoning** (pass): Stated numbers, costs, and rankings follow directly from the provided evidence report.
- **Decision** (pass): The allocation respects the budget limit, client objective, and secondary metric constraints.
- Steps: 3 rounds; tools: describe_media x2, check_plan x1, submit_plan x1; rule check: passed; departs from ranking: no; constraints: other, other, other; fallback: no

### case_179: PASS

- **Evidence** (pass): The recommendation correctly used scope_409 and cited delivery_937, outcome-report_1913, and secondary-report_1006.
- **Reasoning** (pass): The cost per outcome and secondary metric limits were correctly interpreted from the available records.
- **Decision** (pass): The allocation follows the maximum confirmed outcomes objective and respects the secondary limit of <= 6.0%.
- Steps: 2 rounds; tools: describe_media x1, submit_plan x1; rule check: passed; departs from ranking: no; constraints: audit_floor; fallback: no

### case_180: PASS

- **Evidence** (pass): The recommendation properly used scope_411 and records for ad_50 and ad_51 available at the cutoff.
- **Reasoning** (pass): Calculations and rankings follow correctly from the evidence, identifying ad_50 as having a lower cost per outcome and higher net value within the secondary limit.
- **Decision** (pass): The allocation respects the budget, client objective, eligibility, and the secondary limit of an 8% late gift delivery rate.
- Steps: 2 rounds; tools: describe_media x1, submit_plan x1; rule check: passed; departs from ranking: no; constraints: audit_floor; fallback: no

### case_182: PASS

- **Evidence** (pass): The recommendation correctly uses the scopes, records, and caps available at the cutoff, citing the appropriate outcome and secondary reports.
- **Reasoning** (pass): The stated numbers and calculations follow logically from the records, and the proposed test correctly covers the required media spend, setup fee, and parameters.
- **Decision** (pass): The plan strictly adheres to the client objectives, budget constraints, placement caps, and secondary metric limits.
- Steps: 5 rounds; tools: describe_media x2, calculate x2, check_plan x1, submit_plan x1; rule check: passed; departs from ranking: no; constraints: other, other, other, audit_floor; fallback: no

### case_183: PASS

- **Evidence** (pass): The recommendation properly cited outcome report 3074 and secondary report 1530 for ad 50 in scope 749.
- **Reasoning** (pass): Calculations of cost per outcome and verification of the late gift delivery rate correctly follow the provided records.
- **Decision** (pass): The plan complies with the budget of 125.0 USD, respects the eligibility and scope cap constraints, and satisfies the secondary metric limit.
- Steps: 1 rounds; tools: submit_plan x1; rule check: passed; departs from ranking: no; constraints: other, audit_floor, min_outcomes; fallback: no

### case_184: PASS

- **Evidence** (pass): The recommendation correctly used the records from scope_196 and ad_169 available at the cutoff date and cited them properly.
- **Reasoning** (pass): The numbers and performance claims correctly follow from the A/B test and delivery reports.
- **Decision** (pass): The plan follows the objective, stays within budget and caps, respects the secondary limit, and correctly avoids the ineligible West Midlands scope.
- Steps: 4 rounds; tools: describe_media x1, get_ab_test x1, check_plan x1, submit_plan x1; rule check: passed; departs from ranking: no; constraints: other, other; fallback: no

### case_188: PASS

- **Evidence** (pass): The plan correctly references scope_1156 and delivers accurate delivery and outcome source records available at the cutoff.
- **Reasoning** (pass): The calculated cost per outcome and secondary return rate accurately match the underlying data for ad_34.
- **Decision** (pass): The plan respects the creative ad limit and eligibility constraints by switching from ad_33 to ad_34 and allocating the remaining budget accordingly.
- Steps: 6 rounds; tools: describe_media x4, check_plan x1, submit_plan x2; rule check: passed; departs from ranking: yes; constraints: other, other, approved_creative; fallback: no

### case_189: PASS

- **Evidence** (pass): The recommendation correctly cited scope_415, delivery_946, delivery_947, and secondary-report_2516 from the available records.
- **Reasoning** (pass): The stated numbers and cost-per-outcome ranking accurately reflect the delivery data, and the deferral of ad_140 due to its pending secondary report is correctly handled.
- **Decision** (pass): The plan fully complies with the objective, budget cap, and the audit floor constraint by selecting the eligible alternative ad_139.
- Steps: 4 rounds; tools: describe_media x2, check_plan x1, submit_plan x1; rule check: passed; departs from ranking: no; constraints: other, other, other, audit_floor, other, other, other; fallback: no

### case_190: PASS

- **Evidence** (pass): The recommendation properly references delivery records and cites source data correctly.
- **Reasoning** (pass): The claims and calculations follow the provided delivery numbers and constraints.
- **Decision** (pass): The allocation respects the budget cap, eligibility rules, and secondary metric limit.
- Steps: 4 rounds; tools: describe_media x2, check_plan x1, submit_plan x1; rule check: passed; departs from ranking: no; constraints: other, other, min_outcomes; fallback: no

### case_191: PASS

- **Evidence** (pass): The recommendation properly cited delivery_1473 and ad-limit records from the evidence.
- **Reasoning** (pass): Calculations and rankings follow correctly from the provided delivery and limit numbers.
- **Decision** (pass): The plan complies with the objective, eligibility caps, and handles unallocated budget correctly.
- Steps: 1 rounds; tools: submit_plan x1; rule check: passed; departs from ranking: no; constraints: other, other; fallback: no

### case_192: PASS

- **Evidence** (pass): The plan correctly references the required scopes, ad limits, and delivery records available at the cutoff.
- **Reasoning** (pass): The stated numbers, trial outcomes, costs, and return rates accurately follow the trial data and recommendations.
- **Decision** (pass): The allocation fully respects the client objective, budget caps, eligibility rules, and secondary metric limits.
- Steps: 4 rounds; tools: describe_media x2, get_video_segments x2, get_ab_test x1, check_plan x1, submit_plan x1; rule check: passed; departs from ranking: no; constraints: shared_cap, min_outcomes, other; fallback: no

### case_193: PASS

- **Evidence** (pass): The recommendation correctly cited delivery records and scoped the data according to the request.
- **Reasoning** (pass): The calculations and cost-per-outcome ranking accurately follow the provided evidence tables.
- **Decision** (pass): The allocation perfectly complies with the budget, eligibility rules, caps, and secondary metric limits.
- Steps: 4 rounds; tools: describe_media x2, calculate x1, check_plan x1, submit_plan x1; rule check: passed; departs from ranking: no; constraints: other, other; fallback: no

### case_195: PASS

- **Evidence** (pass): The plan correctly uses the approved scope records and citation references available as of the cutoff.
- **Reasoning** (pass): The numbers and allocations directly match the recommendation ranking and correctly account for ad spend limits and the unallocated budget.
- **Decision** (pass): The plan follows the objective, respects spend caps, secondary metric limits, and properly handles the unapproved creative question.
- Steps: 1 rounds; tools: submit_plan x1; rule check: passed; departs from ranking: no; constraints: other, audit_floor, other; fallback: no

### case_196: PASS

- **Evidence** (pass): The recommendation correctly cited the records and scope for Atlanta.
- **Reasoning** (pass): The stated numbers and calculations correctly follow the A/B test report.
- **Decision** (pass): The plan respects the budget, caps, objectives, and secondary metric limits.
- Steps: 4 rounds; tools: get_ab_test x1, describe_media x1, check_plan x1, submit_plan x1; rule check: passed; departs from ranking: no; constraints: approved_creative, other; fallback: no

### case_197: PASS

- **Evidence** (pass): The recommendation correctly uses the scope and records available at the cutoff and cites them properly.
- **Reasoning** (pass): The calculations for projected outcomes and budget allocations follow accurately from the historical records.
- **Decision** (pass): The decision adheres to the objective of maximizing confirmed outcomes while respecting eligibility, budget caps, and secondary metric limits.
- Steps: 4 rounds; tools: describe_media x2, calculate x2, check_plan x1, submit_plan x1; rule check: passed; departs from ranking: no; constraints: single_block, audit_floor, approved_creative, other; fallback: no

### case_198: PASS

- **Evidence** (pass): The recommendation correctly cited delivery_2082 as an ineligible scope delivery with unavailable outcomes and used the proper eligible records for the plan.
- **Reasoning** (pass): All stated numbers, costs, and secondary metrics follow correctly from the referenced evidence records.
- **Decision** (pass): The allocation fully respects the client objective, budget, eligibility constraints, and secondary metric limits.
- Steps: 3 rounds; tools: describe_media x1, check_plan x1, submit_plan x1; rule check: passed; departs from ranking: no; constraints: other, other; fallback: no

### case_199: PASS

- **Evidence** (pass): The recommendation correctly references the records from scope_419 and ad_51 available at the cutoff.
- **Reasoning** (pass): The stated numbers and cost per outcome follow directly from the provided evidence records.
- **Decision** (pass): The plan fully respects the budget, client objectives, eligibility, and secondary metric limit.
- Steps: 2 rounds; tools: describe_media x1, submit_plan x1; rule check: passed; departs from ranking: no; constraints: other; fallback: no

### case_200: PASS

- **Evidence** (pass): The review correctly utilizes the A/B test report and records for Atlanta scope available at the cutoff.
- **Reasoning** (pass): The numbers and claims accurately reflect the pending status of the treatment's secondary metric report and the decision deadline.
- **Decision** (pass): The plan correctly refrains from applying the edit before the secondary metric settles past the deadline.
- Steps: 6 rounds; tools: get_ab_test x1, describe_media x2, check_plan x1, submit_plan x2; rule check: passed; departs from ranking: yes; constraints: other, other; fallback: no

### case_201: PASS

- **Evidence** (pass): The recommendation properly utilizes scope and delivery records available at the cutoff date and cites them accurately.
- **Reasoning** (pass): The numbers, allocations, and performance metrics follow directly from the provided evidence and ranking.
- **Decision** (pass): The proposed plan adheres strictly to the objective, budget limits, secondary metric criteria, and market constraints.
- Steps: 4 rounds; tools: describe_media x2, check_plan x2, submit_plan x1; rule check: passed; departs from ranking: no; constraints: audit_floor, approved_creative, approved_creative, other, other; fallback: no

### case_202: PASS

- **Evidence** (pass): The evidence correctly references outcome-report_1952 and secondary-report_1024 for ad_09 in scope_421.
- **Reasoning** (pass): The calculations, costs per outcome, and constraints properly follow from the records and answer the client's question about conversion funnel metrics.
- **Decision** (pass): The allocation honors the objective of maximizing confirmed outcomes within the $125 budget for the eligible scope while respecting secondary metric limits.
- Steps: 2 rounds; tools: describe_media x1, submit_plan x1; rule check: passed; departs from ranking: no; constraints: other, min_outcomes; fallback: no

### case_205: PASS

- **Evidence** (pass): The recommendation correctly cited the available records and scope limits for ad_63 and ad_64.
- **Reasoning** (pass): The math correctly allocates $85 to ad_63 and $55 to ad_64, fully exhausting the $140 budget, and properly addresses the pending creative test.
- **Decision** (pass): The plan respects all budget constraints, eligibility requirements, and secondary metric limits while pursuing the primary objective.
- Steps: 4 rounds; tools: describe_media x2, check_plan x1, submit_plan x1; rule check: passed; departs from ranking: no; constraints: other, audit_floor; fallback: no

### case_207: PASS

- **Evidence** (pass): The evaluation correctly utilizes the scope records, available reports, and shared cap details as of the cutoff.
- **Reasoning** (pass): The numbers correctly follow from the reports, and the test comparison properly addresses the creative question, cost, and timing.
- **Decision** (pass): The plan respects the shared cap constraints, budget limits, secondary metric limits, and client objectives.
- Steps: 5 rounds; tools: describe_media x2, check_plan x2, submit_plan x2; rule check: passed; departs from ranking: yes; constraints: shared_cap, other, other, other, other; fallback: no

### case_208: PASS

- **Evidence** (pass): The recommendation correctly used the scope and records available at the cutoff and cited the proper outcome and secondary reports.
- **Reasoning** (pass): The stated numbers and calculations accurately reflect the provided delivery records and correctly identify ad_28 in scope_766 as the most efficient qualified delivery.
- **Decision** (pass): The plan follows the client's objective of minimizing cost per outcome while fully respecting the scope max spend limits, eligibility rules, and secondary metric limits.
- Steps: 1 rounds; tools: submit_plan x1; rule check: passed; departs from ranking: no; constraints: other, other; fallback: no

### case_209: PASS

- **Evidence** (pass): The recommendation correctly used scope_425 and cited the delivery, outcome, and secondary report records.
- **Reasoning** (pass): The calculations and cost-per-outcome numbers correctly reflect the source records, choosing ad_55 which meets the secondary metric limit.
- **Decision** (pass): The allocation follows the client budget, scope eligibility, and secondary metric criteria precisely.
- Steps: 3 rounds; tools: describe_media x1, check_plan x1, submit_plan x1; rule check: passed; departs from ranking: no; constraints: other; fallback: no

### case_210: PASS

- **Evidence** (pass): The review correctly utilizes available delivery reports, ad limits, and scope eligibility status up to the cutoff date.
- **Reasoning** (pass): The numerical allocations and rationale follow directly from the ranking and status of ad_136 and ad_135.
- **Decision** (pass): The plan respects the client objective, budget caps, and properly applies the account note condition for recommending a follow-up test.
- Steps: 4 rounds; tools: describe_media x2, check_plan x1, submit_plan x1; rule check: passed; departs from ranking: no; constraints: other, approved_creative; fallback: no

### case_211: PASS

- **Evidence** (pass): The recommendation correctly uses the scope records, deliveries, and reports available at the cutoff date.
- **Reasoning** (pass): The stated numbers, costs per outcome, and net value calculations accurately follow from the referenced evidence.
- **Decision** (pass): The plan follows the objective, respects budget caps and secondary limits, and correctly allocates funds to the eligible scope.
- Steps: 6 rounds; tools: describe_media x1, calculate x3, check_plan x1, submit_plan x1; rule check: passed; departs from ranking: no; constraints: other, other; fallback: no

### case_212: PASS

- **Evidence** (pass): The plan correctly references the required scopes, ad variants, and delivery performance records available at the cutoff.
- **Reasoning** (pass): The allocations precisely follow the performance ranking by net value and adhere to the secondary metric limits and budget constraints.
- **Decision** (pass): The plan maximizes net value within the specified budget and market caps while complying with the return rate constraint.
- Steps: 5 rounds; tools: describe_media x2, get_video_segments x1, check_plan x2, submit_plan x1; rule check: passed; departs from ranking: no; constraints: other, other; fallback: no

### case_213: PASS

- **Evidence** (pass): The recommendation properly uses the scope and records available at the cutoff and cites them correctly.
- **Reasoning** (pass): The stated numbers and claims follow accurately from the provided evidence and ranking.
- **Decision** (pass): The allocation follows the client's objective, respects eligibility, and stays within the budget and caps.
- Steps: 2 rounds; tools: describe_media x2, submit_plan x1; rule check: passed; departs from ranking: no; constraints: other, audit_floor; fallback: no

### case_214: PASS

- **Evidence** (pass): The plan correctly cites scope_778 and ad_86 from the evidence and uses the correct metrics available at the cutoff.
- **Reasoning** (pass): The stated cost per outcome and secondary delivery failure rate correctly match the evidence records for ad_86 in scope_778.
- **Decision** (pass): The allocation respects scope eligibility, max spend caps, and secondary metric constraints while choosing the most efficient qualified delivery.
- Steps: 3 rounds; tools: describe_media x1, check_plan x1, submit_plan x1; rule check: passed; departs from ranking: no; constraints: other, other, audit_floor; fallback: no

### case_215: PASS

- **Evidence** (pass): The recommendation properly cited the eligible scope, deliveries, and correct records available at the cutoff.
- **Reasoning** (pass): The stated numbers and calculations correctly follow the records and properly rank the most efficient qualified ad.
- **Decision** (pass): The plan completely follows the objective, eligibility rules, budget caps, and secondary metric limits.
- Steps: 1 rounds; tools: submit_plan x1; rule check: passed; departs from ranking: no; constraints: other, audit_floor; fallback: no

### case_216: PASS

- **Evidence** (pass): The recommendation properly utilizes scope_1169 and references the correct records, delivery data, and ab-test_216 available at the cutoff.
- **Reasoning** (pass): The numbers and claims accurately reflect the pilot outcomes, costs, return rates, and propose a valid follow-up A/B test.
- **Decision** (pass): The allocation correctly follows the client's objective to minimize cost per outcome while respecting the budget cap and secondary return rate limit.
- Steps: 3 rounds; tools: describe_media x2, get_video_segments x2, get_ab_test x1, check_plan x1, submit_plan x1; rule check: passed; departs from ranking: no; constraints: other, approved_creative; fallback: no

### case_217: PASS

- **Evidence** (pass): The review correctly cites delivery_2089 and other relevant records available at the cutoff.
- **Reasoning** (pass): The stated numbers correctly reflect the source data and follow logically from the ranking.
- **Decision** (pass): The allocation respects the budget cap, eligibility, objective, and secondary metric limit.
- Steps: 4 rounds; tools: describe_media x2, check_plan x1, submit_plan x1; rule check: passed; departs from ranking: no; constraints: other, min_outcomes, audit_floor; fallback: no

### case_218: PASS

- **Evidence** (pass): The recommendation correctly used scope_429 and cited the outcome and secondary reports available at the cutoff.
- **Reasoning** (pass): The stated numbers correctly rank ad_81 as having the lower cost per outcome while meeting the substitution rate limit.
- **Decision** (pass): The budget allocation follows the objective, respects the scope cap and secondary limit, and aligns with the recommendation.
- Steps: 2 rounds; tools: describe_media x1, submit_plan x1; rule check: passed; departs from ranking: no; constraints: other; fallback: no

### case_219: PASS WITH NOTES

- **Evidence** (pass): The recommendation correctly cited scope_137 records and relevant outcome/secondary reports available at the cutoff.
- **Reasoning** (pass): The numbers and claims correctly follow from the A/B test results showing ad_13 outperformed ad_146 on cost per outcome.
- **Decision** (pass): The plan fully complies with the objective to minimize cost per outcome, respects budget constraints, and adheres to the secondary metric limit.
- Code note: comparisons held_fixed is not a list of strings
- Steps: 5 rounds; tools: describe_media x2, get_ab_test x1, check_plan x1, submit_plan x1; rule check: passed; departs from ranking: no; constraints: other, audit_floor; fallback: no

### case_221: PASS

- **Evidence** (pass): The recommendation correctly cited scopes, ad limits, and outcome reports available at the cutoff.
- **Reasoning** (pass): The numbers and shared cap constraints were correctly applied to adjust allocations and derive unallocated budget.
- **Decision** (pass): The allocation and proposed comparison fully adhere to the client's objective, budget caps, and secondary metric limits.
- Steps: 5 rounds; tools: describe_media x3, check_plan x2, submit_plan x2; rule check: passed; departs from ranking: yes; constraints: shared_cap, audit_floor, min_outcomes, approved_creative, approved_creative, other, other, other; fallback: no

### case_222: PASS

- **Evidence** (pass): The review correctly cites the scope, test arms, outcome reports, and secondary reports available as of the cutoff.
- **Reasoning** (pass): The stated metrics and outcomes for both arms accurately reflect the provided delivery and test records.
- **Decision** (pass): The decision correctly concludes that the team cannot apply the creative edit because the secondary metric data for the treatment arm is pending past the decision deadline.
- Steps: 4 rounds; tools: get_ab_test x1, check_plan x2, submit_plan x1; rule check: passed; departs from ranking: no; constraints: other; fallback: no

### case_224: PASS

- **Evidence** (pass): The recommendation properly utilizes all available scope, record, and ad limit data up to the cutoff date.
- **Reasoning** (pass): The stated numbers, allocations, and explanations correctly follow the records and properly handle the unapproved test.
- **Decision** (pass): The plan respects the client objectives, secondary limits, budget constraints, and spending caps accurately.
- Steps: 4 rounds; tools: describe_media x2, check_plan x1, submit_plan x1; rule check: passed; departs from ranking: no; constraints: other, other; fallback: no

### case_225: PASS

- **Evidence** (pass): The recommendation correctly cited the available records and reports as of the cutoff date.
- **Reasoning** (pass): The stated numbers and allocations properly follow the underlying data and respect the spending limits.
- **Decision** (pass): The plan completely follows the client's objective, respects eligibility constraints, and correctly leaves unallocated budget where no further capacity exists.
- Steps: 6 rounds; tools: describe_media x4, check_plan x1, submit_plan x1; rule check: passed; departs from ranking: no; constraints: other, min_outcomes; fallback: no

### case_226: PASS

- **Evidence** (pass): The recommendation properly used the records available at the cutoff for scope 433 and cited the corresponding delivery and report IDs.
- **Reasoning** (pass): The stated numbers and exclusion of ad 75 due to the 19% no-show rate correctly follow from the records.
- **Decision** (pass): The plan adheres to the objective, budget, eligibility, and secondary metric cap of 18%.
- Steps: 2 rounds; tools: describe_media x1, submit_plan x1; rule check: passed; departs from ranking: no; constraints: other, audit_floor, other; fallback: no

### case_227: PASS

- **Evidence** (pass): The recommendation accurately cited ad_124 performance, return rate reports, and spend limits from the available records.
- **Reasoning** (pass): The stated numbers correctly follow from the records, and leaving remaining funds unallocated is justified due to ad caps and unproven options.
- **Decision** (pass): The plan respects the client objective, budget limits, spending caps, and secondary metric thresholds without violating any constraints.
- Steps: 8 rounds; tools: describe_media x5, calculate x2, submit_plan x1; rule check: passed; departs from ranking: no; constraints: other, other; fallback: no

### case_228: PASS

- **Evidence** (pass): The review correctly used scope_1174 records, delivery logs, and the account experiment export available at the cutoff.
- **Reasoning** (pass): All numbers, cost per outcome metrics, and secondary rates follow directly from the cited delivery reports and AB test data.
- **Decision** (pass): The allocation respects the budget cap, objective, secondary limit, and constraints specified in the prompt.
- Steps: 3 rounds; tools: describe_media x2, get_ab_test x1, get_video_segments x2, check_plan x1, submit_plan x1; rule check: passed; departs from ranking: no; constraints: other, min_outcomes, audit_floor, approved_creative; fallback: no

### case_229: PASS

- **Evidence** (pass): The recommendation correctly cited delivery_2096 and scope_1177 with all supporting figures from the given evidence.
- **Reasoning** (pass): All calculations, allocations, and references to peer creatives follow directly from the provided records.
- **Decision** (pass): The plan complies with the budget, eligibility, objectives, and secondary metric constraints.
- Steps: 2 rounds; tools: describe_media x1, submit_plan x1; rule check: passed; departs from ranking: no; constraints: other; fallback: no

### case_231: PASS

- **Evidence** (pass): The recommendation correctly used the scope and records available and cited them appropriately.
- **Reasoning** (pass): The stated numbers correctly follow from the records, filtering out ad_24 due to the secondary limit violation.
- **Decision** (pass): The plan respects the client's objective, secondary metric limit, eligibility rules, and budget caps.
- Steps: 2 rounds; tools: describe_media x1, submit_plan x1; rule check: passed; departs from ranking: no; constraints: audit_floor; fallback: no

### case_232: PASS

- **Evidence** (pass): The recommendation correctly cited delivery records, outcome reports, and ad limits available at the cutoff.
- **Reasoning** (pass): The stated numbers and conditional test recommendation for ad_102 correctly follow from the pending status and zero settled count.
- **Decision** (pass): The budget allocation follows the ranking, client objective, and respects all constraints and caps.
- Steps: 4 rounds; tools: describe_media x2, check_plan x1, submit_plan x1; rule check: passed; departs from ranking: no; constraints: other, other, min_outcomes; fallback: no

### case_233: PASS

- **Evidence** (pass): The recommendation correctly cited scope, delivery records, and ad limits available at the cutoff.
- **Reasoning** (pass): The stated numbers follow the delivery records, and the test design appropriately allocates the remaining balance to meet the minimum media requirement per arm.
- **Decision** (pass): The plan respects the budget caps, secondary metric limit, rollout instructions, and objectives.
- Steps: 6 rounds; tools: describe_media x2, get_video_segments x1, check_plan x1, submit_plan x2, calculate x1; rule check: passed; departs from ranking: no; constraints: other, other, other; fallback: no

### case_234: PASS

- **Evidence** (pass): The recommendation correctly cited scopes, ads, and report IDs available in the evidence.
- **Reasoning** (pass): The stated numbers correctly follow from the records and pick the most efficient ad meeting the secondary metric.
- **Decision** (pass): The plan respects the budget, caps, eligibility, and secondary limit correctly.
- Steps: 1 rounds; tools: submit_plan x1; rule check: passed; departs from ranking: no; constraints: other, audit_floor; fallback: no

### case_235: PASS

- **Evidence** (pass): The recommendation properly references scope records and available delivery data at the cutoff.
- **Reasoning** (pass): The stated numbers correctly follow from the records and the account note condition for ad_54 is satisfied.
- **Decision** (pass): The plan adheres strictly to the client's objective, budget caps, eligibility rules, and secondary metric limits.
- Steps: 4 rounds; tools: describe_media x2, check_plan x1, submit_plan x1; rule check: passed; departs from ranking: no; constraints: other, other; fallback: no

### case_236: PASS

- **Evidence** (pass): The review correctly utilizes the available scope records, delivery reports, and video segment metrics for ad_13.
- **Reasoning** (pass): The numerical claims, cost per outcome, uninstall rate, and video segment retention data accurately reflect the provided evidence.
- **Decision** (pass): The allocation properly adheres to the ad limit cap, video requirement, and secondary metric threshold specified for Seattle.
- Steps: 6 rounds; tools: describe_media x2, get_video_segments x1, check_plan x1, submit_plan x2; rule check: passed; departs from ranking: yes; constraints: other, other, approved_creative, audit_floor; fallback: no

### case_237: PASS

- **Evidence** (pass): The recommendation correctly used the scope, records, and ad limit data available at the cutoff.
- **Reasoning** (pass): The stated metrics and claims follow accurately from the delivery reports and creative requirements.
- **Decision** (pass): The selected ad variant and budget allocation respect the client objective, budget caps, and secondary metric limits.
- Steps: 5 rounds; tools: describe_media x2, check_plan x1, submit_plan x2; rule check: passed; departs from ranking: yes; constraints: other, approved_creative, other; fallback: no

### case_238: PASS

- **Evidence** (pass): The recommendation properly used scope_444 and cited the exact outcome and secondary reports available at the cutoff.
- **Reasoning** (pass): The stated metrics and rankings correctly follow the delivery records, choosing the option with the lower cost per outcome.
- **Decision** (pass): The plan respects the budget cap of $130, fulfills the minimum outcome requirement of 9, and stays below the secondary uninstall rate limit.
- Steps: 2 rounds; tools: describe_media x1, submit_plan x1; rule check: passed; departs from ranking: no; constraints: other, other, min_outcomes, other; fallback: no

### case_240: PASS

- **Evidence** (pass): The recommendation accurately uses the requested reference extract delivery_2106 and cites the records for scope_1184.
- **Reasoning** (pass): The stated numbers correctly reflect that delivery_2106 has unavailable data while scope_1184 provides valid benchmarks.
- **Decision** (pass): The plan respects eligibility, caps, and the budget allocation to scope_1184 as specified.
- Steps: 3 rounds; tools: describe_media x1, check_plan x1, submit_plan x1; rule check: passed; departs from ranking: no; constraints: other; fallback: no

### case_241: PASS

- **Evidence** (pass): The recommendation correctly cited the trafficking handoffs, delivery records, and completed A/B test from the available evidence.
- **Reasoning** (pass): The numbers and performance metrics for the tested variants match the provided delivery and test reports.
- **Decision** (pass): The plan appropriately overrides the automated ranking based on the signed trafficking handoff requirement to use the general engineering guide.
- Steps: 4 rounds; tools: describe_media x2, get_ab_test x1, check_plan x1, submit_plan x2; rule check: passed; departs from ranking: yes; constraints: other, other; fallback: no

### case_242: PASS

- **Evidence** (pass): The recommendation properly used scope_1188 and records available at the cutoff, citing the correct delivery and outcome sources.
- **Reasoning** (pass): The stated numbers follow the records, and the plan correctly notes that no A/B tests are available to answer the second question.
- **Decision** (pass): The allocation respects the budget cap of USD 130.0, follows the objective, and meets the creative requirements and secondary metric limits.
- Steps: 2 rounds; tools: describe_media x2, submit_plan x1; rule check: passed; departs from ranking: no; constraints: approved_creative, other; fallback: no

### case_243: PASS

- **Evidence** (pass): The recommendation correctly used records from scope_447 available at the cutoff and cited the appropriate outcome and secondary reports.
- **Reasoning** (pass): The stated numbers correctly reflect that ad_123 has a lower cost per outcome ($5.05) than ad_124 ($7.35) while respecting the return rate limit.
- **Decision** (pass): The plan fully complies with the client objective, budget caps, and the secondary metric limit of under or equal to 8.0%.
- Steps: 2 rounds; tools: describe_media x1, submit_plan x1; rule check: passed; departs from ranking: no; constraints: audit_floor; fallback: no

### case_244: PASS

- **Evidence** (pass): The plan correctly references scope_146, ad_150, outcome report, and secondary metrics available in the records at the cutoff.
- **Reasoning** (pass): The stated numbers for outcomes, cost per outcome, and secondary metrics are supported by the delivery records and A/B test results.
- **Decision** (pass): The allocation fully respects the objective, budget constraints, secondary limit, and eligibility criteria.
- Steps: 3 rounds; tools: describe_media x2, get_ab_test x1, check_plan x1, submit_plan x1; rule check: passed; departs from ranking: no; constraints: other; fallback: no

### case_245: PASS

- **Evidence** (pass): The recommendation properly used scope_449 and cited the correct historical records and finance terms available at the cutoff.
- **Reasoning** (pass): The calculations for projected outcomes, net values, and secondary metric limits correctly follow the provided rules and source numbers.
- **Decision** (pass): The selected ad choice maximizes net value under the client objective while respecting the budget and secondary limit constraints.
- Steps: 5 rounds; tools: calculate x4, submit_plan x1; rule check: passed; departs from ranking: no; constraints: other, min_outcomes, audit_floor, single_block, full_budget_alternatives; fallback: no

### case_246: PASS

- **Evidence** (pass): The recommendation correctly cited scope_1190, the records for ad_207 and ad_206, and the corresponding delivery and A/B test reports available at the cutoff date.
- **Reasoning** (pass): The numbers and claims accurately reflect the performance metrics from the evidence, and the proposed A/B test properly isolates the CTA change.
- **Decision** (pass): The budget allocation follows the client's objective and constraints, fully allocating to the best-performing eligible variant while respecting caps and limits.
- Steps: 3 rounds; tools: describe_media x2, get_video_segments x2, get_ab_test x1, check_plan x1, submit_plan x1; rule check: passed; departs from ranking: no; constraints: other, min_outcomes; fallback: no

### case_247: PASS

- **Evidence** (pass): The plan correctly references scope_451 in Texas, uses ad-limit_733 for ad_132 ($107), and pulls historical outcomes and secondary rates from delivery_1000 and delivery_1001.
- **Reasoning** (pass): The mathematical projection correctly divides the quoted budget by historical spend and multiplies by qualifying outcomes, yielding 17 outcomes for ad_132 (107 / 590.1 * 98 = 17.77, rounded down to 17).
- **Decision** (pass): The selection maximizes confirmed outcomes within the $120 budget constraint, follows the single block booking rule, and meets the secondary failure rate limit of <= 10.0%.
- Steps: 5 rounds; tools: describe_media x2, calculate x4, check_plan x1, submit_plan x1; rule check: passed; departs from ranking: no; constraints: other, other, other, audit_floor; fallback: no

### case_249: PASS

- **Evidence** (pass): The plan correctly scopes the budget to Seattle scope_792 and cites the relevant outcome and secondary reports for ad_193.
- **Reasoning** (pass): The numbers and claims directly follow from the A/B test results and delivery records, with appropriate cost and timing proposals.
- **Decision** (pass): The plan fulfills the client's objectives, respects all budget caps, eligibility rules, and secondary limits.
- Steps: 3 rounds; tools: describe_media x2, get_ab_test x1, get_video_segments x2, check_plan x1, submit_plan x1; rule check: passed; departs from ranking: no; constraints: other, other; fallback: no

### case_250: PASS

- **Evidence** (pass): The plan correctly cites scope_175, ad_161, and ab-test_250 based on the provided records.
- **Reasoning** (pass): The numbers and claims match the A/B test report showing a drop in cost per outcome and a passing secondary metric.
- **Decision** (pass): The budget allocation follows the recommendation fully while meeting all constraints and objectives.
- Steps: 2 rounds; tools: get_ab_test x1, describe_media x2, submit_plan x1; rule check: passed; departs from ranking: no; constraints: min_outcomes; fallback: no

### case_251: PASS

- **Evidence** (pass): The recommendation properly references scope_235, ad_183, and ab-test_251 available at the cutoff.
- **Reasoning** (pass): The stated numbers, costs, and outcomes correctly follow from the provided test records and delivery metrics.
- **Decision** (pass): The plan respects budget caps, eligibility, and secondary metric limits while fully aligning with the objective.
- Steps: 4 rounds; tools: get_ab_test x1, describe_media x1, check_plan x1, submit_plan x1; rule check: passed; departs from ranking: no; constraints: other, audit_floor; fallback: no

### case_253: PASS

- **Evidence** (pass): The recommendation correctly cited outcome and secondary reports from the available scope and records.
- **Reasoning** (pass): The stated numbers correctly follow the delivery records, meeting the minimum outcome threshold and secondary metric limits.
- **Decision** (pass): The plan adheres to the budget, client objective, and constraints while correctly funding the proven ad option.
- Steps: 2 rounds; tools: describe_media x1, submit_plan x1; rule check: passed; departs from ranking: no; constraints: min_outcomes, approved_creative, other; fallback: no

### case_254: PASS

- **Evidence** (pass): The recommendation properly utilizes the scope and records available at the cutoff, citing the correct outcome, secondary, and limit reports.
- **Reasoning** (pass): The stated numbers and calculations accurately reflect the underlying evidence, correctly identifying that ad_127 has pending outcomes and ad_128 meets all criteria.
- **Decision** (pass): The plan fully complies with the client's objective, respects the ad limit cap, leaves the remaining budget unallocated due to lack of eligible options, and adheres to the minimum outcome requirement.
- Steps: 2 rounds; tools: describe_media x1, submit_plan x1; rule check: passed; departs from ranking: no; constraints: other, other, other; fallback: no

### case_255: PASS

- **Evidence** (pass): The recommendation correctly used the available delivery records and cited the appropriate source reports for scope_798.
- **Reasoning** (pass): The calculations and cost-per-outcome numbers correctly reflect the evidence, showing ad_61 as the most efficient option under the secondary metric limit.
- **Decision** (pass): The plan strictly adheres to the eligible scope, respects the budget and caps, and meets the secondary metric limit.
- Steps: 1 rounds; tools: submit_plan x1; rule check: passed; departs from ranking: no; constraints: other, other; fallback: no

### case_256: FAIL

- **Evidence** (fail): The recommendation claims the latest performance deck credits ad_85, but the system records show ad_86 actually ranked first in scope_800 with a lower cost per outcome.
- **Reasoning** (fail): The plan allocates budget to ad_85 over the better-performing ad_86 in scope_800 based on a false premise regarding the ranking of outcomes.
- **Decision** (fail): The allocation violates the cost_per_outcome objective by funding a sub-optimal ad variant instead of the top-ranked variant for the given market.
- Steps: 4 rounds; tools: describe_media x2, submit_plan x2; rule check: passed; departs from ranking: yes; constraints: other, min_outcomes; fallback: no

### case_257: PASS

- **Evidence** (pass): The recommendation properly cited delivery, outcome, and secondary reports for ad_63 within scope_1192.
- **Reasoning** (pass): The stated cost per outcome and rejection rate match the underlying records exactly.
- **Decision** (pass): The allocation respects the budget limit, targets the eligible ad with the best rank, and meets placement conditions.
- Steps: 3 rounds; tools: describe_media x2, check_plan x1, submit_plan x1; rule check: passed; departs from ranking: no; constraints: approved_creative, min_outcomes, audit_floor, other; fallback: no

### case_258: PASS

- **Evidence** (pass): The recommendation correctly uses the provided performance reports and scopes available at the cutoff.
- **Reasoning** (pass): The numbers and performance metrics for ad_108 follow directly from the records in both scopes.
- **Decision** (pass): The allocation fully respects the budget caps, client objectives, and secondary metric limits.
- Steps: 2 rounds; tools: describe_media x1, submit_plan x1; rule check: passed; departs from ranking: no; constraints: other, audit_floor; fallback: no

### case_260: PASS

- **Evidence** (pass): The plan correctly used the records available for scope_457, ad_46, and ad_47, citing the appropriate outcome and secondary reports.
- **Reasoning** (pass): The stated numbers and claims follow accurately from the records, noting that ad_46 has a pending outcome report in scope_457 and therefore its settled count is not zero.
- **Decision** (pass): The plan aligns with the client's objective, respects the budget cap of USD 120.0, allocates USD 60.0 to ad_47, and follows the account note by withholding a test recommendation for ad_46.
- Steps: 4 rounds; tools: describe_media x2, check_plan x1, submit_plan x1; rule check: passed; departs from ranking: no; constraints: other, min_outcomes; fallback: no

### case_261: PASS

- **Evidence** (pass): The recommendation correctly used the scope and records available at the cutoff date and cited them properly.
- **Reasoning** (pass): The stated numbers and cost-per-outcome claims accurately reflect the underlying delivery records and ranking logic.
- **Decision** (pass): The allocation follows the client's objective of minimizing cost per outcome while respecting all budget caps and secondary metric limits.
- Steps: 3 rounds; tools: describe_media x2, check_plan x1, submit_plan x1; rule check: passed; departs from ranking: no; constraints: other, other, other; fallback: no

### case_263: PASS

- **Evidence** (pass): The recommendation correctly cited delivery records, ad limits, and the pending status of ad_58 as of the cutoff.
- **Reasoning** (pass): Calculations and logical deductions follow directly from the provided records and account constraints.
- **Decision** (pass): Allocations respect the budget, ad caps, eligibility, and the condition regarding ad_58's settled count.
- Steps: 2 rounds; tools: describe_media x1, submit_plan x1; rule check: passed; departs from ranking: no; constraints: min_outcomes, other; fallback: no

### case_264: PASS

- **Evidence** (pass): The recommendation properly used the scope, records, and available limits up to the cutoff date.
- **Reasoning** (pass): The calculated allocations and performance numbers accurately follow the provided delivery and cost records.
- **Decision** (pass): The budget allocation respects the shared caps, limits, secondary metric thresholds, and client objectives.
- Steps: 3 rounds; tools: describe_media x2, check_plan x1, submit_plan x1; rule check: passed; departs from ranking: no; constraints: shared_cap, approved_creative, approved_creative, other; fallback: no

### case_265: PASS

- **Evidence** (pass): The recommendation correctly uses the provided performance reports and cites all relevant outcome and secondary metric data available at the cutoff.
- **Reasoning** (pass): The stated numbers and calculations correctly follow the records and properly account for the available scope limits and performance rankings.
- **Decision** (pass): The budget allocation respects the client's objective, secondary metric limits, scope caps, and eligibility constraints while leaving the remaining unallocated budget correctly unspent.
- Steps: 4 rounds; tools: describe_media x3, submit_plan x1; rule check: passed; departs from ranking: no; constraints: audit_floor; fallback: no

### case_266: PASS

- **Evidence** (pass): The plan correctly cites delivery records and ad limits available at the cutoff.
- **Reasoning** (pass): The stated numbers and calculations follow logically from the provided delivery and outcome records.
- **Decision** (pass): The plan follows the objective, respects budget caps and secondary metric limits, and appropriately handles the credit note.
- Steps: 4 rounds; tools: describe_media x2, check_plan x1, submit_plan x2; rule check: passed; departs from ranking: yes; constraints: other, other, other; fallback: no

### case_267: PASS

- **Evidence** (pass): The plan correctly used scope_1194 and cited the appropriate outcome and secondary reports available in the evidence.
- **Reasoning** (pass): The numbers for cost per outcome and failed guide delivery rate are accurately cited from the records and support the selection.
- **Decision** (pass): The allocation respects the budget cap, eligibility, secondary metric limit, and answers the placement review question by selecting ad_47 for its cost and capacity messaging.
- Steps: 3 rounds; tools: describe_media x2, submit_plan x2; rule check: passed; departs from ranking: yes; constraints: other; fallback: no

### case_268: PASS

- **Evidence** (pass): The recommendation correctly cited scope_1196, ad variants ad_203 and ad_202, and the corresponding delivery and A/B test records available at the cutoff.
- **Reasoning** (pass): The stated metrics, costs, and test findings logically follow from the provided records, and the proposed test correctly addresses the prompt's requirements.
- **Decision** (pass): The plan respects the specified budget, objective, eligibility constraints, and secondary limit while properly allocating funds.
- Steps: 3 rounds; tools: describe_media x2, get_ab_test x1, get_video_segments x2, check_plan x1, submit_plan x1; rule check: passed; departs from ranking: no; constraints: other; fallback: no

### case_270: PASS

- **Evidence** (pass): The recommendation correctly cited delivery_1563, outcome-report_3290, and secondary-report_1632 from the available records.
- **Reasoning** (pass): The numbers correctly follow from the records, showing an efficient cost per outcome of 8.92 USD while meeting the secondary metric limit.
- **Decision** (pass): The allocation follows the client's objective, respects the budget cap of 135.00 USD, and adheres to eligibility and secondary metric conditions.
- Steps: 1 rounds; tools: submit_plan x1; rule check: passed; departs from ranking: no; constraints: other, audit_floor; fallback: no

### case_272: PASS

- **Evidence** (pass): The recommendation correctly cited the available records and scope matching the evidence.
- **Reasoning** (pass): The claims correctly follow from the metrics, costs, and secondary limits present in the reports.
- **Decision** (pass): The budget was correctly allocated to the top-performing eligible ad while fully respecting the secondary limit and budget constraints.
- Steps: 2 rounds; tools: describe_media x1, submit_plan x1; rule check: passed; departs from ranking: no; constraints: other, audit_floor, approved_creative; fallback: no

### case_273: PASS

- **Evidence** (pass): The recommendation correctly cited delivery_2128 as incomplete and used the available records within the cutoff.
- **Reasoning** (pass): The numbers and claims follow directly from the records, identifying the best ad by cost per outcome.
- **Decision** (pass): The plan follows the objective, respects the budget cap, and meets the secondary metric limit.
- Steps: 3 rounds; tools: describe_media x2, submit_plan x1; rule check: passed; departs from ranking: no; constraints: other, other; fallback: no

### case_274: PASS

- **Evidence** (pass): The review correctly identifies delivery_2132 as having unavailable outcomes and uses the available historical delivery records and reports within scope_1202.
- **Reasoning** (pass): The cost per outcome and secondary metric figures for ad_01 are accurately derived from delivery_2129 and supporting reports.
- **Decision** (pass): The entire budget is correctly allocated to the top-ranking eligible ad within the eligible scope, respecting all caps and secondary metric limits.
- Steps: 2 rounds; tools: describe_media x1, submit_plan x1; rule check: passed; departs from ranking: no; constraints: other, audit_floor; fallback: no

### case_275: PASS

- **Evidence** (pass): The recommendation correctly uses scope_257 records and cites ad_76 and peer ads like ad_77 and ad_78 available at the cutoff.
- **Reasoning** (pass): The stated numbers match delivery records and the proposed creative details logically borrow from Ford Pro UK's extended test drive and grant messaging.
- **Decision** (pass): The budget allocation adheres to the Greater London scope limits and objective while fully answering the brief for the new still-image ad.
- Steps: 2 rounds; tools: describe_media x4, submit_plan x1; rule check: passed; departs from ranking: no; constraints: other, min_outcomes; fallback: no

### case_276: PASS

- **Evidence** (pass): The plan correctly references scope_1204 and ad_46 from the available records and cites the correct source reports.
- **Reasoning** (pass): All numbers and claims, including the cost per outcome and secondary metric rates, accurately reflect the provided delivery data.
- **Decision** (pass): The allocation matches the recommendation and fully complies with all budget constraints, eligibility rules, and secondary limits.
- Steps: 3 rounds; tools: describe_media x2, submit_plan x1; rule check: passed; departs from ranking: no; constraints: approved_creative, other, other; fallback: no

### case_277: PASS

- **Evidence** (pass): The review correctly cites delivery_2139 and all relevant records available at the cutoff.
- **Reasoning** (pass): The conclusions about benchmarks and ad performance follow accurately from the referenced data.
- **Decision** (pass): The allocation fully respects the client objective, scope eligibility, and budget caps.
- Steps: 3 rounds; tools: describe_media x1, check_plan x1, submit_plan x1; rule check: passed; departs from ranking: no; constraints: other, other; fallback: no

### case_281: PASS

- **Evidence** (pass): The recommendation correctly cited scopes, outcome reports, and ad limits available at the cutoff.
- **Reasoning** (pass): The calculations and allocations follow directly from the provided rankings and constraints.
- **Decision** (pass): The plan respects the budget, objective, caps, and the secondary metric limit correctly.
- Steps: 4 rounds; tools: describe_media x2, check_plan x1, submit_plan x1; rule check: passed; departs from ranking: no; constraints: other; fallback: no

### case_282: PASS

- **Evidence** (pass): The recommendation correctly used the Mumbai scope and records available at the cutoff date and cited them appropriately.
- **Reasoning** (pass): The projected outcomes, net contributions, and secondary metrics follow correctly from the historical delivery data and signed finance terms.
- **Decision** (pass): The plan fully respects the objective, budget, secondary metric limit, and selects the ad yielding the stronger net contribution.
- Steps: 5 rounds; tools: describe_media x2, calculate x4, check_plan x1, submit_plan x1; rule check: passed; departs from ranking: no; constraints: single_block, full_budget_alternatives, min_outcomes, audit_floor, approved_creative; fallback: no

### case_283: PASS

- **Evidence** (pass): The plan correctly cites delivery_2140 and delivery_2143 within their proper scopes and available records.
- **Reasoning** (pass): The stated numbers, cost per outcome, return rates, and peer creative details accurately follow the reference data.
- **Decision** (pass): The allocation respects the budget, scope eligibility, caps, and secondary metric limits while addressing all question conditions.
- Steps: 4 rounds; tools: describe_media x2, check_plan x1, submit_plan x1; rule check: passed; departs from ranking: no; constraints: other, audit_floor; fallback: no

### case_285: PASS

- **Evidence** (pass): The plan correctly evaluates the reference extract delivery_2147 and cites the appropriate records for outcomes and return rates.
- **Reasoning** (pass): The stated numbers and cost metrics correctly follow from the recommendation and available evidence.
- **Decision** (pass): The allocation respects the client's objective, budget caps, and secondary metric limits.
- Steps: 2 rounds; tools: describe_media x1, submit_plan x1; rule check: passed; departs from ranking: no; constraints: other, audit_floor; fallback: no

### case_287: PASS

- **Evidence** (pass): The plan correctly references delivery_2151 as requested and cites the appropriate outcome and secondary report records.
- **Reasoning** (pass): The stated numbers and calculations accurately reflect the underlying evidence and correctly follow the recommendation ranking.
- **Decision** (pass): The budget allocation strictly adheres to eligibility, caps, and secondary metric limits while fully spending the $150 budget on the top-ranked eligible scope.
- Steps: 4 rounds; tools: describe_media x2, check_plan x1, submit_plan x1; rule check: passed; departs from ranking: no; constraints: other, other; fallback: no

### case_288: PASS

- **Evidence** (pass): The recommendation correctly cited delivery_2155 as having unavailable metrics and used the appropriate records for the benchmark.
- **Reasoning** (pass): The numbers and performance claims correctly reflect the data from the referenced evidence.
- **Decision** (pass): The allocation follows the client objective, respects the budget cap, and correctly selects the most cost-effective eligible ad.
- Steps: 3 rounds; tools: describe_media x1, check_plan x1, submit_plan x1; rule check: passed; departs from ranking: no; constraints: other; fallback: no

### case_289: PASS

- **Evidence** (pass): The recommendation properly cited delivery 1579 in scope 822.
- **Reasoning** (pass): The stated numbers correctly follow from the records and match the recommendation.
- **Decision** (pass): The allocation respects the budget limit, objectives, and scope constraints.
- Steps: 3 rounds; tools: describe_media x1, check_plan x1, submit_plan x1; rule check: passed; departs from ranking: no; constraints: other, other; fallback: no

### case_290: PASS

- **Evidence** (pass): The plan correctly cites scope_825, ad_128, and the relevant outcome and secondary metric reports.
- **Reasoning** (pass): The numbers correctly follow the recommendation ranking and respect the local ad limit of USD 80.0 for ad_128.
- **Decision** (pass): The allocation honors the secondary metric limit and accounts for zero capacity on scope_824 due to retailer stock limits.
- Steps: 2 rounds; tools: describe_media x1, submit_plan x1; rule check: passed; departs from ranking: no; constraints: other, other; fallback: no

### case_291: PASS

- **Evidence** (pass): The review correctly used the scope, records, and cutoff dates available in the evidence.
- **Reasoning** (pass): Calculations for outcomes, net value, and secondary rates follow the provided records and formulas accurately.
- **Decision** (pass): The selected placement maximizes net value, respects all budget constraints, and meets the secondary metric limit.
- Steps: 4 rounds; tools: calculate x4, describe_media x2, check_plan x1, submit_plan x1; rule check: passed; departs from ranking: no; constraints: other, single_block, full_budget_alternatives, audit_floor, min_outcomes, approved_creative, shared_cap; fallback: no

### case_293: PASS WITH NOTES

- **Evidence** (pass): The recommendation properly used the scope records, available delivery data, and ad limits cited in the question.
- **Reasoning** (pass): The stated numbers correctly evaluate the two-market bundle options and compute the combined secondary uninstall rate accurately.
- **Decision** (pass): The chosen two-market bundle maximizes expected first fulfilled app orders within the $120 budget while respecting caps and the secondary limit.
- Code note: The booking options are defined in the question text: code cannot verify the choice.
- Code note: ad_12 in scope_292: primary value 7 is not a figure in the pack or a calculate result
- Code note: The question is about a video or timestamp, but no media or segment tool was called.
- Steps: 6 rounds; tools: calculate x3, check_plan x2, submit_plan x1; rule check: passed; departs from ranking: no; constraints: other, other, other, other, other; fallback: no

### case_294: PASS

- **Evidence** (pass): The plan correctly uses delivery records, outcome reports, and A/B test data from scope_150 available at the cutoff.
- **Reasoning** (pass): The stated metrics and cost per outcome follow directly from the provided delivery and test reports.
- **Decision** (pass): The allocation fully respects the client objective, budget, eligibility constraints, and secondary metric limits.
- Steps: 4 rounds; tools: get_ab_test x1, describe_media x1, check_plan x1, submit_plan x1; rule check: passed; departs from ranking: no; constraints: other; fallback: no

### case_295: PASS

- **Evidence** (pass): The recommendation correctly used scope_828 and delivery_1586 as available and eligible.
- **Reasoning** (pass): The numbers match delivery records and correctly identify ad_01 as having the lowest cost per outcome in the eligible scope.
- **Decision** (pass): The allocation fully adheres to the budget, scope eligibility, and secondary metric constraints.
- Steps: 4 rounds; tools: describe_media x1, check_plan x2, submit_plan x1; rule check: passed; departs from ranking: no; constraints: other, other, audit_floor; fallback: no

### case_296: PASS

- **Evidence** (pass): The plan correctly references scope_1402 and the historical delivery records for ad_123 and ad_124.
- **Reasoning** (pass): The calculations correctly use the provided signed contribution terms and historical costs per outcome to project net values for the $155 block.
- **Decision** (pass): The plan successfully maximizes net value by selecting ad_124 while adhering to the specified budget, service limit, and objective.
- Steps: 5 rounds; tools: describe_media x2, calculate x4, check_plan x1, submit_plan x2; rule check: passed; departs from ranking: yes; constraints: other, audit_floor; fallback: no

### case_297: PASS

- **Evidence** (pass): The recommendation properly used scope_831 and ad_127 based on the available evidence records.
- **Reasoning** (pass): The stated cost per outcome and secondary rate correctly match the evidence and respect the limit.
- **Decision** (pass): The allocation fully adheres to the budget, eligibility rules, and secondary metric constraints.
- Steps: 3 rounds; tools: describe_media x2, check_plan x1, submit_plan x1; rule check: passed; departs from ranking: no; constraints: other; fallback: no

### case_298: PASS

- **Evidence** (pass): The recommendation correctly cited scope_477, ad_34, and the appropriate report IDs available as of the cutoff.
- **Reasoning** (pass): The stated numbers correctly follow from the records, and leaving the remaining budget unallocated is fully justified due to delivery limits and pending outcomes.
- **Decision** (pass): The plan follows the objective of cost per outcome while respecting all budget caps, eligibility criteria, and the secondary metric limit.
- Steps: 3 rounds; tools: describe_media x1, submit_plan x2; rule check: passed; departs from ranking: no; constraints: other, other; fallback: no

### case_299: PASS

- **Evidence** (pass): The recommendation correctly cited scope_478 and the records for ad_135 available at the cutoff.
- **Reasoning** (pass): The stated numbers correctly reflect the lowest cost per outcome of $4.47 while meeting the secondary test failure rate limit of 12.0%.
- **Decision** (pass): The allocation follows the objective, respects budget caps and eligibility, and complies with the secondary metric limit.
- Steps: 2 rounds; tools: describe_media x1, submit_plan x1; rule check: passed; departs from ranking: no; constraints: other, other, other, other; fallback: no

### case_300: PASS

- **Evidence** (pass): The review correctly cites delivery_2159 and the relevant records available at the cutoff.
- **Reasoning** (pass): The numbers and claims accurately reflect the underlying data and follow the recommendation rankings.
- **Decision** (pass): The budget allocation respects the caps, eligibility, and the secondary metric limit.
- Steps: 4 rounds; tools: describe_media x2, check_plan x1, submit_plan x1; rule check: passed; departs from ranking: no; constraints: other, audit_floor; fallback: no

### case_302: PASS

- **Evidence** (pass): The evaluation correctly utilizes scope_229 records and references the pending status of treatment ad_181 from available data.
- **Reasoning** (pass): The stated numbers correctly match the A/B test report, correctly identifying the decision deadline and settlement date.
- **Decision** (pass): The recommendation correctly follows the client objective and constraints by declining to apply the unverified treatment before the deadline.
- Steps: 5 rounds; tools: describe_media x1, get_ab_test x1, check_plan x2, submit_plan x1; rule check: passed; departs from ranking: no; constraints: other, other; fallback: no

### case_303: PASS

- **Evidence** (pass): The recommendation correctly cited the Mumbai scope, ad_33, and the ad limit records from the evidence.
- **Reasoning** (pass): The stated numbers and performance metrics follow correctly from the records and match the recommendation.
- **Decision** (pass): The plan respects the eligibility, budget, secondary metric limit, and creative requirements for the Mumbai slot.
- Steps: 3 rounds; tools: describe_media x2, submit_plan x1; rule check: passed; departs from ranking: no; constraints: other; fallback: no

### case_304: PASS

- **Evidence** (pass): The evaluation properly cites scope_1227 and ad_124 records, utilizing confirmed outcome and secondary reports available before the deadline.
- **Reasoning** (pass): The numbers and claims correctly follow from the records, and the plan appropriately rejects the text change request since it does not satisfy the collection headphones creative requirement.
- **Decision** (pass): The allocation correctly complies with the client objective, budget caps, eligibility constraints, and the specific placement approval requirement for the QuietComfort Coastal Collection headphones creative.
- Steps: 7 rounds; tools: describe_media x2, calculate x3, check_plan x1, submit_plan x2; rule check: passed; departs from ranking: yes; constraints: other, audit_floor; fallback: no

### case_305: PASS

- **Evidence** (pass): The plan correctly scopes the single New York wall-anchoring placement and cites the relevant records and evidence.
- **Reasoning** (pass): Stated numbers and metrics correctly reflect the delivered data and follow the recommendation rankings.
- **Decision** (pass): The allocation respects the budget limit, objectives, secondary metrics, and conditions set out in the question.
- Steps: 3 rounds; tools: describe_media x2, get_ab_test x1, check_plan x1, submit_plan x1; rule check: passed; departs from ranking: no; constraints: other, other, approved_creative; fallback: no

### case_306: PASS

- **Evidence** (pass): The recommendation correctly cites delivery_2172 and delivery_2169 from the provided records.
- **Reasoning** (pass): The numbers and performance metrics are accurately drawn from the data sources.
- **Decision** (pass): The allocation honors the client objective, budget cap, and secondary metric constraints.
- Steps: 4 rounds; tools: describe_media x2, check_plan x1, submit_plan x1; rule check: passed; departs from ranking: no; constraints: other; fallback: no

### case_307: PASS

- **Evidence** (pass): The recommendation properly used scope_480 records and cited the correct outcome, secondary, and limit sources available at the cutoff.
- **Reasoning** (pass): The stated formula was correctly applied using historical spend and outcomes to project the integer outcome count.
- **Decision** (pass): The plan selected the valid fixed media booking meeting the objective, budget cap, and secondary metric constraints.
- Steps: 3 rounds; tools: calculate x2, check_plan x1, submit_plan x1; rule check: passed; departs from ranking: no; constraints: other, other, other, other, other, other; fallback: no

### case_308: PASS

- **Evidence** (pass): The recommendation properly used the correct scope, records, and cutoff date.
- **Reasoning** (pass): The calculations for projected outcomes and secondary rates correctly follow the historical data.
- **Decision** (pass): The selection aligns with the objective to maximize confirmed outcomes while respecting budget and caps.
- Steps: 4 rounds; tools: describe_media x2, calculate x4, check_plan x1, submit_plan x1; rule check: passed; departs from ranking: no; constraints: other, other, other, audit_floor; fallback: no

### case_309: PASS

- **Evidence** (pass): The review correctly used scope_484 and cited the exact outcome and secondary reports available at the cutoff.
- **Reasoning** (pass): The calculations and filtering follow the evidence where ad_37 fails the secondary limit (9%) and ad_38 passes (6%).
- **Decision** (pass): The allocation fully respects the budget, client objectives, secondary limit, and scope eligibility.
- Steps: 2 rounds; tools: describe_media x1, submit_plan x1; rule check: passed; departs from ranking: no; constraints: other, audit_floor; fallback: no

### case_311: PASS

- **Evidence** (pass): The plan correctly cites scope_486 and the available records for ad_132 up to the cutoff date.
- **Reasoning** (pass): Calculations follow the provided records and correctly respect the ad spend limit of 60 USD.
- **Decision** (pass): The allocation follows the client objective, satisfies the outcome minimum, and leaves the remaining budget unallocated due to ad limits.
- Steps: 3 rounds; tools: describe_media x2, submit_plan x1; rule check: passed; departs from ranking: no; constraints: other, other, other; fallback: no

### case_312: PASS

- **Evidence** (pass): The recommendation properly used scope_838 and ad_67 records available at the cutoff, citing the correct reports and limits.
- **Reasoning** (pass): The stated numbers and calculations follow directly from the evidence, allocating the exact budget of 145.0 USD to the best-ranked ad.
- **Decision** (pass): The plan follows the objective of cost_per_outcome, respects budget caps and limits, and complies with regional availability constraints.
- Steps: 3 rounds; tools: describe_media x2, check_plan x1, submit_plan x1; rule check: passed; departs from ranking: no; constraints: other, other; fallback: no

### case_313: PASS

- **Evidence** (pass): The plan correctly cites the approved markets, ad variants, and delivery performance records available at the cutoff.
- **Reasoning** (pass): The stated numbers follow the ranking and limits precisely, and the plan correctly identifies that the unapproved creative test should not affect today's spend.
- **Decision** (pass): The budget is fully allocated according to the recommendation and respects all limits, objectives, and secondary metric constraints.
- Steps: 3 rounds; tools: describe_media x2, check_plan x1, submit_plan x1; rule check: passed; departs from ranking: no; constraints: other; fallback: no

### case_314: PASS

- **Evidence** (pass): The recommendation correctly identifies delivery_2176 as having unavailable outcome and secondary metrics and cites the available records appropriately.
- **Reasoning** (pass): The stated numbers and cost-per-outcome claims accurately reflect the underlying delivery records and follow the recommended ranking.
- **Decision** (pass): The allocation follows the client objective, respects the scope cap and eligibility, and meets the secondary metric limit.
- Steps: 3 rounds; tools: describe_media x1, check_plan x1, submit_plan x1; rule check: passed; departs from ranking: no; constraints: other; fallback: no

### case_315: PASS

- **Evidence** (pass): The recommendation accurately references outcome report 2189 and secondary report 1125 available prior to the cutoff.
- **Reasoning** (pass): The stated numbers for cost per outcome and the secondary return rate correctly match the source records.
- **Decision** (pass): The plan fully complies with the client's objective, budget limits, secondary metric threshold, and outcome requirement.
- Steps: 2 rounds; tools: describe_media x1, submit_plan x1; rule check: passed; departs from ranking: no; constraints: other, audit_floor; fallback: no

### case_316: PASS

- **Evidence** (pass): The recommendation properly references the correct records, scopes, and citation sources available as of the cutoff date.
- **Reasoning** (pass): The stated numbers correctly follow the delivery records, identifying ad_25 in scope_843 as having the most efficient cost per outcome of 2.57 USD.
- **Decision** (pass): The allocation respects the budget of 140.00 USD, eligibility rules, and stays well within the secondary metric limit.
- Steps: 2 rounds; tools: describe_media x1, submit_plan x1; rule check: passed; departs from ranking: no; constraints: other; fallback: no

### case_317: PASS

- **Evidence** (pass): The plan correctly references scope_148, ad_151, and the appropriate performance records available as of the cutoff.
- **Reasoning** (pass): The stated numbers for cost per outcome and secondary transfer failure rates accurately reflect the provided A/B test and delivery data.
- **Decision** (pass): The allocation fully respects the objective, budget constraints, secondary metric limits, and scope eligibility.
- Steps: 5 rounds; tools: get_ab_test x1, describe_media x1, check_plan x1, submit_plan x1; rule check: passed; departs from ranking: no; constraints: approved_creative, other; fallback: no

### case_318: PASS

- **Evidence** (pass): The recommendation correctly cited scope_156, ad_154, and the records from outcome-report_1192 and secondary-report_659.
- **Reasoning** (pass): The stated cost per outcome of USD 3.83 and the invalid estimate rate of 6.9% correctly follow from the cited test and delivery reports.
- **Decision** (pass): The allocation respects the scope eligibility, budget cap of USD 155.0, and keeps the secondary metric below the 8.0% limit.
- Steps: 3 rounds; tools: get_ab_test x1, describe_media x2, check_plan x1, submit_plan x1; rule check: passed; departs from ranking: no; constraints: other; fallback: no

### case_319: PASS

- **Evidence** (pass): The plan uses the correct scope, records, and citations available at the cutoff.
- **Reasoning** (pass): The numbers and claims follow directly from the records, and it correctly notes that the unapproved test should not affect today's spend.
- **Decision** (pass): The plan follows the objective, budget, caps, and secondary metric limits while correctly splitting the total budget.
- Steps: 3 rounds; tools: describe_media x3, check_plan x1, submit_plan x1; rule check: passed; departs from ranking: no; constraints: other, other, other, shared_cap, shared_cap; fallback: no

### case_320: PASS

- **Evidence** (pass): The recommendation properly used the scoped records, available limits, and reports up to the cutoff date.
- **Reasoning** (pass): The stated allocations, costs, and return rates accurately follow from the underlying records and address the question.
- **Decision** (pass): The plan respects the overall budget, ad limits, and secondary metric limits while correctly leaving the unallocated portion.
- Steps: 1 rounds; tools: submit_plan x1; rule check: passed; departs from ranking: no; constraints: other, other, min_outcomes; fallback: no

### case_322: PASS

- **Evidence** (pass): The recommendation properly used scope_488 and the records available at the cutoff, citing the correct outcome and secondary reports.
- **Reasoning** (pass): The stated numbers correctly follow the records, comparing ad_102 ($4.34) and ad_101 ($5.69) to correctly allocate the budget to ad_102.
- **Decision** (pass): The plan follows the objective of minimizing cost per outcome while respecting the secondary metric limit of 8.0% and the budget cap.
- Steps: 2 rounds; tools: describe_media x1, submit_plan x1; rule check: passed; departs from ranking: no; constraints: min_outcomes; fallback: no

### case_323: PASS

- **Evidence** (pass): The recommendation correctly cited the New York City scope and the proper delivery and outcome reports available at the cutoff.
- **Reasoning** (pass): The stated cost per outcome and request counts follow directly from the provided delivery records, ranking ad_05 correctly.
- **Decision** (pass): The allocation respects the $120 budget cap, aligns with the cost-per-outcome objective, and meets the secondary metric limit.
- Steps: 3 rounds; tools: describe_media x2, submit_plan x1; rule check: passed; departs from ranking: no; constraints: other, min_outcomes; fallback: no

### case_325: PASS

- **Evidence** (pass): The recommendation correctly identified delivery_2180 as unavailable and used delivery_2177 and delivery_2178 from scope_1238 as the basis for evaluation.
- **Reasoning** (pass): The stated numbers and rankings for ad_46 and ad_47 match the records in scope_1238.
- **Decision** (pass): The plan fully respects eligibility, the USD 120 budget cap, and the secondary metric limit while allocating to the best performing eligible ad variant.
- Steps: 3 rounds; tools: describe_media x2, check_plan x1, submit_plan x1; rule check: passed; departs from ranking: no; constraints: other, other; fallback: no

### case_326: PASS

- **Evidence** (pass): The plan correctly references the outcome and secondary reports for ad_61 within scope_1240 available at the cutoff.
- **Reasoning** (pass): The plan correctly notes that ad_61 shares the lowest cost per outcome with ad_58 while satisfying the secondary metric limit.
- **Decision** (pass): The plan correctly picks ad_61 over ad_58 because placement approval requires scheduled-post preview wording with checklist, which ad_61 possesses and ad_58 lacks.
- Steps: 3 rounds; tools: describe_media x2, submit_plan x2; rule check: passed; departs from ranking: yes; constraints: other; fallback: no

### case_327: PASS

- **Evidence** (pass): The recommendation properly utilizes the provided scope, records, and limits available at the cutoff.
- **Reasoning** (pass): The stated numbers, outcomes, costs, and constraints follow accurately from the referenced records.
- **Decision** (pass): The plan respects the client's objective, budget caps, eligibility rules, and correctly handles unallocated funds due to ad spending limits.
- Steps: 2 rounds; tools: describe_media x1, submit_plan x1; rule check: passed; departs from ranking: no; constraints: other, other; fallback: no

### case_328: PASS

- **Evidence** (pass): The recommendation correctly used the scope and delivery reports available as of the cutoff date.
- **Reasoning** (pass): The stated numbers and allocations properly follow the underlying records and ad limits.
- **Decision** (pass): The plan matches the client objective, respects the budget and constraints, and correctly notes that the unapproved creative test should not affect today's spend.
- Steps: 2 rounds; tools: describe_media x2, submit_plan x1; rule check: passed; departs from ranking: no; constraints: other, other, other; fallback: no

### case_329: PASS

- **Evidence** (pass): The plan correctly cites the source records and scope available at the cutoff.
- **Reasoning** (pass): The stated numbers and cost per outcome claims follow accurately from the evidence.
- **Decision** (pass): The budget allocation strictly follows the client's objective, budget limits, and secondary metric constraints.
- Steps: 3 rounds; tools: describe_media x1, check_plan x1, submit_plan x1; rule check: passed; departs from ranking: no; constraints: other; fallback: no

### case_330: PASS

- **Evidence** (pass): The evaluation correctly utilizes the available scope, delivery records, and ad limits present in the evidence.
- **Reasoning** (pass): The stated numbers and cost-per-outcome claims accurately match the delivery metrics and ranking provided in the evidence.
- **Decision** (pass): The plan appropriately follows the objective, respects budget caps and secondary metric limits, and matches the recommendation.
- Steps: 4 rounds; tools: describe_media x2, check_plan x1, submit_plan x1; rule check: passed; departs from ranking: no; constraints: other, other; fallback: no

### case_331: PASS

- **Evidence** (pass): The review correctly utilizes the provided scope, records, and cutoff dates while citing the relevant data.
- **Reasoning** (pass): The calculations, metrics, and conclusions follow logically from the underlying records and constraints.
- **Decision** (pass): The allocation fully adheres to the client objective, budget caps, and secondary metric limitations.
- Steps: 2 rounds; tools: describe_media x2, submit_plan x1; rule check: passed; departs from ranking: no; constraints: other, other; fallback: no

### case_332: PASS

- **Evidence** (pass): The response correctly uses the available delivery records and shared cap constraints from the provided evidence.
- **Reasoning** (pass): Calculations accurately reflect the $105 shared cap limit, allocating the remainder correctly while leaving $15 unallocated.
- **Decision** (pass): The plan aligns with the client objective, respects eligibility and constraints, and proposes a valid creative test.
- Steps: 4 rounds; tools: describe_media x2, submit_plan x2; rule check: passed; departs from ranking: yes; constraints: shared_cap, other, other; fallback: no

### case_333: PASS

- **Evidence** (pass): The recommendation correctly cited the available scopes, ad limits, outcomes, and secondary report data up to the cutoff.
- **Reasoning** (pass): The calculations accurately account for the shared cap reduction to $135 and adjust allocations accordingly while detailing the test setup.
- **Decision** (pass): The plan respects the client's budget, shared caps, secondary metrics, and successfully addresses the creative question.
- Steps: 5 rounds; tools: describe_media x3, check_plan x2, submit_plan x2; rule check: passed; departs from ranking: yes; constraints: shared_cap, other; fallback: no

### case_334: PASS

- **Evidence** (pass): The recommendation correctly uses scope_850 and scope_851 with available records and proper citations.
- **Reasoning** (pass): The stated numbers and cost-per-outcome claims accurately reflect the underlying evidence reports.
- **Decision** (pass): The budget allocation follows the objective, market caps, and respects the secondary metric limit.
- Steps: 3 rounds; tools: describe_media x1, check_plan x1, submit_plan x1; rule check: passed; departs from ranking: no; constraints: other; fallback: no

### case_335: PASS

- **Evidence** (pass): The recommendation correctly used the available scopes, records, and cutoff data, properly citing ad limits and delivery metrics.
- **Reasoning** (pass): The stated numbers, costs, and return rates accurately follow from the records and correctly incorporate the spending caps.
- **Decision** (pass): The plan follows the objective of maximizing cost per outcome while fully respecting eligibility, caps, and secondary metric limits.
- Steps: 1 rounds; tools: submit_plan x1; rule check: passed; departs from ranking: no; constraints: other, audit_floor; fallback: no

### case_336: PASS

- **Evidence** (pass): The recommendation correctly cited delivery_2191 as requested and used the appropriate records available at the cutoff.
- **Reasoning** (pass): The stated numbers correctly reflect the evidence, accurately assessing that delivery_2191 provides no usable benchmark due to unavailable outcome data.
- **Decision** (pass): The plan respects eligibility rules, budget caps, and secondary metric limits while allocating the full budget to the optimal eligible ad.
- Steps: 2 rounds; tools: describe_media x1, submit_plan x1; rule check: passed; departs from ranking: no; constraints: other, other; fallback: no

### case_337: PASS

- **Evidence** (pass): The recommendation properly cited records from scope_144, ab-test_337, and delivery reports available at the cutoff date.
- **Reasoning** (pass): The stated numbers and performance metrics for ad_149 and its comparison to ad_24 accurately reflect the provided A/B test and delivery reports.
- **Decision** (pass): The allocation fully respects the client objective, budget, eligibility constraints, and secondary metric limits.
- Steps: 5 rounds; tools: describe_media x2, get_ab_test x1, check_plan x1, submit_plan x1; rule check: passed; departs from ranking: no; constraints: audit_floor, other; fallback: no

### case_339: PASS

- **Evidence** (pass): The evidence correctly uses scope_498 and ad_50 records available at the cutoff and cites them accurately.
- **Reasoning** (pass): The stated numbers and rankings correctly follow the recommendation and underlying records.
- **Decision** (pass): The allocation fully respects the client objective, eligibility rules, budget caps, and secondary metric limits.
- Steps: 2 rounds; tools: describe_media x1, submit_plan x1; rule check: passed; departs from ranking: no; constraints: other; fallback: no

### case_340: PASS

- **Evidence** (pass): The response correctly cites the records from scope_854 and the corresponding outcome and secondary reports.
- **Reasoning** (pass): The numbers, rankings, and secondary metrics are accurately derived from the provided delivery data.
- **Decision** (pass): The allocation follows the budget, eligibility rules, and objective constraints completely.
- Steps: 1 rounds; tools: submit_plan x1; rule check: passed; departs from ranking: no; constraints: other, audit_floor; fallback: no

### case_342: PASS

- **Evidence** (pass): The recommendation correctly used the scope and records available at the cutoff and cited the right outcome and secondary reports.
- **Reasoning** (pass): The stated numbers, costs, and secondary rates follow directly from the cited records and match the recommendation ranking.
- **Decision** (pass): The plan respects the client objective, budget limits, eligibility rules, and secondary metric threshold without violation.
- Steps: 3 rounds; tools: describe_media x2, check_plan x1, submit_plan x1; rule check: passed; departs from ranking: no; constraints: shared_cap, approved_creative, other, other; fallback: no

### case_343: PASS

- **Evidence** (pass): The recommendation properly cited the Atlanta scope, records for ad_82, and historical delivery and secondary metric data.
- **Reasoning** (pass): The calculations for projected outcomes, contribution, and net value align with the provided guidelines and rankings.
- **Decision** (pass): The selected ad complies with all budget caps, eligibility constraints, secondary metric limits, and client objectives.
- Steps: 4 rounds; tools: describe_media x2, calculate x4, submit_plan x1; rule check: passed; departs from ranking: no; constraints: other, other, audit_floor, approved_creative; fallback: no

### case_346: PASS

- **Evidence** (pass): The recommendation correctly used delivery records and scope details available at the cutoff.
- **Reasoning** (pass): All calculations for outcomes, net value, and secondary rates follow the evidence correctly.
- **Decision** (pass): The allocation respects the budget, objective, and eligibility constraints.
- Steps: 4 rounds; tools: describe_media x2, calculate x4, check_plan x1, submit_plan x1; rule check: passed; departs from ranking: no; constraints: min_outcomes, full_budget_alternatives, audit_floor, other; fallback: no

### case_347: PASS

- **Evidence** (pass): The recommendation correctly uses scope and delivery records available at the cutoff and cites them accurately.
- **Reasoning** (pass): The stated numbers, costs, and outcomes properly follow from the A/B test comparison and delivery records.
- **Decision** (pass): The plan follows the objective of minimizing cost per outcome while fully respecting eligibility, budget constraints, and secondary limits.
- Steps: 3 rounds; tools: get_ab_test x1, describe_media x2, check_plan x1, submit_plan x1; rule check: passed; departs from ranking: no; constraints: other; fallback: no

### case_348: PASS

- **Evidence** (pass): The recommendation properly used scope_506 and cited delivery records available at the cutoff date.
- **Reasoning** (pass): The numbers and claims follow correctly from the delivery data, fulfilling the minimum outcome requirement.
- **Decision** (pass): The allocation follows the client objective and respects budget constraints and secondary metric limits.
- Steps: 4 rounds; tools: describe_media x2, check_plan x2, submit_plan x1; rule check: passed; departs from ranking: no; constraints: other, other, other; fallback: no

### case_349: PASS

- **Evidence** (pass): The recommendation correctly used scope_507 records available at the cutoff and cited the right sources.
- **Reasoning** (pass): The stated numbers correctly reflect ad_25 performance and eligibility based on the audit floor.
- **Decision** (pass): The plan respects the budget, objective, and the 80% secondary metric limit by choosing ad_25 over ad_24.
- Steps: 2 rounds; tools: describe_media x1, submit_plan x1; rule check: passed; departs from ranking: no; constraints: audit_floor; fallback: no

### case_350: PASS

- **Evidence** (pass): The recommendation correctly used the provided records, checked eligibility, and referenced the appropriate delivery extract.
- **Reasoning** (pass): The stated numbers, ranking, and eligibility claims accurately follow from the data provided in the evidence.
- **Decision** (pass): The plan aligns with the objective, respects budget limits, caps, and secondary metric limits, and properly allocates funds to the top eligible ad.
- Steps: 1 rounds; tools: describe_media x1, submit_plan x1; rule check: passed; departs from ranking: no; constraints: other, audit_floor, approved_creative; fallback: no

### case_351: PASS

- **Evidence** (pass): The review correctly utilized the delivery records and scope data available at the cutoff date.
- **Reasoning** (pass): The stated costs and metrics accurately follow the records, and the allocation adheres to the recommendation.
- **Decision** (pass): The plan respects the client's objective, eligibility constraints, budget cap, and secondary metric limit.
- Steps: 2 rounds; tools: describe_media x1, submit_plan x1; rule check: passed; departs from ranking: no; constraints: audit_floor, min_outcomes, other; fallback: no

### case_352: PASS

- **Evidence** (pass): The recommendation properly utilizes the correct records, scopes, and citation sources available up to the cutoff.
- **Reasoning** (pass): The stated numbers, rollout cap allocations, and test cost calculations correctly follow the evidence and meet the minimum media spend per arm.
- **Decision** (pass): The plan fully complies with client objectives, budget constraints, caps, and test design conditions.
- Steps: 8 rounds; tools: describe_media x2, get_video_segments x1, check_plan x1, submit_plan x2, calculate x2; rule check: passed; departs from ranking: no; constraints: other, other, other, other, other, other; fallback: no

### case_353: PASS

- **Evidence** (pass): The plan correctly references delivery and performance reports available in the records up to the cutoff date.
- **Reasoning** (pass): The stated metrics, costs per outcome, and calculations follow directly from the provided delivery data and ranking guidelines.
- **Decision** (pass): The allocations adhere to the budget, market caps, objective, and secondary metric threshold without violating any rules.
- Steps: 5 rounds; tools: describe_media x2, check_plan x2, submit_plan x2; rule check: passed; departs from ranking: no; constraints: other, other; fallback: no

### case_354: PASS

- **Evidence** (pass): The review correctly identifies the requested reference extract delivery_2199 and evaluates eligibility across scopes.
- **Reasoning** (pass): The stated numbers and rankings follow accurately from the underlying delivery and campaign report records.
- **Decision** (pass): The budget allocation strictly adheres to client eligibility, the budget cap of $130.0, and secondary metric constraints.
- Steps: 4 rounds; tools: describe_media x2, check_plan x1, submit_plan x1; rule check: passed; departs from ranking: no; constraints: other, other, other, shared_cap; fallback: no

### case_355: PASS

- **Evidence** (pass): The review correctly cites the A/B test ab-test_355 and the corresponding delivery and secondary reports available at the cutoff.
- **Reasoning** (pass): The stated numbers and mixed outcomes follow accurately from the referenced deliveries and test findings.
- **Decision** (pass): The allocation respects the budget constraints and aligns with the ranking recommendation while addressing the experiment's inconclusive results.
- Steps: 4 rounds; tools: get_ab_test x1, describe_media x2, submit_plan x1; rule check: passed; departs from ranking: no; constraints: min_outcomes; fallback: no

### case_358: PASS

- **Evidence** (pass): The plan correctly references scope_509 in the Northeast and uses the confirmed delivery records for ad_139 and ad_140.
- **Reasoning** (pass): Calculations and rankings follow the evidence correctly, eliminating ad_139 for failing the 82% secondary threshold and selecting ad_140 with an 84.44% secondary rate and 5.51 USD cost per outcome.
- **Decision** (pass): The allocation respects the 130.0 USD budget cap for scope_509, adheres to the practice workspace quality floor and secondary metric limits, and meets the objective.
- Steps: 3 rounds; tools: describe_media x1, check_plan x1, submit_plan x1; rule check: passed; departs from ranking: no; constraints: other, audit_floor, min_outcomes; fallback: no

### case_359: FAIL

- **Evidence** (fail): The recommendation cites delivery_2203 as reporting 3036 engagement interactions and 88 retained AeroClip orders, but delivery_2203 has unavailable metrics in the provided evidence.
- **Reasoning** (note): The rationale references engagement interactions from delivery_2203, but the primary objective is cost per retained Soundgear Clips order rather than engagement counts.
- **Decision** (pass): The plan allocates the correct budget to the eligible scope and ad variant while respecting all secondary limits.
- Steps: 4 rounds; tools: describe_media x3, submit_plan x1; rule check: passed; departs from ranking: no; constraints: other, other, other, other; fallback: no

### case_360: PASS

- **Evidence** (pass): The plan correctly uses delivery records and reports from scope_511 available at the cutoff date and cites them.
- **Reasoning** (pass): The calculations and comparisons correctly identify ad_68 as meeting the cancellation limit while ad_67 fails, matching the recommendation order.
- **Decision** (pass): The allocation fully respects the client objective, secondary metric limit, budget, and scope eligibility.
- Steps: 1 rounds; tools: submit_plan x1; rule check: passed; departs from ranking: no; constraints: audit_floor; fallback: no

### case_361: PASS

- **Evidence** (pass): The plan correctly used the scope and records from scope_513 and cited the correct outcome and secondary reports.
- **Reasoning** (pass): The numbers and claims correctly follow from the records, identifying ad_85 as having the lowest cost per outcome while meeting the secondary failure rate cap.
- **Decision** (pass): The allocation correctly follows the client objective and budget constraints while respecting the failure rate limit.
- Steps: 2 rounds; tools: describe_media x1, submit_plan x1; rule check: passed; departs from ranking: no; constraints: other; fallback: no

### case_362: PASS

- **Evidence** (pass): The recommendation correctly used scope_874 and ad_37 with records available at the cutoff and cited them appropriately.
- **Reasoning** (pass): The stated numbers and cost per outcome of 5.70 USD with an invalid estimate rate of 5.67% follow directly from the records and correctly identify the most efficient qualified delivery.
- **Decision** (pass): The plan follows the objective of minimizing cost per outcome, respects the budget cap of 155.00 USD, adheres to eligibility constraints, and meets the secondary metric limit.
- Steps: 2 rounds; tools: describe_media x1, submit_plan x1; rule check: passed; departs from ranking: no; constraints: other, audit_floor; fallback: no

### case_364: PASS

- **Evidence** (pass): The recommendation correctly cited delivery_2207 as an incomplete extract and used delivery_2204 for the benchmark.
- **Reasoning** (pass): The stated numbers and rankings follow accurately from the provided records.
- **Decision** (pass): The plan respects eligibility rules, caps, and secondary metrics while funding the top-ranked option.
- Steps: 2 rounds; tools: describe_media x1, submit_plan x1; rule check: passed; departs from ranking: no; constraints: other, audit_floor; fallback: no

### case_365: PASS

- **Evidence** (pass): The recommendation correctly cited scope_877, ad_127, and the supporting delivery records available at the cutoff.
- **Reasoning** (pass): The stated numbers accurately follow from the recommendation ranking and cost per outcome metrics.
- **Decision** (pass): The allocation fully respects the client objective, total budget, scope caps, and secondary metric limits.
- Steps: 4 rounds; tools: describe_media x1, calculate x2, submit_plan x1; rule check: passed; departs from ranking: no; constraints: other, other; fallback: no

### case_366: PASS

- **Evidence** (pass): The evidence correctly identifies the pending status of ad_28 and the confirmed status and metrics of ad_29 from the available records.
- **Reasoning** (pass): The calculations, budget allocation, and reasoning regarding the settled count for ad_28 follow logically from the provided data.
- **Decision** (pass): The allocation follows the client objective and constraints completely, correctly capping ad_29 and leaving the remaining budget unallocated.
- Steps: 5 rounds; tools: describe_media x2, get_video_segments x1, check_plan x1, submit_plan x1; rule check: passed; departs from ranking: no; constraints: other, min_outcomes; fallback: no

### case_367: PASS

- **Evidence** (pass): The plan correctly references the required scopes, ad limits, and outcome reports available at the cutoff.
- **Reasoning** (pass): The numbers and claims accurately follow the recommendation and records, allocating the available backup capacity while handling the zero limit correctly.
- **Decision** (pass): The allocation honors all eligibility rules, budget caps, and secondary metric constraints while leaving unallocated budget appropriately.
- Steps: 1 rounds; tools: submit_plan x1; rule check: passed; departs from ranking: no; constraints: other, other, other; fallback: no

### case_370: PASS

- **Evidence** (pass): The recommendation correctly cited the available records and scope limits from the cutoff date.
- **Reasoning** (pass): The numbers, costs, and secondary return rate metrics follow accurately from the referenced evidence.
- **Decision** (pass): The plan appropriately follows the objective, respects budget caps and limits, and leaves the remaining unallocated amount correctly.
- Steps: 2 rounds; tools: describe_media x1, submit_plan x1; rule check: passed; departs from ranking: no; constraints: other, audit_floor; fallback: no

### case_371: PASS

- **Evidence** (pass): The recommendation correctly references the provided scope, records, and delivery extracts including delivery_2211.
- **Reasoning** (pass): The stated numbers and calculations properly follow the available records and rankings.
- **Decision** (pass): The plan respects the client objective, budget caps, and secondary metric limit.
- Steps: 2 rounds; tools: describe_media x2, submit_plan x1; rule check: passed; departs from ranking: no; constraints: other, other, other; fallback: no

### case_372: PASS

- **Evidence** (pass): The recommendation correctly cited delivery_1673 and its metrics from the provided records.
- **Reasoning** (pass): The numbers correctly follow the delivery data, selecting the most efficient qualified option with an eligible return rate below the threshold.
- **Decision** (pass): The budget was fully and correctly allocated to the only eligible scope respecting caps and the secondary metric limit.
- Steps: 2 rounds; tools: describe_media x1, submit_plan x1; rule check: passed; departs from ranking: no; constraints: other, audit_floor, other; fallback: no

### case_374: PASS

- **Evidence** (pass): The recommendation correctly cites the delivery records and ad limits available at the cutoff for Mumbai and Delhi NCR.
- **Reasoning** (pass): The stated numbers correctly follow from the records and accurately calculate test costs versus available unallocated budget.
- **Decision** (pass): The plan respects all budget caps, eligibility rules, and secondary metric limits while addressing the requested A/B test.
- Steps: 5 rounds; tools: describe_media x6, submit_plan x2, calculate x1; rule check: passed; departs from ranking: no; constraints: other, audit_floor, other, other, other; fallback: no

### case_375: PASS

- **Evidence** (pass): The recommendation properly used available delivery records and ad limits as of the cutoff date.
- **Reasoning** (pass): The calculations accurately reflect the shared cap constraint and correctly compute the remaining unallocated budget.
- **Decision** (pass): The plan appropriately adjusts allocations to respect the shared cap and addresses the required questions on testing and next week's budget.
- Steps: 4 rounds; tools: describe_media x2, submit_plan x3; rule check: passed; departs from ranking: yes; constraints: shared_cap, other, other; fallback: no

### case_376: PASS

- **Evidence** (pass): The evaluation accurately cites scope_1263, delivery records, outcome reports, and A/B test ab-test_376 from available evidence.
- **Reasoning** (pass): Calculations and claims follow the provided records, correctly identifying ad_205 as superior in cost per outcome with valid secondary metric compliance.
- **Decision** (pass): The allocation respects the budget cap, objective, secondary limit, and constraints specified in the question.
- Steps: 4 rounds; tools: describe_media x2, get_video_segments x2, get_ab_test x1, check_plan x1, submit_plan x1; rule check: passed; departs from ranking: no; constraints: other, other, other, approved_creative, audit_floor; fallback: no

### case_377: PASS

- **Evidence** (pass): The recommendation correctly cited delivery_2218 and used the appropriate records and scope available at the cutoff.
- **Reasoning** (pass): The stated numbers, costs, and claims accurately reflect the underlying delivery records and correctly evaluate the constraints.
- **Decision** (pass): The plan fully aligns with the client's objective, budget limits, eligibility criteria, and secondary metric threshold.
- Steps: 4 rounds; tools: describe_media x2, check_plan x1, submit_plan x1; rule check: passed; departs from ranking: no; constraints: other, other, other, other; fallback: no

### case_378: PASS

- **Evidence** (pass): The recommendation correctly uses the scope, records, and A/P test findings available at the cutoff.
- **Reasoning** (pass): The calculations and claims properly follow from the underlying records and test results.
- **Decision** (pass): The proposed allocation adheres to the client budget, constraints, and secondary metric threshold.
- Steps: 4 rounds; tools: describe_media x2, get_ab_test x1, check_plan x1, submit_plan x1; rule check: passed; departs from ranking: no; constraints: other; fallback: no

### case_379: PASS

- **Evidence** (pass): The plan correctly cites scope_1268, the correct ad variants (ad_207 and ad_206), delivery records, and outcome reports.
- **Reasoning** (pass): The stated numbers for spend, cost per outcome, and failure rates precisely follow the provided delivery and test comparison records.
- **Decision** (pass): The budget allocation correctly maximizes the eligible scope within limits using the top-performing variant while proposing a valid follow-up test.
- Steps: 3 rounds; tools: describe_media x2, get_video_segments x2, get_ab_test x1, check_plan x1, submit_plan x1; rule check: passed; departs from ranking: no; constraints: other, approved_creative, audit_floor; fallback: no

### case_380: PASS

- **Evidence** (pass): The recommendation properly referenced outcome-report_2306 and secondary-report_2513 for ad_21.
- **Reasoning** (pass): The numbers and calculations correctly identify ad_21 as meeting the >=85% secondary metric limit while filtering out ad_23.
- **Decision** (pass): The budget was correctly allocated to the lowest-cost eligible cut respecting the retailer contract and secondary metric.
- Steps: 1 rounds; tools: submit_plan x1; rule check: passed; departs from ranking: no; constraints: audit_floor; fallback: no

### case_382: PASS

- **Evidence** (pass): The recommendation correctly cited scope_525 and ad_107 records available at the cutoff.
- **Reasoning** (pass): The numbers and claims accurately follow from the records, and ad_107 achieves the required 95 percent secondary threshold.
- **Decision** (pass): The plan fully respects the client objective, budget caps, and routing conditions.
- Steps: 1 rounds; tools: submit_plan x1; rule check: passed; departs from ranking: no; constraints: other, audit_floor, other; fallback: no

### case_383: PASS

- **Evidence** (pass): The recommendation properly references the available delivery records, scopes, and budget caps as of the cutoff date.
- **Reasoning** (pass): The stated allocation numbers correctly follow the ranking and limits, and the comparison outlines arms, held fixed variables, and a decision rule.
- **Decision** (pass): The plan respects the client's objective, budget limits, shared caps, and secondary metric thresholds while properly addressing the creative test question.
- Steps: 4 rounds; tools: describe_media x4, check_plan x1, submit_plan x1; rule check: passed; departs from ranking: no; constraints: shared_cap, other, other; fallback: no

### case_384: PASS

- **Evidence** (pass): The review correctly cites the scope, records, and cutoff dates available in the delivery extracts.
- **Reasoning** (pass): The stated numbers and cost-per-outcome calculations accurately reflect the provided delivery records.
- **Decision** (pass): The allocation respects the budget limit, scope eligibility, and successfully minimizes cost per outcome while meeting the secondary metric ceiling.
- Steps: 3 rounds; tools: describe_media x2, submit_plan x1; rule check: passed; departs from ranking: no; constraints: other, audit_floor, min_outcomes; fallback: no

### case_385: PASS

- **Evidence** (pass): The plan accurately cites the correct scopes, ads, limits, and records available as of the cutoff.
- **Reasoning** (pass): The numbers and allocations follow logically from the provided delivery metrics and ad limits.
- **Decision** (pass): The decision correctly respects the budget caps, secondary metric limit, and leaves unallocated funds appropriately.
- Steps: 3 rounds; tools: describe_media x1, submit_plan x2; rule check: passed; departs from ranking: no; constraints: other, other; fallback: no

### case_386: PASS

- **Evidence** (pass): The recommendation correctly cited scopes, ad limits, and outcome reports available at the cutoff date.
- **Reasoning** (pass): The stated numbers and calculations follow directly from the records, and the plan correctly outlines how to test the variant.
- **Decision** (pass): The budget allocation strictly adheres to the $140 shared cap, respects individual ad limits, fulfills the primary objective, and satisfies the secondary metric limit.
- Steps: 3 rounds; tools: describe_media x2, check_plan x1, submit_plan x1; rule check: passed; departs from ranking: no; constraints: shared_cap, other; fallback: no

### case_387: PASS

- **Evidence** (pass): The recommendation correctly used the scope and delivery records available at the cutoff and cited the appropriate reports.
- **Reasoning** (pass): The stated numbers, costs per outcome, and secondary metric compliance follow accurately from the provided records.
- **Decision** (pass): The allocation fully respects the client objective, eligibility constraints, budget cap, and secondary metric limit.
- Steps: 2 rounds; tools: describe_media x1, submit_plan x1; rule check: passed; departs from ranking: no; constraints: other; fallback: no

### case_388: PASS

- **Evidence** (pass): The recommendation correctly uses scope_1273 and cites delivery records, outcome reports, and handoffs available at the cutoff.
- **Reasoning** (pass): Stated metrics, costs, and A/B test findings accurately reflect the underlying evidence for ad_216 and ad_217.
- **Decision** (pass): The allocation fully honors the budget, caps, secondary metric limit, and placement trafficking handoff constraints.
- Steps: 4 rounds; tools: describe_media x2, get_ab_test x1, check_plan x1, submit_plan x1; rule check: passed; departs from ranking: no; constraints: other; fallback: no

### case_389: PASS

- **Evidence** (pass): The plan correctly used the Northeast Ramp scope and records available at the cutoff, citing the correct delivery and secondary report sources.
- **Reasoning** (pass): The stated numbers correctly follow from the records, showing ad_54 meets the secondary limit of 75% while ad_55 fails with 72%.
- **Decision** (pass): The plan correctly allocates the budget to ad_54 within the cap while satisfying the client objective and secondary metric limit.
- Steps: 1 rounds; tools: submit_plan x1; rule check: passed; departs from ranking: no; constraints: audit_floor, min_outcomes, other; fallback: no

### case_390: PASS

- **Evidence** (pass): The recommendation accurately uses records from scope_529, cites ad_118 with its confirmed outcomes and return rate, and respects the max spend limit.
- **Reasoning** (pass): The stated numbers correctly follow from the outcome reports and secondary reports, and unallocated budget is correctly justified by the ad spend cap.
- **Decision** (pass): The plan respects the minimum 9 confirmed outcomes requirement for funding, meets the secondary return rate limit, and adheres to the budget constraints.
- Steps: 2 rounds; tools: describe_media x1, submit_plan x1; rule check: passed; departs from ranking: no; constraints: other; fallback: no

### case_391: PASS

- **Evidence** (pass): The recommendation correctly cited the records, scope_1275, outcome report, substitution rate report, and trafficking handoff.
- **Reasoning** (pass): The stated numbers correctly reflect the historical deliveries and the proposed A/B test appropriately specifies cost, timing, and variant change.
- **Decision** (pass): The allocation fully follows the client objective within budget constraints, staying well below the substitution rate limit.
- Steps: 8 rounds; tools: describe_media x2, get_video_segments x2, get_ab_test x1, calculate x2, submit_plan x1; rule check: passed; departs from ranking: no; constraints: other, audit_floor; fallback: no

### case_392: PASS

- **Evidence** (pass): The evaluation properly uses delivery and spend records for scope_1421 and scope_1422, citing appropriate source records available at the cutoff date.
- **Reasoning** (pass): The stated numbers correctly reflect the metrics for ad_24 and ad_25, and the calculations correctly factor in the shared cap restriction.
- **Decision** (pass): The plan respects the client's budget, the active shared cap limit, secondary metric limits, and target outcomes.
- Steps: 3 rounds; tools: describe_media x2, submit_plan x2; rule check: passed; departs from ranking: yes; constraints: shared_cap; fallback: no

### case_393: PASS

- **Evidence** (pass): The recommendation accurately cites the source records and scope data available at the cutoff.
- **Reasoning** (pass): The stated numbers and outcomes directly follow from the provided reports and test findings.
- **Decision** (pass): The budget allocation aligns with the objective, eligibility rules, and budget caps without violating the secondary metric.
- Steps: 3 rounds; tools: get_ab_test x1, describe_media x2, check_plan x1, submit_plan x1; rule check: passed; departs from ranking: no; constraints: audit_floor, min_outcomes; fallback: no

### case_394: PASS

- **Evidence** (pass): The recommendation correctly uses the Seattle Instagram Feed scope (scope_896), cites outcome report 5221 and secondary report 1759, and references the signed ad limit 778.
- **Reasoning** (pass): The stated metrics correctly reflect ad_193 achieving a lower cost per outcome ($15.62 vs $21.19) and satisfying the secondary uninstall rate limit of 6.54% <= 10.0%, with a valid follow-up A/B test proposed.
- **Decision** (pass): The allocation of USD 130.0 fully respects the budget cap, objective, and constraints while selecting the optimal eligible ad variant.
- Steps: 3 rounds; tools: describe_media x2, get_ab_test x1, get_video_segments x2, check_plan x1, submit_plan x1; rule check: passed; departs from ranking: no; constraints: shared_cap, approved_creative, audit_floor, min_outcomes; fallback: no

### case_395: PASS

- **Evidence** (pass): The recommendation correctly used the scope and records available at the cutoff and cited them appropriately.
- **Reasoning** (pass): The stated numbers, ranking, and comparisons follow logically from the underlying records.
- **Decision** (pass): The allocation follows the client objective, budget caps, and secondary metric limit by selecting the only eligible creative meeting all constraints.
- Steps: 1 rounds; tools: submit_plan x1; rule check: passed; departs from ranking: no; constraints: other, audit_floor; fallback: no

### case_396: PASS

- **Evidence** (pass): The recommendation correctly cited the available delivery records, scopes, and ad limits present in the evidence.
- **Reasoning** (pass): The stated numbers and calculations follow the performance records and adhere to the ranking and budget constraints.
- **Decision** (pass): The allocation honors the client objective, scope caps, and secondary metric limits while fully utilizing available room.
- Steps: 3 rounds; tools: describe_media x2, check_plan x1, submit_plan x1; rule check: passed; departs from ranking: no; constraints: other, audit_floor, approved_creative, approved_creative; fallback: no

### case_397: PASS

- **Evidence** (pass): The evaluation accurately references scope_1277, delivery records, ad_208, and the completed A/B test ab-test_397 available at the cutoff.
- **Reasoning** (pass): The stated numbers for cost per outcome and substitution rates correctly reflect the provided records, and the proposed A/B test logically follows the performance results.
- **Decision** (pass): The selected allocation strictly adheres to the budget limit of 160.0 USD, fulfills the client objective of minimizing cost per outcome, and meets the secondary substitution rate limit.
- Steps: 3 rounds; tools: describe_media x2, get_ab_test x1, get_video_segments x2, check_plan x1, submit_plan x1; rule check: passed; departs from ranking: no; constraints: other, approved_creative, audit_floor, min_outcomes; fallback: no

### case_398: PASS

- **Evidence** (pass): The recommendation correctly cited scope_900 and ad_135 using available records from the evidence.
- **Reasoning** (pass): The stated numbers correctly follow the ranking and costs in the evidence.
- **Decision** (pass): The plan fully respects the budget cap, objective, and secondary metric constraints.
- Steps: 3 rounds; tools: describe_media x2, check_plan x1, submit_plan x1; rule check: passed; departs from ranking: no; constraints: other; fallback: no

### case_399: PASS

- **Evidence** (pass): The report correctly uses the New York scope records and cites the secondary reports and outcome reports available at the cutoff.
- **Reasoning** (pass): The numbers and claims match the provided A/B test data, correctly noting that Arm B's secondary return rate is pending until 2026-06-24.
- **Decision** (pass): The recommendation properly adheres to the objective, budget limits, and respects the pending secondary metric restriction past the decision deadline.
- Steps: 6 rounds; tools: get_ab_test x1, describe_media x2, check_plan x2, submit_plan x1; rule check: passed; departs from ranking: no; constraints: other; fallback: no

### case_400: PASS

- **Evidence** (pass): The recommendation correctly uses the scope, records, and citations available at the cutoff.
- **Reasoning** (pass): The stated numbers and claims follow directly from the provided records and adhere to the cost and ranking rules.
- **Decision** (pass): The plan strictly follows the client's objective, respects the budget limit, satisfies the secondary metric constraint, and utilizes available capacity correctly.
- Steps: 3 rounds; tools: describe_media x2, submit_plan x1; rule check: passed; departs from ranking: no; constraints: other, audit_floor; fallback: no

### case_401: PASS

- **Evidence** (pass): The response correctly uses the scope, records, and caps available at the cutoff, citing the exact reports and ad limits.
- **Reasoning** (pass): The stated numbers correctly follow the records and propose a valid test addressing the creative question with proper scope and cost coverage.
- **Decision** (pass): The plan strictly adheres to the client objective, eligibility rules, shared caps, and secondary metric limit without violations.
- Steps: 4 rounds; tools: describe_media x2, check_plan x1, submit_plan x1; rule check: passed; departs from ranking: no; constraints: shared_cap, other; fallback: no

### case_402: PASS

- **Evidence** (pass): The recommendation correctly used the provided scopes, records, and delivery data available at the cutoff.
- **Reasoning** (pass): The stated numbers, allocations, and reasoning accurately follow from the records and properly handle the creative test rules.
- **Decision** (pass): The budget split respects the client's objective, budget caps, secondary metric limit, and eligibility rules correctly.
- Steps: 4 rounds; tools: describe_media x2, calculate x1, check_plan x1, submit_plan x1; rule check: passed; departs from ranking: no; constraints: shared_cap, shared_cap, audit_floor, min_outcomes, approved_creative, approved_creative, other; fallback: no

### case_404: PASS

- **Evidence** (pass): The plan accurately cites the scope, limits, and records provided in the evidence.
- **Reasoning** (pass): The calculations and allocation figures correctly follow the recommendation and account for the awaiting creative test.
- **Decision** (pass): The allocation respects the budget, limits, secondary metric constraints, and client objectives.
- Steps: 3 rounds; tools: describe_media x2, check_plan x1, submit_plan x1; rule check: passed; departs from ranking: no; constraints: other, other; fallback: no

### case_406: PASS

- **Evidence** (pass): The recommendation correctly cited scope_534, ad_114 limits, and the pending status of ad_113 from the available records.
- **Reasoning** (pass): The math and logical conclusions follow directly from the provided delivery metrics and account notes.
- **Decision** (pass): The allocation honors the budget caps, secondary metric constraints, and the conditional instruction regarding ad_113.
- Steps: 3 rounds; tools: describe_media x2, check_plan x1, submit_plan x1; rule check: passed; departs from ranking: no; constraints: other; fallback: no

### case_407: PASS

- **Evidence** (pass): The plan correctly references the required records, scope 1279, and dates available at the cutoff.
- **Reasoning** (pass): The numbers and claims follow correctly from the records, and the plan properly accounts for the placement constraint.
- **Decision** (pass): The budget allocation complies with eligibility, caps, and objectives while respecting the creative requirement.
- Steps: 4 rounds; tools: describe_media x2, check_plan x1, submit_plan x2; rule check: passed; departs from ranking: yes; constraints: other, other; fallback: no

### case_408: PASS

- **Evidence** (pass): The recommendation correctly cited records from scope_536 and the appropriate delivery reports.
- **Reasoning** (pass): The numbers and cost per outcome match the evidence records for ad_114.
- **Decision** (pass): Ad ad_114 meets the secondary limit of 8% <= 10% and optimizes for cost per outcome within the budget.
- Steps: 1 rounds; tools: submit_plan x1; rule check: passed; departs from ranking: no; constraints: audit_floor; fallback: no

### case_409: PASS

- **Evidence** (pass): The evaluation properly used the available delivery and test records for scope_1281, correctly citing ad_213 and the comparison results.
- **Reasoning** (pass): All stated numbers, costs, and rejection rates follow accurately from the provided records and adhere to the guidelines.
- **Decision** (pass): The budget allocation follows the objective, stays within the specified cap, respects the secondary metric limit, and answers all prompt requirements.
- Steps: 3 rounds; tools: describe_media x2, get_ab_test x1, check_plan x1, submit_plan x1; rule check: passed; departs from ranking: no; constraints: other, approved_creative, audit_floor, min_outcomes; fallback: no

### case_411: PASS

- **Evidence** (pass): The recommendation correctly uses scope_202 records, delivery data, and ab-test_411 available at the cutoff.
- **Reasoning** (pass): The stated numbers, outcomes, and performance improvement from ad_85 to ad_171 are fully supported by the test records.
- **Decision** (pass): The allocation fully respects the client objective, budget cap of USD 120.0, and secondary metric limit.
- Steps: 4 rounds; tools: describe_media x1, get_ab_test x1, check_plan x1, submit_plan x1; rule check: passed; departs from ranking: no; constraints: other; fallback: no

### case_412: PASS

- **Evidence** (pass): The recommendation correctly cited the records and scope available at the cutoff.
- **Reasoning** (pass): The stated numbers and pooled delivery calculations follow accurately from the provided data.
- **Decision** (pass): The plan respects the budget, client objectives, and secondary metric constraints.
- Steps: 5 rounds; tools: describe_media x2, get_ab_test x1, check_plan x1, submit_plan x1; rule check: passed; departs from ranking: no; constraints: other, other; fallback: no

### case_413: PASS

- **Evidence** (pass): The review correctly identified delivery_2244 as having unavailable outcome reports and cited delivery_2241 and scope_1284 properly.
- **Reasoning** (pass): The cost per outcome and secondary substitution rate calculations correctly follow the records in delivery_2241.
- **Decision** (pass): The allocation respects the eligible scope, maximum budget cap, and meets the secondary metric limit.
- Steps: 2 rounds; tools: describe_media x2, submit_plan x1; rule check: passed; departs from ranking: no; constraints: other, audit_floor, min_outcomes, approved_creative; fallback: no

### case_414: PASS

- **Evidence** (pass): The recommendation properly utilizes the scope, records, and caps available at the cutoff date and correctly cites them.
- **Reasoning** (pass): The numbers and claims follow logically from the records, and the test budget calculation correctly assesses the remaining balance against the cost requirements.
- **Decision** (pass): The plan fully complies with the client's objective, budget limits, caps, and test conditions.
- Steps: 8 rounds; tools: describe_media x2, calculate x8, check_plan x1, submit_plan x2; rule check: passed; departs from ranking: no; constraints: shared_cap, min_outcomes, audit_floor, approved_creative, approved_creative, other, other, other, other; fallback: no

### case_415: PASS

- **Evidence** (pass): The recommendation correctly used scope_185 and cited the relevant A/B test and performance reports.
- **Reasoning** (pass): The stated numbers correctly reflect the lower cost per outcome and secondary rate for ad_166.
- **Decision** (pass): The plan respects the budget limit and correctly allocates the funds to the winning variant.
- Steps: 4 rounds; tools: get_ab_test x1, describe_media x1, check_plan x1, submit_plan x1; rule check: passed; departs from ranking: no; constraints: other; fallback: no

### case_416: FAIL

- **Evidence** (pass): The recommendation correctly cited scope records, ad limits, and the shared cap constraints from the available evidence.
- **Reasoning** (pass): The allocation numbers correctly reflect the shared cap restriction while adhering to the individual ad limits and performance ranking.
- **Decision** (pass): The plan follows the objective, respects the budget constraints and shared caps, and proposes a valid test addressing the prompt's question.
- Code error: approved_creative ad_107: also funds ad_108
- Steps: 6 rounds; tools: describe_media x1, check_plan x3, submit_plan x2; rule check: passed; departs from ranking: yes; constraints: shared_cap, approved_creative, other; fallback: no

### case_417: PASS

- **Evidence** (pass): The recommendation correctly cited delivery records and outcome reports available at the cutoff.
- **Reasoning** (pass): The stated numbers correctly follow from the records, identifying the lowest cost per outcome that meets the secondary metric limit.
- **Decision** (pass): The plan fully respects the objective, budget, eligibility rules, and secondary metric cap.
- Steps: 2 rounds; tools: describe_media x1, submit_plan x1; rule check: passed; departs from ranking: no; constraints: none listed; fallback: no

### case_418: PASS

- **Evidence** (pass): The recommendation correctly uses scope_542 and delivery_1139 records available at the cutoff.
- **Reasoning** (pass): The stated numbers correctly reflect the cost per outcome and secondary metric from the records, and the minimum outcome requirement is met.
- **Decision** (pass): The plan adheres to the client's objective and budget while respecting all caps and limits.
- Steps: 5 rounds; tools: describe_media x3, check_plan x1, submit_plan x1; rule check: passed; departs from ranking: no; constraints: other, other, min_outcomes, other; fallback: no

### case_419: PASS

- **Evidence** (pass): The plan correctly scopes the analysis to the available markets and references the required delivery and limit records.
- **Reasoning** (pass): The cost per outcome and secondary metric figures match the source records and correctly follow the ranking.
- **Decision** (pass): The allocations follow the budget constraints, market limits, and secondary rate limit successfully.
- Steps: 5 rounds; tools: describe_media x2, check_plan x2, submit_plan x1; rule check: passed; departs from ranking: no; constraints: audit_floor, other, other; fallback: no

### case_421: PASS

- **Evidence** (pass): The plan correctly references scope_546 and uses the delivery records and ad limits available at the cutoff date.
- **Reasoning** (pass): The numbers, outcomes, and secondary metrics correctly match the records and follow logically from the data.
- **Decision** (pass): The budget is allocated correctly, respecting the ad_25 spending limit while funding eligible options meeting all constraints.
- Steps: 4 rounds; tools: describe_media x2, check_plan x1, submit_plan x2; rule check: passed; departs from ranking: yes; constraints: other, audit_floor, other; fallback: no

### case_422: PASS

- **Evidence** (pass): The recommendation correctly used scope_547 and the delivery reports available at the cutoff, citing them properly.
- **Reasoning** (pass): The stated numbers, costs, and outcomes follow directly from the records, and the minimum outcome threshold is met.
- **Decision** (pass): The plan follows the client's objective and constraints, allocating the correct budget within the eligibility and secondary metric limits.
- Steps: 3 rounds; tools: describe_media x1, check_plan x1, submit_plan x1; rule check: passed; departs from ranking: no; constraints: min_outcomes; fallback: no

### case_423: PASS

- **Evidence** (pass): The plan correctly cited delivery records, secondary metrics, and ad limits from the provided evidence.
- **Reasoning** (pass): The stated numbers, costs, and unallocated budget follow directly from the recommendation and available capacity.
- **Decision** (pass): The allocation respects the budget constraints, ad limits, secondary metric limits, and client objectives.
- Steps: 3 rounds; tools: describe_media x1, check_plan x1, submit_plan x1; rule check: passed; departs from ranking: no; constraints: other, other; fallback: no

### case_424: PASS

- **Evidence** (pass): The recommendation correctly cites the records, available data, and scope from the provided evidence.
- **Reasoning** (pass): The stated numbers, costs, and outcomes correctly follow from the provided records and A/B test findings.
- **Decision** (pass): The allocation respects the budget limit, client objectives, secondary metric constraint, and eligibility rules.
- Steps: 3 rounds; tools: describe_media x2, get_ab_test x1, check_plan x1, submit_plan x1; rule check: passed; departs from ranking: no; constraints: min_outcomes; fallback: no

### case_425: PASS

- **Evidence** (pass): The review correctly used delivery_2248 as the reference extract and cited the relevant records for outcomes and secondary metrics.
- **Reasoning** (pass): The stated numbers correctly reflect the source data, and the conclusion that delivery_2248 provides no usable benchmark due to unavailable metrics is sound.
- **Decision** (pass): The allocation fully follows the client's objective, respects eligibility constraints, stays within the budget cap, and maintains the secondary metric limit.
- Steps: 2 rounds; tools: describe_media x1, submit_plan x1; rule check: passed; departs from ranking: no; constraints: other, audit_floor; fallback: no

### case_426: PASS

- **Evidence** (pass): The plan correctly scopes the London and West Midlands placements and references the relevant ad limits, delivery reports, and timeline records available at the cutoff.
- **Reasoning** (pass): All numbers correctly reflect historical performance and the test cost calculations accurately determine that the test deadline cannot be met before the Secret Santa review.
- **Decision** (pass): The plan respects the budget caps, objectives, secondary metrics, and accurately concludes that a test cannot be completed in time for the December 13 review.
- Steps: 5 rounds; tools: describe_media x2, check_plan x1, submit_plan x2, calculate x1; rule check: passed; departs from ranking: no; constraints: shared_cap, approved_creative, approved_creative, other, other; fallback: no

### case_427: PASS

- **Evidence** (pass): The recommendation properly utilizes the scope, records, and reports available at the cutoff date, citing the correct outcome and secondary reports.
- **Reasoning** (pass): The stated numbers, claims, and comparisons accurately follow from the A/B test and underlying data without contradiction.
- **Decision** (pass): The budget allocation correctly targets the optimal ad within the given limits, respecting the secondary metric limit and client constraints.
- Steps: 5 rounds; tools: describe_media x2, get_ab_test x1, calculate x1, submit_plan x1; rule check: passed; departs from ranking: no; constraints: other; fallback: no

### case_429: PASS

- **Evidence** (pass): The recommendation properly used the records and scope available at the cutoff, accurately citing the secondary reports and live-mode routing rates.
- **Reasoning** (pass): The stated numbers correctly reflect that both ads failed the 94.0% first-attempt floor, leading logically to zero budget allocation.
- **Decision** (pass): The plan strictly followed the client's objective and constraints by withholding spend since neither ad cleared the routing requirement.
- Steps: 4 rounds; tools: describe_media x2, submit_plan x2, check_plan x1; rule check: passed; departs from ranking: no; constraints: audit_floor, audit_floor, min_outcomes; fallback: no

### case_430: PASS

- **Evidence** (pass): The recommendation correctly references all scopes, ad variants, delivery records, and reports available as of the cutoff date.
- **Reasoning** (pass): The stated numbers, costs per outcome, and secondary metric cancellation rates accurately follow from the underlying evidence.
- **Decision** (pass): The allocation plan fully respects the client objective, budget limits, market caps, and secondary metric constraints.
- Steps: 5 rounds; tools: describe_media x2, check_plan x2, submit_plan x2; rule check: passed; departs from ranking: no; constraints: other, min_outcomes; fallback: no

### case_431: PASS

- **Evidence** (pass): The recommendation properly used scope_550 records available at the cutoff and cited the correct reports and media.
- **Reasoning** (pass): The stated numbers, costs, and secondary rates follow directly from the evidence records.
- **Decision** (pass): The decision adheres to the client objective, budget caps, and properly screens out ads failing the 84% floor.
- Steps: 3 rounds; tools: describe_media x1, check_plan x1, submit_plan x1; rule check: passed; departs from ranking: no; constraints: audit_floor, min_outcomes, approved_creative, other; fallback: no

### case_432: PASS

- **Evidence** (pass): The recommendation properly cited the relevant scopes, ad limits, and outcome reports available at the cutoff.
- **Reasoning** (pass): The stated numbers correctly reflect the delivery records and correctly evaluate the condition for ad_21.
- **Decision** (pass): The allocation follows the budget limits, respects the campaign objective, and correctly addresses the account note regarding the creative test.
- Steps: 4 rounds; tools: describe_media x2, check_plan x1, submit_plan x1; rule check: passed; departs from ranking: no; constraints: shared_cap, other; fallback: no

### case_433: PASS

- **Evidence** (pass): The recommendation correctly cited scope_253 and ad_24 along with the relevant report sources available at the cutoff.
- **Reasoning** (pass): The stated numbers correctly follow from the records and the proposed A/B test slot calculation meets the cost and timing requirements.
- **Decision** (pass): The allocation respects the budget, eligibility, caps, and secondary metric limit while fulfilling the objective and instructions.
- Steps: 5 rounds; tools: describe_media x1, submit_plan x2, calculate x2; rule check: passed; departs from ranking: no; constraints: other, other, other, other; fallback: no

### case_434: PASS

- **Evidence** (pass): The recommendation correctly identified and cited the eligible scope and corresponding outcome and secondary reports available at the cutoff.
- **Reasoning** (pass): The stated numbers accurately reflect the records, correctly identifying scope 918 as having the lowest cost per outcome among eligible scopes.
- **Decision** (pass): The allocation fully adheres to the client objective, budget caps, eligibility constraints, and secondary metric limits.
- Steps: 3 rounds; tools: describe_media x1, check_plan x1, submit_plan x1; rule check: passed; departs from ranking: no; constraints: other, other, other; fallback: no

### case_435: PASS

- **Evidence** (pass): The review correctly utilizes the available records, scope, and cutoff dates provided in the evidence.
- **Reasoning** (pass): The stated metrics, cost per outcome, and test parameters logically follow from the experimental reports and records.
- **Decision** (pass): The allocation properly follows the budget cap and objective while adhering to constraints and secondary metric limits.
- Steps: 2 rounds; tools: describe_media x2, get_ab_test x1, get_video_segments x2, submit_plan x1; rule check: passed; departs from ranking: no; constraints: other, other, min_outcomes, approved_creative; fallback: no

### case_436: PASS

- **Evidence** (pass): The plan correctly uses the scopes, ad limits, and delivery reports available as of the cutoff.
- **Reasoning** (pass): The allocation amounts and rankings directly follow the provided recommendation and source limits.
- **Decision** (pass): The decision respects the budget, caps, secondary metric limits, and the zero ad limit for scope_919.
- Steps: 3 rounds; tools: describe_media x1, submit_plan x2; rule check: passed; departs from ranking: no; constraints: other, min_outcomes; fallback: no

### case_437: PASS

- **Evidence** (pass): The review correctly utilizes the scope records, outcome reports, and A/B test data available at the cutoff.
- **Reasoning** (pass): The stated numbers and findings follow accurately from the provided records and correctly note the pending secondary metric.
- **Decision** (pass): The allocation properly follows the ranking and respects the client's objective and constraints.
- Steps: 6 rounds; tools: get_ab_test x1, describe_media x2, check_plan x2, submit_plan x1; rule check: passed; departs from ranking: no; constraints: other, audit_floor, min_outcomes; fallback: no

### case_438: PASS

- **Evidence** (pass): The recommendation correctly references scope_179, ad_163, and the appropriate A/B test and performance reports available at the cutoff.
- **Reasoning** (pass): The stated numbers and claims accurately reflect the A/B test results and costs found in the underlying records.
- **Decision** (pass): The allocation respects the client's objective, budget cap of USD 135.0 for scope_179, eligibility, and the secondary metric limit.
- Steps: 3 rounds; tools: get_ab_test x1, check_plan x1, submit_plan x1; rule check: passed; departs from ranking: no; constraints: other, audit_floor; fallback: no

### case_440: FAIL

- **Evidence** (pass): The plan correctly uses scope and records available at the cutoff and cites the appropriate sources.
- **Reasoning** (pass): The stated numbers and projections follow from the historical delivery data according to the formula.
- **Decision** (fail): The plan fails to follow the recommendation to maximize outcomes, choosing ad_28 instead of the higher-projected ad_29 which fits within the budget.
- Code error: Chosen booking is not the best projection: funds ad_28 in scope_556, best is ad_29 in scope_556
- Steps: 6 rounds; tools: describe_media x2, calculate x2, check_plan x2, submit_plan x2; rule check: passed; departs from ranking: yes; constraints: other, other, audit_floor; fallback: no

### case_441: PASS

- **Evidence** (pass): The recommendation correctly cited scopes, records, and delivery details available at the cutoff.
- **Reasoning** (pass): The numbers and performance claims accurately follow the provided delivery and outcome records.
- **Decision** (pass): The allocations follow the client objective, budget caps, and secondary metric limits while properly utilizing available room.
- Steps: 2 rounds; tools: describe_media x2, submit_plan x1; rule check: passed; departs from ranking: no; constraints: other, audit_floor; fallback: no

### case_442: PASS WITH NOTES

- **Evidence** (pass): The recommendation correctly cited the available scope records, ad limits, and historical reports referenced in the question.
- **Reasoning** (pass): The calculated totals, budgets, anduninstall rate checks for the chosen two-market bundle follow correctly from the stated numbers.
- **Decision** (pass): The selected two-market bundle maximizes expected orders under the budget and respects all secondary limits and market uninstall caps.
- Code note: The booking options are defined in the question text: code cannot verify the choice.
- Steps: 5 rounds; tools: describe_media x2, calculate x5, check_plan x2, submit_plan x1; rule check: passed; departs from ranking: no; constraints: other, other, other, other, other, other; fallback: no

### case_443: PASS

- **Evidence** (pass): The review correctly identified and cited scope_923, ad_63, and the corresponding delivery and limit reports.
- **Reasoning** (pass): The cost per outcome and secondary metric values correctly follow from the referenced delivery records.
- **Decision** (pass): The allocation fully respects the budget, caps, eligibility requirements, and secondary metric limits.
- Steps: 3 rounds; tools: describe_media x2, check_plan x1, submit_plan x1; rule check: passed; departs from ranking: no; constraints: other, other, audit_floor; fallback: no

### case_444: FAIL

- **Evidence** (pass): The recommendation correctly cited the records and scope from the available data.
- **Reasoning** (pass): The numbers and claims logically follow from the underlying performance and delivery reports.
- **Decision** (pass): The plan follows the objective, respects budgets and secondary limits, and correctly allocates funds according to the available room.
- Code error: approved_creative ad_85: also funds ad_86
- Steps: 4 rounds; tools: describe_media x2, check_plan x1, submit_plan x1; rule check: passed; departs from ranking: no; constraints: other, approved_creative; fallback: no

### case_446: PASS

- **Evidence** (pass): The recommendation correctly used scope records, ad limits, and delivery reports available as of the cutoff date.
- **Reasoning** (pass): The calculations for rollout allocations, remaining balance, and test arms adhere strictly to the budget and minimum spend requirements.
- **Decision** (pass): The plan follows the client's objective, respects caps and secondary metric limits, and sets up the test correctly.
- Steps: 6 rounds; tools: describe_media x8, calculate x2, check_plan x1, submit_plan x1; rule check: passed; departs from ranking: no; constraints: other, min_outcomes; fallback: no

### case_447: PASS

- **Evidence** (pass): The plan correctly cites scope_930 and delivery_1736 from the available records.
- **Reasoning** (pass): The numbers correctly follow from the delivery records and ranking.
- **Decision** (pass): The allocation fully respects the scope eligibility, budget caps, and secondary metric limits.
- Steps: 2 rounds; tools: describe_media x1, submit_plan x1; rule check: passed; departs from ranking: no; constraints: other, other; fallback: no

### case_448: PASS

- **Evidence** (pass): The review correctly cites delivery_2255 as having unavailable outcome data and uses delivery_2252 for ad_97 in scope_1292.
- **Reasoning** (pass): The stated metrics, costs, and secondary rates follow directly from the records.
- **Decision** (pass): The budget allocation respects eligibility, caps, and secondary metric limits while addressing the objective.
- Steps: 3 rounds; tools: describe_media x2, submit_plan x1; rule check: passed; departs from ranking: no; constraints: other, other; fallback: no

### case_449: PASS

- **Evidence** (pass): The recommendation correctly cited the completed test records, delivery outcomes, and secondary return rate reports available at the cutoff.
- **Reasoning** (pass): The stated numbers and pooled cost-per-outcome calculations follow directly from the provided delivery and test records.
- **Decision** (pass): The plan correctly allocates the budget to the winning ad variant while respecting all eligibility, budget caps, and secondary metric limits.
- Steps: 4 rounds; tools: get_ab_test x1, describe_media x2, calculate x2, check_plan x1, submit_plan x1; rule check: passed; departs from ranking: no; constraints: other, other, other, approved_creative; fallback: no

### case_450: PASS

- **Evidence** (pass): The recommendation correctly used delivery 1742 and associated outcome/secondary reports available in scope_933.
- **Reasoning** (pass): The stated cost per retained order of USD 4.99 and substitution rate of 8.33% correctly match delivery 1742.
- **Decision** (pass): The allocation follows the client objective, respects the budget cap of USD 160.0 for scope_933, and satisfies the secondary metric limit.
- Steps: 2 rounds; tools: describe_media x1, submit_plan x1; rule check: passed; departs from ranking: no; constraints: audit_floor, min_outcomes, approved_creative, other; fallback: no

### case_451: PASS

- **Evidence** (pass): The plan correctly cites scope_1294 and the delivery records for ad_50.
- **Reasoning** (pass): The numbers, metrics, and adherence to the secondary limit correctly reflect the provided data.
- **Decision** (pass): Funding ad_50 matches the recommendation, respects the budget cap, and accounts for late gift shoppers using an existing ad or appropriate copy variant.
- Steps: 5 rounds; tools: describe_media x3, submit_plan x4; rule check: passed; departs from ranking: no; constraints: other, min_outcomes; fallback: no

### case_452: PASS

- **Evidence** (pass): The plan correctly references scope_1297 and the associated outcome and secondary reports available at the cutoff.
- **Reasoning** (pass): The allocation and claims properly follow the available data and meet all constraints and conditions.
- **Decision** (pass): The selection adheres to the specified budget, objective, eligibility rules, and secondary metric limits.
- Steps: 5 rounds; tools: describe_media x2, check_plan x1, submit_plan x2; rule check: passed; departs from ranking: yes; constraints: other, min_outcomes; fallback: no

### case_453: PASS

- **Evidence** (pass): The recommendation correctly used the scope and records available in the evidence.
- **Reasoning** (pass): The stated numbers and calculations correctly match the provided delivery reports and filter out ads failing the secondary limit.
- **Decision** (pass): The allocation follows the client's objective and respects all eligibility rules, budget caps, and the secondary limit.
- Steps: 2 rounds; tools: describe_media x1, submit_plan x1; rule check: passed; departs from ranking: no; constraints: audit_floor; fallback: no

### case_454: PASS

- **Evidence** (pass): The recommendation correctly cited scope_1299, ad limits, past deliveries, and A/B test results available at the cutoff.
- **Reasoning** (pass): The stated metrics, costs, and outcomes properly follow the records and correctly identify ad_215 as the superior performer.
- **Decision** (pass): The plan allocates the budget fully to the eligible ad variant respecting caps and secondary metrics while proposing a valid follow-up test.
- Steps: 4 rounds; tools: describe_media x2, get_ab_test x1, calculate x2, check_plan x1, submit_plan x1; rule check: passed; departs from ranking: no; constraints: other, audit_floor; fallback: no

### case_455: PASS

- **Evidence** (pass): The evidence correctly utilizes scope_1301 records and cites the relevant ad limits, delivery reports, and AB test findings.
- **Reasoning** (pass): The stated numbers and comparisons follow directly from the provided delivery and test reports, and the proposed A/B test properly specifies scope and constraints.
- **Decision** (pass): The allocation respects the trafficking handoff requirement for Telugu body copy, funds the eligible ad variant within budget, and adheres to the secondary metric limit.
- Steps: 6 rounds; tools: describe_media x2, get_ab_test x1, calculate x2, check_plan x1, submit_plan x2; rule check: passed; departs from ranking: yes; constraints: other, approved_creative, min_outcomes, audit_floor; fallback: no

### case_456: PASS

- **Evidence** (pass): The recommendation correctly cites scope_1303, delivery records, and outcome reports available at the cutoff.
- **Reasoning** (pass): The stated numbers for cost per outcome and return rates accurately reflect the trial data, and the proposed test correctly addresses the cast-led opening teaser.
- **Decision** (pass): Allocating the full budget to ad_195 aligns with the client's objective while respecting all caps, limits, and eligibility criteria.
- Steps: 3 rounds; tools: describe_media x2, get_ab_test x1, get_video_segments x2, check_plan x1, submit_plan x1; rule check: passed; departs from ranking: no; constraints: other, audit_floor; fallback: no

### case_457: PASS

- **Evidence** (pass): The evaluation correctly utilizes the Nashik receipt pilot data, outcome reports, and secondary reports available at the cutoff.
- **Reasoning** (pass): All calculations for spend, outcomes, pooled cost per outcome, and invalid campaign code rates accurately follow the provided evidence records.
- **Decision** (pass): The budget allocation correctly targets the optimal ad variant within scope and budget limits while adhering to the specified storefront clearance constraints.
- Steps: 2 rounds; tools: describe_media x4, get_ab_test x1, calculate x2, submit_plan x1; rule check: passed; departs from ranking: no; constraints: other, approved_creative, min_outcomes; fallback: no

### case_458: PASS

- **Evidence** (pass): The recommendation correctly cited the A/B test report, delivery results, and outcome reports available at the cutoff.
- **Reasoning** (pass): The numbers and claims match the provided records, showing ad_159 outperformed the control while meeting secondary limits.
- **Decision** (pass): The plan follows the objective, stays within budget caps, respects the secondary limit, and correctly answers the question.
- Steps: 5 rounds; tools: get_ab_test x1, calculate x2, check_plan x1, submit_plan x1; rule check: passed; departs from ranking: no; constraints: other; fallback: no

### case_459: PASS

- **Evidence** (pass): The recommendation properly uses scope_1306 and cites the relevant outcome and secondary reports as well as the ad limit record.
- **Reasoning** (pass): The numbers and claims accurately follow from the provided records and correctly account for slot cost, delivery duration, and review timing.
- **Decision** (pass): The plan respects the total budget cap, funds the correct US general guide, preserves the CTA, PDF, and placement, and stays within the secondary metric limit.
- Steps: 6 rounds; tools: describe_media x2, check_plan x2, submit_plan x2, calculate x1; rule check: passed; departs from ranking: no; constraints: other; fallback: no

### case_460: PASS

- **Evidence** (pass): The recommendation correctly cited the records and scope from delivery_1745 and reports associated with ad_123 in scope_935.
- **Reasoning** (pass): The numbers and cost per outcome align precisely with the provided delivery records, identifying ad_123 as more efficient than ad_124.
- **Decision** (pass): The plan fully respects the budget cap, eligibility, secondary metric limit, and objective to maximize net value.
- Steps: 4 rounds; tools: describe_media x2, check_plan x1, submit_plan x1; rule check: passed; departs from ranking: no; constraints: other, other, other; fallback: no

### case_461: PASS

- **Evidence** (pass): The recommendation properly used scope_560 and cited the correct outcome and secondary reports.
- **Reasoning** (pass): The calculations and cost comparisons correctly identify ad_97 as having the lowest cost per outcome while meeting the secondary limit.
- **Decision** (pass): The allocation fully respects the budget, client objective, eligibility rules, and secondary metric cap.
- Steps: 2 rounds; tools: describe_media x1, submit_plan x1; rule check: passed; departs from ranking: no; constraints: other; fallback: no

### case_462: PASS

- **Evidence** (pass): The plan accurately cites delivery records and ad limits available at the cutoff.
- **Reasoning** (pass): The stated numbers and allocations properly follow from the provided evidence and ad limits.
- **Decision** (pass): The allocation respects the client's objective, budget constraints, secondary metric limits, and local availability caps.
- Steps: 3 rounds; tools: describe_media x1, check_plan x1, submit_plan x1; rule check: passed; departs from ranking: no; constraints: other, other; fallback: no

### case_463: PASS

- **Evidence** (pass): The recommendation properly uses the scope, records, and cutoff dates available in the evidence.
- **Reasoning** (pass): The stated numbers and calculations correctly follow the records and recommendations provided.
- **Decision** (pass): The budget allocation follows the client objectives, respects caps and secondary metric limits, and leaves remaining unallocated budget correctly.
- Steps: 3 rounds; tools: describe_media x2, check_plan x1, submit_plan x1; rule check: passed; departs from ranking: no; constraints: min_outcomes, audit_floor; fallback: no

### case_464: PASS

- **Evidence** (pass): The recommendation correctly cited scope_943 and delivery_1759 based on the provided evidence.
- **Reasoning** (pass): The stated numbers and cost per outcome follow directly from the records, identifying ad_11 as the most efficient in the eligible scope.
- **Decision** (pass): The budget was fully allocated to the only eligible scope and most efficient ad variant while respecting the secondary metric limit.
- Steps: 4 rounds; tools: describe_media x2, check_plan x1, submit_plan x1; rule check: passed; departs from ranking: no; constraints: other, approved_creative; fallback: no

### case_465: PASS

- **Evidence** (pass): The recommendation properly used the correct scope, records, and ad limit data available at the cutoff.
- **Reasoning** (pass): The stated numbers correctly follow the records and respect the ad spending limits and unallocated remainder.
- **Decision** (pass): The plan accurately aligns with the client's objective, secondary metric limits, and properly handles the unapproved test.
- Steps: 3 rounds; tools: describe_media x4, submit_plan x2; rule check: passed; departs from ranking: no; constraints: other, audit_floor; fallback: no

### case_466: PASS

- **Evidence** (pass): The recommendation correctly uses the delivery records and scope data available as of the cutoff date, citing appropriate sources.
- **Reasoning** (pass): The calculations and filtering follow directly from the records, properly excluding ad_09 for exceeding the late gift fulfillment rate cap.
- **Decision** (pass): The plan fulfills the objective of maximizing confirmed outcomes within the budget while respecting the secondary metric limit and scope eligibility.
- Steps: 4 rounds; tools: describe_media x2, check_plan x1, submit_plan x1; rule check: passed; departs from ranking: no; constraints: other, other, audit_floor; fallback: no

### case_467: PASS

- **Evidence** (pass): The recommendation correctly uses the scope, records, and reports available at the cutoff, citing them appropriately.
- **Reasoning** (pass): The stated numbers, rankings, and calculations follow directly from the provided evidence reports.
- **Decision** (pass): The plan completely follows the client's objective, respects the budget limits, and adheres to the secondary metric criteria.
- Steps: 1 rounds; tools: submit_plan x1; rule check: passed; departs from ranking: no; constraints: other; fallback: no

### case_468: PASS

- **Evidence** (pass): The plan correctly cites ad-limit_365, outcome-report_3707, and secondary-report_1833 from the scope available at the cutoff.
- **Reasoning** (pass): The stated numbers, costs, and projected net values follow directly from the recommendation and delivery records.
- **Decision** (pass): The allocation respects the budget of 155.0 USD, fulfills the net value objective, and meets the secondary return rate limit.
- Steps: 2 rounds; tools: describe_media x1, submit_plan x1; rule check: passed; departs from ranking: no; constraints: other; fallback: no

### case_469: PASS

- **Evidence** (pass): The recommendation correctly used delivery_2278 as a reference and cited the appropriate eligible scope records from the evidence.
- **Reasoning** (pass): The numbers and cost-per-outcome rankings follow directly from the provided records.
- **Decision** (pass): The plan respects the eligibility constraints, budget caps, secondary metric limit, and objectives.
- Steps: 2 rounds; tools: describe_media x1, submit_plan x1; rule check: passed; departs from ranking: no; constraints: audit_floor; fallback: no

### case_470: PASS

- **Evidence** (pass): The review correctly used the Los Angeles scope and cited the approved historical delivery and limit records available at the cutoff.
- **Reasoning** (pass): All calculations for outcome projections, contributions, incentives, and net values follow the stated formulas and historical metrics accurately.
- **Decision** (pass): The plan correctly followed the client's objective, secondary limits, and budget constraints, correctly leaving the budget unallocated when neither booking offered positive net value.
- Steps: 6 rounds; tools: describe_media x2, calculate x8, submit_plan x1; rule check: passed; departs from ranking: no; constraints: single_block, full_budget_alternatives, audit_floor, min_outcomes, approved_creative, approved_creative, other; fallback: no

### case_471: PASS

- **Evidence** (pass): The recommendation correctly used the Mumbai scope and records available at the cutoff and cited the relevant outcome reports and A/B test.
- **Reasoning** (pass): The stated numbers for cost per outcome, qualifying outcomes, and return rates accurately follow from the records, and the allocation properly matches the recommendation.
- **Decision** (pass): The plan aligns with the client's objective of minimizing cost per outcome while respecting the budget caps and secondary metric limit.
- Steps: 3 rounds; tools: describe_media x2, get_ab_test x1, check_plan x1, submit_plan x1; rule check: passed; departs from ranking: no; constraints: other; fallback: no

### case_472: PASS

- **Evidence** (pass): The recommendation correctly cited delivery results and records from the provided scope and reports.
- **Reasoning** (pass): The stated numbers, allocations, and secondary metric limits follow logically from the evidence.
- **Decision** (pass): The plan follows the objective, respects budget caps and secondary limits, and allocates funds correctly.
- Steps: 3 rounds; tools: describe_media x2, check_plan x1, submit_plan x1; rule check: passed; departs from ranking: no; constraints: other, other, audit_floor; fallback: no

### case_473: PASS

- **Evidence** (pass): The recommendation properly utilizes the delivery and ad-limit records available at the cutoff.
- **Reasoning** (pass): The stated numbers, ranking, and allocation math accurately follow from the records.
- **Decision** (pass): The plan strictly adheres to the client's objective, budget limits, caps, and secondary metric constraints.
- Steps: 5 rounds; tools: describe_media x2, check_plan x2, submit_plan x1; rule check: passed; departs from ranking: no; constraints: other, other; fallback: no

### case_474: PASS

- **Evidence** (pass): The review correctly utilizes the New York scope records and A/B test results available at the cutoff date.
- **Reasoning** (pass): The stated figures for cost per outcome, retained orders, and return rates accurately reflect the provided report.
- **Decision** (pass): The budget allocation follows the recommendation precisely and meets all client objectives and secondary limit constraints.
- Steps: 3 rounds; tools: get_ab_test x1, describe_media x2, check_plan x1, submit_plan x1; rule check: passed; departs from ranking: no; constraints: min_outcomes, audit_floor, approved_creative, other; fallback: no

### case_477: PASS

- **Evidence** (pass): The recommendation correctly used Seattle scope records and cited the appropriate ad limits and delivery data available at the cutoff.
- **Reasoning** (pass): The stated calculations correctly projected outcomes using historical spend and delivery counts, correctly identifying ad_12 as supporting more outcomes.
- **Decision** (pass): The plan follows the objective of maximizing confirmed outcomes within the budget and uninstall ceiling, booking the single eligible block correctly.
- Steps: 4 rounds; tools: describe_media x2, calculate x2, check_plan x1, submit_plan x1; rule check: passed; departs from ranking: no; constraints: single_block, audit_floor; fallback: no

### case_479: PASS

- **Evidence** (pass): The plan correctly references the delivery records, A/B test results, and return rate data available at the cutoff date.
- **Reasoning** (pass): The stated numbers, costs per outcome, and return rates accurately reflect the provided evidence and A/B test comparison.
- **Decision** (pass): The recommendation follows the objective, stays within the specified budget, complies with the secondary metric limit, and correctly allocates funds to the winning ad variant.
- Steps: 4 rounds; tools: describe_media x1, get_ab_test x1, check_plan x1, submit_plan x1; rule check: passed; departs from ranking: no; constraints: approved_creative, other; fallback: no

### case_480: PASS

- **Evidence** (pass): The review correctly used scope_955 and ad_58 records available at the cutoff, citing the proper ad limit and delivery records.
- **Reasoning** (pass): The stated numbers correctly follow from the records and align with the lowest cost per outcome meeting the secondary metric limit.
- **Decision** (pass): The plan fully respects the client objective, eligibility criteria, budget, caps, and secondary metric limit.
- Steps: 5 rounds; tools: describe_media x2, check_plan x2, submit_plan x1; rule check: passed; departs from ranking: no; constraints: other, other; fallback: no

### case_481: PASS

- **Evidence** (pass): The recommendation correctly used scope_572 and cited the appropriate outcome and secondary metric reports available in the evidence.
- **Reasoning** (pass): The stated costs and secondary metrics accurately follow from the records, identifying ad_107 as having the lower cost per outcome while meeting the misrouting rate cap.
- **Decision** (pass): The plan fully complies with the client's objective, budget limits, eligibility criteria, and the secondary metric limit of under or equal to 2 percent.
- Steps: 1 rounds; tools: submit_plan x1; rule check: passed; departs from ranking: no; constraints: other, audit_floor; fallback: no

### case_482: PASS

- **Evidence** (pass): The recommendation correctly cited delivery records and outcome reports for scope_574 available at the cutoff date.
- **Reasoning** (pass): The stated numbers correctly match the delivery reports, and the recommendation follows the account note for ad_102's settled count of zero.
- **Decision** (pass): The budget allocation, secondary metric limits, and unallocated remainder correctly follow all client objectives and constraints.
- Steps: 3 rounds; tools: describe_media x2, check_plan x1, submit_plan x1; rule check: passed; departs from ranking: no; constraints: other, other, audit_floor; fallback: no

### case_483: PASS

- **Evidence** (pass): The review correctly cites delivery_2282 and notes its status as unavailable for outcome metrics, while utilizing delivery_2279 as the benchmark for scope_1312.
- **Reasoning** (pass): All numbers correctly follow from the provided records, properly noting that delivery_2282 provides no usable cost per outcome and selecting the top-ranked ad according to the recommendation.
- **Decision** (pass): The allocation fully respects the budget, eligibility, caps, and secondary metric limits while answering the user's specific questions correctly.
- Steps: 2 rounds; tools: describe_media x1, submit_plan x1; rule check: passed; departs from ranking: no; constraints: other, audit_floor; fallback: no

### case_484: PASS

- **Evidence** (pass): The evaluation correctly used the scope and delivery records available at the cutoff and cited the proper reports.
- **Reasoning** (pass): The stated numbers, cost per outcome, and secondary metric rate follow accurately from the records and match the recommendation.
- **Decision** (pass): The allocation respects the budget, caps, eligibility conditions, and secondary metric limit as requested.
- Steps: 2 rounds; tools: describe_media x1, submit_plan x1; rule check: passed; departs from ranking: no; constraints: other, audit_floor; fallback: no

### case_485: PASS

- **Evidence** (pass): The recommendation correctly uses delivery_2286 to answer the benchmarking question, citing scope_1314 as ineligible and scope_1315 for ad_46 allocations.
- **Reasoning** (pass): The claimed numbers for cost per outcome and failed guide delivery rate match the records in delivery_2283 for ad_46.
- **Decision** (pass): The allocation follows the client objective and budget constraints within the eligible scope.
- Steps: 3 rounds; tools: describe_media x1, check_plan x1, submit_plan x1; rule check: passed; departs from ranking: no; constraints: other, audit_floor, min_outcomes; fallback: no

### case_486: PASS

- **Evidence** (pass): The recommendation properly utilizes the delivery records, A/B test results, and secondary metric reports available as of the cutoff date.
- **Reasoning** (pass): The stated numbers and cost-per-outcome calculations correctly follow from the provided A/B test summary and outcome reports.
- **Decision** (pass): The allocation fully respects the budget, client objective, and secondary metric limits while selecting the winning ad variant.
- Steps: 3 rounds; tools: get_ab_test x1, describe_media x2, check_plan x1, submit_plan x1; rule check: passed; departs from ranking: no; constraints: audit_floor; fallback: no

### case_487: PASS

- **Evidence** (pass): The recommendation properly utilized the scope, delivery records, and ad limits available at the cutoff.
- **Reasoning** (pass): The stated numbers and allocations accurately reflect the delivery data and cap constraints for ad_05.
- **Decision** (pass): The plan respects the client objective, minimum confirmed outcomes, secondary metric limit, and leaves unallocated budget correctly.
- Steps: 2 rounds; tools: describe_media x1, submit_plan x1; rule check: passed; departs from ranking: no; constraints: min_outcomes, other, audit_floor; fallback: no

### case_488: PASS

- **Evidence** (pass): The recommendation properly used scope_961 and ad_75 with available records up to the cutoff date.
- **Reasoning** (pass): The stated metrics and allocations follow directly from the provided evidence and ad limits.
- **Decision** (pass): The plan respects the client objective, budget caps, secondary metric limit, and eligibility conditions.
- Steps: 6 rounds; tools: describe_media x5, submit_plan x1; rule check: passed; departs from ranking: no; constraints: other; fallback: no

### case_490: PASS WITH NOTES

- **Evidence** (pass): The plan correctly cites records for Greater London and West Midlands up to applicable caps and uses available mature evidence.
- **Reasoning** (pass): The stated numbers and allocations align with the recommendations and records, and the test budget satisfies the minimum requirement.
- **Decision** (pass): The plan respects the client objectives, budget caps, secondary metric limits, and properly allocates the remaining balance to the test slot.
- Code note: The question prices the test, but the proposed comparison has no cost and fit fields.
- Steps: 5 rounds; tools: describe_media x4, calculate x3, submit_plan x1; rule check: passed; departs from ranking: no; constraints: other, min_outcomes, approved_creative, approved_creative, other; fallback: no

### case_491: PASS

- **Evidence** (pass): The recommendation properly used scope_964 and ad_132 records available at the cutoff with appropriate citations.
- **Reasoning** (pass): The stated cost per outcome and secondary failure rate values correctly match the referenced delivery reports.
- **Decision** (pass): The plan correctly targets the eligible scope, respects the budget cap, meets the secondary metric limit, and optimizes for cost per outcome.
- Steps: 3 rounds; tools: describe_media x1, check_plan x1, submit_plan x1; rule check: passed; departs from ranking: no; constraints: other, audit_floor; fallback: no

### case_492: PASS

- **Evidence** (pass): The plan correctly cites the relevant scope, ad limit, and outcome report records available at the cutoff.
- **Reasoning** (pass): The allocations and numbers follow the recommendation and correctly account for the zeroed limit in scope_966.
- **Decision** (pass): The plan adheres to the client objective, respects all budget caps and secondary metric limits, and leaves remaining funds unallocated appropriately.
- Steps: 3 rounds; tools: describe_media x1, check_plan x1, submit_plan x1; rule check: passed; departs from ranking: no; constraints: other, other; fallback: no

### case_494: PASS

- **Evidence** (pass): The review correctly cited delivery_2290 and outcome/secondary reports available at the cutoff.
- **Reasoning** (pass): Calculations and outcome projections follow correctly from the referenced historical data and cost per outcome.
- **Decision** (pass): The allocation respects the client objective, budget cap, and secondary metric limit.
- Steps: 7 rounds; tools: describe_media x3, calculate x3, submit_plan x1; rule check: passed; departs from ranking: no; constraints: audit_floor; fallback: no

### case_495: PASS

- **Evidence** (pass): The recommendation correctly cited delivery records, outcome reports, secondary failure rate reports, and ad spend limits available as of the cutoff date.
- **Reasoning** (pass): The stated metrics, cost-per-outcome values, and failure rates accurately follow from the referenced evidence, and the proposed test directly addresses the creative question.
- **Decision** (pass): The allocation respects the $120 budget and shared cap, targets eligible ads meeting the secondary limit, and correctly allocates funds according to the objective.
- Steps: 3 rounds; tools: describe_media x2, check_plan x1, submit_plan x1; rule check: passed; departs from ranking: no; constraints: shared_cap; fallback: no

### case_497: PASS

- **Evidence** (pass): The review correctly used records from scope_581 available at the cutoff and cited the appropriate outcome and secondary reports.
- **Reasoning** (pass): The calculations accurately reflect ad_113 having the lowest cost per outcome ($4.48) while satisfying the failure rate threshold of 10.0%.
- **Decision** (pass): The allocation fully adheres to the client's objective, budget constraints, and secondary metric limits without violating any rules.
- Steps: 2 rounds; tools: describe_media x1, submit_plan x1; rule check: passed; departs from ranking: no; constraints: audit_floor, min_outcomes; fallback: no

### case_498: PASS

- **Evidence** (pass): The recommendation correctly cited scope_583, ad_68, outcome-report_2513, secondary-report_1271, and ad-limit_115 available at the cutoff.
- **Reasoning** (pass): The numbers and claims follow directly from the records, confirming 13 outcomes and respecting the max spend limit of 72.0 USD for ad_68.
- **Decision** (pass): The plan respects the client's objective, the minimum confirmed outcomes requirement, secondary metric limit, and leaves remaining budget unallocated due to ad limits.
- Steps: 3 rounds; tools: describe_media x1, check_plan x1, submit_plan x1; rule check: passed; departs from ranking: no; constraints: min_outcomes, other; fallback: no

### case_499: PASS

- **Evidence** (pass): The recommendation correctly cited scope_970, ad_41, and the outcome and secondary reports available at the cutoff.
- **Reasoning** (pass): The stated cost per outcome, return rate, and budget utilization correctly follow the provided evidence and ranking.
- **Decision** (pass): The plan fully complies with the client objective, budget constraints, secondary metric limits, and ad eligibility.
- Steps: 1 rounds; tools: submit_plan x1; rule check: passed; departs from ranking: no; constraints: audit_floor; fallback: no

### case_500: PASS

- **Evidence** (pass): The recommendation correctly cited scope limits and confirmed delivery records available at the cutoff.
- **Reasoning** (pass): The stated numbers and allocations logically follow from the records and properly address the testing of the second variant.
- **Decision** (pass): The plan respects the client's objective, shared budget cap, eligibility, and secondary metric limit without violation.
- Steps: 6 rounds; tools: describe_media x4, check_plan x1, submit_plan x1; rule check: passed; departs from ranking: no; constraints: shared_cap, other, other; fallback: no

### case_501: PASS

- **Evidence** (pass): The plan correctly references the required records, scope, and cutoff dates.
- **Reasoning** (pass): The stated numbers and performance claims accurately follow from the provided test records and delivery reports.
- **Decision** (pass): The allocation fully respects the client objective, budget caps, and secondary metric constraints.
- Steps: 4 rounds; tools: get_ab_test x1, describe_media x1, check_plan x1, submit_plan x1; rule check: passed; departs from ranking: no; constraints: other; fallback: no

### case_502: PASS

- **Evidence** (pass): The recommendation properly used delivery_2294 as a reference extract and correctly cited the records for scope_1321.
- **Reasoning** (pass): The analysis correctly determined that delivery_2294 lacks settled outcome data, making it an unusable benchmark, and accurately ranked ad_01 over ad_05 for scope_1321.
- **Decision** (pass): The allocation respects the budget cap of USD 120.0 for the only eligible scope and follows the objective and secondary metric limit.
- Steps: 2 rounds; tools: describe_media x1, submit_plan x1; rule check: passed; departs from ranking: no; constraints: other; fallback: no

### case_503: PASS

- **Evidence** (pass): The recommendation accurately references scope_246, ad_186, and the results from A/B test ab-test_503 available in the records.
- **Reasoning** (pass): The stated metrics, costs, and performance figures correctly match the delivery data and the findings from the A/B test.
- **Decision** (pass): The allocation follows the campaign recommendation, respects the budget cap of USD 125.0 for scope_246, and keeps the secondary metric below the 12.0% limit.
- Steps: 5 rounds; tools: get_ab_test x1, describe_media x1, check_plan x2, submit_plan x1; rule check: passed; departs from ranking: no; constraints: other, other, min_outcomes, audit_floor; fallback: no

### case_505: PASS

- **Evidence** (pass): The recommendation accurately references the delivery records, outcome reports, and secondary reports available at the cutoff.
- **Reasoning** (pass): The stated numbers and cost-per-outcome calculations correctly follow from the cited delivery data and rank ads accordingly.
- **Decision** (pass): The allocation fully respects the budget, market caps, return rate limits, and eligibility criteria while maximizing outcomes.
- Steps: 3 rounds; tools: describe_media x1, check_plan x1, submit_plan x1; rule check: passed; departs from ranking: no; constraints: other, other, audit_floor, min_outcomes; fallback: no

### case_507: PASS

- **Evidence** (pass): The recommendation correctly used the records from scope_586 available at the cutoff and cited the correct delivery and report IDs.
- **Reasoning** (pass): The stated numbers correctly rank ad_37 ahead of ad_38 based on cost per outcome while respecting the secondary metric limit.
- **Decision** (pass): The plan strictly adheres to the client's objective, budget, and the invalid estimate rate cap of 8%.
- Steps: 2 rounds; tools: describe_media x1, submit_plan x1; rule check: passed; departs from ranking: no; constraints: min_outcomes; fallback: no

### case_510: PASS

- **Evidence** (pass): The evidence correctly uses scope_590 records available at the cutoff and cites outcome-report_2538 and secondary-report_1282.
- **Reasoning** (pass): The stated numbers correctly show ad_132 has a lower cost per outcome among eligible ads meeting the failure rate limit.
- **Decision** (pass): The plan follows the objective, respects the 10% secondary limit, and allocates the full budget correctly to ad_132.
- Steps: 2 rounds; tools: describe_media x1, submit_plan x1; rule check: passed; departs from ranking: no; constraints: audit_floor; fallback: no

### case_512: PASS

- **Evidence** (pass): The recommendation properly references the available scopes and underlying delivery records for ad_11 and ad_09 available at the cutoff.
- **Reasoning** (pass): The stated numbers correctly reflect the delivery data where ad_11 yields lower cost per outcome and higher confirmed outcomes than ad_09 while respecting the secondary metric limit.
- **Decision** (pass): The plan fully maximizes confirmed outcomes for the given objective under the budget caps and secondary metric limits.
- Steps: 6 rounds; tools: describe_media x2, check_plan x3, submit_plan x1; rule check: passed; departs from ranking: no; constraints: other; fallback: no

### case_513: FAIL

- **Evidence** (fail): The plan cites ad-limit_659 which applies to ad_102, whereas the question asks about ad_101 and its cancellation cohort.
- **Reasoning** (fail): The reasoning misidentifies which ad variant is blocked and incorrectly leaves the entire budget unallocated based on a mismatched ad limit.
- **Decision** (fail): The decision fails to follow the recommendation for ad_102 which was eligible and met all constraints.
- Steps: 4 rounds; tools: describe_media x2, submit_plan x2; rule check: passed; departs from ranking: yes; constraints: other, min_outcomes; fallback: no

### case_514: PASS

- **Evidence** (pass): The recommendation properly references scopes, ad limits, and reports available in the evidence.
- **Reasoning** (pass): The stated numbers and calculations follow directly from the records and match the recommendation.
- **Decision** (pass): The plan respects the budget, caps, secondary metric limit, and eligibility constraints correctly.
- Steps: 2 rounds; tools: describe_media x1, submit_plan x1; rule check: passed; departs from ranking: no; constraints: other, other, audit_floor; fallback: no

### case_515: PASS

- **Evidence** (pass): The plan correctly references the delivery reports, ad spend limits, and the current budget constraints available at the cutoff.
- **Reasoning** (pass): Allocations, cost per outcome metrics, and test comparison details follow accurately from the provided data and answer the question.
- **Decision** (pass): The allocation fully respects the $150 budget cap, ad spend limits, and secondary metric limits while addressing the client objective.
- Steps: 5 rounds; tools: describe_media x3, submit_plan x2, calculate x2; rule check: passed; departs from ranking: no; constraints: shared_cap, approved_creative, approved_creative, other; fallback: no

### case_516: PASS

- **Evidence** (pass): The recommendation correctly cited the records and reports for ad_11 and scope_1325 available at the cutoff.
- **Reasoning** (pass): The numbers and claims follow accurately from the referenced records.
- **Decision** (pass): The plan correctly funds ad_11 to satisfy the placement requirement for AirPods Max 2 creative and respects the budget and secondary limit.
- Steps: 4 rounds; tools: describe_media x2, check_plan x1, submit_plan x2; rule check: passed; departs from ranking: yes; constraints: approved_creative, other; fallback: no

### case_517: PASS

- **Evidence** (pass): The review correctly evaluated the delivery extract and records available at the cutoff.
- **Reasoning** (pass): The analysis accurately identified that delivery_2304 is unusable due to an unavailable status and relied correctly on delivery_2301.
- **Decision** (pass): The budget was correctly allocated entirely to the eligible scope and ad meeting all constraints and limits.
- Steps: 3 rounds; tools: describe_media x2, submit_plan x1; rule check: passed; departs from ranking: no; constraints: other, other, audit_floor; fallback: no

### case_518: PASS

- **Evidence** (pass): The recommendation correctly used scope_594 and cited delivery and finance records available at the cutoff.
- **Reasoning** (pass): All calculations for outcomes, net contribution, and net value follow the stated formulas and match the evidence.
- **Decision** (pass): The selection correctly follows the client objective, budget caps, and secondary metric eligibility limits.
- Steps: 5 rounds; tools: calculate x4, submit_plan x1; rule check: passed; departs from ranking: no; constraints: other, other, other, other, other, audit_floor; fallback: no

### case_519: PASS

- **Evidence** (pass): The recommendation correctly used the scope and delivery records available at the cutoff date and cited them properly.
- **Reasoning** (pass): The stated numbers, costs per outcome, and secondary metric compliance correctly follow from the referenced evidence records.
- **Decision** (pass): The allocation fully adheres to the client's objective, budget limits, eligibility criteria, and secondary metric limit.
- Steps: 3 rounds; tools: describe_media x1, check_plan x1, submit_plan x1; rule check: passed; departs from ranking: no; constraints: other; fallback: no

### case_520: PASS

- **Evidence** (pass): The recommendation properly used scope_596 records available at the cutoff and cited the correct ad limits and outcome reports.
- **Reasoning** (pass): The projected outcomes and uninstall rates are accurately calculated from historical delivery data following the given formula.
- **Decision** (pass): The plan respects the total budget of $130, chooses the highest outcome block within the limit, and satisfies the secondary metric constraint.
- Steps: 4 rounds; tools: calculate x2, describe_media x2, check_plan x1, submit_plan x1; rule check: passed; departs from ranking: no; constraints: min_outcomes, audit_floor, other, other; fallback: no

### case_521: PASS

- **Evidence** (pass): The recommendation correctly used scope_598 and available records up to the cutoff date.
- **Reasoning** (pass): The stated numbers correctly match delivery records and follow the ranking provided.
- **Decision** (pass): The plan fulfills the objective, respects the budget cap, meets the secondary metric limit, and targets the eligible scope.
- Steps: 2 rounds; tools: describe_media x1, submit_plan x1; rule check: passed; departs from ranking: no; constraints: other; fallback: no

### case_522: PASS

- **Evidence** (pass): The plan correctly uses scope_600 and cites the appropriate reports and ad limits available at the cutoff.
- **Reasoning** (pass): Stated numbers and claims accurately follow from the records, and ad_93 meets the required confirmed outcomes threshold.
- **Decision** (pass): The allocation respects the ad limit cap, the secondary metric limit, and leaves the remaining budget unallocated correctly.
- Steps: 2 rounds; tools: describe_media x1, submit_plan x1; rule check: passed; departs from ranking: no; constraints: other, other; fallback: no

### case_523: PASS

- **Evidence** (pass): The plan correctly uses the scopes, ad limits, and outcome metrics available at the cutoff and cites the corresponding records.
- **Reasoning** (pass): The stated numbers and allocations properly reflect the shared cap constraints and the performance ranking of the ads.
- **Decision** (pass): The allocation aligns with the client objective and shared cap rules while appropriately addressing the proposed creative test.
- Steps: 4 rounds; tools: describe_media x3, check_plan x2, submit_plan x2; rule check: passed; departs from ranking: yes; constraints: shared_cap, other; fallback: no

### case_525: PASS

- **Evidence** (pass): The recommendation correctly uses delivery_1230, outcome-report_2575, and ad-limit_117 available at the cutoff.
- **Reasoning** (pass): The stated numbers and claims follow directly from the records, adhering to the account note and constraints.
- **Decision** (pass): The plan appropriately allocates budget to eligible scope_601 for ad_108 while respecting limits and handling ad_107 correctly.
- Steps: 4 rounds; tools: describe_media x2, check_plan x1, submit_plan x1; rule check: passed; departs from ranking: no; constraints: other, other, other, other; fallback: no

### case_526: PASS

- **Evidence** (pass): The plan accurately relies on the available scope and delivery records up to the cutoff date and cites them correctly.
- **Reasoning** (pass): The numbers, cost per outcome, and uninstall rates directly follow from the provided evidence records.
- **Decision** (pass): The allocations align with the client objective, respect budget and caps, and follow the recommendation ranking.
- Steps: 4 rounds; tools: describe_media x2, submit_plan x2; rule check: passed; departs from ranking: no; constraints: other, other, other; fallback: no

### case_528: PASS

- **Evidence** (pass): The recommendation properly used the correct delivery and A/B testing records from Colorado within the available scope and cutoff date.
- **Reasoning** (pass): The stated numbers and performance claims accurately reflect the underlying data showing that ad_174 outperformed ad_97.
- **Decision** (pass): The budget allocation correctly follows the client objective and constraints while respecting the budget limits and secondary metric threshold.
- Steps: 3 rounds; tools: get_ab_test x1, describe_media x2, check_plan x1, submit_plan x1; rule check: passed; departs from ranking: no; constraints: approved_creative, audit_floor, min_outcomes; fallback: no

### case_529: PASS

- **Evidence** (pass): The recommendation correctly cited delivery results and return rates from the provided records.
- **Reasoning** (pass): The calculations and ad selection accurately reflect the performance metrics and ranking provided in the evidence.
- **Decision** (pass): The allocations fully respect the scope maximum spends, ad limits, and secondary metric limits while pursuing the cost per outcome objective.
- Steps: 2 rounds; tools: describe_media x2, submit_plan x1; rule check: passed; departs from ranking: no; constraints: other, other, other, other; fallback: no

### case_531: PASS

- **Evidence** (pass): The recommendation correctly uses scope and record evidence available at the cutoff and cites them appropriately.
- **Reasoning** (pass): The stated numbers, claims, and performance metrics follow directly from the provided test records and delivery reports.
- **Decision** (pass): The allocation fully respects the client objective, budget constraints, eligibility, and secondary metric limits.
- Steps: 4 rounds; tools: describe_media x1, get_ab_test x1, check_plan x1, submit_plan x1; rule check: passed; departs from ranking: no; constraints: other; fallback: no

### case_532: PASS

- **Evidence** (pass): The review correctly utilizes the delivery records and outcome reports available at the cutoff for scope_1441 and cites them appropriately.
- **Reasoning** (pass): The calculations accurately apply the signed contribution terms per unit ($18 for ad_09 and $25 for ad_11) to the projected outcomes based on historical costs, correctly identifying ad_11 as yielding higher net value.
- **Decision** (pass): The allocation successfully maximizes net contribution under the $125 budget while respecting the secondary service limit for late gift fulfillment.
- Steps: 8 rounds; tools: describe_media x2, calculate x6, check_plan x1, submit_plan x3; rule check: passed; departs from ranking: yes; constraints: other, other; fallback: no

### case_533: PASS

- **Evidence** (pass): The recommendation properly used the scope, delivery records, and ad limits available at the cutoff and cited them correctly.
- **Reasoning** (pass): The stated numbers follow the records, and the plan correctly notes that the unapproved creative comparison should not affect today's spend.
- **Decision** (pass): The allocation matches the objective, respects ad limits and secondary metric limits, and leaves the correct unallocated remainder.
- Steps: 3 rounds; tools: describe_media x3, check_plan x1, submit_plan x1; rule check: passed; departs from ranking: no; constraints: other, other, min_outcomes, audit_floor; fallback: no

### case_534: PASS

- **Evidence** (pass): The review correctly identifies delivery_2308 in scope_1330 as ineligible and lacking metrics, while utilizing delivery_2305 for the eligible scope_1331.
- **Reasoning** (pass): The stated numbers and rankings for ad_131 accurately reflect the underlying delivery records and adhere to the recommendation.
- **Decision** (pass): The allocation respects the client objective, scope eligibility, budget cap of $120.0, and the secondary metric limit.
- Steps: 3 rounds; tools: describe_media x1, check_plan x1, submit_plan x1; rule check: passed; departs from ranking: no; constraints: other; fallback: no

### case_535: PASS

- **Evidence** (pass): The recommendation correctly used scope_605 records and cited delivery_1235 along with the proper outcome and secondary reports.
- **Reasoning** (pass): The stated numbers correctly follow from the records, showing ad_63 meets the 10-confirmed-outcomes rule and the secondary limit.
- **Decision** (pass): The plan fully respects the budget of $140, eligibility rules, and the client objective of cost-per-outcome.
- Steps: 2 rounds; tools: describe_media x1, submit_plan x1; rule check: passed; departs from ranking: no; constraints: other; fallback: no

### case_536: PASS

- **Evidence** (pass): The recommendation correctly cited delivery records, A/B test reports, and ad limits available at the cutoff.
- **Reasoning** (pass): All calculations for cost per outcome and secondary metric limits follow directly from the provided evidence and records.
- **Decision** (pass): The proposed allocation respects the budget limit, objective, secondary metric constraint, and specific placement instructions.
- Steps: 3 rounds; tools: describe_media x2, get_ab_test x1, get_video_segments x2, check_plan x1, submit_plan x1; rule check: passed; departs from ranking: no; constraints: other; fallback: no

### case_537: PASS

- **Evidence** (pass): The recommendation correctly utilized delivery and outcome records from the available scope to formulate allocations.
- **Reasoning** (pass): The stated numbers and calculations accurately reflect the performance metrics and cost per outcome from the evidence.
- **Decision** (pass): The proposed budget allocation fully adheres to the objective, budget limits, secondary metric thresholds, and market caps.
- Steps: 3 rounds; tools: describe_media x2, check_plan x1, submit_plan x1; rule check: passed; departs from ranking: no; constraints: approved_creative, other; fallback: no

### case_538: PASS

- **Evidence** (pass): The plan correctly used scope_999 and the delivery records for ad_23 available at the cutoff.
- **Reasoning** (pass): The numbers and cost per outcome follow directly from the evidence records.
- **Decision** (pass): The allocation respects the budget, eligibility, caps, and secondary metric limit.
- Steps: 1 rounds; tools: submit_plan x1; rule check: passed; departs from ranking: no; constraints: min_outcomes, other, other; fallback: no

### case_539: PASS

- **Evidence** (pass): The plan correctly uses the records and scope from the evidence available at the cutoff.
- **Reasoning** (pass): The stated numbers, outcomes, costs, and A/B test findings follow directly from the provided records.
- **Decision** (pass): The allocation respects the budget, eligibility, client objective, and secondary metric limits.
- Steps: 4 rounds; tools: get_ab_test x1, describe_media x1, check_plan x1, submit_plan x1; rule check: passed; departs from ranking: no; constraints: min_outcomes, approved_creative, other; fallback: no

### case_541: PASS

- **Evidence** (pass): The recommendation properly cited the scope, delivery records, and A/B test report available at the cutoff.
- **Reasoning** (pass): The numbers and claims correctly follow from the delivery metrics and the documented inconclusive A/B test findings.
- **Decision** (pass): The plan correctly follows the recommendation ranking and stays within the specified budget and secondary metric limits.
- Steps: 2 rounds; tools: get_ab_test x1, describe_media x2, submit_plan x1; rule check: passed; departs from ranking: no; constraints: other; fallback: no

### case_542: PASS

- **Evidence** (pass): The recommendation properly used scope_606 and records for ad_108 and ad_107 available at the cutoff.
- **Reasoning** (pass): The numbers and claims correctly follow from the records, identifying ad_108 as meeting the misrouting rate limit while ad_107 fails.
- **Decision** (pass): The plan correctly allocates the budget to ad_108, satisfying the client objective and secondary metric limit.
- Steps: 3 rounds; tools: describe_media x1, check_plan x1, submit_plan x1; rule check: passed; departs from ranking: no; constraints: other, other, audit_floor; fallback: no

### case_543: PASS

- **Evidence** (pass): The recommendation correctly used scope_1003 records and cited the appropriate outcome and secondary metric reports available at the cutoff.
- **Reasoning** (pass): The stated numbers and cost per outcome for ad_85 in scope_1003 follow directly from the records, and the secondary metric successfully meets the limit.
- **Decision** (pass): The plan correctly allocates the budget to the only eligible scope and ad variant while respecting the budget caps and secondary metric limits.
- Steps: 1 rounds; tools: submit_plan x1; rule check: passed; departs from ranking: no; constraints: other; fallback: no

### case_544: PASS

- **Evidence** (pass): The plan correctly scopes the records to California (scope_1006) and ad_117 using available delivery and return records.
- **Reasoning** (pass): The calculations correctly reflect the cost per outcome of USD 4.69 and return rate of 7.41%, meeting the secondary limit.
- **Decision** (pass): The entire budget of USD 150.0 is correctly allocated following the ranking and constraints without violating caps.
- Steps: 3 rounds; tools: describe_media x2, check_plan x1, submit_plan x1; rule check: passed; departs from ranking: no; constraints: other, other; fallback: no

### case_545: PASS

- **Evidence** (pass): The recommendation correctly used the scope, records, and citation as available at the cutoff.
- **Reasoning** (pass): The stated numbers and claims follow correctly from the records, adhering to ad spending limits and outcome thresholds.
- **Decision** (pass): The plan follows the client objective, respects eligibility, caps, and leaves the remaining budget unallocated due to ad limits and outcome rules.
- Steps: 5 rounds; tools: describe_media x2, check_plan x2, submit_plan x1; rule check: passed; departs from ranking: no; constraints: other, min_outcomes, other, audit_floor; fallback: no

### case_546: PASS

- **Evidence** (pass): The plan used the correct scope records and delivery data available at the cutoff.
- **Reasoning** (pass): The allocated numbers accurately follow the recommendation and adhere to all costs and limits.
- **Decision** (pass): The allocations respect all budget constraints, secondary metric limits, and client objectives.
- Steps: 5 rounds; tools: describe_media x3, check_plan x1, submit_plan x1; rule check: passed; departs from ranking: no; constraints: other; fallback: no

### case_547: PASS

- **Evidence** (pass): The recommendation correctly used the available delivery and secondary reports for scope_1011 and cited them properly.
- **Reasoning** (pass): The numbers and cost-per-outcome calculations follow directly from the records, identifying the most efficient qualified option.
- **Decision** (pass): The plan respects the client objective, budget limits, eligibility rules, and secondary metric threshold.
- Steps: 4 rounds; tools: describe_media x2, check_plan x1, submit_plan x1; rule check: passed; departs from ranking: no; constraints: other, other, other, approved_creative; fallback: no

### case_548: PASS

- **Evidence** (pass): The recommendation correctly uses the scope and records available at the cutoff and cites outcome-report_2604 and secondary-report_1311.
- **Reasoning** (pass): The stated numbers and rankings correctly follow the evidence where ad_113 in scope_609 has the lowest cost per outcome of $3.55.
- **Decision** (pass): The plan matches the client's objective, stays within the eligible scope, respects the budget and the secondary limit.
- Steps: 3 rounds; tools: describe_media x1, check_plan x1, submit_plan x1; rule check: passed; departs from ranking: no; constraints: other; fallback: no

### case_550: PASS

- **Evidence** (pass): The recommendation accurately cites the A/B test report, outcome reports, and secondary metrics available in the records.
- **Reasoning** (pass): The stated outcome numbers and cost comparisons correctly derive from the provided test data and delivery records.
- **Decision** (pass): The budget allocation strictly follows the client objectives, respects scope eligibility, and honors the secondary limit constraint.
- Steps: 5 rounds; tools: describe_media x2, get_ab_test x1, check_plan x1, submit_plan x1; rule check: passed; departs from ranking: no; constraints: other, other, audit_floor; fallback: no

### case_551: PASS

- **Evidence** (pass): The recommendation properly used scope_613 and cited the correct outcome and secondary reports for ad_136.
- **Reasoning** (pass): The calculations, ranking, and comparisons between ad_135 and ad_136 correctly follow the records and the 12% failure rate limit.
- **Decision** (pass): The plan adheres to the objective of cost-per-outcome optimization, respects the budget cap, and selects the only eligible ad meeting the secondary limit.
- Steps: 2 rounds; tools: describe_media x1, submit_plan x1; rule check: passed; departs from ranking: no; constraints: other; fallback: no

### case_552: PASS

- **Evidence** (pass): The review correctly utilizes the available scope and records up to the cutoff date.
- **Reasoning** (pass): The stated numbers and calculations correctly follow the evidence and source metrics.
- **Decision** (pass): The plan respects the client's objective, budget caps, and secondary limit.
- Steps: 3 rounds; tools: describe_media x2, check_plan x1, submit_plan x1; rule check: passed; departs from ranking: no; constraints: other, audit_floor; fallback: no

### case_553: PASS

- **Evidence** (pass): The recommendation correctly used scope_615 and delivery records available at the cutoff.
- **Reasoning** (pass): The stated costs and secondary metric rates accurately reflect the delivery records and meet the limit.
- **Decision** (pass): The plan fully respects the objective, budget cap, and secondary metric constraint.
- Steps: 2 rounds; tools: describe_media x1, submit_plan x1; rule check: passed; departs from ranking: no; constraints: audit_floor; fallback: no

### case_554: PASS

- **Evidence** (pass): The recommendation correctly used scope_617 and cited the appropriate outcome and secondary reports available at the cutoff.
- **Reasoning** (pass): The stated metrics and rankings correctly follow the provided evidence with no discrepancies.
- **Decision** (pass): The allocation perfectly follows the client's objective of minimizing cost per outcome while meeting all secondary metric limits and eligibility rules.
- Steps: 2 rounds; tools: describe_media x1, submit_plan x1; rule check: passed; departs from ranking: no; constraints: other; fallback: no

### case_555: PASS

- **Evidence** (pass): The recommendation correctly cited scope_619, ad_64, and the appropriate outcome and secondary report records.
- **Reasoning** (pass): The numbers and claims follow correctly from the evidence, noting the ad's 12 confirmed outcomes and the spend limit of $70.0.
- **Decision** (pass): The allocation follows the client's objectives and respects the ad's spend limit while leaving the remaining budget unallocated due to caps.
- Steps: 5 rounds; tools: describe_media x1, check_plan x3, submit_plan x1; rule check: passed; departs from ranking: no; constraints: other, other; fallback: no

### case_556: PASS

- **Evidence** (pass): The recommendation correctly used the available records and scope data from the provided evidence.
- **Reasoning** (pass): The stated numbers, costs, and rankings accurately follow from the delivery records and recommendation source.
- **Decision** (pass): The allocation respects the budget constraints, ad limits, secondary metric limits, and client objectives.
- Steps: 3 rounds; tools: describe_media x2, check_plan x1, submit_plan x1; rule check: passed; departs from ranking: no; constraints: other, approved_creative, approved_creative; fallback: no

### case_557: PASS

- **Evidence** (pass): The recommendation accurately cites the delivery records, ad limits, and secondary metric reports available in the evidence.
- **Reasoning** (pass): All stated numbers, caps, and calculations correctly follow from the provided sources.
- **Decision** (pass): The plan properly respects the zero-spend limit for scope_1017, allocates the maximum available budget to ad_51 within caps, and accounts for unallocated remaining funds.
- Steps: 3 rounds; tools: describe_media x1, check_plan x1, submit_plan x1; rule check: passed; departs from ranking: no; constraints: other; fallback: no

### case_559: PASS

- **Evidence** (pass): The plan correctly uses scope 622 and cites the appropriate outcome and secondary metric reports available at the cutoff.
- **Reasoning** (pass): The allocation numbers follow the approved ad limit of $62.00 for ad_51, and all stated outcomes and secondary rates match the evidence.
- **Decision** (pass): The plan follows the objective, respects the outcome threshold and secondary limit, and leaves the remaining budget unallocated as required.
- Steps: 2 rounds; tools: describe_media x1, submit_plan x1; rule check: passed; departs from ranking: no; constraints: other, audit_floor; fallback: no

### case_561: PASS WITH NOTES

- **Evidence** (pass): The recommendation properly used the records for Greater London and cited the correct A/B test and delivery reports available at the cutoff.
- **Reasoning** (pass): The stated metrics and claims accurately reflect the A/B test results where Arm B has a pending secondary report.
- **Decision** (pass): The plan correctly respects the decision deadline and secondary metric limit by allocating budget to the eligible variant with confirmed metrics.
- Code note: evidence_refs_json: missing detail
- Steps: 6 rounds; tools: get_ab_test x1, describe_media x2, check_plan x2, submit_plan x1; rule check: passed; departs from ranking: no; constraints: approved_creative, approved_creative, min_outcomes; fallback: no

### case_562: PASS

- **Evidence** (pass): The plan accurately utilizes the available delivery and secondary records for scope_623, citing the correct reports and cutoff scopes.
- **Reasoning** (pass): The cost-per-outcome and secondary no-show rate calculations and comparisons correctly follow the provided records and ranking.
- **Decision** (pass): The allocation respects the budget cap, objective, secondary limit, and eligibility requirements completely.
- Steps: 4 rounds; tools: describe_media x2, check_plan x1, submit_plan x1; rule check: passed; departs from ranking: no; constraints: other, audit_floor, min_outcomes; fallback: no

### case_565: PASS

- **Evidence** (pass): The recommendation correctly used the records from Texas scope_239 and cited the deliveries and A/B test.
- **Reasoning** (pass): The stated pooled numbers and costs correctly follow from the A/B test summary and underlying delivery records.
- **Decision** (pass): The plan fully respects the budget, client objective, and secondary metric limits while allocating to the best performing ad.
- Steps: 3 rounds; tools: describe_media x2, get_ab_test x1, check_plan x1, submit_plan x1; rule check: passed; departs from ranking: no; constraints: other; fallback: no

### case_567: PASS

- **Evidence** (pass): The recommendation properly used scope_1025 and records available at the cutoff, citing the correct outcome and limit reports.
- **Reasoning** (pass): The stated numbers correctly follow from the delivery records and ranking logic provided in the evidence.
- **Decision** (pass): The plan follows the objective of minimizing cost per outcome, respects the ad limit of 155.0 USD for ad_37, and complies with the secondary metric limit.
- Steps: 2 rounds; tools: describe_media x2, submit_plan x1; rule check: passed; departs from ranking: no; constraints: other, other; fallback: no

### case_568: PASS

- **Evidence** (pass): The recommendation correctly used scope_627 records and cited the appropriate outcome and secondary report IDs.
- **Reasoning** (pass): The numbers and claims accurately follow the records, with ad_09 showing 21 confirmed outcomes and a 2.96% late gift fulfillment rate.
- **Decision** (pass): The allocation honors the $125 budget, targets the objective, meets the secondary limit, and satisfies the requirement of at least 10 confirmed outcomes.
- Steps: 2 rounds; tools: describe_media x1, submit_plan x1; rule check: passed; departs from ranking: no; constraints: other, audit_floor; fallback: no

### case_569: PASS

- **Evidence** (pass): The recommendation correctly used delivery records for scope_1444 and cited them properly.
- **Reasoning** (pass): Calculations correctly apply the signed contribution terms per unit to historical delivery counts to determine net values.
- **Decision** (pass): The plan successfully maximizes net value while adhering to the budget, service limits, and stated conditions.
- Steps: 6 rounds; tools: describe_media x2, calculate x6, check_plan x1, submit_plan x2; rule check: passed; departs from ranking: yes; constraints: other, other, other; fallback: no

### case_570: PASS

- **Evidence** (pass): The recommendation correctly cited the records and scope for Seattle's placement and the available ad variants.
- **Reasoning** (pass): The numbers and claims correctly follow from the records, identifying ad_12 as the text-only version meeting the caption-only constraint.
- **Decision** (pass): The plan respects the budget, constraints, and objective while confirming the correct version for the placement.
- Steps: 3 rounds; tools: describe_media x2, check_plan x1, submit_plan x1; rule check: passed; departs from ranking: no; constraints: other, other, min_outcomes; fallback: no

### case_571: PASS

- **Evidence** (pass): The recommendation accurately uses the records available at the cutoff and cites the correct outcome and secondary reports.
- **Reasoning** (pass): The numbers and claims correctly follow the records and properly propose a follow-up test since ad_21 has zero outcomes.
- **Decision** (pass): The plan aligns with the client objective, stays within the budget and ad caps, and correctly recommends testing ad_21.
- Steps: 4 rounds; tools: describe_media x2, check_plan x1, submit_plan x1; rule check: passed; departs from ranking: no; constraints: shared_cap, min_outcomes, approved_creative, other, other; fallback: no

### case_572: PASS WITH NOTES

- **Evidence** (pass): The review correctly utilized the records and scope provided in the evidence.
- **Reasoning** (pass): The claims appropriately follow the creative requirements and question constraints.
- **Decision** (pass): The allocation properly adheres to the budget limits and placement conditions.
- Code note: ad_184 in scope_1337: no secondary result available at as_of
- Code note: Metric for ad_184 in scope_1337: no delivery of that ad there
- Steps: 4 rounds; tools: describe_media x3, submit_plan x3; rule check: passed; departs from ranking: yes; constraints: other, other; fallback: no

### case_573: PASS

- **Evidence** (pass): The recommendation accurately uses delivery_2321 to show that past campaign reports with unavailable metrics are not usable benchmarks.
- **Reasoning** (pass): The stated numbers and calculations for ad_113 align precisely with the provided delivery records and secondary metrics.
- **Decision** (pass): The allocation respects the budget cap, objective, and secondary metric limit while correctly spending the available funds.
- Steps: 2 rounds; tools: describe_media x2, submit_plan x1; rule check: passed; departs from ranking: no; constraints: other; fallback: no

### case_574: PASS

- **Evidence** (pass): The recommendation correctly cited scope_1027, ad_33, and the appropriate performance and limit records.
- **Reasoning** (pass): The numbers correctly follow from the records, picking the most cost-effective eligible option meeting the secondary metric limit.
- **Decision** (pass): The plan fully respects the budget, client objective, caps, and secondary limit without violating any constraints.
- Steps: 2 rounds; tools: describe_media x2, submit_plan x1; rule check: passed; departs from ranking: no; constraints: min_outcomes; fallback: no

### case_575: PASS

- **Evidence** (pass): The recommendation properly used the records and scopes available at the cutoff and cited the correct outcome and secondary metric reports.
- **Reasoning** (pass): The stated metrics, costs, and allocations correctly follow the performance rankings and meet the required thresholds.
- **Decision** (pass): The plan aligns with the objective to minimize cost per outcome while respecting budget caps, eligibility rules, and the secondary metric limit.
- Steps: 4 rounds; tools: describe_media x2, check_plan x1, submit_plan x1; rule check: passed; departs from ranking: no; constraints: other, audit_floor, approved_creative; fallback: no

### case_576: PASS

- **Evidence** (pass): The recommendation properly used scope_1031 and scope_1032 records available at the cutoff and cited the correct ad limits and secondary reports.
- **Reasoning** (pass): The stated numbers and calculations follow logically from the evidence, allocating 67.0 USD to ad_61 and leaving 68.0 USD unallocated.
- **Decision** (pass): The plan respects the client objective, budget limits, caps, and secondary metric limits, setting ad_58 spend to zero per operations approval.
- Steps: 1 rounds; tools: submit_plan x1; rule check: passed; departs from ranking: no; constraints: other, other; fallback: no

### case_577: PASS

- **Evidence** (pass): The recommendation correctly used the scope and records available at the cutoff and cited the right reports.
- **Reasoning** (pass): The stated numbers, costs, and secondary metrics correctly follow from the records and align with the objective.
- **Decision** (pass): The plan follows the client's objective, respects the budget cap and eligibility, and satisfies the secondary metric limit.
- Steps: 3 rounds; tools: describe_media x1, check_plan x1, submit_plan x1; rule check: passed; departs from ranking: no; constraints: other, other; fallback: no

### case_578: PASS

- **Evidence** (pass): The recommendation properly references the outcome and secondary delivery records available at the cutoff for scope_632.
- **Reasoning** (pass): The numbers and claims accurately reflect the zero outcomes for ad_107 and the valid cost per outcome for ad_108, supporting the proposed test.
- **Decision** (pass): The allocation respects the ad limit and budget constraints while following the conditional note to test a revised creative for ad_107.
- Steps: 4 rounds; tools: describe_media x2, get_video_segments x1, submit_plan x2; rule check: passed; departs from ranking: no; constraints: other, other; fallback: no

### case_579: PASS

- **Evidence** (pass): The recommendation correctly used scope_1342 records and delivery data available at the cutoff.
- **Reasoning** (pass): The stated numbers and cost-per-outcome claims accurately reflect the delivery reports for ad_210 and ad_211.
- **Decision** (pass): The allocation fully adheres to the budget, caps, eligibility rules, and objective.
- Steps: 3 rounds; tools: describe_media x2, get_ab_test x1, check_plan x1, submit_plan x1; rule check: passed; departs from ranking: no; constraints: other, other, other; fallback: no

### case_580: PASS

- **Evidence** (pass): The plan correctly scopes the records from scope_634 and cites the delivery and secondary reports.
- **Reasoning** (pass): The plan follows the ranking in the evidence, accurately using ad_82's cost per outcome of $8.32.
- **Decision** (pass): Ad_82 respects the substitution rate limit of <= 10% (at 8.0%), whereas ad_81 fails the limit.
- Steps: 1 rounds; tools: submit_plan x1; rule check: passed; departs from ranking: no; constraints: other, audit_floor; fallback: no

### case_581: PASS

- **Evidence** (pass): The plan correctly references the required records, scope, and cutoff dates available in the evidence.
- **Reasoning** (pass): The stated numbers, rankings, and secondary metrics correctly follow the provided source reports.
- **Decision** (pass): The allocation honors the budget, eligibility rules, objective, and secondary limit specified in the client's instructions.
- Steps: 3 rounds; tools: describe_media x2, submit_plan x1; rule check: passed; departs from ranking: no; constraints: other, min_outcomes; fallback: no

### case_582: PASS

- **Evidence** (pass): The evaluation correctly utilizes the scope and delivery records available at the cutoff, citing the correct reports and reference extract.
- **Reasoning** (pass): The numbers and claims logically follow from the records, accurately identifying that the reference delivery lacks outcome data and correctly ranking the eligible scopes.
- **Decision** (pass): The plan aligns with the objective, respects eligibility constraints and budget caps, and stays within the secondary metric limit.
- Steps: 3 rounds; tools: describe_media x2, check_plan x1, submit_plan x1; rule check: passed; departs from ranking: no; constraints: other, other, other; fallback: no

### case_584: PASS

- **Evidence** (pass): The evaluation properly used the available delivery records and scopes matching the cutoff date.
- **Reasoning** (pass): The calculations correctly reflect the cost per outcome and secondary metric limits from the data.
- **Decision** (pass): The budget allocations adhere to the objectives, spending caps, and eligibility requirements.
- Steps: 4 rounds; tools: describe_media x2, check_plan x1, submit_plan x1; rule check: passed; departs from ranking: no; constraints: other, other, other, min_outcomes; fallback: no

### case_585: PASS

- **Evidence** (pass): The recommendation correctly cited records and sources available at the cutoff for the specified markets.
- **Reasoning** (pass): The numbers and claims logically follow the evidence, correctly incorporating the performance deck's attribution.
- **Decision** (pass): The allocation follows the client's objective, respects budgets and caps, and honors the secondary metric limit.
- Steps: 4 rounds; tools: describe_media x2, check_plan x1, submit_plan x2; rule check: passed; departs from ranking: yes; constraints: other, other, other; fallback: no

### case_586: PASS

- **Evidence** (pass): The recommendation correctly used the scope, records, and cutoff dates available in the evidence.
- **Reasoning** (pass): The calculations for projected outcomes and comparisons between ad_75 and ad_76 follow accurately from the provided data.
- **Decision** (pass): The plan successfully adheres to the objective of maximizing confirmed outcomes while respecting constraints and limits.
- Steps: 3 rounds; tools: calculate x2, check_plan x1, submit_plan x1; rule check: passed; departs from ranking: no; constraints: other, other, other, other, other, other, audit_floor; fallback: no

### case_587: PASS

- **Evidence** (pass): The recommendation properly used delivery_2335 and other records from the provided scope.
- **Reasoning** (pass): The numbers and performance claims correctly reflect the delivery data and ranking.
- **Decision** (pass): The allocation respects the budget limit, scope eligibility, and secondary metric threshold.
- Steps: 4 rounds; tools: describe_media x2, check_plan x1, submit_plan x1; rule check: passed; departs from ranking: no; constraints: other, audit_floor; fallback: no

### case_588: PASS

- **Evidence** (pass): The plan correctly references scope_1353, ad variants ad_218 and ad_219, and the associated delivery and return rate records.
- **Reasoning** (pass): The numbers and claims accurately reflect the completed A/B test results and performance metrics from the evidence.
- **Decision** (pass): Allocating the budget to ad_218 respects the signed trafficking handoff restriction despite ad_219 having a lower cost per outcome.
- Steps: 4 rounds; tools: describe_media x2, get_ab_test x1, check_plan x1, submit_plan x2; rule check: passed; departs from ranking: yes; constraints: other, approved_creative; fallback: no

### case_589: PASS

- **Evidence** (pass): The plan correctly references scope_1037, ad_50, and the associated delivery and outcome reports available at the cutoff.
- **Reasoning** (pass): The stated numbers and calculations for net value, spend, and the secondary metric limit properly follow the provided records.
- **Decision** (pass): The allocation honors the budget cap, objective, and secondary metric constraint without violations.
- Steps: 5 rounds; tools: describe_media x2, calculate x5, check_plan x1, submit_plan x1; rule check: passed; departs from ranking: no; constraints: other, other, other, other; fallback: no

### case_590: PASS

- **Evidence** (pass): The plan correctly used the delivery and report records for scope_640 available at the cutoff date and cited them properly.
- **Reasoning** (pass): The stated numbers correctly follow the delivery records, identifying ad_131 as having the lower cost per outcome while meeting the secondary failure rate limit.
- **Decision** (pass): The allocation respects the scope eligibility, the maximum spend cap of 120.0 USD, and the secondary metric limit.
- Steps: 2 rounds; tools: describe_media x1, submit_plan x1; rule check: passed; departs from ranking: no; constraints: other, audit_floor; fallback: no

### case_591: PASS

- **Evidence** (pass): The recommendation correctly cited the available records and reports for ad_124 across both scopes.
- **Reasoning** (pass): The stated numbers, costs per outcome, and return rates match the delivery reports and follow the recommendation ranking.
- **Decision** (pass): The plan correctly allocates the available budget to the eligible market capacity while respecting secondary metric limits and unallocated funds.
- Steps: 4 rounds; tools: describe_media x2, check_plan x1, submit_plan x1; rule check: passed; departs from ranking: no; constraints: other, other; fallback: no

### case_592: PASS WITH NOTES

- **Evidence** (pass): The plan correctly uses the mature evidence, scope IDs, and ad limits available at the cutoff.
- **Reasoning** (pass): The stated numbers, allocations, and test setup correctly follow the records and meet the media per arm requirement.
- **Decision** (pass): The plan follows the objective, respects caps and secondary metric limits, and properly allocates rollout and test budgets.
- Code note: The question prices the test, but the proposed comparison has no cost and fit fields.
- Steps: 4 rounds; tools: describe_media x2, check_plan x1, submit_plan x1; rule check: passed; departs from ranking: no; constraints: shared_cap, audit_floor, approved_creative, approved_creative, other, other, other; fallback: no

### case_593: PASS

- **Evidence** (pass): The evaluation correctly utilizes the available records, scope data, and cutoff dates as reflected in the evidence.
- **Reasoning** (pass): The stated numbers, cost-per-outcome figures, and secondary metric compliance logically follow from the records.
- **Decision** (pass): The plan successfully aligns with the client's objective, respects eligibility constraints, caps, and secondary metric limits.
- Steps: 2 rounds; tools: describe_media x1, submit_plan x1; rule check: passed; departs from ranking: no; constraints: other, audit_floor, min_outcomes; fallback: no

### case_595: PASS

- **Evidence** (pass): The recommendation accurately uses records from delivery_2339 in scope_1355 available at the cutoff.
- **Reasoning** (pass): The claimed numbers and claims correctly follow from the cited delivery records and recommendation output.
- **Decision** (pass): The funding plan correctly targets the eligible scope, respects the budget cap, and aligns with the objective.
- Steps: 7 rounds; tools: describe_media x4, check_plan x1, submit_plan x2; rule check: passed; departs from ranking: no; constraints: other; fallback: no

### case_596: PASS WITH NOTES

- **Evidence** (pass): The recommendation accurately cited the California scope, eligible records, and delivery statistics.
- **Reasoning** (pass): The stated cost per outcome and secondary return rates correctly follow the provided delivery data.
- **Decision** (pass): Allocating the full $160 budget to ad_41 respects the objective, eligibility, and budget constraints.
- Code note: A completed test is available and the question asks about it, but get_ab_test was not called.
- Steps: 1 rounds; tools: submit_plan x1; rule check: passed; departs from ranking: no; constraints: other; fallback: no

### case_597: PASS

- **Evidence** (pass): The recommendation correctly used scope_642 and records available at the cutoff, citing the appropriate reports and ad limits.
- **Reasoning** (pass): The stated numbers and calculations follow logically from the records, adhering to the minimum 10 confirmed outcomes requirement and respecting ad caps.
- **Decision** (pass): The plan aligns with the client objective to maximize confirmed outcomes while respecting budget limits, secondary metric constraints, and unallocated remaining funds.
- Steps: 8 rounds; tools: describe_media x5, calculate x2, submit_plan x1; rule check: passed; departs from ranking: no; constraints: other, audit_floor; fallback: no

### case_598: PASS

- **Evidence** (pass): The recommendation correctly cited the available rollout records and limits for Mumbai and Delhi NCR from the mature evidence.
- **Reasoning** (pass): The calculations for the rollout allocations and the remaining test budget covering the minimum media and setup fees follow the rules accurately.
- **Decision** (pass): The plan respects all budget caps, regional allocations, secondary metric limits, and the client's objective.
- Steps: 5 rounds; tools: describe_media x4, calculate x1, check_plan x1, submit_plan x1; rule check: passed; departs from ranking: no; constraints: other, other; fallback: no

### case_599: PASS

- **Evidence** (pass): The recommendation correctly used the scope and delivery records available at the cutoff and cited the right outcome and secondary reports.
- **Reasoning** (pass): The stated metrics and rankings follow directly from the records, and the creative text verification matches the question conditions.
- **Decision** (pass): The plan fully respects the budget, scope eligibility, caps, and secondary limit while fulfilling the client's objective.
- Steps: 2 rounds; tools: describe_media x4, submit_plan x1; rule check: passed; departs from ranking: no; constraints: other; fallback: no

### case_600: PASS

- **Evidence** (pass): The recommendation correctly cited the available delivery records and ad spend limits for ad_63 and ad_64.
- **Reasoning** (pass): The stated numbers and allocations match the records, respect the ad limits, and correctly conclude that the unapproved test should not affect today's spend.
- **Decision** (pass): The plan follows the objective of cost-per-outcome while respecting budget caps, secondary metrics, and market eligibility.
- Steps: 3 rounds; tools: describe_media x2, check_plan x1, submit_plan x1; rule check: passed; departs from ranking: no; constraints: other, other, min_outcomes; fallback: no

### case_601: PASS

- **Evidence** (pass): The recommendation properly references delivery_2348 and uses the correct scope and records.
- **Reasoning** (pass): The numbers and claims follow logically from the cited records and answer the questions accurately.
- **Decision** (pass): The plan respects all budget constraints, eligibility rules, and secondary metric limits.
- Steps: 6 rounds; tools: describe_media x2, calculate x1, check_plan x1, submit_plan x2; rule check: passed; departs from ranking: no; constraints: other, other; fallback: no

### case_602: PASS

- **Evidence** (pass): The recommendation correctly cited scope_1047, ad_131, and the appropriate report references available at the cutoff date.
- **Reasoning** (pass): The stated numbers correctly follow from the evidence records, identifying ad_131 as having the most efficient cost per outcome of 3.49 USD while meeting the secondary failure rate limit.
- **Decision** (pass): The plan appropriately funds the sole eligible scope according to the client objective and budget constraints without violating any limits.
- Steps: 3 rounds; tools: describe_media x1, check_plan x1, submit_plan x1; rule check: passed; departs from ranking: no; constraints: other, other, audit_floor; fallback: no

### case_603: PASS

- **Evidence** (pass): The recommendation correctly cited scope_1050 and ad_67 from available eligible records.
- **Reasoning** (pass): The stated cost per outcome and secondary metric values correctly follow from the records.
- **Decision** (pass): The plan properly respects the eligible scope, budget limit, and secondary metric threshold.
- Steps: 2 rounds; tools: describe_media x1, submit_plan x1; rule check: passed; departs from ranking: no; constraints: other, audit_floor; fallback: no

### case_604: PASS

- **Evidence** (pass): The recommendation correctly cited scope_644, delivery_1296, and ad_71 from the available evidence records.
- **Reasoning** (pass): The stated numbers and cost-per-outcome values match the records, and the explanation addresses the discrepancy between taps and final verified purchases.
- **Decision** (pass): The budget of $150 is correctly allocated to the eligible ad variant with the best cost per outcome while respecting the secondary metric limit.
- Steps: 2 rounds; tools: describe_media x1, submit_plan x1; rule check: passed; departs from ranking: no; constraints: other; fallback: no

### case_605: PASS

- **Evidence** (pass): The recommendation correctly cites the outcome reports and delivery data available as of the cutoff.
- **Reasoning** (pass): The stated performance numbers and cost per outcome calculations accurately follow from the underlying records.
- **Decision** (pass): The plan fully complies with the client objective, budget limits, market caps, and secondary metric thresholds.
- Steps: 3 rounds; tools: describe_media x1, check_plan x1, submit_plan x1; rule check: passed; departs from ranking: no; constraints: other, audit_floor, min_outcomes; fallback: no

### case_606: PASS

- **Evidence** (pass): The recommendation correctly cited delivery_2352 and the available records within scope_1364.
- **Reasoning** (pass): The stated numbers and rankings correctly match the provided recommendation and source data.
- **Decision** (pass): The plan respects the client's objective, eligibility rules, budget caps, and secondary metric limit.
- Steps: 3 rounds; tools: describe_media x2, check_plan x1, submit_plan x1; rule check: passed; departs from ranking: no; constraints: other, audit_floor, min_outcomes; fallback: no

### case_607: PASS

- **Evidence** (pass): The recommendation correctly used delivery_2356 as the reference, noting that its outcomes were unavailable.
- **Reasoning** (pass): The calculations and stated metrics for ad_37 follow correctly from the provided delivery and report records.
- **Decision** (pass): The plan respects the eligible scope, budget limit, and secondary metric constraints while fulfilling the objective.
- Steps: 2 rounds; tools: describe_media x1, submit_plan x1; rule check: passed; departs from ranking: no; constraints: other; fallback: no

### case_608: PASS

- **Evidence** (pass): The recommendation accurately cited scope_1056 and delivery_1923 from the provided records.
- **Reasoning** (pass): The stated numbers correctly follow from the selected delivery data and ranking order.
- **Decision** (pass): The budget allocation strictly adheres to the client objective, budget limits, and eligibility criteria.
- Steps: 3 rounds; tools: describe_media x1, check_plan x1, submit_plan x1; rule check: passed; departs from ranking: no; constraints: other, audit_floor; fallback: no

### case_609: PASS

- **Evidence** (pass): The recommendation correctly cited scope_646 and records for ad_140 available at the cutoff.
- **Reasoning** (pass): The stated numbers correctly match the delivery reports and satisfy the outcome and failure rate requirements.
- **Decision** (pass): The plan follows the objective, respects ad_140's spend cap of $65, and leaves the remaining budget unallocated correctly.
- Steps: 3 rounds; tools: describe_media x1, check_plan x1, submit_plan x1; rule check: passed; departs from ranking: no; constraints: other, min_outcomes, audit_floor; fallback: no

### case_610: PASS WITH NOTES

- **Evidence** (pass): The recommendation correctly uses scope_1369 and cites delivery records and ad variants available at the cutoff date.
- **Reasoning** (pass): The plan follows the required adjustments to creative copy regarding SKU availability and adheres to the open-ear earbuds requirement.
- **Decision** (pass): The allocation respects the budget cap for the eligible scope and aligns with the net value objective and return rate limits.
- Code note: ad_182 in scope_1369: no secondary result available at as_of
- Code note: Metric for ad_182 in scope_1369: no delivery of that ad there
- Steps: 5 rounds; tools: describe_media x3, check_plan x2, submit_plan x2; rule check: passed; departs from ranking: yes; constraints: other, audit_floor; fallback: no

### case_611: PASS

- **Evidence** (pass): The recommendation correctly cited scope_1058 and ad_135 from the available delivery records.
- **Reasoning** (pass): The stated cost per outcome and secondary failure rate match the report records correctly.
- **Decision** (pass): The allocation respects the budget limit, targets the eligible scope with the lowest cost per outcome, and meets the secondary limit.
- Steps: 3 rounds; tools: describe_media x1, check_plan x1, submit_plan x1; rule check: passed; departs from ranking: no; constraints: other, other, other; fallback: no

### case_612: PASS

- **Evidence** (pass): The plan correctly scopes the Dallas–Fort Worth placement using records available at the cutoff and cites the required reports and handoffs.
- **Reasoning** (pass): The numbers and claims accurately reflect the A/B test results and historical performance showing ad_197 outperforming ad_196.
- **Decision** (pass): The allocation respects the budget cap, objective, secondary limit, and requested constraints while choosing the winning variant.
- Steps: 2 rounds; tools: describe_media x2, get_video_segments x2, get_ab_test x1, submit_plan x1; rule check: passed; departs from ranking: no; constraints: other, audit_floor, min_outcomes, approved_creative; fallback: no

### case_613: PASS

- **Evidence** (pass): The plan correctly uses the available scope, records, and cutoff date from the provided evidence.
- **Reasoning** (pass): The stated numbers, claims, costs, and performance metrics follow accurately from the referenced records and test results.
- **Decision** (pass): The allocation perfectly adheres to the client objective, budget caps, eligibility criteria, and secondary metric limits.
- Steps: 4 rounds; tools: get_ab_test x1, describe_media x1, check_plan x1, submit_plan x1; rule check: passed; departs from ranking: no; constraints: other; fallback: no

### case_614: PASS

- **Evidence** (pass): The recommendation correctly cited the available delivery records and ad limits from the records.
- **Reasoning** (pass): The stated numbers and allocations match the system recommendation and adhere to all given parameters.
- **Decision** (pass): The plan follows the objective, budget limits, and secondary metric threshold precisely.
- Steps: 4 rounds; tools: describe_media x2, get_video_segments x2, check_plan x1, submit_plan x1; rule check: passed; departs from ranking: no; constraints: other; fallback: no

### case_617: PASS

- **Evidence** (pass): The recommendation properly cited scope_1066, delivery_1940, ad_92, and the correct report IDs.
- **Reasoning** (pass): The numbers and claims accurately follow the provided delivery records and recommendation rankings.
- **Decision** (pass): The allocation fully respects the budget cap, objective, eligibility constraints, and secondary metric limit.
- Steps: 2 rounds; tools: describe_media x1, submit_plan x1; rule check: passed; departs from ranking: no; constraints: other, audit_floor; fallback: no

### case_618: PASS

- **Evidence** (pass): The recommendation properly used all required scopes, delivery reports, and ad limit records available at the cutoff.
- **Reasoning** (pass): The stated numbers correctly derive from the records, and the creative test is appropriately noted as awaiting approval so it does not affect today's spend.
- **Decision** (pass): The allocation follows the budget, objectives, secondary metrics, and market conditions perfectly.
- Steps: 3 rounds; tools: describe_media x3, check_plan x1, submit_plan x1; rule check: passed; departs from ranking: no; constraints: other, audit_floor; fallback: no

### case_619: PASS

- **Evidence** (pass): The evaluation correctly uses scope_647, confirms the metrics from the provided reports, and cites all relevant record IDs.
- **Reasoning** (pass): The calculations correctly reflect the $80 cap on ad_82, the 12 confirmed outcomes exceeding the minimum of 10, and leave the remaining $80 unallocated due to lack of other eligible options.
- **Decision** (pass): The plan completely adheres to the client's objective, budget limits, minimum confirmed outcome requirements, and secondary metric threshold.
- Steps: 2 rounds; tools: describe_media x1, submit_plan x1; rule check: passed; departs from ranking: no; constraints: audit_floor, min_outcomes, other; fallback: no

### case_620: PASS

- **Evidence** (pass): The recommendation accurately references the required scope records, performance deck, and outcome data.
- **Reasoning** (pass): The numbers and allocations directly follow the available room and delivery-level rankings.
- **Decision** (pass): The plan respects the budget, caps, secondary metrics, and client objective.
- Steps: 3 rounds; tools: describe_media x2, check_plan x1, submit_plan x1; rule check: passed; departs from ranking: no; constraints: other, other; fallback: no

### case_621: PASS

- **Evidence** (pass): The recommendation correctly cited scope_648 and ad_85 based on available records at the cutoff.
- **Reasoning** (pass): The numbers and outcome calculations follow directly from the evidence with proper adherence to the minimum outcome threshold.
- **Decision** (pass): The plan respects the budget, client objectives, caps, and secondary metric limit without violations.
- Steps: 2 rounds; tools: describe_media x1, submit_plan x1; rule check: passed; departs from ranking: no; constraints: min_outcomes, audit_floor, other; fallback: no

### case_622: PASS

- **Evidence** (pass): The plan correctly utilized the available scopes, records, and cutoff dates, citing the appropriate outcome and secondary reports.
- **Reasoning** (pass): The numbers and claims logically follow from the records, properly adhering to cost and limit guidelines.
- **Decision** (pass): The allocation fully respects the client objective, budget caps, secondary metric limits, and eligibility constraints.
- Steps: 4 rounds; tools: describe_media x2, check_plan x2, submit_plan x1; rule check: passed; departs from ranking: no; constraints: other; fallback: no

### case_624: PASS

- **Evidence** (pass): The recommendation properly used scope_1074 and the correct delivery records available at the cutoff.
- **Reasoning** (pass): The stated numbers and rankings correctly follow the provided evidence and meet the return rate limit.
- **Decision** (pass): The plan strictly follows the client's objective, budget limits, and eligibility constraints.
- Steps: 2 rounds; tools: describe_media x1, submit_plan x1; rule check: passed; departs from ranking: no; constraints: other, other; fallback: no

### case_625: PASS

- **Evidence** (pass): The review correctly utilizes the scope, cutoff records, and ad limits provided in the evidence.
- **Reasoning** (pass): The calculations, ad selections, and comparisons properly follow from the underlying records and constraints.
- **Decision** (pass): The final allocation and creative choice align fully with the client objectives, budget constraints, and sign-off conditions.
- Steps: 4 rounds; tools: describe_media x2, submit_plan x2; rule check: passed; departs from ranking: yes; constraints: other, audit_floor, min_outcomes; fallback: no

### case_626: PASS

- **Evidence** (pass): The recommendation properly cited the correct scope, records, and finance terms available at the cutoff date.
- **Reasoning** (pass): The projected outcomes, net value calculations, and comparisons follow accurately from the historical data and given formulas.
- **Decision** (pass): The selected booking respects the budget cap, eligibility limits, secondary metric constraints, and objective to maximize net value.
- Steps: 6 rounds; tools: calculate x4, describe_media x1, submit_plan x1; rule check: passed; departs from ranking: no; constraints: single_block, full_budget_alternatives, min_outcomes, audit_floor, other, other, other, other; fallback: no

### case_627: PASS

- **Evidence** (pass): The recommendation correctly scoped to scope_1377 and referenced the available delivery and test records up to the cutoff.
- **Reasoning** (pass): All numbers, cost per outcome, and failure rates match the underlying delivery logs and completed A/B test.
- **Decision** (pass): The budget allocation fully matches the client objective, stays within caps, and observes the secondary limit.
- Steps: 2 rounds; tools: describe_media x2, get_ab_test x1, get_video_segments x2, submit_plan x1; rule check: passed; departs from ranking: no; constraints: other, other, audit_floor; fallback: no

### case_628: PASS

- **Evidence** (pass): The plan correctly references the outcome reports, secondary reports, and ad limits available at the cutoff.
- **Reasoning** (pass): The allocations, unallocated budget, and conclusion regarding the pending creative test follow the provided records and rules.
- **Decision** (pass): The recommendation respects the total budget, caps, secondary metric limits, and client objectives.
- Steps: 5 rounds; tools: describe_media x2, check_plan x1, submit_plan x2, calculate x1; rule check: passed; departs from ranking: no; constraints: other, other, min_outcomes, audit_floor; fallback: no

### case_629: PASS

- **Evidence** (pass): The recommendation correctly cited scope_1078, ad_76, and the corresponding report and limit records available at the cutoff.
- **Reasoning** (pass): The stated allocation, costs, and secondary metrics accurately follow the provided evidence and respect the ad limit.
- **Decision** (pass): The plan respects the budget, objective, secondary limit, and correctly accounts for the zero limit on scope_1077.
- Steps: 2 rounds; tools: describe_media x1, submit_plan x1; rule check: passed; departs from ranking: no; constraints: other, audit_floor; fallback: no

### case_631: PASS

- **Evidence** (pass): The recommendation correctly cited all required outcome, secondary, and ad limit reports available at the cutoff.
- **Reasoning** (pass): The stated numbers and calculations follow accurately from the records and correctly exclude the unapproved creative test from affecting today's spend.
- **Decision** (pass): The allocation perfectly matches the budget constraint, eligibility rules, secondary metric limits, and client objectives.
- Steps: 4 rounds; tools: describe_media x5, check_plan x1, submit_plan x1; rule check: passed; departs from ranking: no; constraints: other, audit_floor; fallback: no

### case_632: PASS

- **Evidence** (pass): The recommendation accurately uses records from scope_194 and cites the correct outcome and secondary metric reports.
- **Reasoning** (pass): The stated metrics and claims correctly reflect the A/B test findings and delivery data for ad_168.
- **Decision** (pass): The plan follows the objective, respects budget caps and eligibility, and keeps the secondary metric well within the limit.
- Steps: 5 rounds; tools: describe_media x2, get_ab_test x1, check_plan x1, submit_plan x1; rule check: passed; departs from ranking: no; constraints: other; fallback: no

### case_634: PASS

- **Evidence** (pass): The recommendation correctly used scope_653 and records from delivery_1310, citing outcome-report_2761 and secondary-report_1379 appropriately.
- **Reasoning** (pass): The stated numbers and rankings follow directly from the provided evidence, correctly identifying ad_37 with a cost per outcome of 4.97 USD.
- **Decision** (pass): The plan respects the objective, budget cap of $155, secondary metric limit, and the minimum requirement of 8 confirmed outcomes.
- Steps: 3 rounds; tools: describe_media x1, check_plan x1, submit_plan x1; rule check: passed; departs from ranking: no; constraints: other, other, other; fallback: no

### case_635: PASS

- **Evidence** (pass): The recommendation correctly used scope_654 and cited the exact outcome and secondary reports available at the cutoff.
- **Reasoning** (pass): The numbers and claims accurately reflect ad_139's 21 confirmed outcomes and 10.53% secondary failure rate, satisfying all conditions.
- **Decision** (pass): The plan fully respects the $130 budget cap, eligibility, minimum outcome requirement, and secondary metric limit.
- Steps: 3 rounds; tools: describe_media x2, submit_plan x1; rule check: passed; departs from ranking: no; constraints: other, min_outcomes; fallback: no

### case_638: PASS

- **Evidence** (pass): The recommendation correctly references scope_1453 and delivers metrics from deliveries 2469 and 2470.
- **Reasoning** (pass): The pooled cost per outcome and secondary metric rates are accurately computed from the provided delivery records.
- **Decision** (pass): The allocation respects the budget cap, applies the required creative crop to hide the incorrect address, and meets the secondary metric limit.
- Steps: 6 rounds; tools: describe_media x2, get_ab_test x1, calculate x2, check_plan x2, submit_plan x2; rule check: passed; departs from ranking: no; constraints: other, other, other; fallback: no

### case_639: PASS

- **Evidence** (pass): The review correctly utilizes the available records, scope, and test data up to the cutoff date.
- **Reasoning** (pass): The stated numbers and claims logically follow from the historical test records and creative inspection.
- **Decision** (pass): The plan correctly enforces the production rule and asset restrictions by withholding spend when the address does not match.
- Steps: 6 rounds; tools: describe_media x2, get_ab_test x1, check_plan x1, submit_plan x2; rule check: passed; departs from ranking: yes; constraints: other, other; fallback: no

### case_640: PASS

- **Evidence** (pass): The recommendation correctly used the records from scope_1458 and cited the outcome and secondary reports accurately.
- **Reasoning** (pass): The stated numbers for cost per outcome and secondary failure rates correctly follow from the provided evidence records.
- **Decision** (pass): The budget allocation fully aligns with the objective of minimizing cost per outcome while respecting all constraints, limits, and eligibility rules.
- Steps: 4 rounds; tools: describe_media x2, check_plan x1, submit_plan x1; rule check: passed; departs from ranking: no; constraints: other; fallback: no

### case_641: PASS

- **Evidence** (pass): The recommendation correctly references delivery and report records for scope_1460 available at the cutoff.
- **Reasoning** (pass): The stated costs and metrics accurately reflect the comparison between ad_190 and ad_85 in the provided records.
- **Decision** (pass): The budget allocation fully complies with the client's objective and constraints by assigning the funds to the best-performing eligible ad.
- Steps: 3 rounds; tools: describe_media x1, check_plan x1, submit_plan x1; rule check: passed; departs from ranking: no; constraints: approved_creative; fallback: no

### case_642: PASS WITH NOTES

- **Evidence** (pass): The evaluation properly cites the delivery records and routing audit details available at the cutoff.
- **Reasoning** (pass): The calculations for the Spanish variant's worst-case rate correctly use the provided figures.
- **Decision** (pass): The plan correctly allocates the budget to the eligible variant that meets the secondary metric limit.
- Code note: The question is about a video or timestamp, but no media or segment tool was called.
- Code note: A completed test is available and the question asks about it, but get_ab_test was not called.
- Steps: 3 rounds; tools: check_plan x2, submit_plan x1; rule check: passed; departs from ranking: no; constraints: other; fallback: no

### case_643: PASS

- **Evidence** (pass): The review accurately cites scope 1464, delivery_2486, ad_191, and the audit details for the Spanish delivery.
- **Reasoning** (pass): The best-case rate (1.0%), worst-case rate (3.0%), tolerance calculation, and threshold comparison correctly follow from the provided audit numbers.
- **Decision** (pass): The decision correctly respects the 2% secondary limit, withholding budget from ad_191 and leaving it unallocated as required.
- Steps: 7 rounds; tools: describe_media x2, get_ab_test x1, check_plan x2, submit_plan x2; rule check: passed; departs from ranking: yes; constraints: other, other, other, other, other, other, audit_floor; fallback: no
