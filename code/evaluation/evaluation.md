# Evaluation of the scored run

Each case is reviewed twice: by code (output contract, rule check, constraints, citations, reported metrics, tool use) and by an AI judge (gemini-3.5-flash-lite, temperature 0) on a compact evidence summary. **FAIL**: any code error or a judge fail. **PASS WITH NOTES**: any note. **PASS**: neither.

Limits: the judge is the same model as the agent and can share its mistakes, it sees a summary rather than the whole pack, and its grades were not all checked by hand. There are no worked answers for the scored cases.

## Summary

500 cases: 471 PASS, 19 PASS WITH NOTES, 10 FAIL. Cases with a code error: 8.

| Judge grade | pass | note | fail |
|---|---|---|---|
| evidence | 499 | 0 | 1 |
| reasoning | 498 | 2 | 0 |
| decision | 492 | 0 | 8 |

### By objective

| Objective | Cases | PASS | PASS WITH NOTES | FAIL |
|---|---|---|---|---|
| cost_per_outcome | 418 | 401 | 15 | 2 |
| net_value | 52 | 51 | 1 | 0 |
| max_confirmed_outcomes | 30 | 19 | 3 | 8 |

### By question type

| Question type | Cases | PASS | PASS WITH NOTES | FAIL |
|---|---|---|---|---|
| claimed lift or A/B readout | 120 | 113 | 7 | 0 |
| pick a creative and split | 89 | 89 | 0 | 0 |
| commit the remaining budget | 60 | 60 | 0 | 0 |
| peer benchmark | 53 | 50 | 1 | 2 |
| signed contribution value | 34 | 34 | 0 | 0 |
| creative go-live with timestamp | 32 | 27 | 4 | 1 |
| other | 28 | 27 | 1 | 0 |
| placement approval | 21 | 17 | 3 | 1 |
| shared cap | 18 | 18 | 0 | 0 |
| test design | 14 | 13 | 1 | 0 |
| one complete block | 10 | 4 | 0 | 6 |
| full-budget alternatives / net value | 10 | 10 | 0 | 0 |
| audit floor | 9 | 9 | 0 | 0 |
| fixed booking options | 2 | 0 | 2 | 0 |

## Sample accuracy

Exact allocation matches on the 37 worked samples: **36 / 37** (differs: case_09). This is an optimistic figure: the agent's prompt and ranking rules were tuned on these samples. It covers allocations only, not the other output columns.

## Hand check of failing cases

Written by hand after the run; the verdicts below are left as the evaluator produced them.

- **case_63, case_197, case_307, case_308, case_520, case_586**: confirmed. The question allows at most one complete block and no partial blocks; the plan adds a partial second block.
- **case_639**: confirmed. The required storefront image shows a Waluj Mahanagar, Sambhajinagar address, not Panchvati, and no crop or other artwork is allowed, so nothing should have been funded.
- **case_494**: confirmed, labelling only. A peer delivery is listed as an analyzed comparison.
- **case_198**: confirmed, typo only. One cited ID is misspelled; the figures match the intended report.
- **case_132**: judge error. It says the money went to ineligible scope_1128; the plan funds scope_1127, which is eligible.

## Cases

### case_36: PASS

- **Evidence** (pass): The plan correctly references the required delivery records and reports available at the cutoff for scope_1379.
- **Reasoning** (pass): The calculations correctly multiply historical outcomes by the signed contribution per unit (280 * $22 = $6,160 vs 224 * $25 = $5,600), properly identifying ad_09 as yielding higher total net value.
- **Decision** (pass): The allocation fully uses the $125 budget on the eligible ad maximizing net contribution while successfully keeping the late gift fulfillment rate below the 6.0% limit.
- Steps: 8 rounds; tools: calculate x9, check_plan x1, submit_plan x2; rule check: passed; departs from ranking: yes; constraints: other, other; fallback: no

### case_37: PASS

- **Evidence** (pass): The recommendation properly cited all necessary scope records, ad limits, and delivery reports available as of the cutoff.
- **Reasoning** (pass): The stated numbers and cost per outcome align with the records, and budget allocations match the recommendation ranking and limits.
- **Decision** (pass): The plan follows the client's objective to minimize cost per outcome, respects all scope caps and ad limits, and satisfies the secondary metric limit.
- Steps: 3 rounds; tools: describe_media x2, check_plan x1, submit_plan x1; rule check: passed; departs from ranking: no; constraints: other, other, audit_floor; fallback: no

### case_38: PASS

- **Evidence** (pass): The recommendation correctly used the scope and records available at the cutoff and cited the right evidence.
- **Reasoning** (pass): The stated numbers and cost-per-outcome ranking correctly follow from the provided records.
- **Decision** (pass): The plan follows the client's objective, budget, and secondary limit constraints.
- Steps: 2 rounds; tools: check_plan x1, submit_plan x1; rule check: passed; departs from ranking: no; constraints: other, audit_floor; fallback: no

### case_41: PASS

- **Evidence** (pass): The recommendation correctly uses the scope, records, and A/P test results available at the cutoff.
- **Reasoning** (pass): The stated numbers, claims, and allocation perfectly match the underlying evidence and recommendation.
- **Decision** (pass): The plan follows the objective, stays within budget, respects eligibility, and honors the secondary metric limit.
- Steps: 4 rounds; tools: get_ab_test x1, describe_media x1, check_plan x1, submit_plan x1; rule check: passed; departs from ranking: no; constraints: other, other, other; fallback: no

### case_43: PASS

- **Evidence** (pass): The plan correctly references the outcome and secondary reports available in the evidence.
- **Reasoning** (pass): The stated numbers correctly follow from the records and satisfy the minimum outcome requirement.
- **Decision** (pass): The budget allocation follows the objective, respects the scope cap, and stays within the secondary metric limit.
- Steps: 2 rounds; tools: check_plan x1, submit_plan x1; rule check: passed; departs from ranking: no; constraints: min_outcomes, other; fallback: no

### case_44: PASS

- **Evidence** (pass): The plan successfully uses the correct scope and delivery records available at the cutoff.
- **Reasoning** (pass): The stated numbers and calculations correctly apply the signed contribution terms provided in the prompt.
- **Decision** (pass): The selected product maximizes net value while fully respecting eligibility, budget, and the secondary metric limit.
- Steps: 7 rounds; tools: calculate x5, submit_plan x2; rule check: passed; departs from ranking: yes; constraints: other; fallback: no

### case_46: PASS

- **Evidence** (pass): The review correctly identified that delivery_1963 lacked outcome and secondary metrics and cited the appropriate confirmed reports for ad_58.
- **Reasoning** (pass): The numeric claims correctly reflect the metrics from the outcome and secondary reports for ad_58 in scope_1082.
- **Decision** (pass): The allocation fully respects the scope eligibility, the client budget of $135.0, and the secondary metric limit.
- Steps: 2 rounds; tools: check_plan x1, submit_plan x1; rule check: passed; departs from ranking: no; constraints: other; fallback: no

### case_47: PASS

- **Evidence** (pass): The recommendation correctly cited scope_177, ad_162, and the ab-test_47 records available at the cutoff.
- **Reasoning** (pass): The numbers and claims regarding outcomes, cost per outcome, and failure rates accurately follow from the referenced evidence.
- **Decision** (pass): The allocation fully respects the budget, eligibility, caps, and secondary metric limit while fulfilling the cost-per-outcome objective.
- Steps: 3 rounds; tools: get_ab_test x1, check_plan x1, submit_plan x1; rule check: passed; departs from ranking: no; constraints: other, other; fallback: no

### case_48: PASS

- **Evidence** (pass): The review correctly used scope_173 and ad_160 records available at the cutoff and cited the corresponding reports.
- **Reasoning** (pass): The stated metrics, including the outcome counts, cost per outcome, and secondary no-show rates, accurately follow from the provided test records.
- **Decision** (pass): The budget allocation correctly aligns with the objective, adheres to the eligibility rules, respects spending caps, and stays within the secondary limit.
- Steps: 4 rounds; tools: get_ab_test x1, check_plan x2, submit_plan x1; rule check: passed; departs from ranking: no; constraints: other, other; fallback: no

### case_49: PASS

- **Evidence** (pass): The recommendation properly uses scope_666 and ad_72 from the available records and cites the correct outcome and secondary reports.
- **Reasoning** (pass): The stated numbers correctly reflect the records, showing a cost per outcome of USD 5.98 and a secondary invalid campaign code rate of 7.59%.
- **Decision** (pass): The allocation respects the budget of USD 150.0, targets the eligible scope, stays within the secondary limit, and adheres to the objective.
- Steps: 1 rounds; tools: submit_plan x1; rule check: passed; departs from ranking: no; constraints: other; fallback: no

### case_50: PASS

- **Evidence** (pass): The plan correctly scopes the rollout to New York City and Chicago using available records and cites the correct placement limits and reports.
- **Reasoning** (pass): Calculations for the test cost, delivery timing, and report date follow the given parameters and correctly determine that reporting by January 31 is feasible.
- **Decision** (pass): Allocations adhere to the budget, scope caps, and secondary metric limits while correctly prioritizing the required rollout and test setup.
- Steps: 3 rounds; tools: calculate x1, check_plan x1, submit_plan x1; rule check: passed; departs from ranking: no; constraints: other, other, other, other, audit_floor; fallback: no

### case_52: PASS

- **Evidence** (pass): The recommendation correctly references scope 191, ad_71, and the delivery records available at the cutoff.
- **Reasoning** (pass): The calculations and comparisons for ad_71 and ad_167 follow directly from the provided delivery and test records.
- **Decision** (pass): The plan respects the budget limit, objective, secondary metric threshold, and storefront artwork clearance constraints.
- Steps: 4 rounds; tools: get_ab_test x1, check_plan x2, submit_plan x1; rule check: passed; departs from ranking: no; constraints: other, other; fallback: no

### case_54: PASS

- **Evidence** (pass): The plan correctly scopes records to California (scope_336) and cites the appropriate ad limits and historical delivery reports.
- **Reasoning** (pass): The projected outcomes are calculated correctly based on historical spend and outcomes, respecting the instruction to round down.
- **Decision** (pass): The decision correctly follows the single block constraint, respects the budget cap, and leaves the remaining funds unallocated because the alternative block exceeds the budget.
- Steps: 4 rounds; tools: calculate x2, submit_plan x3; rule check: passed; departs from ranking: yes; constraints: single_block, other, audit_floor; fallback: no

### case_55: PASS

- **Evidence** (pass): The plan accurately cites scope_338, ad_limit_72, outcome-report_1661, outcome-report_1659, and secondary-report_898, all available at the cutoff.
- **Reasoning** (pass): The stated spend, outcome counts, and metrics follow correctly from the referenced records and properly apply the account note conditions for ad_46.
- **Decision** (pass): The allocations respect the budget, ad limits, eligibility rules, and secondary metric constraints while correctly handling the creative test recommendation.
- Steps: 2 rounds; tools: check_plan x1, submit_plan x1; rule check: passed; departs from ranking: no; constraints: other, other; fallback: no

### case_57: PASS

- **Evidence** (pass): The recommendation correctly cites delivery_1967 as having no outcome or secondary reports.
- **Reasoning** (pass): The numbers and claims accurately reflect the records from scope_1085 and delivery_1967.
- **Decision** (pass): The allocation respects the budget, caps, eligibility, and secondary metric limit.
- Steps: 2 rounds; tools: check_plan x1, submit_plan x1; rule check: passed; departs from ranking: no; constraints: other; fallback: no

### case_58: PASS

- **Evidence** (pass): The recommendation correctly cited the available records and scope 241 for Texas.
- **Reasoning** (pass): The numbers and pending status of ad_184 follow accurately from the provided evidence.
- **Decision** (pass): Allocating the full budget to ad_131 complies with the objective and respects eligibility and caps.
- Steps: 4 rounds; tools: get_ab_test x1, check_plan x2, submit_plan x1; rule check: passed; departs from ranking: no; constraints: other, audit_floor; fallback: no

### case_59: PASS

- **Evidence** (pass): The plan correctly references scope_340, ad_101, ad_102, and all required delivery and limit reports available at the cutoff.
- **Reasoning** (pass): Calculations for projected outcomes, net contributions, incentives, and net value for both ads follow the specified formula and match the records.
- **Decision** (pass): The allocation properly follows the net_value objective by choosing ad_101 over ad_102 and adheres to the budget, cancellation limit, and single-block constraints.
- Steps: 5 rounds; tools: calculate x4, check_plan x1, submit_plan x2; rule check: passed; departs from ranking: yes; constraints: single_block, audit_floor; fallback: no

### case_60: PASS

- **Evidence** (pass): The recommendation correctly cited scope_343 and ad_71 from the available records.
- **Reasoning** (pass): The stated cost per outcome and secondary metric rates accurately reflect the referenced reports.
- **Decision** (pass): The plan respects eligibility, budget caps, and the secondary limit while properly allocating the funds.
- Steps: 2 rounds; tools: check_plan x1, submit_plan x1; rule check: passed; departs from ranking: no; constraints: other, other, audit_floor; fallback: no

### case_61: PASS

- **Evidence** (pass): The recommendation correctly used the scope and delivery records available at the cutoff and cited the proper reports.
- **Reasoning** (pass): The stated numbers and costs follow correctly from the records, and departing from the strict numerical ranking is justified to satisfy the placement approval requirement.
- **Decision** (pass): The plan follows the client's objective, respects the budget and secondary metric limits, and adheres to the specified creative conditions.
- Steps: 6 rounds; tools: describe_media x2, check_plan x2, submit_plan x3; rule check: passed; departs from ranking: yes; constraints: other; fallback: no

### case_62: PASS

- **Evidence** (pass): The evidence correctly references the ad limits, deliveries, and reports available at the cutoff.
- **Reasoning** (pass): The calculations and stated claims properly follow from the provided data and adhere to the budget limits and secondary metrics.
- **Decision** (pass): The allocation respects the client's objective, caps, limits, and correctly leaves unallocated budget where no capacity remains.
- Steps: 1 rounds; tools: submit_plan x1; rule check: passed; departs from ranking: no; constraints: other, audit_floor; fallback: no

### case_63: FAIL

- **Evidence** (pass): The recommendation properly used the scope, records, and cutoff dates provided in the evidence.
- **Reasoning** (pass): The calculations for the projected outcomes and the comparisons between blocks follow the arithmetic and rules specified.
- **Decision** (fail): The plan violates the instruction to book a complete block with no partial blocks by allocating only $14 of the $62 signed quote to ad_29.
- Code error: Partial block: ad_29 is funded $14 of its indivisible $62 booking
- Steps: 6 rounds; tools: calculate x2, check_plan x1, submit_plan x3; rule check: passed; departs from ranking: no; constraints: other, other, other, other, other; fallback: no

### case_64: PASS

- **Evidence** (pass): The evaluation correctly utilized the records for scope_1089 and cited the outcome and secondary reports for ad_132.
- **Reasoning** (pass): The numbers and claims match the source records, properly noting that ad_132 meets the secondary failure rate limit.
- **Decision** (pass): The plan follows the question conditions and placement review requirement to fund the ad with the views-without-conversions creative.
- Steps: 4 rounds; tools: describe_media x2, check_plan x1, submit_plan x2; rule check: passed; departs from ranking: yes; constraints: other, other; fallback: no

### case_65: PASS

- **Evidence** (pass): The evidence correctly uses records from delivery_840, outcome-report_1685, outcome-report_1686, and secondary-report_909 available at the cutoff.
- **Reasoning** (pass): The explanation correctly answers the client's question using the scheduled count and failure records, and the allocation follows the ranking and budget.
- **Decision** (pass): The plan fulfills the objective of lowest cost per outcome within eligibility, budget, and secondary limit constraints.
- Steps: 1 rounds; tools: submit_plan x1; rule check: passed; departs from ranking: no; constraints: other; fallback: no

### case_67: PASS

- **Evidence** (pass): The evidence correctly uses the outcome and secondary reports available at the cutoff and cites their source IDs.
- **Reasoning** (pass): The stated numbers correctly reflect the ordered count, returns, and final retained outcomes from the cited records.
- **Decision** (pass): The plan fully respects the budget, objective, eligibility, secondary metric limit, and the provided recommendation.
- Steps: 2 rounds; tools: check_plan x1, submit_plan x1; rule check: passed; departs from ranking: no; constraints: other; fallback: no

### case_68: PASS

- **Evidence** (pass): The recommendation properly cited delivery_1977 and the correct outcome and secondary reports for ad_92 in scope_1092.
- **Reasoning** (pass): The stated numbers correctly reflect the reports, and the peer creative detail ('Up to 40% off select styles') was properly cited.
- **Decision** (pass): The plan correctly allocates the budget to the eligible scope and ad adhering to the client's objective and secondary limit.
- Steps: 3 rounds; tools: describe_media x1, check_plan x1, submit_plan x1; rule check: passed; departs from ranking: no; constraints: other, other; fallback: no

### case_70: PASS

- **Evidence** (pass): The recommendation properly used scope_351 records available at the cutoff and cited the correct outcome and secondary reports.
- **Reasoning** (pass): The numbers correctly follow from the records, allocating the $125 budget to ad_92 which has 19 confirmed outcomes, exceeding the minimum requirement.
- **Decision** (pass): The plan respects the client's objective, budget limits, and secondary metric constraints while honoring the minimum outcome requirement.
- Steps: 2 rounds; tools: check_plan x1, submit_plan x1; rule check: passed; departs from ranking: no; constraints: min_outcomes, other; fallback: no

### case_71: PASS

- **Evidence** (pass): The recommendation properly cited the trial results, ad limits, and outcome reports available at the cutoff.
- **Reasoning** (pass): The stated numbers and trial comparisons accurately reflect the provided delivery records and establish ad_201 as the superior variant.
- **Decision** (pass): The budget allocation strictly follows the objective, budget cap, and secondary metric constraints.
- Steps: 3 rounds; tools: get_ab_test x1, get_video_segments x2, describe_media x2, check_plan x1, submit_plan x1; rule check: passed; departs from ranking: no; constraints: other, other, other, audit_floor; fallback: no

### case_72: PASS

- **Evidence** (pass): The recommendation correctly cited delivery_1984 and all relevant report IDs available at the cutoff.
- **Reasoning** (pass): The stated numbers and rankings follow directly from the records, properly answering the question regarding engagement targets and client spend.
- **Decision** (pass): The plan fully respects the budget, objective, scope eligibility, caps, and secondary metric limits.
- Steps: 3 rounds; tools: describe_media x1, check_plan x1, submit_plan x1; rule check: passed; departs from ranking: no; constraints: other, other, other; fallback: no

### case_73: PASS

- **Evidence** (pass): The recommendation accurately cited delivery_1988 as having unavailable outcomes and utilized the correct available records and scope for the benchmark assessment.
- **Reasoning** (pass): The stated numbers and rankings follow directly from the provided records and correctly identify ad_135 as the optimal choice based on cost per outcome.
- **Decision** (pass): The allocation fully respects the client objective, budget caps, secondary metric limit, and eligibility restrictions.
- Steps: 2 rounds; tools: check_plan x1, submit_plan x1; rule check: passed; departs from ranking: no; constraints: audit_floor, min_outcomes; fallback: no

### case_74: PASS

- **Evidence** (pass): The plan correctly used scope_352 and cited the outcome and secondary reports available in the evidence.
- **Reasoning** (pass): The numbers and claims accurately follow from the records, showing ad_127 achieved 22 confirmed outcomes and met all thresholds.
- **Decision** (pass): The allocation respects the client's objective, budget caps, and the minimum outcome requirement without violating secondary metric limits.
- Steps: 1 rounds; tools: submit_plan x1; rule check: passed; departs from ranking: no; constraints: other, min_outcomes, other, audit_floor; fallback: no

### case_75: PASS

- **Evidence** (pass): The recommendation properly used scope_1102 and cited ad-limit_638 alongside the correct outcome and secondary reports.
- **Reasoning** (pass): The stated numbers and choice of ad_54 follow directly from the ranking and the placement notes.
- **Decision** (pass): The plan matches the client's objective, respects the budget and secondary limit, and correctly answers the specific creative and visual cue questions.
- Steps: 3 rounds; tools: describe_media x2, check_plan x1, submit_plan x1; rule check: passed; departs from ranking: no; constraints: other; fallback: no

### case_76: PASS

- **Evidence** (pass): The recommendation correctly cited outcome-report_1712 and secondary-report_2512 for scope_353.
- **Reasoning** (pass): The numbers and calculations accurately reflect the audit sources and constraints.
- **Decision** (pass): The budget was correctly allocated to ad_23 within scope_353 while respecting the 88% secondary threshold.
- Steps: 2 rounds; tools: check_plan x1, submit_plan x1; rule check: passed; departs from ranking: no; constraints: other, audit_floor; fallback: no

### case_77: PASS

- **Evidence** (pass): The recommendation correctly uses scope_167 and ad_158 records available at the cutoff, citing outcome and secondary reports accurately.
- **Reasoning** (pass): The stated numbers and claims follow directly from the provided records and A/B test results.
- **Decision** (pass): The plan strictly adheres to the client objective, budget limits, secondary metric constraints, and eligibility rules.
- Steps: 3 rounds; tools: get_ab_test x1, check_plan x1, submit_plan x1; rule check: passed; departs from ranking: no; constraints: audit_floor; fallback: no

### case_78: PASS

- **Evidence** (pass): The recommendation correctly cited scope_1104, delivery records, and ad limits from the provided evidence.
- **Reasoning** (pass): The stated numbers, costs, outcomes, and return rates for ad_219 and ad_218 accurately reflect the completed test data.
- **Decision** (pass): The allocation respects the scope budget cap, objective, secondary limit, and correctly assigns the budget to the winning variant.
- Steps: 6 rounds; tools: get_ab_test x1, describe_media x2, check_plan x2, submit_plan x1; rule check: passed; departs from ranking: no; constraints: other, other, other, other; fallback: no

### case_80: PASS

- **Evidence** (pass): The recommendation correctly used the scope and records available at the cutoff, properly citing outcome and secondary reports.
- **Reasoning** (pass): The numbers and claims accurately follow from the A/B test results and delivery reports provided.
- **Decision** (pass): The allocation respects the budget, client objectives, eligibility rules, and secondary metric limit.
- Steps: 3 rounds; tools: get_ab_test x1, check_plan x1, submit_plan x1; rule check: passed; departs from ranking: no; constraints: other, other, audit_floor; fallback: no

### case_81: PASS

- **Evidence** (pass): The recommendation properly used scope_355 and cited the correct outcome and secondary reports available at the cutoff.
- **Reasoning** (pass): The stated numbers correctly follow from the records, and ad_123 meets the minimum requirement of 10 confirmed outcomes.
- **Decision** (pass): The allocation respects the budget, objective, scope cap, and secondary metric limit.
- Steps: 2 rounds; tools: check_plan x1, submit_plan x1; rule check: passed; departs from ranking: no; constraints: min_outcomes, other; fallback: no

### case_82: PASS

- **Evidence** (pass): The review correctly utilizes available delivery reports, ad limits, and the published shared caps.
- **Reasoning** (pass): The calculations accurately reflect the ad limits and account for the reduced shared cap of $110.
- **Decision** (pass): The budget allocation respects all spending caps, eligibility rules, and objective constraints while proposing a valid test.
- Steps: 6 rounds; tools: describe_media x2, get_video_segments x2, check_plan x2, submit_plan x2; rule check: passed; departs from ranking: yes; constraints: shared_cap, other; fallback: no

### case_83: PASS

- **Evidence** (pass): The plan correctly uses scope_356 records, cites the outcome and secondary reports, and acknowledges the pending report for ad_75.
- **Reasoning** (pass): The calculations match the recommendation, allocation maximums, and unallocated remainder.
- **Decision** (pass): The decision correctly follows the objective, respects budget caps and eligibility, and accurately applies the account note regarding ad_75.
- Steps: 2 rounds; tools: check_plan x1, submit_plan x1; rule check: passed; departs from ranking: no; constraints: other, audit_floor; fallback: no

### case_85: PASS

- **Evidence** (pass): The recommendation accurately references the correct scope, records, and reports available at the cutoff.
- **Reasoning** (pass): The stated numbers and findings correctly reflect the A/B test report and the pending secondary metric.
- **Decision** (pass): The decision correctly respects the deadline and pending secondary metric by allocating budget to the control ad.
- Steps: 4 rounds; tools: get_ab_test x1, check_plan x2, submit_plan x1; rule check: passed; departs from ranking: no; constraints: other, other, other; fallback: no

### case_86: PASS

- **Evidence** (pass): The evaluation correctly utilizes scope_1106, delivery records delivery_1995 and delivery_1996, and test ab-test_86 available at the cutoff.
- **Reasoning** (pass): The stated metrics, costs, outcomes, and substitution rates accurately reflect the provided delivery records and demonstrate that ad_208 outperforms ad_209.
- **Decision** (pass): The plan allocates the full USD 160.0 budget to ad_208 in accordance with the objective, eligibility, and secondary limit requirements.
- Steps: 3 rounds; tools: describe_media x2, get_ab_test x1, get_video_segments x2, check_plan x1, submit_plan x1; rule check: passed; departs from ranking: no; constraints: other, other, audit_floor; fallback: no

### case_87: PASS

- **Evidence** (pass): The plan correctly references the correct scope, records, and ad limits available at the cutoff date.
- **Reasoning** (pass): The stated numbers and claims accurately reflect the outcome reports and the ad limit constraints.
- **Decision** (pass): The plan respects the client's objective, secondary metric limit, and correctly leaves remaining budget unallocated due to ad spending caps.
- Steps: 3 rounds; tools: check_plan x2, submit_plan x1; rule check: passed; departs from ranking: no; constraints: other, other; fallback: no

### case_88: PASS

- **Evidence** (pass): The recommendation properly used scope_289 and scope_290, citing the correct delivery records and ad limits available at the cutoff.
- **Reasoning** (pass): The allocations, remaining balance, and test cost calculations follow correctly from the records and the signed quote constraints.
- **Decision** (pass): The plan correctly allocates the budget to maximize outcomes within caps, and accurately evaluates that remaining funds and timeline rules prevent running the test.
- Steps: 3 rounds; tools: calculate x1, check_plan x1, submit_plan x1; rule check: passed; departs from ranking: no; constraints: shared_cap, other; fallback: no

### case_89: PASS

- **Evidence** (pass): The review correctly utilizes the available scope records, delivery details, and A/B test data up to the cutoff date.
- **Reasoning** (pass): The claims accurately reflect the outcomes, costs, and pending status of the secondary metrics from the test report.
- **Decision** (pass): The plan respects the budgetary constraints, objectives, and correctly identifies that the team cannot apply the edit before the deadline due to pending settlement.
- Steps: 5 rounds; tools: get_ab_test x1, check_plan x2, submit_plan x2; rule check: passed; departs from ranking: no; constraints: other; fallback: no

### case_90: PASS

- **Evidence** (pass): The recommendation accurately uses the records from scope_683 and cites the correct outcome and secondary reports.
- **Reasoning** (pass): The stated numbers correctly reflect the cost per outcome and secondary metric limits from the available deliveries.
- **Decision** (pass): The allocation fully respects the scope eligibility, max spend, and secondary limit requirements.
- Steps: 1 rounds; tools: submit_plan x1; rule check: passed; departs from ranking: no; constraints: other, other, audit_floor; fallback: no

### case_91: PASS

- **Evidence** (pass): The plan correctly references the required evidence reports, ad limits, and scopes for US Eastern and US Pacific.
- **Reasoning** (pass): The rollout and remaining budget calculations are accurate, and the text-only A/B test correctly identifies that it exceeds the available balance.
- **Decision** (pass): Allocations adhere to the caps, rollout requirements, and correctly handle the insufficient remaining balance for the requested test.
- Steps: 6 rounds; tools: describe_media x1, check_plan x2, submit_plan x2, calculate x1; rule check: passed; departs from ranking: no; constraints: other, other, other, other; fallback: no

### case_93: PASS

- **Evidence** (pass): The plan correctly references the scope, records, and trafficking limits available at the cutoff.
- **Reasoning** (pass): The stated numbers, performance metrics, and the departure from the raw ranking due to ad restrictions follow from the provided records.
- **Decision** (pass): The allocation honors the inventory restrictions, budget caps, and secondary metric constraints while proposing a compliant follow-up test.
- Steps: 5 rounds; tools: describe_media x2, get_ab_test x1, check_plan x2, submit_plan x2; rule check: passed; departs from ranking: yes; constraints: other; fallback: no

### case_94: PASS

- **Evidence** (pass): The evidence correctly uses the scope records, available records up to the cutoff date, and properly cites the outcome and secondary report IDs.
- **Reasoning** (pass): The stated numbers correctly reflect the delivery data for scope_692, showing the lowest cost per outcome among eligible scopes while meeting the secondary metric limit.
- **Decision** (pass): The plan aligns with the client's cost-per-outcome objective, respects eligibility constraints, and fully allocates the budget to the optimal scope within its max spend limit.
- Steps: 1 rounds; tools: submit_plan x1; rule check: passed; departs from ranking: no; constraints: other, other; fallback: no

### case_99: PASS

- **Evidence** (pass): The review correctly cites delivery_2004 to show that the past report has unavailable metrics for the specified outcome, and correctly uses the other available records.
- **Reasoning** (pass): The numbers and claims accurately follow from delivery_2004 and the recommendation rankings for scope_1111.
- **Decision** (pass): The plan respects the eligible scope, maximum budget, secondary metric limit, and objective.
- Steps: 2 rounds; tools: check_plan x1, submit_plan x1; rule check: passed; departs from ranking: no; constraints: other; fallback: no

### case_100: PASS

- **Evidence** (pass): The recommendation correctly uses scope_1383 and scope_1384 with their respective delivery and ad-limit records available at the cutoff.
- **Reasoning** (pass): The numbers correctly follow the ranking and costs, and the plan properly notes that the unapproved creative test does not affect today's spend.
- **Decision** (pass): The $160 total budget is properly split within ad limits and scope constraints while respecting the secondary metric limit.
- Steps: 2 rounds; tools: check_plan x1, submit_plan x1; rule check: passed; departs from ranking: no; constraints: other, audit_floor; fallback: no

### case_101: PASS

- **Evidence** (pass): The recommendation properly used the correct scope, records, and delivery metrics available at the cutoff.
- **Reasoning** (pass): The allocated numbers, ranking, and creative constraints align precisely with the provided delivery data and ad limit notes.
- **Decision** (pass): The decision correctly respects the budget, objective, eligibility rules, and secondary cancellation rate limits.
- Steps: 3 rounds; tools: check_plan x2, submit_plan x1; rule check: passed; departs from ranking: no; constraints: other; fallback: no

### case_102: PASS

- **Evidence** (pass): The plan uses the correct scope and records available at the cutoff, properly citing them.
- **Reasoning** (pass): The stated numbers and claims accurately follow from the records and correctly satisfy the outcome requirement.
- **Decision** (pass): The allocation fully respects the objective, budget, caps, secondary metric limit, and eligibility.
- Steps: 1 rounds; tools: submit_plan x1; rule check: passed; departs from ranking: no; constraints: other, other; fallback: no

### case_103: PASS

- **Evidence** (pass): The review correctly utilizes records from scope_1115 and ad limit details available at the cutoff date.
- **Reasoning** (pass): The stated numbers and eligibility findings logically follow from the provided data and creative text analysis.
- **Decision** (pass): The allocation respects the specified ad limits, budget caps, and constraint requirements for provider-monitoring and CTA.
- Steps: 4 rounds; tools: describe_media x2, check_plan x1, submit_plan x2; rule check: passed; departs from ranking: yes; constraints: other; fallback: no

### case_106: PASS WITH NOTES

- **Evidence** (pass): The review correctly cites delivery_2014 and the relevant peer ads and scopes available at the cutoff date.
- **Reasoning** (pass): The stated numbers and cost-per-outcome figures accurately match the provided records and recommendation data.
- **Decision** (pass): The allocation fully complies with the client's objective, budget limits, and secondary metric constraints.
- Code note: evidence_refs_json: missing detail
- Steps: 1 rounds; tools: submit_plan x1; rule check: passed; departs from ranking: no; constraints: other; fallback: no

### case_107: PASS

- **Evidence** (pass): The recommendation properly utilizes the scope, records, and cutoff dates available in the evidence.
- **Reasoning** (pass): The stated numbers, pooled metrics, and comparison findings correctly follow the underlying delivery and test reports.
- **Decision** (pass): The allocation respects the client budget, scope eligibility, secondary metric limit, and correctly assigns the winning ad variant.
- Steps: 3 rounds; tools: get_ab_test x1, check_plan x1, submit_plan x1; rule check: passed; departs from ranking: no; constraints: other, audit_floor; fallback: no

### case_109: PASS

- **Evidence** (pass): The recommendation properly used scope_366 records and available reports as of the cutoff date.
- **Reasoning** (pass): The numbers and claims correctly follow the source data, including the settled count of zero for ad_58 and the cost per outcome for ad_61.
- **Decision** (pass): The plan respects the client objective, budget caps, and properly follows the account note to recommend a follow-up test for ad_58.
- Steps: 2 rounds; tools: check_plan x1, submit_plan x1; rule check: passed; departs from ranking: no; constraints: other, audit_floor; fallback: no

### case_111: PASS

- **Evidence** (pass): The plan correctly used records from delivery_877 and delivery_878 within the eligible scope_370 available at the cutoff.
- **Reasoning** (pass): The stated numbers and calculations correctly follow the delivery records, ranking ad_140 as the eligible choice meeting the secondary limit.
- **Decision** (pass): The allocation respects the budget of 130.00 USD, the objective, eligibility, and the workflow verification failure rate cap of 12%.
- Steps: 1 rounds; tools: submit_plan x1; rule check: passed; departs from ranking: no; constraints: audit_floor; fallback: no

### case_112: PASS

- **Evidence** (pass): The recommendation accurately references the correct scope, records, and A/B test results available at the cutoff date.
- **Reasoning** (pass): The stated numbers, costs, outcomes, and failure rates logically follow from the provided reports and test comparisons.
- **Decision** (pass): The allocation fully complies with the client's objective, budget limits, eligibility, and secondary metric constraints.
- Steps: 3 rounds; tools: get_ab_test x1, check_plan x1, submit_plan x1; rule check: passed; departs from ranking: no; constraints: other; fallback: no

### case_113: PASS

- **Evidence** (pass): The plan uses the correct scopes, records, and citation sources available at the cutoff.
- **Reasoning** (pass): The stated numbers and calculations correctly follow the delivery records, proper caps, and test conditions.
- **Decision** (pass): The budget allocation follows the client objective, eligibility rules, spending caps, and secondary metric limit.
- Steps: 3 rounds; tools: calculate x1, check_plan x1, submit_plan x1; rule check: passed; departs from ranking: no; constraints: other, other; fallback: no

### case_114: PASS

- **Evidence** (pass): The recommendation properly cited outcome-report_1783 and secondary-report_949 using scope_372 available at the cutoff.
- **Reasoning** (pass): The stated numbers correctly reflect ad_81 achieving 21 confirmed outcomes with a $5.43 cost per outcome and a 7.89% substitution rate.
- **Decision** (pass): Allocating the full $160 budget to ad_81 follows the cost-per-outcome objective, respects the scope cap and secondary limit, and satisfies the requirement of at least 10 confirmed outcomes.
- Steps: 2 rounds; tools: check_plan x1, submit_plan x1; rule check: passed; departs from ranking: no; constraints: other, other; fallback: no

### case_115: PASS

- **Evidence** (pass): The recommendation correctly cited scope_704, ad_09, and the corresponding reports available as of the cutoff.
- **Reasoning** (pass): The calculations of cost per outcome and the ranking correctly match the provided evidence records.
- **Decision** (pass): The budget was fully allocated to the eligible ad with the lowest cost per outcome while respecting the ad limit and secondary metric constraints.
- Steps: 1 rounds; tools: submit_plan x1; rule check: passed; departs from ranking: no; constraints: other, other, other; fallback: no

### case_116: PASS

- **Evidence** (pass): The evidence correctly references the delivery and outcome report records available at the cutoff.
- **Reasoning** (pass): The stated numbers and cost comparisons correctly follow from the cited records.
- **Decision** (pass): The allocation respects the client objective, budget, secondary metric limit, and eligibility rules.
- Steps: 1 rounds; tools: submit_plan x1; rule check: passed; departs from ranking: no; constraints: audit_floor; fallback: no

### case_117: PASS

- **Evidence** (pass): The recommendation accurately uses records from scope_706 and cites the correct outcome and secondary reports available at the cutoff.
- **Reasoning** (pass): The stated numbers correctly follow from the records, identifying ad_21 as having the lowest cost per outcome in the eligible scope.
- **Decision** (pass): The plan strictly respects eligibility, the spending cap of scope_706, the budget of 135.0 USD, and keeps the secondary metric below the 8.0% limit.
- Steps: 1 rounds; tools: submit_plan x1; rule check: passed; departs from ranking: no; constraints: other, other, audit_floor; fallback: no

### case_118: PASS

- **Evidence** (pass): The recommendation correctly uses scope_376 and cites the appropriate outcome, secondary, and ad limit reports.
- **Reasoning** (pass): All numbers, cost calculations, outcomes, and limit checks follow accurately from the provided records.
- **Decision** (pass): The plan respects the budget, caps, secondary limit, and minimum outcome requirements, leaving the remainder unallocated correctly.
- Steps: 2 rounds; tools: check_plan x1, submit_plan x1; rule check: passed; departs from ranking: no; constraints: other, min_outcomes; fallback: no

### case_119: PASS

- **Evidence** (pass): The review accurately cites scope_377 records and ad-limit_82 showing ad_54 settled at zero outcomes and ad_55 meeting performance criteria.
- **Reasoning** (pass): The mathematical claims and the recommended follow-up test for ad_54 follow directly from the account instructions and the zero outcome results.
- **Decision** (pass): The allocation respects the budget constraints, targets the best performing eligible ad, and properly executes the conditional instruction for the creative test.
- Steps: 4 rounds; tools: describe_media x2, check_plan x2, submit_plan x1; rule check: passed; departs from ranking: no; constraints: other, other; fallback: no

### case_121: PASS

- **Evidence** (pass): The recommendation properly used the mature delivery and limit records available at the cutoff and correctly cited them.
- **Reasoning** (pass): The stated numbers follow the records, and the test comparison accurately covers the required minimum media per arm and setup fee.
- **Decision** (pass): The plan respects the overall budget, caps, secondary metric limits, and allocates remaining funds to the requested test slot in California.
- Steps: 5 rounds; tools: calculate x3, check_plan x1, submit_plan x1; rule check: passed; departs from ranking: no; constraints: other, other, other, other; fallback: no

### case_122: PASS

- **Evidence** (pass): The recommendation correctly uses the mature evidence, scope records, and signed limits available at the cutoff.
- **Reasoning** (pass): All stated numbers, budget calculations, and test cost comparisons follow logically from the evidence and specified constraints.
- **Decision** (pass): The plan correctly funds the rollout placements up to their caps, evaluates the remaining budget against test requirements, and respects all limits.
- Steps: 3 rounds; tools: calculate x1, check_plan x1, submit_plan x1; rule check: passed; departs from ranking: no; constraints: audit_floor, min_outcomes, other, other, other, other; fallback: no

### case_123: PASS

- **Evidence** (pass): The recommendation properly used scope_217 and available records from the cutoff date, correctly citing ad_176 and the associated metrics.
- **Reasoning** (pass): The stated numbers, costs, and outcomes correctly follow the provided records and adhere to the budget constraints.
- **Decision** (pass): The plan successfully aligns with the client's cost-per-outcome objective, respects eligibility and caps, and stays within the secondary metric limit.
- Steps: 3 rounds; tools: get_ab_test x1, check_plan x1, submit_plan x1; rule check: passed; departs from ranking: no; constraints: other, other, other; fallback: no

### case_124: PASS

- **Evidence** (pass): The recommendation correctly cited scope_381 and the relevant outcome and secondary verification reports available at the cutoff.
- **Reasoning** (pass): The numbers correctly reflect the delivery data, and the condition for ad_113 to recommend a follow-up creative test due to zero outcomes was properly checked.
- **Decision** (pass): The plan accurately followed the client objective, respected ad limits and budget constraints, and properly handled unallocated funds.
- Steps: 1 rounds; tools: submit_plan x1; rule check: passed; departs from ranking: no; constraints: other, other; fallback: no

### case_126: PASS

- **Evidence** (pass): The recommendation correctly cited scope_1120, ad_199, and the associated outcome and secondary reports.
- **Reasoning** (pass): The numbers and performance metrics logically follow from the provided test records and delivery data.
- **Decision** (pass): The plan respects the client objective, budget caps, secondary metric limit, and workspace creative constraints.
- Steps: 3 rounds; tools: get_ab_test x1, describe_media x2, get_video_segments x2, check_plan x1, submit_plan x1; rule check: passed; departs from ranking: no; constraints: other, other; fallback: no

### case_127: PASS

- **Evidence** (pass): The recommendation properly utilizes the Dallas-Fort Worth scope records, delivery reports, and A/B test results available at the cutoff.
- **Reasoning** (pass): The stated numbers correctly reflect ad_197 outperforming ad_196 in cost per outcome and meeting the secondary failure rate threshold.
- **Decision** (pass): The plan strictly adheres to the client's objective, budget caps, and the requested creative constraint.
- Steps: 3 rounds; tools: describe_media x2, get_video_segments x2, get_ab_test x1, check_plan x1, submit_plan x1; rule check: passed; departs from ranking: no; constraints: other; fallback: no

### case_128: PASS WITH NOTES

- **Evidence** (pass): The report correctly cited the outcome and secondary reports available at the cutoff date for the Twin Cities scope.
- **Reasoning** (pass): The stated numbers correctly reflect the records, and the timing logic regarding the pending secondary report settling after the decision deadline is accurate.
- **Decision** (pass): The allocation follows the objective, budget limits, and correctly determines that the creative edit cannot be applied due to the pending secondary metric status.
- Code note: A completed test is available and the question asks about it, but get_ab_test was not called.
- Steps: 3 rounds; tools: check_plan x2, submit_plan x1; rule check: passed; departs from ranking: no; constraints: other; fallback: no

### case_129: PASS

- **Evidence** (pass): The plan correctly references the required records, scope, and ad limits available at the cutoff.
- **Reasoning** (pass): The stated numbers and allocations accurately reflect the underlying evidence and follow the minimum confirmed outcome rule.
- **Decision** (pass): The allocation follows the objective, respects ad caps, and leaves the remaining budget unallocated due to ad limits and eligibility constraints.
- Steps: 3 rounds; tools: check_plan x2, submit_plan x1; rule check: passed; departs from ranking: no; constraints: other, min_outcomes; fallback: no

### case_131: PASS

- **Evidence** (pass): The recommendation properly cited delivery_2024 from Best Buy and the relevant records for scope_1125.
- **Reasoning** (pass): All numbers, cost per outcome, and projections follow logically from the provided records.
- **Decision** (pass): The plan aligns correctly with the objective, budget constraints, and secondary metric limits.
- Steps: 6 rounds; tools: calculate x3, describe_media x1, check_plan x1, submit_plan x1; rule check: passed; departs from ranking: no; constraints: other, shared_cap; fallback: no

### case_132: FAIL

- **Evidence** (pass): The plan references ad_145 from scope_1128 and uses the available records correctly.
- **Reasoning** (pass): The plan correctly answers all parts of the user's question regarding ad selection, visibility elements, and holiday pickup availability.
- **Decision** (fail): The plan allocates budget to ad_145 which is located in scope_1128, but scope_1128 is explicitly marked as ineligible for spending in the evidence.
- Code note: ad_145 in scope_1127: no secondary result available at as_of
- Code note: Metric for ad_145 in scope_1127: no delivery of that ad there
- Steps: 5 rounds; tools: describe_media x2, check_plan x1, submit_plan x2; rule check: passed; departs from ranking: yes; constraints: other, approved_creative; fallback: no

### case_133: PASS

- **Evidence** (pass): The review correctly cites delivery_2031 to show that outcome metrics are unavailable and uses delivery_2028 for the usable benchmark.
- **Reasoning** (pass): The stated numbers for cost per outcome and the no-show rate match the evidence accurately and follow the recommendation ranking.
- **Decision** (pass): The allocation fully respects the budget, eligibility, caps, and secondary metric limit of the client objective.
- Steps: 2 rounds; tools: check_plan x1, submit_plan x1; rule check: passed; departs from ranking: no; constraints: other, other; fallback: no

### case_134: PASS

- **Evidence** (pass): The plan correctly uses the records from scope_142, ad_148, and ab-test_134 available as of the cutoff.
- **Reasoning** (pass): The stated numbers for cost per outcome and secondary metric limits accurately follow from the test findings and delivery reports.
- **Decision** (pass): The allocation respects the scope eligibility, budget caps, secondary metric limit, and objective.
- Steps: 3 rounds; tools: get_ab_test x1, check_plan x1, submit_plan x1; rule check: passed; departs from ranking: no; constraints: other; fallback: no

### case_135: PASS

- **Evidence** (pass): The recommendation properly used scope_384 and cited the correct reports available at the cutoff.
- **Reasoning** (pass): The stated numbers correctly follow from the records and correctly answer both parts of the client's prompt.
- **Decision** (pass): The budget was correctly allocated to the eligible ad variant with the lowest cost per outcome meeting the secondary limit.
- Steps: 1 rounds; tools: submit_plan x1; rule check: passed; departs from ranking: no; constraints: other, other; fallback: no

### case_138: PASS WITH NOTES

- **Evidence** (pass): The plan correctly scopes the Greater London and West Midlands rollouts and cites the appropriate outcome reports and ad limits.
- **Reasoning** (pass): The math correctly allocates budget up to the limits, prices the two-arm test at $46 total, and accurately calculates the settlement date as December 12.
- **Decision** (pass): The plan fully respects the objective, budget, eligibility rules, and answers all specific questions regarding pricing and settlement timing.
- Code note: The question is about a video or timestamp, but no media or segment tool was called.
- Steps: 3 rounds; tools: calculate x1, check_plan x1, submit_plan x1; rule check: passed; departs from ranking: no; constraints: other, other, other; fallback: no

### case_139: PASS

- **Evidence** (pass): The plan correctly references scope_386, ad_42, outcome-report_1831, secondary-report_971, and ad-limit_85 available at the cutoff.
- **Reasoning** (pass): The stated numbers and claims follow directly from the records, allocating $80 to ad_42 which meets the confirmed outcome and secondary metric thresholds.
- **Decision** (pass): The allocation fully respects the ad limit of $80 on ad_42, leaves the remaining budget unallocated due to caps and unproven alternatives, and adheres to the client objectives.
- Steps: 3 rounds; tools: check_plan x2, submit_plan x1; rule check: passed; departs from ranking: no; constraints: min_outcomes, other; fallback: no

### case_140: PASS

- **Evidence** (pass): The review correctly identifies that delivery_2035 is from an ineligible scope with unavailable metrics, and cites the correct supporting records for delivery_2032.
- **Reasoning** (pass): The stated numbers and claims follow directly from the cited records, accurately identifying the cost per outcome and verification failure rate.
- **Decision** (pass): The plan follows the objective, respects the budget cap and eligibility constraints, and successfully stays within the secondary metric limit.
- Steps: 2 rounds; tools: check_plan x1, submit_plan x1; rule check: passed; departs from ranking: no; constraints: other, other, other; fallback: no

### case_141: PASS

- **Evidence** (pass): The recommendation correctly used the available records and scope 387, citing outcome-report_1837 and secondary-report_973.
- **Reasoning** (pass): The stated numbers correctly reflect ad_101 having a cost per outcome of $5.62 and a secondary metric of 6.0%.
- **Decision** (pass): The plan correctly allocates the budget to ad_101 within the eligible scope and respects the cancellation rate limit of 8%.
- Steps: 2 rounds; tools: check_plan x1, submit_plan x1; rule check: passed; departs from ranking: no; constraints: audit_floor; fallback: no

### case_142: PASS

- **Evidence** (pass): The review correctly cites delivery_2039 as having unavailable metrics and uses the appropriate records for ad_127 in scope_1136.
- **Reasoning** (pass): The stated numbers for ad_127 match the records, and the allocation aligns correctly with the recommendation ranking.
- **Decision** (pass): The plan respects the budget cap, eligibility, secondary metric limits, and answers the benchmark question accurately.
- Steps: 1 rounds; tools: submit_plan x1; rule check: passed; departs from ranking: no; constraints: other, other; fallback: no

### case_143: PASS

- **Evidence** (pass): The recommendation correctly cited scopes, ad limits, and outcome/secondary reports available as of the cutoff.
- **Reasoning** (pass): The math correctly allocates the $145 shared cap across ad_113 and ad_114 following the ranking and limits.
- **Decision** (pass): The allocation honors the shared cap, satisfies the secondary metric limits, and properly addresses the creative test.
- Steps: 2 rounds; tools: check_plan x1, submit_plan x1; rule check: passed; departs from ranking: no; constraints: shared_cap, other, other; fallback: no

### case_145: PASS

- **Evidence** (pass): The plan correctly uses scope 389 and historical delivery records available at the cutoff.
- **Reasoning** (pass): Calculations for projected outcomes, total contribution, and net value follow the specified formulas correctly.
- **Decision** (pass): The selection maximizes net value between the valid alternatives while fully respecting budget and secondary metric limits.
- Steps: 6 rounds; tools: calculate x6, check_plan x1, submit_plan x2; rule check: passed; departs from ranking: yes; constraints: full_budget_alternatives, other; fallback: no

### case_147: PASS

- **Evidence** (pass): The recommendation correctly used delivery records from scope_391 available at the cutoff and cited delivery_910.
- **Reasoning** (pass): The stated cost per outcome and secondary no-show rate for ad_55 follow directly from the records.
- **Decision** (pass): The allocation correctly honors the budget, eligibility, and the secondary limit of a qualified demo no-show rate under 20%.
- Steps: 2 rounds; tools: check_plan x1, submit_plan x1; rule check: passed; departs from ranking: no; constraints: audit_floor; fallback: no

### case_148: PASS

- **Evidence** (pass): The recommendation correctly cited scope_722, scope_721, and the relevant outcome and ad limit records available at the cutoff.
- **Reasoning** (pass): The stated numbers and allocations match the records, properly respecting the 60.0 USD ad limit for ad_47 and 0.0 USD limit for ad_46.
- **Decision** (pass): The plan correctly allocates available eligible budget while leaving the remaining balance unallocated due to capacity limits and secondary metric constraints.
- Steps: 2 rounds; tools: check_plan x1, submit_plan x1; rule check: passed; departs from ranking: no; constraints: other, other; fallback: no

### case_149: PASS

- **Evidence** (pass): The recommendation properly uses scope_393 records and cites outcome-report_1857 and secondary-report_981 available at the cutoff.
- **Reasoning** (pass): All stated numbers and claims accurately follow from the records, adhering to the requested outcome thresholds and rankings.
- **Decision** (pass): The plan fully complies with the objective, scope maximum spend cap of $120, and respects the secondary metric limit.
- Steps: 3 rounds; tools: describe_media x1, check_plan x1, submit_plan x1; rule check: passed; departs from ranking: no; constraints: other, other, other; fallback: no

### case_150: PASS

- **Evidence** (pass): The plan correctly cites scope limits, ad approvals, and secondary metrics from the provided evidence.
- **Reasoning** (pass): The allocation amounts and projected values correctly follow the recommendations and cost metrics provided in the data.
- **Decision** (pass): The allocations adhere to the budget, market caps, eligibility rules, and secondary metric limits.
- Steps: 2 rounds; tools: check_plan x1, submit_plan x1; rule check: passed; departs from ranking: no; constraints: other, other; fallback: no

### case_151: PASS

- **Evidence** (pass): The recommendation properly used scope_394 and records from outcome-report_1861 and secondary-report_984 available at the cutoff.
- **Reasoning** (pass): The numbers and claims correctly follow from the cited records, accurately identifying Ad 124's cost per outcome and return rate.
- **Decision** (pass): The plan respects the client's objective, budget cap of $155, and enforces the secondary return rate limit of <= 8% correctly.
- Steps: 2 rounds; tools: check_plan x1, submit_plan x1; rule check: passed; departs from ranking: no; constraints: audit_floor; fallback: no

### case_152: PASS

- **Evidence** (pass): The review correctly identified delivery_2043 as unavailable and used delivery_2040 for the benchmark metrics.
- **Reasoning** (pass): The stated numbers and rankings correctly match the underlying delivery records and respect the client's objective.
- **Decision** (pass): The budget was correctly allocated to the only eligible scope while adhering to the budget cap and secondary metric limit.
- Steps: 2 rounds; tools: check_plan x1, submit_plan x1; rule check: passed; departs from ranking: no; constraints: other; fallback: no

### case_153: PASS WITH NOTES

- **Evidence** (pass): The recommendation properly uses the available scope and record citations matching the evidence and cutoff.
- **Reasoning** (pass): The stated numbers correctly follow the rollout plan and the remaining balance correctly evaluates the test budget requirements.
- **Decision** (pass): The plan appropriately funds the approved rollout caps, respects secondary metric limits, and accurately determines that the test budget is insufficient.
- Code note: The question prices the test, but the proposed comparison has no cost and fit fields.
- Steps: 3 rounds; tools: calculate x1, check_plan x1, submit_plan x1; rule check: passed; departs from ranking: no; constraints: other, other, other; fallback: no

### case_155: PASS

- **Evidence** (pass): The recommendation correctly used delivery records, outcome reports, and secondary reports available at the cutoff.
- **Reasoning** (pass): The numbers and claims correctly follow the cited records and rankings.
- **Decision** (pass): The plan fully complies with the client's objective, budget caps, and secondary metric limit.
- Steps: 1 rounds; tools: submit_plan x1; rule check: passed; departs from ranking: no; constraints: other; fallback: no

### case_156: PASS

- **Evidence** (pass): The recommendation correctly used the available scopes and delivery records up to the cutoff date and cited them.
- **Reasoning** (pass): The stated numbers and cost per outcome claims match the delivery records and ranking logic.
- **Decision** (pass): The plan follows the objective of maximizing confirmed outcomes while respecting budget limits and secondary metric constraints.
- Steps: 1 rounds; tools: submit_plan x1; rule check: passed; departs from ranking: no; constraints: other, other; fallback: no

### case_157: PASS

- **Evidence** (pass): The plan correctly references scope_1141 and the reports for ad_98 available at the cutoff.
- **Reasoning** (pass): The calculations, metrics, and inability to evaluate timing due to lack of A/B test data follow correctly from the records.
- **Decision** (pass): The allocation respects the budget, client objectives, secondary metric limits, and the placement review constraint.
- Steps: 4 rounds; tools: describe_media x2, check_plan x1, submit_plan x2; rule check: passed; departs from ranking: yes; constraints: other; fallback: no

### case_158: PASS

- **Evidence** (pass): The plan correctly references the historical delivery, outcome report, and secondary report available in the evidence scope.
- **Reasoning** (pass): The calculations accurately apply the signed contributions ($22 for ad_123 and $25 for ad_124) to the unit costs and historical volumes to determine net values.
- **Decision** (pass): The allocation fulfills the objective to maximize net contribution while staying within the $155 budget and respecting the service limits.
- Steps: 5 rounds; tools: calculate x4, check_plan x1, submit_plan x2; rule check: passed; departs from ranking: yes; constraints: other; fallback: no

### case_160: PASS

- **Evidence** (pass): The review correctly uses delivery_2050 and other specified records within their available scope and cutoff constraints.
- **Reasoning** (pass): The stated numbers and calculations correctly follow the records and appropriately address the prompt questions.
- **Decision** (pass): The allocation follows the client's budget, eligibility, caps, and secondary metric limit correctly.
- Steps: 6 rounds; tools: calculate x4, describe_media x1, submit_plan x1; rule check: passed; departs from ranking: no; constraints: other, audit_floor; fallback: no

### case_161: PASS

- **Evidence** (pass): The recommendation properly used scope_208 and the correct records from delivery and return reports available at the cutoff.
- **Reasoning** (pass): The calculations and claims correctly follow from the test results, properly noting that the test variant failed the secondary limit due to the return rate.
- **Decision** (pass): The plan fully respects the objective, budget constraints, eligibility rules, and secondary metric limits by allocating to incumbent ad_92.
- Steps: 4 rounds; tools: get_ab_test x1, check_plan x2, submit_plan x1; rule check: passed; departs from ranking: no; constraints: other; fallback: no

### case_162: PASS

- **Evidence** (pass): The plan correctly uses scope_1146 and cites the required reports and ad limits available at the cutoff.
- **Reasoning** (pass): The numbers and cost-per-outcome calculations follow the records, and ad_75 correctly matches the creative and destination constraints.
- **Decision** (pass): The allocation fully respects the client objective, budget, eligibility, secondary metric limit, and creative conditions.
- Steps: 1 rounds; tools: submit_plan x1; rule check: passed; departs from ranking: no; constraints: other, other, other, other, other; fallback: no

### case_164: PASS

- **Evidence** (pass): The recommendation correctly used the scope and records available for New York City and cited the matching reports.
- **Reasoning** (pass): The stated numbers correctly match the provided delivery data and correctly rank ad_01 over ad_05 based on cost per outcome.
- **Decision** (pass): The budget was fully and correctly allocated to the eligible ad within the New York City scope while respecting the secondary metric limit.
- Steps: 2 rounds; tools: describe_media x1, submit_plan x1; rule check: passed; departs from ranking: no; constraints: other, other; fallback: no

### case_165: PASS

- **Evidence** (pass): The recommendation properly uses the scope, limits, and records available at the cutoff date and cites them.
- **Reasoning** (pass): The numbers and allocations correctly match the records and respect the budget and constraints, though testing details were omitted because the test is awaiting approval.
- **Decision** (pass): The plan fully respects the client objective, eligibility, the $125 shared cap, and secondary metric limits.
- Steps: 1 rounds; tools: submit_plan x1; rule check: passed; departs from ranking: no; constraints: shared_cap, other, other; fallback: no

### case_166: PASS

- **Evidence** (pass): The recommendation properly utilizes the outcome reports, secondary reports, and A/B test records available at the cutoff.
- **Reasoning** (pass): The calculations and cited performance metrics for ad_179 follow directly from the provided evidence.
- **Decision** (pass): The allocation respects the budget limit, scope eligibility, and secondary metric constraint while meeting the client's objective.
- Steps: 3 rounds; tools: get_ab_test x1, check_plan x1, submit_plan x1; rule check: passed; departs from ranking: no; constraints: other; fallback: no

### case_168: PASS

- **Evidence** (pass): The plan correctly used the scope and records available at the cutoff and cited them properly.
- **Reasoning** (pass): The stated numbers, claims, and creative test conditions follow logically from the referenced reports.
- **Decision** (pass): The allocation respects the budget limit, eligibility rules, secondary metrics, and the conditional account note.
- Steps: 1 rounds; tools: submit_plan x1; rule check: passed; departs from ranking: no; constraints: other, other; fallback: no

### case_169: PASS

- **Evidence** (pass): The recommendation correctly cited delivery_1431 and associated reports from scope_733.
- **Reasoning** (pass): The stated cost per outcome and secondary metric values correctly follow from the cited records.
- **Decision** (pass): The budget was correctly allocated to the most efficient eligible ad within limits.
- Steps: 1 rounds; tools: submit_plan x1; rule check: passed; departs from ranking: no; constraints: other, other; fallback: no

### case_170: PASS

- **Evidence** (pass): The review correctly utilizes delivery records and cites ad_107 and peer ads appropriately.
- **Reasoning** (pass): The stated numbers correctly match delivery_2054 and the recommendation accurately addresses the peer creative source.
- **Decision** (pass): The allocation respects the budget limit of USD 140.0 for scope_1149 and follows the client objective while adhering to constraints.
- Steps: 5 rounds; tools: calculate x2, check_plan x2, submit_plan x1; rule check: passed; departs from ranking: no; constraints: other, other, other, other; fallback: no

### case_171: PASS WITH NOTES

- **Evidence** (pass): The recommendation correctly uses scope_1151 and cites delivery and outcome records available at the cutoff date.
- **Reasoning** (pass): The numerical claims follow directly from the records, and the creative recommendation properly addresses the placement constraint.
- **Decision** (pass): The plan strictly follows the client's objective, budget limits, eligibility criteria, and secondary metric conditions while satisfying the creative requirement.
- Code note: The question is about a video or timestamp, but no media or segment tool was called.
- Steps: 2 rounds; tools: submit_plan x2; rule check: passed; departs from ranking: yes; constraints: other, other; fallback: no

### case_172: PASS

- **Evidence** (pass): The recommendation properly used scope_406 records and correctly cited the outcome and secondary reports available at the cutoff.
- **Reasoning** (pass): All stated numbers, costs, and conditions follow directly from the records, and the account condition regarding ad_75's settled count of zero was correctly checked.
- **Decision** (pass): The plan respects the objective, budget limits, caps, and secondary metric limits while correctly executing the creative test recommendation.
- Steps: 1 rounds; tools: submit_plan x1; rule check: passed; departs from ranking: no; constraints: other, other; fallback: no

### case_173: PASS

- **Evidence** (pass): The review used the correct scope, records, and cutoff date from the evidence.
- **Reasoning** (pass): The stated numbers correctly match the records and follow the recommendation ranking.
- **Decision** (pass): The allocation follows the objective, budget, eligibility rules, and secondary limit.
- Steps: 2 rounds; tools: check_plan x1, submit_plan x1; rule check: passed; departs from ranking: no; constraints: other, audit_floor; fallback: no

### case_175: PASS

- **Evidence** (pass): The plan correctly references the eligible scope_742 and delivery records from the provided data.
- **Reasoning** (pass): The calculated cost per outcome and secondary metric limits match the underlying report numbers exactly.
- **Decision** (pass): The entire budget is allocated to the most efficient eligible ad while respecting the secondary metric limit and caps.
- Steps: 1 rounds; tools: submit_plan x1; rule check: passed; departs from ranking: no; constraints: other; fallback: no

### case_176: PASS

- **Evidence** (pass): The recommendation properly cited delivery_2064 and other relevant records available at the cutoff.
- **Reasoning** (pass): The calculations, claims, and conclusions appropriately address the Google Pixel engagement question using the provided data.
- **Decision** (pass): The plan respects the client objective, budget caps, secondary metric limit, and eligibility conditions.
- Steps: 1 rounds; tools: submit_plan x1; rule check: passed; departs from ranking: no; constraints: other, audit_floor; fallback: no

### case_177: PASS

- **Evidence** (pass): The recommendation properly used scope_408 records available at the cutoff and cited the correct outcome and secondary reports.
- **Reasoning** (pass): The numbers correctly follow from the records, showing 22 confirmed outcomes for ad_50, exceeding the minimum requirement of 11.
- **Decision** (pass): The plan matches the client's objective and budget constraints while respecting the secondary metric limit and eligibility rules.
- Steps: 2 rounds; tools: check_plan x1, submit_plan x1; rule check: passed; departs from ranking: no; constraints: min_outcomes, other; fallback: no

### case_178: PASS

- **Evidence** (pass): The recommendation properly used scope_744 and the relevant delivery records available at the cutoff, citing them accurately.
- **Reasoning** (pass): The stated numbers and calculations correctly follow from the records and align with the recommendation's ranking.
- **Decision** (pass): The plan respects the client's objective, budget caps, secondary metric limit, and eligibility constraints.
- Steps: 2 rounds; tools: check_plan x1, submit_plan x1; rule check: passed; departs from ranking: no; constraints: other, other, other; fallback: no

### case_179: PASS

- **Evidence** (pass): The recommendation correctly cited delivery_937, outcome-report_1913, and secondary-report_1006 from the eligible scope_409 available at the cutoff.
- **Reasoning** (pass): The stated cost per outcome of $4.40 and outcomes follow accurately from the referenced delivery records.
- **Decision** (pass): Allocating the full $125.00 budget to ad_09 matches the lowest cost per outcome while fully respecting the late gift fulfillment rate cap of 6.0%.
- Steps: 5 rounds; tools: calculate x3, check_plan x1, submit_plan x1; rule check: passed; departs from ranking: no; constraints: other; fallback: no

### case_180: PASS

- **Evidence** (pass): The plan correctly references the required records from scope_411 and cites the appropriate outcome and secondary report sources.
- **Reasoning** (pass): The stated cost per outcome and secondary rate follow accurately from the provided data.
- **Decision** (pass): The allocation respects the budget limit, scope eligibility, and the secondary metric limit of 8%.
- Steps: 1 rounds; tools: submit_plan x1; rule check: passed; departs from ranking: no; constraints: audit_floor; fallback: no

### case_182: PASS

- **Evidence** (pass): The recommendation correctly cited scope records, deliveries, and limits available at the cutoff.
- **Reasoning** (pass): The calculated cost per outcome, budget math, and test cost requirements follow accurately from the provided data.
- **Decision** (pass): The plan aligns with the objective, respects budget caps and limits, and correctly configures the test.
- Steps: 4 rounds; tools: calculate x2, check_plan x1, submit_plan x1; rule check: passed; departs from ranking: no; constraints: other, other, audit_floor; fallback: no

### case_183: PASS

- **Evidence** (pass): The recommendation properly used scope_749 and ad_50 records available at the cutoff and cited them correctly.
- **Reasoning** (pass): The calculations correctly follow the lowest cost per outcome of USD 4.59 for ad_50 in scope_749 while meeting the secondary metric.
- **Decision** (pass): The allocation respects the budget of USD 125.0, eligibility rules, and secondary limit.
- Steps: 5 rounds; tools: calculate x2, check_plan x1, submit_plan x2; rule check: passed; departs from ranking: no; constraints: other, other, other; fallback: no

### case_184: PASS

- **Evidence** (pass): The recommendation properly utilizes the delivery, outcome, and A/P test records available at the cutoff date and cites them accurately.
- **Reasoning** (pass): The stated numbers and outcomes directly follow from the provided test records and ranking recommendations.
- **Decision** (pass): The plan respects the client's objective, budget limits, eligibility criteria, and secondary metric threshold.
- Steps: 3 rounds; tools: get_ab_test x1, check_plan x1, submit_plan x1; rule check: passed; departs from ranking: no; constraints: other; fallback: no

### case_188: PASS

- **Evidence** (pass): The recommendation correctly uses scope_1156 and cites the available delivery records and ad limits from the evidence.
- **Reasoning** (pass): The stated numbers and cost-per-outcome metrics follow correctly from the records, and departing from the automated ranking is justified due to creative constraints.
- **Decision** (pass): The plan respects eligibility, budget caps, and secondary metric limits while correctly handling the creative constraints for the mobile placement.
- Steps: 4 rounds; tools: check_plan x2, submit_plan x2; rule check: passed; departs from ranking: yes; constraints: other; fallback: no

### case_189: PASS

- **Evidence** (pass): The plan correctly used scope_415 and cited the delivery and audit report references available at the cutoff.
- **Reasoning** (pass): The stated costs and secondary rates match the records in the evidence, and ad_140 was properly deferred due to its pending status.
- **Decision** (pass): The allocation respects the budget cap, meets the secondary metric floor of 82.0%, and follows the objective of finding the lowest cost per outcome among eligible settled ads.
- Steps: 3 rounds; tools: check_plan x2, submit_plan x1; rule check: passed; departs from ranking: no; constraints: other, audit_floor, other; fallback: no

### case_190: PASS

- **Evidence** (pass): The review correctly references delivery_2071 and utilizes the available records and ranking data properly.
- **Reasoning** (pass): The stated numbers, costs, and secondary metrics correctly follow from the provided reports and ranking.
- **Decision** (pass): The allocation fully adheres to the client budget, caps, eligibility conditions, and secondary metric limits.
- Steps: 2 rounds; tools: check_plan x1, submit_plan x1; rule check: passed; departs from ranking: no; constraints: other, other; fallback: no

### case_191: PASS

- **Evidence** (pass): The recommendation properly cited the available ad limits and delivery records from the correct scopes.
- **Reasoning** (pass): The calculations and ranking align correctly with the provided records and respect the stated ad limits.
- **Decision** (pass): The budget allocation follows the client objective, stays within the budget and caps, and correctly leaves unallocated budget where capacity is zero.
- Steps: 2 rounds; tools: check_plan x1, submit_plan x1; rule check: passed; departs from ranking: no; constraints: other, other; fallback: no

### case_192: PASS

- **Evidence** (pass): The plan correctly scopes the California open-ear placement and cites the confirmed delivery and outcome records available at the cutoff.
- **Reasoning** (pass): The stated numbers and trial findings accurately reflect the performance metrics of ad_201 and ad_200 from the provided evidence.
- **Decision** (pass): The allocation fully respects the budget, meets the secondary metric limit, and answers all parts of the question correctly.
- Steps: 4 rounds; tools: get_ab_test x1, get_video_segments x2, describe_media x4, calculate x1, check_plan x1, submit_plan x1; rule check: passed; departs from ranking: no; constraints: audit_floor, min_outcomes, approved_creative, other; fallback: no

### case_193: PASS

- **Evidence** (pass): The review correctly cites the records, available scope, and delivery_2078 as reference.
- **Reasoning** (pass): All numbers and claims follow correctly from the provided records and constraints.
- **Decision** (pass): The plan fully complies with the client objective, budget caps, and secondary metric limit.
- Steps: 3 rounds; tools: describe_media x1, check_plan x1, submit_plan x1; rule check: passed; departs from ranking: no; constraints: min_outcomes, audit_floor; fallback: no

### case_195: PASS

- **Evidence** (pass): The recommendation correctly cited the available records and scoping limitations from the evidence provided.
- **Reasoning** (pass): All stated numbers, costs, and substitution rates correctly follow from the records, respecting the ad limits and unallocated budget.
- **Decision** (pass): The plan correctly allocates budget within the caps, addresses the secondary limit, and properly handles the unapproved creative test.
- Steps: 2 rounds; tools: check_plan x1, submit_plan x1; rule check: passed; departs from ranking: no; constraints: other, audit_floor, other, other; fallback: no

### case_196: PASS

- **Evidence** (pass): The recommendation correctly uses the A/B test results and delivery records for Atlanta from the provided evidence.
- **Reasoning** (pass): The calculated cost per outcome and secondary metric limits accurately reflect the source data and comparison report.
- **Decision** (pass): The budget allocation follows the objective, respects scope limits, and accurately targets the winning ad variant.
- Steps: 3 rounds; tools: get_ab_test x1, check_plan x1, submit_plan x1; rule check: passed; departs from ranking: no; constraints: audit_floor; fallback: no

### case_197: FAIL

- **Evidence** (pass): The plan references the correct scope, records, and cutoff dates available in the evidence.
- **Reasoning** (pass): Calculations and projections follow the source records, although the recommendation itself followed a flawed source template.
- **Decision** (fail): The plan violates the condition to book at most one complete block with no partial placements, funding ad_75 with only $13 out of its required $69 block.
- Code error: Partial block: ad_75 is funded $13 of its indivisible $69 booking
- Steps: 5 rounds; tools: calculate x2, check_plan x2, submit_plan x2; rule check: passed; departs from ranking: no; constraints: other, min_outcomes; fallback: no

### case_198: FAIL

- **Evidence** (pass): The plan correctly references delivery_2082 and uses the available scope and record details from the evidence pack.
- **Reasoning** (note): The plan cites a non-existent source ID secondary-rect_2131 instead of secondary-report_2131, though the numbers themselves are correct.
- **Decision** (pass): The allocation respects the budget, scope eligibility, caps, and secondary metric limits while following the recommendation.
- Code error: Cites 'secondary-rect_2131', which is neither in the evidence pack nor returned by a tool
- Steps: 3 rounds; tools: describe_media x1, check_plan x1, submit_plan x1; rule check: passed; departs from ranking: no; constraints: other, other; fallback: no

### case_199: PASS

- **Evidence** (pass): The plan correctly cited scope_419 and the delivery records available at the cutoff.
- **Reasoning** (pass): The cost per outcome and secondary metric values correctly follow from the cited records.
- **Decision** (pass): The budget allocation follows the recommendation, respects the client's net value objective, and stays within the secondary limit.
- Steps: 1 rounds; tools: submit_plan x1; rule check: passed; departs from ranking: no; constraints: other; fallback: no

### case_200: PASS

- **Evidence** (pass): The review correctly utilizes the A/B test report for scope_200 in Atlanta and cites the correct records and cutoff dates.
- **Reasoning** (pass): The stated numbers for outcomes, costs, and the pending status of the secondary metric correctly follow from the provided records.
- **Decision** (pass): The conclusion properly follows the client's objective and constraints by withholding approval for the creative edit due to the pending secondary metric.
- Steps: 3 rounds; tools: get_ab_test x1, submit_plan x2; rule check: passed; departs from ranking: no; constraints: other; fallback: no

### case_201: PASS

- **Evidence** (pass): The recommendation properly utilizes the available scopes, records, and cutoff dates provided in the evidence.
- **Reasoning** (pass): The stated numbers and allocations accurately reflect the underlying data and respect the budget and limits.
- **Decision** (pass): The plan fully adheres to the client's objective, market availability, eligibility, caps, and secondary metric constraints.
- Steps: 2 rounds; tools: check_plan x1, submit_plan x1; rule check: passed; departs from ranking: no; constraints: other, other; fallback: no

### case_202: PASS

- **Evidence** (pass): The recommendation correctly cited outcome and secondary reports from the available evidence records.
- **Reasoning** (pass): The cost per outcome and unit numbers are accurate, and the explanation for the gap between gross orders and net fulfilled units is sound.
- **Decision** (pass): The full budget was allocated to the eligible ad variant with the lowest cost per outcome while respecting the secondary metric limit.
- Steps: 5 rounds; tools: calculate x3, check_plan x1, submit_plan x1; rule check: passed; departs from ranking: no; constraints: other; fallback: no

### case_205: PASS

- **Evidence** (pass): The recommendation correctly uses the scope, records, and cutoff dates available in the evidence.
- **Reasoning** (pass): The numbers and claims follow directly from the records, and it properly addresses the pending creative test.
- **Decision** (pass): The budget is allocated according to the objective, staying within limits and respecting the secondary metric constraints.
- Steps: 2 rounds; tools: check_plan x1, submit_plan x1; rule check: passed; departs from ranking: no; constraints: other, other, other; fallback: no

### case_207: PASS

- **Evidence** (pass): The recommendation properly utilizes all available records, scopes, and ad limits present in the evidence up to the cutoff date.
- **Reasoning** (pass): All calculations correctly respect the shared cap constraint and ad-specific limits while answering the creative test question.
- **Decision** (pass): The plan aligns with the client's objective and budgetary rules while properly handling the shared cap restriction and unallocated funds.
- Steps: 5 rounds; tools: describe_media x3, check_plan x2, submit_plan x2; rule check: passed; departs from ranking: yes; constraints: shared_cap, other; fallback: no

### case_208: PASS

- **Evidence** (pass): The recommendation properly used scope_766 records available at the cutoff and cited the correct outcome and secondary reports.
- **Reasoning** (pass): The stated numbers correctly reflect the lowest cost per outcome for ad_28 while satisfying the secondary metric limit.
- **Decision** (pass): The plan respects eligibility, caps, and budget constraints by fully allocating to the only valid and most efficient option.
- Steps: 1 rounds; tools: submit_plan x1; rule check: passed; departs from ranking: no; constraints: other; fallback: no

### case_209: PASS

- **Evidence** (pass): The recommendation properly used scope_425 records available at the cutoff and cited the correct delivery and secondary reports.
- **Reasoning** (pass): Ad_54 was correctly eliminated for missing the secondary limit of 80%, leaving ad_55 as the most efficient eligible choice.
- **Decision** (pass): The budget was correctly allocated to ad_55 respecting the Northeast region scope, eligibility, and the 80% secondary metric audit floor.
- Steps: 2 rounds; tools: check_plan x1, submit_plan x1; rule check: passed; departs from ranking: no; constraints: audit_floor, other; fallback: no

### case_210: PASS

- **Evidence** (pass): The plan correctly references the outcome report and ad limits available as of the cutoff.
- **Reasoning** (pass): The calculations and logic follow correctly from the provided records and account notes.
- **Decision** (pass): The allocation strictly respects the budget, caps, eligibility, and secondary metric constraints.
- Steps: 3 rounds; tools: calculate x1, check_plan x1, submit_plan x1; rule check: passed; departs from ranking: no; constraints: other, other; fallback: no

### case_211: PASS

- **Evidence** (pass): The recommendation properly used scope_770 records available at the cutoff and cited them correctly.
- **Reasoning** (pass): The stated cost per outcome and secondary metric rates accurately reflect the underlying delivery reports.
- **Decision** (pass): The plan successfully respects eligibility rules, the budget cap of 125.0 USD, and the secondary metric limit.
- Steps: 1 rounds; tools: submit_plan x1; rule check: passed; departs from ranking: no; constraints: other, other, other; fallback: no

### case_212: PASS

- **Evidence** (pass): The plan correctly used the scope and delivery records available at the cutoff and cited the right sources.
- **Reasoning** (pass): The stated numbers, net value calculations, and outcome projections correctly follow the supporting records.
- **Decision** (pass): The allocation respects the client objectives, budget constraints, market caps, and secondary metric limits.
- Steps: 6 rounds; tools: calculate x8, check_plan x2, submit_plan x1; rule check: passed; departs from ranking: no; constraints: other, other; fallback: no

### case_213: PASS

- **Evidence** (pass): The recommendation correctly cited the records and scope available at the cutoff.
- **Reasoning** (pass): The stated numbers correctly follow from the delivery reports and adhere to the ranking.
- **Decision** (pass): The plan respects all eligibility rules, caps, the secondary metric limit, and the client objective.
- Steps: 2 rounds; tools: check_plan x1, submit_plan x1; rule check: passed; departs from ranking: no; constraints: other, other; fallback: no

### case_214: PASS

- **Evidence** (pass): The plan correctly used the records available at the cutoff and cited the right evidence for scope_778 and ad_86.
- **Reasoning** (pass): The stated numbers correctly follow from the records, identifying the lowest cost per outcome of USD 4.16 that meets the secondary metric limit.
- **Decision** (pass): The decision correctly follows eligibility rules by choosing the only eligible scope and fully allocating the budget to the best-performing ad within the cap.
- Steps: 2 rounds; tools: check_plan x1, submit_plan x1; rule check: passed; departs from ranking: no; constraints: other, other; fallback: no

### case_215: PASS

- **Evidence** (pass): The recommendation accurately references the correct scope, records, and cutoff date from the provided evidence.
- **Reasoning** (pass): The stated numbers and calculations correctly follow the records and properly identify the most efficient qualified ad.
- **Decision** (pass): The plan respects eligibility rules, budget limits, objectives, and secondary metric constraints.
- Steps: 1 rounds; tools: submit_plan x1; rule check: passed; departs from ranking: no; constraints: other; fallback: no

### case_216: PASS WITH NOTES

- **Evidence** (pass): The plan correctly cites scope_1169, delivery records, ad limits, and video playback segments available at the cutoff.
- **Reasoning** (pass): The stated metrics and cost per outcome follow directly from the delivery reports, and the follow-up A/B test proposal isolates the initial hook audio.
- **Decision** (pass): The budget allocation maximizes outcomes within the $160 limit, respects the secondary return rate limit, and aligns with the objective.
- Code note: A completed test is available and the question asks about it, but get_ab_test was not called.
- Steps: 3 rounds; tools: get_video_segments x2, describe_media x2, check_plan x1, submit_plan x1; rule check: passed; departs from ranking: no; constraints: other, other, other; fallback: no

### case_217: PASS

- **Evidence** (pass): The review correctly utilizes delivery_2089 and notes its lack of confirmed outcomes.
- **Reasoning** (pass): The stated numbers for ad_131 in scope_1172 accurately reflect the underlying evidence.
- **Decision** (pass): The allocation respects the budget limit, eligibility, secondary metric constraints, and client objectives.
- Steps: 3 rounds; tools: describe_media x2, check_plan x1, submit_plan x1; rule check: passed; departs from ranking: no; constraints: other, other; fallback: no

### case_218: PASS

- **Evidence** (pass): The recommendation correctly used the scope and records available at the cutoff and cited them properly.
- **Reasoning** (pass): The stated costs and substitution rates correctly follow from the records and accurately apply the secondary limit.
- **Decision** (pass): The plan follows the client's objective, respects the budget cap, and correctly selects ad_81.
- Steps: 1 rounds; tools: submit_plan x1; rule check: passed; departs from ranking: no; constraints: other; fallback: no

### case_219: PASS

- **Evidence** (pass): The recommendation correctly uses scope_137 records available at the cutoff date and cites the appropriate reports.
- **Reasoning** (pass): The stated cost per outcome and secondary rates accurately reflect the data from the eligible Seattle delivery block.
- **Decision** (pass): The plan allocates the full budget to ad_13 in scope_137, which achieved the lower cost per outcome while respecting the secondary metric limit.
- Steps: 1 rounds; tools: submit_plan x1; rule check: passed; departs from ranking: no; constraints: none listed; fallback: no

### case_221: PASS

- **Evidence** (pass): The recommendation properly references available records and scopes as of the cutoff date.
- **Reasoning** (pass): The claims correctly apply the shared budget cap and allocation limits to determine spend and test criteria.
- **Decision** (pass): The plan respects the client objective, budget caps, and secondary metric constraints accurately.
- Steps: 5 rounds; tools: describe_media x1, check_plan x1, submit_plan x3; rule check: passed; departs from ranking: yes; constraints: shared_cap, other; fallback: no

### case_222: PASS

- **Evidence** (pass): The review accurately cites scope_171, delivery records, and secondary reports available as of the cutoff.
- **Reasoning** (pass): The deduction correctly follows from the pending secondary report status for ad_159 settling past the decision deadline.
- **Decision** (pass): The final decision respects the client constraints, secondary metric limits, and decision deadlines.
- Steps: 4 rounds; tools: get_ab_test x1, check_plan x2, submit_plan x1; rule check: passed; departs from ranking: no; constraints: other; fallback: no

### case_224: PASS

- **Evidence** (pass): The recommendation correctly cited the available scopes, ad limits, and outcome records from the evidence.
- **Reasoning** (pass): The numbers and unallocated budget follow the performance ranking and ad limits, correctly excluding unapproved tests from affecting spend.
- **Decision** (pass): The plan respects the total budget constraint, secondary metric limits, and ad spend caps while fulfilling the objective.
- Steps: 2 rounds; tools: check_plan x1, submit_plan x1; rule check: passed; departs from ranking: no; constraints: other, other; fallback: no

### case_225: PASS

- **Evidence** (pass): The plan correctly references the required records, scope, and ad limit available at the cutoff.
- **Reasoning** (pass): The stated numbers and claims follow directly from the cited records, correctly respecting the ad-limit ceiling and outcome requirements.
- **Decision** (pass): The plan adheres to the client's objective, budget limits, secondary metric limits, and unallocated fund rules properly.
- Steps: 1 rounds; tools: submit_plan x1; rule check: passed; departs from ranking: no; constraints: min_outcomes, other; fallback: no

### case_226: PASS

- **Evidence** (pass): The plan correctly references delivery_973, secondary-report_1042, and outcome-report_1994 from the available evidence at the cutoff.
- **Reasoning** (pass): The numbers and claims logically follow from the records and correctly identify ad_76 as meeting the secondary metric limit.
- **Decision** (pass): The plan fully respects the budget, client objective, caps, and secondary metric limit while adhering to the recommendation.
- Steps: 2 rounds; tools: submit_plan x2; rule check: passed; departs from ranking: no; constraints: audit_floor, min_outcomes; fallback: no

### case_227: PASS

- **Evidence** (pass): The recommendation correctly cited the available scope records, cutoff dates, and outcome reports.
- **Reasoning** (pass): The stated numbers and projections follow accurately from the referenced reports and spending constraints.
- **Decision** (pass): The plan respects the ad limits, minimum confirmed outcomes, secondary metric limits, and client objective.
- Steps: 2 rounds; tools: submit_plan x2; rule check: passed; departs from ranking: no; constraints: other, other; fallback: no

### case_228: PASS

- **Evidence** (pass): The review correctly utilizes scope_1174 and cites delivery, outcome, and secondary metric reports available at the cutoff.
- **Reasoning** (pass): The stated performance numbers, A/B test arms, and outcomes follow directly from the provided records and meet all constraints.
- **Decision** (pass): The allocation matches the client's cost per outcome objective, respects the budget cap, and maintains the secondary metric limit.
- Steps: 5 rounds; tools: describe_media x2, get_video_segments x2, get_ab_test x1, check_plan x3, submit_plan x1; rule check: passed; departs from ranking: no; constraints: other, other; fallback: no

### case_229: PASS

- **Evidence** (pass): The review correctly used delivery_2096 and cited the appropriate records available at the cutoff.
- **Reasoning** (pass): The calculated engagement metrics and claims follow directly from the provided delivery records and peer ad details.
- **Decision** (pass): The allocation fully respects the client objective, budget caps, secondary metric limits, and eligibility criteria.
- Steps: 2 rounds; tools: calculate x1, submit_plan x1; rule check: passed; departs from ranking: no; constraints: other, other; fallback: no

### case_231: PASS

- **Evidence** (pass): The plan correctly used the records available for scope_438 and cited the appropriate outcome and secondary reports.
- **Reasoning** (pass): The calculations and cost-per-outcome ranking accurately reflect the source records, correctly bypassing ad_24 due to failing the secondary limit.
- **Decision** (pass): The allocation fully complies with the client's objective, budget caps, and secondary metric limit of an 8% failed guide delivery rate.
- Steps: 2 rounds; tools: check_plan x1, submit_plan x1; rule check: passed; departs from ranking: no; constraints: audit_floor, min_outcomes, other; fallback: no

### case_232: PASS

- **Evidence** (pass): The plan correctly cites the outcome report, secondary report, and ad limit for ad_101, as well as the pending report status for ad_102.
- **Reasoning** (pass): The stated numbers accurately reflect the records and correctly interpret that ad_102's cohort is still pending, so a test recommendation is withheld per instructions.
- **Decision** (pass): Allocations, budget limits, and eligibility constraints are fully respected, leaving the correct amount unallocated while following the account note.
- Steps: 2 rounds; tools: check_plan x1, submit_plan x1; rule check: passed; departs from ranking: no; constraints: other, other, other, other; fallback: no

### case_233: PASS

- **Evidence** (pass): The recommendation properly used the records and scope available at the cutoff, citing the correct delivery and limit sources.
- **Reasoning** (pass): The numbers and claims follow accurately from the evidence, correctly calculating that the remaining budget cannot fund a two-arm test meeting the minimum media threshold.
- **Decision** (pass): The plan respects the rollout allocations, caps, remaining budget balance, and secondary metric constraints appropriately.
- Steps: 3 rounds; tools: calculate x2, submit_plan x1; rule check: passed; departs from ranking: no; constraints: other, other, other; fallback: no

### case_234: PASS

- **Evidence** (pass): The recommendation correctly used the scope and delivery records available at the cutoff and cited the right evidence reports.
- **Reasoning** (pass): The stated numbers and cost-per-outcome calculations follow directly from the records, identifying the most efficient qualified ad within the eligible scope.
- **Decision** (pass): The allocation respects eligibility, scope max spend caps, and the secondary metric limit while optimizing for the cost_per_outcome objective.
- Steps: 1 rounds; tools: submit_plan x1; rule check: passed; departs from ranking: no; constraints: other, other; fallback: no

### case_235: PASS

- **Evidence** (pass): The plan correctly references scope_442, delivery records, ad limits, and outcome reports available at the cutoff.
- **Reasoning** (pass): The calculations, spending limits, and the interpretation of the pending status for ad_54 follow accurately from the provided evidence.
- **Decision** (pass): The allocation honors the budget, caps, secondary metric limits, and properly follows the account note condition regarding ad_54's test.
- Steps: 1 rounds; tools: submit_plan x1; rule check: passed; departs from ranking: no; constraints: other, other; fallback: no

### case_236: PASS

- **Evidence** (pass): The plan correctly references scope 1179, delivery records, ad limits, and video segment reports available at the cutoff.
- **Reasoning** (pass): The calculations and stated metrics for cost per outcome and segment performance correctly follow from the provided records.
- **Decision** (pass): The allocation properly adheres to the ad limit restriction for Seattle mobile video clearance while respecting the client objective and budget caps.
- Steps: 5 rounds; tools: describe_media x3, get_video_segments x1, check_plan x2, submit_plan x2; rule check: passed; departs from ranking: yes; constraints: other; fallback: no

### case_237: PASS

- **Evidence** (pass): The evaluation uses the correct records and available evidence up to the cutoff date.
- **Reasoning** (pass): The claims correctly follow from the provided metrics and creative requirements.
- **Decision** (pass): The allocation properly respects the budget, constraints, and secondary metric limits.
- Steps: 6 rounds; tools: describe_media x2, check_plan x2, submit_plan x2; rule check: passed; departs from ranking: yes; constraints: other, other, other; fallback: no

### case_238: PASS

- **Evidence** (pass): The plan accurately cites the correct records and scope available at the cutoff.
- **Reasoning** (pass): The stated numbers and calculations correctly follow from the cited delivery reports and recommendation ranking.
- **Decision** (pass): The plan fully respects the client objective, eligibility, budget, caps, and the secondary metric limit.
- Steps: 2 rounds; tools: check_plan x1, submit_plan x1; rule check: passed; departs from ranking: no; constraints: min_outcomes, other; fallback: no

### case_240: PASS

- **Evidence** (pass): The recommendation correctly cited delivery records and properly identified that delivery_2106 contained no confirmed outcomes.
- **Reasoning** (pass): The stated numbers correctly follow from the records, showing ad_135 achieving a lower cost per outcome while meeting the secondary metric limit.
- **Decision** (pass): The allocation respects the budget constraints, client objectives, and eligibility rules by fully funding ad_135 in the eligible scope.
- Steps: 3 rounds; tools: describe_media x2, check_plan x1, submit_plan x1; rule check: passed; departs from ranking: no; constraints: other, other; fallback: no

### case_241: PASS

- **Evidence** (pass): The evaluation correctly utilizes scope, records, and dates available at the cutoff.
- **Reasoning** (pass): The stated numbers and comparisons follow directly from the provided delivery and report records.
- **Decision** (pass): The plan properly respects the signed trafficking handoff constraints and budget limits.
- Steps: 5 rounds; tools: get_ab_test x1, describe_media x2, check_plan x2, submit_plan x2; rule check: passed; departs from ranking: yes; constraints: other, other; fallback: no

### case_242: PASS

- **Evidence** (pass): The recommendation correctly used scope_1188 and cited the appropriate outcome and secondary reports available at the cutoff.
- **Reasoning** (pass): The stated numbers and claims follow directly from the records, and the plan respects the cost and ranking of ad_97.
- **Decision** (pass): The plan matches the objective, respects the budget cap, meets the secondary metric limit, and adheres to the placement approval creative requirement.
- Steps: 4 rounds; tools: describe_media x2, check_plan x2, submit_plan x1; rule check: passed; departs from ranking: no; constraints: other; fallback: no

### case_243: PASS

- **Evidence** (pass): The recommendation correctly used the scope and records available at the cutoff and cited the right outcome and secondary reports.
- **Reasoning** (pass): The calculated net values and costs follow directly from the provided records and correctly identified ad_123 as ranking best.
- **Decision** (pass): The allocation respects the client's objective, the return rate cap of 8.0%, budget limits, and eligibility.
- Steps: 1 rounds; tools: submit_plan x1; rule check: passed; departs from ranking: no; constraints: audit_floor; fallback: no

### case_244: PASS

- **Evidence** (pass): The plan correctly uses the records from scope_146 and cites the relevant outcome reports, secondary reports, and A/B test.
- **Reasoning** (pass): The stated numbers for cost per outcome and failed guide delivery rate accurately reflect the underlying evidence and recommendation.
- **Decision** (pass): The allocation fully respects the budget cap, eligibility, and secondary metric limit while optimizing for cost per outcome.
- Steps: 3 rounds; tools: get_ab_test x1, check_plan x1, submit_plan x1; rule check: passed; departs from ranking: no; constraints: audit_floor; fallback: no

### case_245: PASS

- **Evidence** (pass): The recommendation correctly cited the available records and data sources within the appropriate scope.
- **Reasoning** (pass): The calculations for projected outcomes, contribution, and net value follow the provided formulas and historical data accurately.
- **Decision** (pass): The selected placement adheres to the client objective, budget limits, secondary metric requirements, and alternative constraints.
- Steps: 7 rounds; tools: calculate x4, check_plan x1, submit_plan x2; rule check: passed; departs from ranking: yes; constraints: single_block, full_budget_alternatives, audit_floor; fallback: no

### case_246: PASS

- **Evidence** (pass): The review correctly utilized the available records, scope data, and cutoff constraints.
- **Reasoning** (pass): The claimed numbers and metrics accurately reflect the experiment outcomes and budget constraints.
- **Decision** (pass): The proposed allocation and follow-up test strictly adhere to the client objectives, limits, and question parameters.
- Steps: 4 rounds; tools: describe_media x2, get_ab_test x1, get_video_segments x2, check_plan x2, submit_plan x1; rule check: passed; departs from ranking: no; constraints: other; fallback: no

### case_247: PASS

- **Evidence** (pass): The evidence correctly uses scope_451 for Texas and cites the available delivery and limit records.
- **Reasoning** (pass): The calculations for projected outcomes follow the formula provided in the question.
- **Decision** (pass): The decision correctly adheres to the no-partial-blocks rule, choosing the complete block for ad_132 and leaving the remaining budget unallocated.
- Steps: 6 rounds; tools: calculate x2, check_plan x2, submit_plan x2; rule check: passed; departs from ranking: yes; constraints: other, shared_cap, other; fallback: no

### case_249: PASS

- **Evidence** (pass): The recommendation correctly used scope_792 and records from delivery_1532 and associated reports.
- **Reasoning** (pass): The stated numbers correctly reflect the delivered performance and the proposed test addresses the question.
- **Decision** (pass): The plan strictly adheres to the client objective, budget caps, and secondary limit.
- Steps: 3 rounds; tools: get_ab_test x1, get_video_segments x2, describe_media x1, check_plan x1, submit_plan x1; rule check: passed; departs from ranking: no; constraints: other, other; fallback: no

### case_250: PASS

- **Evidence** (pass): The recommendation correctly used the scope and records available at the cutoff, citing the appropriate outcome and secondary reports.
- **Reasoning** (pass): The stated numbers and claims follow directly from the provided records and correctly reflect the outcomes of the A/B test.
- **Decision** (pass): The plan follows the client's objective, respects the budget cap and secondary metric limit, and allocates funds to the most efficient eligible ad variant.
- Steps: 3 rounds; tools: get_ab_test x1, describe_media x2, check_plan x1, submit_plan x1; rule check: passed; departs from ranking: no; constraints: other; fallback: no

### case_251: PASS

- **Evidence** (pass): The recommendation correctly uses scope_235 and references the appropriate delivery, outcome, and A/B test reports available at the cutoff.
- **Reasoning** (pass): The stated numbers and findings match the A/B test report where ad_183 achieves a lower cost per outcome of $3.70 while meeting the secondary metric limit.
- **Decision** (pass): The plan complies with the budget of $160.0, targets the eligible Northeast scope, and aligns with the objective to minimize cost per outcome.
- Steps: 3 rounds; tools: get_ab_test x1, check_plan x1, submit_plan x1; rule check: passed; departs from ranking: no; constraints: other; fallback: no

### case_253: PASS

- **Evidence** (pass): The recommendation properly used scope_453 records available at the cutoff and cited the correct outcome and secondary reports.
- **Reasoning** (pass): The stated numbers correctly follow from the records and confirm ad_67 has 22 outcomes, exceeding the minimum of 11.
- **Decision** (pass): The plan fully complies with the client's objective, budget of $145.0, and secondary limit constraint.
- Steps: 2 rounds; tools: check_plan x1, submit_plan x1; rule check: passed; departs from ranking: no; constraints: min_outcomes, other; fallback: no

### case_254: PASS

- **Evidence** (pass): The recommendation correctly cited the available records and scope within the cutoff date.
- **Reasoning** (pass): The stated numbers correctly follow from the records, adhering to the required 11 confirmed outcomes threshold.
- **Decision** (pass): The plan respects the client's objective, budget caps, secondary metric limit, and unallocated money handling correctly.
- Steps: 3 rounds; tools: check_plan x2, submit_plan x1; rule check: passed; departs from ranking: no; constraints: other, other, audit_floor; fallback: no

### case_255: PASS

- **Evidence** (pass): The review correctly used scope_798 and ad_61 from the provided reports and cutoff date.
- **Reasoning** (pass): The stated numbers correctly match the records showing ad_61 in scope_798 with a $2.79 cost per outcome and a 9.88% secondary failure rate.
- **Decision** (pass): The allocation respects the eligible scope, budget cap of $135.00, and the secondary metric limit.
- Steps: 2 rounds; tools: check_plan x1, submit_plan x1; rule check: passed; departs from ranking: no; constraints: other, other; fallback: no

### case_256: PASS

- **Evidence** (pass): The plan correctly references the required outcome and delivery reports available as of the cutoff date.
- **Reasoning** (pass): The numbers and cost calculations match the source records and properly rank ad_86.
- **Decision** (pass): The budget allocation strictly respects scope caps, secondary metric limits, and fills the available room correctly.
- Steps: 3 rounds; tools: check_plan x2, submit_plan x1; rule check: passed; departs from ranking: no; constraints: other; fallback: no

### case_257: PASS

- **Evidence** (pass): The recommendation properly used scope_1192 and cited the confirmed outcome report and secondary report.
- **Reasoning** (pass): The numbers correctly follow the provided delivery data and correctly select ad_63 for having a lower rejection rate.
- **Decision** (pass): The plan respects the budget limit, placement approval requirements, and the secondary metric limit.
- Steps: 3 rounds; tools: describe_media x2, check_plan x1, submit_plan x1; rule check: passed; departs from ranking: no; constraints: other; fallback: no

### case_258: PASS

- **Evidence** (pass): The recommendation correctly uses the provided delivery records and cites the appropriate reports and scope limits.
- **Reasoning** (pass): All numbers and cost-per-outcome comparisons correctly derive from the underlying delivery data.
- **Decision** (pass): The allocation respects the budget caps, secondary metric limits, and fills available room in approved markets following the client's objective.
- Steps: 1 rounds; tools: submit_plan x1; rule check: passed; departs from ranking: no; constraints: other, other; fallback: no

### case_260: PASS

- **Evidence** (pass): The plan accurately cites all relevant scope records, delivery reports, and ad limits available at the cutoff date.
- **Reasoning** (pass): The stated numbers, costs per outcome, and delivery metrics logically follow from the provided records, and the analysis of ad_46's pending status correctly follows the account instructions.
- **Decision** (pass): The allocation respects the client's objective, budget caps, eligibility constraints, and secondary metric limits correctly.
- Steps: 1 rounds; tools: submit_plan x1; rule check: passed; departs from ranking: no; constraints: other, other, min_outcomes; fallback: no

### case_261: PASS

- **Evidence** (pass): The recommendation properly uses the correct scope records and delivery metrics available at the cutoff, citing the appropriate outcome and secondary reports.
- **Reasoning** (pass): The stated numbers and calculations correctly follow the ranking of cost per outcome and respect the secondary rejection rate limit.
- **Decision** (pass): The plan allocates the budget correctly across approved markets up to their limits while respecting eligibility and secondary metric constraints.
- Steps: 4 rounds; tools: calculate x3, submit_plan x1; rule check: passed; departs from ranking: no; constraints: other, audit_floor; fallback: no

### case_263: PASS

- **Evidence** (pass): The recommendation correctly cited scope_459, ad_61, ad_58, and their respective outcome and secondary reports available at the cutoff.
- **Reasoning** (pass): The numbers and claims follow directly from the records, allocating budget up to the ad limit for ad_61 and correctly noting that ad_58's report is pending.
- **Decision** (pass): The plan follows the objective, respects eligibility and caps, and correctly withholds the creative test for ad_58 based on the account note.
- Steps: 1 rounds; tools: submit_plan x1; rule check: passed; departs from ranking: no; constraints: other, other; fallback: no

### case_264: PASS

- **Evidence** (pass): The recommendation correctly uses scope_1400 and scope_1401 along with their respective outcome and secondary reports available at the cutoff.
- **Reasoning** (pass): The stated costs per outcome and secondary delivery failure rates match the evidence, and the proposed comparison properly addresses the creative question.
- **Decision** (pass): The budget allocation respects the $140 shared cap, meets the secondary limits, and correctly allocates the remaining funds to the eligible variants.
- Steps: 2 rounds; tools: check_plan x1, submit_plan x1; rule check: passed; departs from ranking: no; constraints: shared_cap, other, other, other; fallback: no

### case_265: PASS

- **Evidence** (pass): The recommendation correctly cites the delivery reports and ad limits available in the scope records.
- **Reasoning** (pass): The calculations correctly reflect the cost per outcome and respect the budget and scope caps.
- **Decision** (pass): The allocation follows the objective, honors secondary metric limits, and properly accounts for unallocated remaining funds.
- Steps: 1 rounds; tools: submit_plan x1; rule check: passed; departs from ranking: no; constraints: other, audit_floor, other; fallback: no

### case_266: PASS

- **Evidence** (pass): The plan accurately cites and utilizes the delivery records and ad limits available as of the cutoff date.
- **Reasoning** (pass): The stated costs per outcome and secondary metric rates follow correctly from the provided delivery records.
- **Decision** (pass): The allocation strategy respects all budget caps, eligibility criteria, and secondary metric limits while properly leaving unallocated funds where caps or capacity run out.
- Steps: 2 rounds; tools: submit_plan x2; rule check: passed; departs from ranking: no; constraints: other; fallback: no

### case_267: PASS

- **Evidence** (pass): The plan accurately cites the correct scope, records, and reports available at the cutoff.
- **Reasoning** (pass): The numbers and claims correctly reflect the metrics from the cited reports.
- **Decision** (pass): The plan successfully adheres to the budget, scope eligibility, and placement approval requirements regarding the cost and capacity message.
- Steps: 4 rounds; tools: describe_media x2, check_plan x1, submit_plan x2; rule check: passed; departs from ranking: yes; constraints: other, other; fallback: no

### case_268: PASS

- **Evidence** (pass): The recommendation accurately uses the Northeast scope and records available at the cutoff, citing the correct ad limits and outcome reports.
- **Reasoning** (pass): All stated numbers, costs per outcome, and secondary metric failure rates correctly follow from the provided evidence records.
- **Decision** (pass): The allocation fully respects the client objective, budget caps, and secondary metric limit while adhering to all eligibility rules.
- Steps: 3 rounds; tools: describe_media x2, get_video_segments x2, get_ab_test x1, check_plan x1, submit_plan x1; rule check: passed; departs from ranking: no; constraints: audit_floor, min_outcomes, other, other; fallback: no

### case_270: PASS

- **Evidence** (pass): The review correctly utilized the delivery records and reports from scope_812 to cite the performance of ad_102.
- **Reasoning** (pass): The cost per outcome and secondary cancellation rates correctly match the underlying data for the proposed allocation.
- **Decision** (pass): The allocation follows the client's objective of minimizing cost per outcome while respecting scope eligibility, budget limits, and the secondary metric threshold.
- Steps: 2 rounds; tools: check_plan x1, submit_plan x1; rule check: passed; departs from ranking: no; constraints: other, other; fallback: no

### case_272: PASS

- **Evidence** (pass): The evidence correctly uses the scope, records, and reports available at the cutoff date and cites them.
- **Reasoning** (pass): The stated numbers correctly follow from the records and match the recommendation's ranking for ad_11 in scope_463.
- **Decision** (pass): The allocation fully respects the client objective, budget of $125, scope eligibility, and secondary limit.
- Steps: 1 rounds; tools: submit_plan x1; rule check: passed; departs from ranking: no; constraints: none listed; fallback: no

### case_273: PASS

- **Evidence** (pass): The recommendation correctly references the specified delivery_2128 and available delivery records from the cutoff.
- **Reasoning** (pass): The claims about past campaign delivery_2128 lacking metrics and the ranking of ad_50 in scope_1199 follow accurately from the records.
- **Decision** (pass): The allocation respects the eligible scope, budget limit, and secondary metric constraints while maximizing net contribution.
- Steps: 4 rounds; tools: calculate x2, check_plan x1, submit_plan x1; rule check: passed; departs from ranking: no; constraints: other; fallback: no

### case_274: PASS

- **Evidence** (pass): The review correctly utilizes delivery_2132 as a reference and cites the appropriate records.
- **Reasoning** (pass): The numbers and claims correctly follow from the cited delivery and outcome records.
- **Decision** (pass): The allocation respects the eligible scope, budget limits, and objective constraints.
- Steps: 1 rounds; tools: submit_plan x1; rule check: passed; departs from ranking: no; constraints: other; fallback: no

### case_275: PASS

- **Evidence** (pass): The recommendation correctly cites the available records and scope for Greater London.
- **Reasoning** (pass): The numbers, creative borrowing from Ford Pro UK, and budget allocation follow the evidence and constraints accurately.
- **Decision** (pass): The plan strictly adheres to the client's objective, budget limits, eligibility rules, and secondary metric thresholds.
- Steps: 5 rounds; tools: describe_media x3, check_plan x3, submit_plan x1; rule check: passed; departs from ranking: no; constraints: other, other; fallback: no

### case_276: PASS

- **Evidence** (pass): The recommendation correctly used scope_1204 and cited the appropriate outcome and secondary metric reports available in the evidence.
- **Reasoning** (pass): The stated numbers and rankings for ad_46 and ad_47 match the provided records correctly.
- **Decision** (pass): The plan follows the objective of cost_per_outcome, respects the budget cap of USD 120.0 for scope_1204, and correctly addresses the creative requirements.
- Steps: 5 rounds; tools: describe_media x2, calculate x2, check_plan x1, submit_plan x1; rule check: passed; departs from ranking: no; constraints: other, min_outcomes; fallback: no

### case_277: PASS

- **Evidence** (pass): The review correctly cites delivery_2136 and the recommendation sources available at the cutoff.
- **Reasoning** (pass): The numbers and claims accurately reflect the data from the referenced reports and constraints.
- **Decision** (pass): The allocation respects the budget, eligibility, caps, and secondary metric limit of the client's objective.
- Steps: 3 rounds; tools: describe_media x2, check_plan x1, submit_plan x1; rule check: passed; departs from ranking: no; constraints: other, audit_floor; fallback: no

### case_281: PASS

- **Evidence** (pass): The recommendation properly references the correct scopes, ads, and delivery reports available as of the cutoff date.
- **Reasoning** (pass): The stated numbers correctly match the delivery data, confirming a settled count of zero for ad_135 and valid outcomes for ad_136.
- **Decision** (pass): The plan respects the budget constraints, eligibility rules, secondary limits, and correctly triggers the creative test for ad_135.
- Steps: 2 rounds; tools: check_plan x1, submit_plan x1; rule check: passed; departs from ranking: no; constraints: other, other, other; fallback: no

### case_282: PASS

- **Evidence** (pass): The recommendation correctly cited the signed account finance terms, historical outcome reports, and secondary return rate reports available at the cutoff for scope_471.
- **Reasoning** (pass): The calculations for projected outcomes, net contributions per order, and total net values for both ad options accurately follow the stated formulas and historical metrics.
- **Decision** (pass): The decision properly allocates the full $150 budget to ad_34 as the alternative yielding the higher positive net value while meeting the return rate constraint.
- Steps: 6 rounds; tools: calculate x4, check_plan x1, submit_plan x2; rule check: passed; departs from ranking: yes; constraints: full_budget_alternatives, audit_floor; fallback: no

### case_283: PASS

- **Evidence** (pass): The recommendation correctly cited delivery_2140 and delivery_2143 using available records.
- **Reasoning** (pass): The numbers and claims correctly follow from the records and correctly answer the questions regarding engagement and cost per outcome.
- **Decision** (pass): The plan follows the objective, budget constraints, caps, and secondary metric limit properly.
- Steps: 1 rounds; tools: submit_plan x1; rule check: passed; departs from ranking: no; constraints: other, audit_floor; fallback: no

### case_285: PASS

- **Evidence** (pass): The recommendation correctly identified delivery_2147 as lacking conversion and return tracking and cited the proper records for scope_1213.
- **Reasoning** (pass): Calculations and claims properly follow from the cited delivery records and recommendation ranking.
- **Decision** (pass): The budget allocation respects the caps, eligibility rules, and secondary metric limits while maximizing net value.
- Steps: 5 rounds; tools: calculate x3, check_plan x1, submit_plan x1; rule check: passed; departs from ranking: no; constraints: other, audit_floor; fallback: no

### case_287: PASS

- **Evidence** (pass): The plan correctly references delivery_2151 and scope_1215 to show it is ineligible and not a usable benchmark.
- **Reasoning** (pass): The stated numbers and performance metrics for scope_1216 match the evidence correctly.
- **Decision** (pass): The budget is allocated correctly within caps and eligibility rules following the client objective.
- Steps: 2 rounds; tools: check_plan x1, submit_plan x1; rule check: passed; departs from ranking: no; constraints: other, audit_floor; fallback: no

### case_288: PASS

- **Evidence** (pass): The review correctly cites the records and scope corresponding to delivery_2155 and the recommendation.
- **Reasoning** (pass): The stated numbers and claims accurately follow from the referenced reports and recommendation.
- **Decision** (pass): The plan strictly adheres to the client's objective, budget limits, eligibility rules, and secondary metric constraints.
- Steps: 1 rounds; tools: submit_plan x1; rule check: passed; departs from ranking: no; constraints: other; fallback: no

### case_289: PASS

- **Evidence** (pass): The recommendation correctly cited scope_822 and ad_136 using available outcome and secondary reports from the cutoff.
- **Reasoning** (pass): The stated costs and secondary rates follow directly from the records, identifying ad_136 as the most efficient option under the limit.
- **Decision** (pass): The budget was fully allocated to the eligible scope respecting all caps, eligibility rules, and secondary metric constraints.
- Steps: 2 rounds; tools: check_plan x1, submit_plan x1; rule check: passed; departs from ranking: no; constraints: other, other; fallback: no

### case_290: PASS

- **Evidence** (pass): The plan correctly references the correct scope, records, and available limits up to the cutoff.
- **Reasoning** (pass): The stated numbers and allocations accurately reflect the recommendation and underlying report data.
- **Decision** (pass): The allocation follows the client objective and constraints, fully respecting the ad limits and leaving unallocated budget where capacity is zero.
- Steps: 1 rounds; tools: submit_plan x1; rule check: passed; departs from ranking: no; constraints: other, other, other; fallback: no

### case_291: PASS

- **Evidence** (pass): The plan correctly scopes the analysis to scope_475 and cites the correct ad limits and delivery reports available as of the cutoff.
- **Reasoning** (pass): The calculations for outcomes, net contribution, and net value for ad_128 follow properly from the historical data and given costs.
- **Decision** (pass): The choice of ad_128 maximizes net value while fully respecting the budget, substitution rate limits, and eligibility constraints.
- Steps: 4 rounds; tools: calculate x4, submit_plan x2; rule check: passed; departs from ranking: yes; constraints: full_budget_alternatives, audit_floor; fallback: no

### case_293: PASS WITH NOTES

- **Evidence** (pass): The recommendation correctly uses the scope records and cites the outcome and secondary reports available at the cutoff.
- **Reasoning** (pass): The stated numbers and calculations follow from the records and match the two-market bundle booking terms given in the prompt.
- **Decision** (pass): The plan follows the objective, respects budget limits, and correctly computes the secondary uninstall rate for the rollout.
- Code note: The question is about a video or timestamp, but no media or segment tool was called.
- Steps: 6 rounds; tools: calculate x1, check_plan x3, submit_plan x2; rule check: passed; departs from ranking: yes; constraints: other, other, other, other, other, other, other, other; fallback: no

### case_294: PASS

- **Evidence** (pass): The recommendation properly utilizes the delivery records and A/B test results available at the cutoff date.
- **Reasoning** (pass): The stated numbers and cost comparisons correctly follow from the provided data and tests.
- **Decision** (pass): The allocation honors the objective, budget cap, secondary metric limits, and eligibility constraints.
- Steps: 3 rounds; tools: get_ab_test x1, check_plan x1, submit_plan x1; rule check: passed; departs from ranking: no; constraints: other; fallback: no

### case_295: PASS

- **Evidence** (pass): The recommendation correctly cited scope_828 and delivery_1586 as available and eligible records.
- **Reasoning** (pass): The numbers and cost-per-outcome rankings follow directly from the provided delivery and outcome records.
- **Decision** (pass): The allocation respects the eligible scope, budget cap, and secondary metric limit while optimizing for cost per outcome.
- Steps: 1 rounds; tools: submit_plan x1; rule check: passed; departs from ranking: no; constraints: other, audit_floor; fallback: no

### case_296: PASS

- **Evidence** (pass): The plan correctly used the available records and scope matching the cutoff date.
- **Reasoning** (pass): The calculation correctly applies the signed contribution values and budget constraints to compare the options.
- **Decision** (pass): The selected allocation successfully maximizes net value while respecting the secondary return rate limit and budget.
- Steps: 7 rounds; tools: calculate x6, check_plan x2, submit_plan x2; rule check: passed; departs from ranking: yes; constraints: other; fallback: no

### case_297: PASS

- **Evidence** (pass): The recommendation correctly used the scope and records available at the cutoff and cited the right source reports.
- **Reasoning** (pass): The stated numbers and cost-per-outcome calculations follow directly from the provided records.
- **Decision** (pass): The plan fully respects the client objective, budget caps, eligibility criteria, and secondary metric limit.
- Steps: 1 rounds; tools: submit_plan x1; rule check: passed; departs from ranking: no; constraints: other; fallback: no

### case_298: PASS

- **Evidence** (pass): The recommendation accurately uses the correct scope, records, and cutoff dates, citing the appropriate sources.
- **Reasoning** (pass): The numbers and claims correctly follow the records and properly enforce the minimum confirmed outcomes requirement.
- **Decision** (pass): The plan strictly adheres to the client's objective, respects ad spending caps, and correctly leaves remaining budget unallocated due to eligibility limits.
- Steps: 3 rounds; tools: check_plan x2, submit_plan x1; rule check: passed; departs from ranking: no; constraints: other, min_outcomes; fallback: no

### case_299: PASS

- **Evidence** (pass): The recommendation correctly uses scope_478 and cites outcomes and reports for ad_135 available at the cutoff.
- **Reasoning** (pass): The stated numbers correctly follow the records, with ad_135 achieving the lowest cost per outcome of 4.47 USD while meeting the secondary failure rate limit of exactly 12.0%.
- **Decision** (pass): The plan respects the client's objective, budget cap of 125.0 USD for scope_478, and secondary limit without violating constraints.
- Steps: 1 rounds; tools: submit_plan x1; rule check: passed; departs from ranking: no; constraints: other, min_outcomes, audit_floor; fallback: no

### case_300: PASS

- **Evidence** (pass): The recommendation properly used scope_1223, delivery_2156, and delivery_2159 available at the cutoff.
- **Reasoning** (pass): The stated numbers and claims follow accurately from the provided records.
- **Decision** (pass): The allocation follows the budget, eligibility, client objective, and secondary metric limits.
- Steps: 3 rounds; tools: calculate x1, check_plan x1, submit_plan x1; rule check: passed; departs from ranking: no; constraints: other; fallback: no

### case_302: PASS

- **Evidence** (pass): The plan correctly scopes the analysis to California and utilizes the available records from delivery_678, delivery_679, and ab-test_302.
- **Reasoning** (pass): The numbers and claims accurately reflect the report where ad_181 has a pending secondary return rate that settles after the decision deadline.
- **Decision** (pass): The decision correctly respects the budget caps, eligibility, and the constraint that pending metrics cannot be confirmed before the deadline.
- Steps: 4 rounds; tools: get_ab_test x1, check_plan x2, submit_plan x1; rule check: passed; departs from ranking: no; constraints: other, other; fallback: no

### case_303: PASS

- **Evidence** (pass): The plan correctly references scope_1225, ad_33, and uses the available delivery records and ad limits cited correctly from the evidence.
- **Reasoning** (pass): The math and rankings align with the recommendation, correctly identifying ad_33 for the Mumbai slot within the specified budget.
- **Decision** (pass): The allocation respects the budget, eligibility, objectives, and creative guidance provided in the question.
- Steps: 1 rounds; tools: submit_plan x1; rule check: passed; departs from ranking: no; constraints: other; fallback: no

### case_304: PASS

- **Evidence** (pass): The recommendation correctly used the data and scope available at the cutoff date and cited the right evidence reports.
- **Reasoning** (pass): The calculations and constraints correctly overrode the default ranking to comply with the specific placement approval requirement for QuietComfort Coastal Collection headphones.
- **Decision** (pass): The plan correctly respects the budget, eligibility, caps, and secondary metric limits while adhering to the client's objective.
- Steps: 7 rounds; tools: describe_media x1, get_video_segments x1, calculate x3, submit_plan x2; rule check: passed; departs from ranking: yes; constraints: other; fallback: no

### case_305: PASS

- **Evidence** (pass): The review correctly utilizes the scope and records available for New York placement scope_1229 and cites the correct source reports and test IDs.
- **Reasoning** (pass): The stated numbers correctly reflect the historical deliveries and the A/B test comparison between ad_213 and ad_212, and propose a valid follow-up test staying within clearance rules.
- **Decision** (pass): The plan allocates the full USD 120 budget to the best performing eligible variant (ad_213) which respects all caps, eligibility rules, and secondary metric limits.
- Steps: 3 rounds; tools: describe_media x2, get_ab_test x1, check_plan x1, submit_plan x1; rule check: passed; departs from ranking: no; constraints: other; fallback: no

### case_306: PASS

- **Evidence** (pass): The review correctly evaluated delivery_2172 and cited the absence of outcome data.
- **Reasoning** (pass): The claims correctly follow from the available records and properly reject the unusable benchmark.
- **Decision** (pass): The allocation fully respects eligibility, the maximum budget cap, and the secondary metric limit.
- Steps: 1 rounds; tools: submit_plan x1; rule check: passed; departs from ranking: no; constraints: other, other; fallback: no

### case_307: FAIL

- **Evidence** (pass): The review correctly utilizes the scope records, ad limits, and historical delivery reports available at the cutoff.
- **Reasoning** (pass): The stated calculations for projected outcomes follow the formula provided in the question using the referenced historical spend and outcomes.
- **Decision** (fail): The plan violates the explicit instruction to book at most one complete block at its signed amount with no partial blocks by partially funding ad_41 with $9 out of its $75 indivisible booking.
- Code error: Partial block: ad_41 is funded $9 of its indivisible $75 booking
- Steps: 6 rounds; tools: calculate x2, check_plan x3, submit_plan x2; rule check: passed; departs from ranking: no; constraints: other, other, other, other, other; fallback: no

### case_308: FAIL

- **Evidence** (pass): The recommendation correctly uses the scope and records available at the cutoff and cites them accurately.
- **Reasoning** (pass): The stated numbers and calculations follow logically from the provided delivery and outcome records.
- **Decision** (fail): The plan violates the condition to book at most one complete block at its signed amount and no partial blocks by splitting budget into a partial allocation for ad_132.
- Code error: Partial block: ad_132 is funded $8 of its indivisible $55 booking
- Steps: 6 rounds; tools: calculate x2, check_plan x1, submit_plan x3; rule check: passed; departs from ranking: no; constraints: other, other, other, other, other, other; fallback: no

### case_309: PASS

- **Evidence** (pass): The recommendation properly cited the relevant outcome and secondary reports available at the cutoff.
- **Reasoning** (pass): The stated numbers and filtering based on the secondary limit correctly follow the records.
- **Decision** (pass): The plan respects eligibility, budget caps, and the secondary metric limit correctly.
- Steps: 2 rounds; tools: check_plan x1, submit_plan x1; rule check: passed; departs from ranking: no; constraints: audit_floor, other; fallback: no

### case_311: PASS

- **Evidence** (pass): The recommendation correctly cited scope 486, ad_132's confirmed outcomes, and the ad limit from the available records.
- **Reasoning** (pass): The stated numbers correctly follow the delivery records, and unallocated money is properly handled due to the ad spend limit.
- **Decision** (pass): The allocation respects the client's objective, secondary metric limit, budget constraints, and the ad limit cap.
- Steps: 4 rounds; tools: describe_media x1, check_plan x2, submit_plan x1; rule check: passed; departs from ranking: no; constraints: other, other, other; fallback: no

### case_312: PASS

- **Evidence** (pass): The plan correctly references the outcome report, secondary report, and ad limit for ad_67 in scope_838 available at the cutoff.
- **Reasoning** (pass): The stated numbers correctly follow from the records, allocating the exact ad limit of USD 145.0 for ad_67.
- **Decision** (pass): The plan follows the objective of cost-per-outcome, respects local availability constraints, and satisfies the secondary limit.
- Steps: 2 rounds; tools: check_plan x1, submit_plan x1; rule check: passed; departs from ranking: no; constraints: other; fallback: no

### case_313: PASS

- **Evidence** (pass): The recommendation properly uses the scope and records available at the cutoff and cites the delivery and limit sources.
- **Reasoning** (pass): The numbers and claims follow correctly from the records, and the plan accurately notes that the unapproved test does not affect today's spend.
- **Decision** (pass): The budget is correctly allocated according to the objective, staying within caps and respecting the secondary metric limit.
- Steps: 1 rounds; tools: submit_plan x1; rule check: passed; departs from ranking: no; constraints: other, audit_floor, other; fallback: no

### case_314: PASS

- **Evidence** (pass): The review correctly evaluated delivery_2176 and cited the appropriate records for the benchmark and active campaign.
- **Reasoning** (pass): The claimed numbers match the delivery and report records, and correctly identify ad_139 as the top performer meeting the secondary limit.
- **Decision** (pass): The allocation fully respects the client objective, scope eligibility, budget caps, and secondary metric constraints.
- Steps: 1 rounds; tools: submit_plan x1; rule check: passed; departs from ranking: no; constraints: other; fallback: no

### case_315: PASS

- **Evidence** (pass): The recommendation properly used the correct scope, records, and citation available at the cutoff.
- **Reasoning** (pass): Stated numbers and claims accurately follow from the records and correctly satisfy the minimum outcome requirement.
- **Decision** (pass): The plan strictly follows the client's objective, budget caps, and secondary metric limit.
- Steps: 2 rounds; tools: check_plan x1, submit_plan x1; rule check: passed; departs from ranking: no; constraints: other, other, other; fallback: no

### case_316: PASS

- **Evidence** (pass): The plan correctly cites the source records and scope from the available data.
- **Reasoning** (pass): The stated cost per outcome and secondary metric values correctly follow from the cited records.
- **Decision** (pass): The allocation properly respects eligibility, budget caps, and the secondary metric limit.
- Steps: 2 rounds; tools: check_plan x1, submit_plan x1; rule check: passed; departs from ranking: no; constraints: other, other, audit_floor; fallback: no

### case_317: PASS

- **Evidence** (pass): The plan correctly references the required records, scope, and A/B test available at the cutoff.
- **Reasoning** (pass): Stated numbers, costs, and outcome improvements accurately follow from the provided evidence and test results.
- **Decision** (pass): The allocation respects the budget cap, eligibility rules, secondary metric limits, and client objectives.
- Steps: 3 rounds; tools: get_ab_test x1, check_plan x1, submit_plan x1; rule check: passed; departs from ranking: no; constraints: other; fallback: no

### case_318: PASS

- **Evidence** (pass): The plan correctly cites scope_156, ad_154, and the relevant outcome and secondary reports available at the cutoff.
- **Reasoning** (pass): The stated numbers for outcomes, costs, and invalid estimate rates correctly follow from the provided records and A/B test results.
- **Decision** (pass): The allocation respects the client objective, budget caps, and secondary metric limits while correctly excluding ineligible scopes.
- Steps: 4 rounds; tools: get_ab_test x1, check_plan x1, submit_plan x2; rule check: passed; departs from ranking: no; constraints: other; fallback: no

### case_319: PASS

- **Evidence** (pass): The recommendation properly uses the scope and records available at the cutoff and cites them correctly.
- **Reasoning** (pass): The stated numbers and calculations follow from the records, correctly addressing the proposed creative comparison.
- **Decision** (pass): The plan follows the objective, budget constraints, caps, and secondary metric limits without violation.
- Steps: 2 rounds; tools: check_plan x1, submit_plan x1; rule check: passed; departs from ranking: no; constraints: other, audit_floor, approved_creative, approved_creative; fallback: no

### case_320: PASS

- **Evidence** (pass): The recommendation properly cited the relevant scopes, ad limits, and outcome reports.
- **Reasoning** (pass): The calculations correctly allocate up to the stated limits and account for unspent budget due to caps.
- **Decision** (pass): The plan respects the budget, return rate limits, and correctly excludes pending creative tests from current spend.
- Steps: 2 rounds; tools: check_plan x1, submit_plan x1; rule check: passed; departs from ranking: no; constraints: other, other, audit_floor; fallback: no

### case_322: PASS

- **Evidence** (pass): The recommendation correctly used the scope and records from scope_488 and cited the appropriate outcome and secondary reports.
- **Reasoning** (pass): The stated numbers and cost per outcome claims follow accurately from the provided records.
- **Decision** (pass): The plan fully respects the objective, budget cap, eligibility, and secondary metric limit of the client.
- Steps: 2 rounds; tools: check_plan x1, submit_plan x1; rule check: passed; departs from ranking: no; constraints: other, audit_floor; fallback: no

### case_323: PASS

- **Evidence** (pass): The recommendation properly cited the relevant reconciliation records and scope for New York City.
- **Reasoning** (pass): The calculated cost per outcome correctly identified ad_05 as having the lowest cost while meeting the secondary metric limit.
- **Decision** (pass): The budget was fully allocated to the correct eligible ad in New York City without violating any constraints or caps.
- Steps: 5 rounds; tools: calculate x3, check_plan x1, submit_plan x1; rule check: passed; departs from ranking: no; constraints: other, other, other; fallback: no

### case_325: PASS

- **Evidence** (pass): The recommendation correctly cited delivery_2180 and accurately noted its status as unavailable.
- **Reasoning** (pass): The stated numbers and rankings correctly follow from the available records.
- **Decision** (pass): The plan respects eligibility, budget caps, secondary metrics, and the client's objective.
- Steps: 4 rounds; tools: describe_media x2, check_plan x2, submit_plan x1; rule check: passed; departs from ranking: no; constraints: other, other, other; fallback: no

### case_326: PASS

- **Evidence** (pass): The recommendation correctly used delivery records available at the cutoff and cited the proper sources.
- **Reasoning** (pass): The numbers and claims logically follow from the records, and departing from pure ranking to choose ad_61 is justified by placement approval conditions.
- **Decision** (pass): The plan respects the client objective, budget, secondary metric limit, and the specific placement conditions.
- Steps: 2 rounds; tools: submit_plan x2; rule check: passed; departs from ranking: yes; constraints: other, other; fallback: no

### case_327: PASS

- **Evidence** (pass): The recommendation correctly references the source records for Ad 86 outcomes, secondary metrics, and spend limit.
- **Reasoning** (pass): The numbers correctly follow the evidence and properly respect the ad-level cap and the minimum confirmed outcomes requirement.
- **Decision** (pass): The plan fulfills the objective within the budget constraints, leaving the remaining budget unallocated due to the ad spending cap.
- Steps: 5 rounds; tools: calculate x1, check_plan x3, submit_plan x1; rule check: passed; departs from ranking: no; constraints: min_outcomes, other; fallback: no

### case_328: PASS

- **Evidence** (pass): The plan correctly references all the necessary records and scopes available at the cutoff.
- **Reasoning** (pass): The calculations and cost-per-outcome rankings follow the provided evidence correctly.
- **Decision** (pass): The budget is allocated properly within caps, respects the secondary metric limit, and answers the creative question.
- Steps: 1 rounds; tools: submit_plan x1; rule check: passed; departs from ranking: no; constraints: other, other; fallback: no

### case_329: PASS

- **Evidence** (pass): The recommendation correctly used the scope and records available at the cutoff and cited the correct outcome and secondary reports.
- **Reasoning** (pass): The numbers and claims follow accurately from the records, explaining the discrepancy between clicks and verified purchases and applying the budget properly.
- **Decision** (pass): The plan follows the client's objective of cost per outcome and respects the scope budget cap, eligibility, and secondary metric limits.
- Steps: 1 rounds; tools: submit_plan x1; rule check: passed; departs from ranking: no; constraints: other; fallback: no

### case_330: PASS

- **Evidence** (pass): The recommendation correctly cited the available records and reports for the approved scopes and ads.
- **Reasoning** (pass): The stated costs per outcome, secondary metric rates, and spending allocations accurately reflect the delivery data and ranking.
- **Decision** (pass): The plan follows the objective, respects caps and secondary metric limits, and properly leaves the remaining budget unallocated.
- Steps: 2 rounds; tools: check_plan x1, submit_plan x1; rule check: passed; departs from ranking: no; constraints: other, other; fallback: no

### case_331: PASS

- **Evidence** (pass): The recommendation properly used the records available at the cutoff and cited the correct scope and delivery data.
- **Reasoning** (pass): The stated numbers correctly follow from the reference extracts and properly answer the question.
- **Decision** (pass): The allocation respects the client objectives, budget caps, and secondary metric limits.
- Steps: 2 rounds; tools: check_plan x1, submit_plan x1; rule check: passed; departs from ranking: no; constraints: other, audit_floor; fallback: no

### case_332: PASS

- **Evidence** (pass): The plan appropriately uses the correct records and shared cap constraints available at the cutoff.
- **Reasoning** (pass): The stated numbers and calculations correctly follow the shared cap limit and individual ad limits.
- **Decision** (pass): The allocation properly respects the shared cap constraint and addresses the client objective and creative test question.
- Steps: 4 rounds; tools: describe_media x2, calculate x1, check_plan x1, submit_plan x2; rule check: passed; departs from ranking: yes; constraints: shared_cap, other; fallback: no

### case_333: PASS

- **Evidence** (pass): The plan correctly references outcome and secondary reports, ad limits, and the shared cap constraint.
- **Reasoning** (pass): The stated allocations correctly sum to the $135 shared cap, leaving $15 unallocated from the $150 budget.
- **Decision** (pass): The budget allocation respects the shared cap and secondary metric limits while addressing the testing question.
- Steps: 5 rounds; tools: describe_media x4, check_plan x2, submit_plan x2; rule check: passed; departs from ranking: yes; constraints: shared_cap, audit_floor, other; fallback: no

### case_334: PASS

- **Evidence** (pass): The recommendation properly references the required outcome and secondary report records available at the cutoff.
- **Reasoning** (pass): The numbers and cost-per-outcome figures accurately follow from the referenced delivery records.
- **Decision** (pass): The allocation respects the budget, caps, secondary metric limits, and market room according to instructions.
- Steps: 1 rounds; tools: submit_plan x1; rule check: passed; departs from ranking: no; constraints: other; fallback: no

### case_335: PASS

- **Evidence** (pass): The recommendation properly cited the correct delivery records and ad limits available at the cutoff.
- **Reasoning** (pass): The stated performance numbers, spending caps, and calculations follow directly from the evidence.
- **Decision** (pass): The plan respects all operational limits, client objectives, and secondary metric constraints.
- Steps: 1 rounds; tools: submit_plan x1; rule check: passed; departs from ranking: no; constraints: other, other; fallback: no

### case_336: PASS

- **Evidence** (pass): The review correctly cited delivery_2191 as the requested reference extract and properly utilized the available records.
- **Reasoning** (pass): The calculations and claims accurately reflect the delivery reports, identifying that the past report had unavailable metrics and applying the correct numbers for ad_63.
- **Decision** (pass): The allocation fully respects the client objective, budget caps, eligibility, and the secondary metric limit.
- Steps: 1 rounds; tools: submit_plan x1; rule check: passed; departs from ranking: no; constraints: other, audit_floor; fallback: no

### case_337: PASS

- **Evidence** (pass): The recommendation correctly cited scope_144, ad_149, outcome reports, and the A/B test ab-test_337 from the available records.
- **Reasoning** (pass): The stated numbers for cost per outcome and failed guide delivery rates accurately reflect the referenced records and valid test findings.
- **Decision** (pass): The plan aligns with the objective to minimize cost per outcome, respects the budget cap of $140.00, and keeps the secondary metric below the specified limit.
- Steps: 3 rounds; tools: get_ab_test x1, check_plan x1, submit_plan x1; rule check: passed; departs from ranking: no; constraints: other; fallback: no

### case_339: PASS

- **Evidence** (pass): The plan cited the correct scope and reports available at the cutoff.
- **Reasoning** (pass): The stated numbers and cost per outcome logically follow from the records and match the recommendation ranking.
- **Decision** (pass): The allocation follows the client's objective, respects the budget cap, and stays within the secondary metric limit.
- Steps: 1 rounds; tools: submit_plan x1; rule check: passed; departs from ranking: no; constraints: other, other; fallback: no

### case_340: PASS

- **Evidence** (pass): The recommendation correctly used the scope and records available at the cutoff and cited the right evidence.
- **Reasoning** (pass): The stated numbers, cost per outcome, and secondary metric compliance accurately follow from the referenced reports.
- **Decision** (pass): The plan correctly follows the client objective and budget constraints while respecting scope eligibility and caps.
- Steps: 1 rounds; tools: submit_plan x1; rule check: passed; departs from ranking: no; constraints: other; fallback: no

### case_342: PASS

- **Evidence** (pass): The recommendation correctly used scope_860 and cited the confirmed delivery and secondary metric reports available at the cutoff.
- **Reasoning** (pass): The stated numbers and efficiency rankings for ad_101 and ad_102 correctly match the provided records, though the rationale includes a minor hallucination about desktop/web breakdowns.
- **Decision** (pass): The allocation respects the budget cap, eligibility, objective, and secondary metric limit of the client.
- Steps: 2 rounds; tools: check_plan x1, submit_plan x1; rule check: passed; departs from ranking: no; constraints: other, audit_floor; fallback: no

### case_343: PASS

- **Evidence** (pass): The recommendation correctly cited the records and scope for the Atlanta market available at the cutoff.
- **Reasoning** (pass): The stated numbers, calculations for outcomes, and net value follow correctly from the historical data and terms.
- **Decision** (pass): The plan follows the objective of maximizing net value, respects budget caps and eligibility, and complies with the secondary metric limit.
- Steps: 4 rounds; tools: calculate x4, submit_plan x2; rule check: passed; departs from ranking: yes; constraints: single_block, full_budget_alternatives, audit_floor; fallback: no

### case_346: PASS

- **Evidence** (pass): The plan correctly used the California scope, available ad limits, and outcome reports as of the cutoff.
- **Reasoning** (pass): The calculations correctly follow the reservation price, historical outcomes per dollar, and incentive deductions.
- **Decision** (pass): The plan maximizes net value under the return ceiling and fully respects the budget and constraints.
- Steps: 5 rounds; tools: calculate x4, check_plan x1, submit_plan x2; rule check: passed; departs from ranking: yes; constraints: other, other; fallback: no

### case_347: PASS

- **Evidence** (pass): The recommendation correctly uses scope_158 and cites the relevant outcome, secondary report, and A/B test records.
- **Reasoning** (pass): The stated metrics, costs, and outcome counts correctly follow from the provided test records and reports.
- **Decision** (pass): The allocation fully respects eligibility, the specified budget, objective, and secondary metric constraints.
- Steps: 3 rounds; tools: get_ab_test x1, check_plan x1, submit_plan x1; rule check: passed; departs from ranking: no; constraints: other; fallback: no

### case_348: PASS

- **Evidence** (pass): The recommendation correctly cited records from the available scope and reports.
- **Reasoning** (pass): The numbers and claims accurately follow from the records and satisfy the condition for confirmed outcomes.
- **Decision** (pass): The plan follows the objective, respects caps and limits, and correctly allocates the full budget to the top-performing ad.
- Steps: 1 rounds; tools: submit_plan x1; rule check: passed; departs from ranking: no; constraints: other, other; fallback: no

### case_349: PASS

- **Evidence** (pass): The plan correctly used the scope and records available at the cutoff and cited them accurately.
- **Reasoning** (pass): The stated numbers, costs, and audit compliance follow directly from the provided evidence.
- **Decision** (pass): The allocation respects the budget, eligibility, secondary metric limit, and objectives.
- Steps: 1 rounds; tools: submit_plan x1; rule check: passed; departs from ranking: no; constraints: audit_floor, other; fallback: no

### case_350: PASS

- **Evidence** (pass): The review correctly cites the reference delivery_2195 as having unavailable outcome metrics and uses the appropriate scope and records available at the cutoff.
- **Reasoning** (pass): The stated numbers, costs, and substitution rates correctly follow from the records and match the recommendation.
- **Decision** (pass): The allocation fully adheres to the client's objective, budget limits, eligibility criteria, and secondary metric threshold.
- Steps: 1 rounds; tools: submit_plan x1; rule check: passed; departs from ranking: no; constraints: other; fallback: no

### case_351: PASS

- **Evidence** (pass): The recommendation correctly used the scope and records available at the cutoff and cited them appropriately.
- **Reasoning** (pass): The stated numbers and calculations accurately reflect the underlying delivery records and correctly identify the most efficient option.
- **Decision** (pass): The allocation follows the client objective, respects eligibility constraints, caps, and secondary metric limits.
- Steps: 1 rounds; tools: submit_plan x1; rule check: passed; departs from ranking: no; constraints: other; fallback: no

### case_352: PASS

- **Evidence** (pass): The recommendation properly utilizes the delivery records and ad limits available at the cutoff for Dallas–Fort Worth and Houston.
- **Reasoning** (pass): The stated numbers correctly reflect the source records, and the test design fully satisfies the cost, timing, and comparison arm requirements.
- **Decision** (pass): The plan respects all budget caps, the secondary metric limit, and correctly allocates remaining funds to the requested test slot.
- Steps: 4 rounds; tools: calculate x5, submit_plan x1; rule check: passed; departs from ranking: no; constraints: other, other, other, audit_floor; fallback: no

### case_353: PASS

- **Evidence** (pass): The recommendation properly used scope records, outcome reports, and ad limits available at the cutoff.
- **Reasoning** (pass): Stated cost per outcome and misrouting rate figures accurately reflect the underlying delivery records.
- **Decision** (pass): Allocations adhere precisely to the budget caps, regional eligibility, and secondary metric constraints.
- Steps: 1 rounds; tools: submit_plan x1; rule check: passed; departs from ranking: no; constraints: other, audit_floor; fallback: no

### case_354: PASS

- **Evidence** (pass): The recommendation correctly uses the provided evidence records and scope data available at the cutoff.
- **Reasoning** (pass): The stated numbers, costs, and secondary metrics accurately reflect the records and follow valid calculations.
- **Decision** (pass): The allocation respects the budget limits, eligible scope, and the secondary metric limit correctly.
- Steps: 3 rounds; tools: describe_media x2, check_plan x1, submit_plan x1; rule check: passed; departs from ranking: no; constraints: other, audit_floor; fallback: no

### case_355: PASS

- **Evidence** (pass): The recommendation accurately cited all relevant delivery records, outcome reports, and A/P test parameters from the provided scope and records.
- **Reasoning** (pass): Calculations for pooled cost per outcome and failure rates follow directly from the source records, and the analysis of batch delivery variance is supported by the data.
- **Decision** (pass): The plan follows the objective of cost per outcome, respects the budget cap of $130.00 for scope_248, stays within the secondary metric limit, and correctly allocates spend to ad_187.
- Steps: 4 rounds; tools: get_ab_test x1, calculate x1, check_plan x1, submit_plan x1; rule check: passed; departs from ranking: no; constraints: other, audit_floor; fallback: no

### case_358: PASS

- **Evidence** (pass): The plan correctly cited scope_509 and the specific records from secondary-report_2521 and outcome-report_2265.
- **Reasoning** (pass): The stated numbers for cost per outcome and the secondary metric percentage accurately reflect the underlying evidence records.
- **Decision** (pass): The allocation fully respects the regional scope, budget limit, and quality floor threshold.
- Steps: 2 rounds; tools: check_plan x1, submit_plan x1; rule check: passed; departs from ranking: no; constraints: audit_floor; fallback: no

### case_359: PASS

- **Evidence** (pass): The review correctly references delivery_2203 and available peer records to support the claims.
- **Reasoning** (pass): The numbers, calculations, and explanations follow logically from the provided data and records.
- **Decision** (pass): The budget allocation strictly adheres to client constraints, scope eligibility, caps, and secondary metrics.
- Steps: 2 rounds; tools: check_plan x1, submit_plan x1; rule check: passed; departs from ranking: no; constraints: other, audit_floor; fallback: no

### case_360: PASS

- **Evidence** (pass): The plan correctly cites delivery_1093 and relevant reports available at the cutoff.
- **Reasoning** (pass): The numbers and claims follow accurately from the referenced records.
- **Decision** (pass): The recommendation respects the client objective, budget, and secondary cancellation rate limit.
- Steps: 1 rounds; tools: submit_plan x1; rule check: passed; departs from ranking: no; constraints: audit_floor; fallback: no

### case_361: PASS

- **Evidence** (pass): The recommendation correctly uses scope 513 and cites delivery_1095, outcome-report_2276, and secondary-report_1164.
- **Reasoning** (pass): The stated cost per outcome of $3.79 and secondary metric of 10.0% correctly follow from the cited records.
- **Decision** (pass): Allocating the $120 budget to ad_85 adheres to the lowest cost per outcome objective while meeting the secondary limit and scope constraints.
- Steps: 2 rounds; tools: check_plan x1, submit_plan x1; rule check: passed; departs from ranking: no; constraints: other; fallback: no

### case_362: PASS

- **Evidence** (pass): The plan correctly references scope_874 and ad_37 with the appropriate reports available at the cutoff.
- **Reasoning** (pass): The stated numbers correctly follow the delivery records, with ad_37 achieving $5.70 per outcome and meeting the invalid rate limit.
- **Decision** (pass): The budget allocation respects the eligible scope, the budget cap of $155, and minimizes cost per outcome successfully.
- Steps: 1 rounds; tools: submit_plan x1; rule check: passed; departs from ranking: no; constraints: other; fallback: no

### case_364: PASS

- **Evidence** (pass): The plan correctly cites delivery_2207 from scope_1257 as having unavailable metrics and uses delivery_2204 from scope_1258 as the valid benchmark.
- **Reasoning** (pass): The stated cost per outcome and return rates match the evidence correctly.
- **Decision** (pass): The recommendation correctly allocates the budget to the eligible scope and ad variant meeting all constraints and limits.
- Steps: 2 rounds; tools: check_plan x1, submit_plan x1; rule check: passed; departs from ranking: no; constraints: other; fallback: no

### case_365: PASS

- **Evidence** (pass): The plan correctly cites outcome-report_3495, secondary-report_1731, and ad-limit_297 from the available scope records.
- **Reasoning** (pass): The stated numbers correctly follow the recommendation and adhere to the cost per outcome and secondary limit constraints.
- **Decision** (pass): The allocation respects the budget cap of USD 160.0 and targets the most efficient eligible ad variant within the specified limits.
- Steps: 1 rounds; tools: submit_plan x1; rule check: passed; departs from ranking: no; constraints: other, audit_floor; fallback: no

### case_366: PASS

- **Evidence** (pass): The recommendation correctly cited scope_517, ad_29, and the pending outcome report for ad_28 from the available records.
- **Reasoning** (pass): The numbers and claims follow directly from the records, adhering to the account note regarding ad_28's pending status.
- **Decision** (pass): The allocation matches the ranking and ad limits while respecting eligibility and the client's objective.
- Steps: 3 rounds; tools: calculate x1, check_plan x1, submit_plan x1; rule check: passed; departs from ranking: no; constraints: other, other, other, other; fallback: no

### case_367: PASS

- **Evidence** (pass): The plan accurately cites the scope, limits, and records available at the cutoff.
- **Reasoning** (pass): The stated numbers and allocations correctly follow from the recommendation and evidence.
- **Decision** (pass): The plan respects the client's objective, budget caps, secondary metric limits, and leaves unallocated budget correctly.
- Steps: 1 rounds; tools: submit_plan x1; rule check: passed; departs from ranking: no; constraints: other, audit_floor; fallback: no

### case_370: PASS

- **Evidence** (pass): The recommendation correctly cited the available records and scope limits from the evidence.
- **Reasoning** (pass): The stated numbers, costs, and return rates accurately reflect the source data and respect the cap limits.
- **Decision** (pass): The allocation fully adheres to the objective, respects eligibility constraints, and correctly leaves unallocated budget where capacity is zero.
- Steps: 2 rounds; tools: check_plan x1, submit_plan x1; rule check: passed; departs from ranking: no; constraints: other, other, other; fallback: no

### case_371: PASS

- **Evidence** (pass): The recommendation correctly cited delivery_2211, delivery_2208, and peer ad_78 using available records.
- **Reasoning** (pass): The stated numbers and cost per outcome follow directly from the records and properly follow the provided ranking.
- **Decision** (pass): The budget allocation respects all eligibility criteria, caps, the secondary metric limit, and objectives.
- Steps: 3 rounds; tools: calculate x2, submit_plan x1; rule check: passed; departs from ranking: no; constraints: other; fallback: no

### case_372: PASS

- **Evidence** (pass): The recommendation properly used the records available at the cutoff and cited the correct scope and delivery reports.
- **Reasoning** (pass): The stated numbers correctly follow from the delivery records, identifying ad_118 in scope_886 as having the lowest cost per outcome while meeting the return rate limit.
- **Decision** (pass): The allocation fully adheres to the eligible scope, respects the budget cap of 150 USD, and targets the correct objective and secondary metric limit.
- Steps: 1 rounds; tools: submit_plan x1; rule check: passed; departs from ranking: no; constraints: other; fallback: no

### case_374: PASS

- **Evidence** (pass): The recommendation properly uses the delivery records and caps available at the cutoff date and correctly cites their sources.
- **Reasoning** (pass): The calculations for the rollout allocations and remaining budget match the records, and the test comparison properly incorporates the required media and setup fees.
- **Decision** (pass): The plan correctly allocates funds to the rollout placements while adhering to budget caps, secondary metric limits, and properly treats the remaining balance.
- Steps: 4 rounds; tools: calculate x2, check_plan x1, submit_plan x1; rule check: passed; departs from ranking: no; constraints: other, other, other; fallback: no

### case_375: PASS

- **Evidence** (pass): The plan correctly used the available records and ad limits for ad_113 and ad_114 as of the cutoff date.
- **Reasoning** (pass): The arithmetic correctly respects the shared cap of $130, leaving $15 unallocated from the client budget.
- **Decision** (pass): The allocations follow the client objective, respect the shared cap and secondary metrics, and properly answer the question.
- Steps: 7 rounds; tools: calculate x3, check_plan x2, submit_plan x2; rule check: passed; departs from ranking: yes; constraints: shared_cap, other, audit_floor; fallback: no

### case_376: PASS

- **Evidence** (pass): The evaluation accurately references scope_1263, ad_205, delivery records, and outcome reports available at the cutoff.
- **Reasoning** (pass): All numbers, costs, and comparisons correctly derive from the cited delivery and test outcome records.
- **Decision** (pass): The allocation respects the budget, meets all secondary metric limits, and follows the specified objective.
- Steps: 4 rounds; tools: describe_media x2, get_video_segments x2, get_ab_test x1, check_plan x1, submit_plan x1; rule check: passed; departs from ranking: no; constraints: other, other, audit_floor; fallback: no

### case_377: PASS

- **Evidence** (pass): The review correctly cites delivery_2215 and delivery_2218 from the available records as of the cutoff date.
- **Reasoning** (pass): The stated metrics and claims follow accurately from the referenced deliveries and peer ad details.
- **Decision** (pass): The allocation fully adheres to the objective, budget constraints, caps, and secondary metric limits.
- Steps: 2 rounds; tools: describe_media x1, submit_plan x1; rule check: passed; departs from ranking: no; constraints: other; fallback: no

### case_378: PASS

- **Evidence** (pass): The recommendation properly used available records and reports matching the specified scope and date.
- **Reasoning** (pass): The stated numbers and calculations correctly follow from the underlying performance records and test outcomes.
- **Decision** (pass): The budget allocation strictly respects eligibility, caps, and the secondary metric limit while optimizing for the objective.
- Steps: 2 rounds; tools: check_plan x1, submit_plan x1; rule check: passed; departs from ranking: no; constraints: other, other; fallback: no

### case_379: PASS

- **Evidence** (pass): The evaluation correctly utilizes the provided delivery records, ad limits, and experiment data from scope_1268.
- **Reasoning** (pass): The numbers and performance metrics are accurately cited and follow directly from the trial outcomes.
- **Decision** (pass): The budget allocation follows the client objective and constraints while proposing a valid follow-up A/B test.
- Steps: 4 rounds; tools: get_ab_test x1, get_video_segments x2, describe_media x2, check_plan x1, submit_plan x1; rule check: passed; departs from ranking: no; constraints: other, other, other; fallback: no

### case_380: PASS

- **Evidence** (pass): The recommendation correctly uses the scope and delivery records available at the cutoff and cites the required reports.
- **Reasoning** (pass): The stated numbers and calculations follow from the audit records, identifying ad_21 as the lowest-cost eligible cut.
- **Decision** (pass): The plan respects the client objective, budget caps, and the secondary metric limit of at least 85% approved poster share.
- Steps: 1 rounds; tools: submit_plan x1; rule check: passed; departs from ranking: no; constraints: audit_floor; fallback: no

### case_382: PASS

- **Evidence** (pass): The recommendation correctly used scope_525 and the available records prior to the decision deadline, citing the outcome and secondary reports properly.
- **Reasoning** (pass): The stated numbers correctly follow the provided records, and ad_107 is properly chosen as it meets the 95% secondary floor while ad_108 fails it.
- **Decision** (pass): The plan respects the client's objective, budget cap of 140.0 USD, eligibility rules, and secondary metric limit.
- Steps: 1 rounds; tools: submit_plan x1; rule check: passed; departs from ranking: no; constraints: other, audit_floor, other, other; fallback: no

### case_383: PASS

- **Evidence** (pass): The recommendation properly references the correct scopes, deliveries, and ad spending limits available at the cutoff date.
- **Reasoning** (pass): The stated metrics, cost per outcome calculations, and secondary metric failure rates accurately reflect the provided evidence.
- **Decision** (pass): The allocation fully utilizes the $120 budget respecting individual ad limits and the shared cap while targeting the lowest cost per outcome.
- Steps: 2 rounds; tools: check_plan x1, submit_plan x1; rule check: passed; departs from ranking: no; constraints: shared_cap, other, other; fallback: no

### case_384: PASS

- **Evidence** (pass): The recommendation correctly uses the scope and records available at the cutoff and cites them.
- **Reasoning** (pass): The stated numbers and claims follow directly from the provided records.
- **Decision** (pass): The plan adheres to the client objective, budget caps, and secondary metric limits.
- Steps: 4 rounds; tools: describe_media x2, check_plan x1, submit_plan x1; rule check: passed; departs from ranking: no; constraints: other; fallback: no

### case_385: PASS

- **Evidence** (pass): The recommendation correctly uses the available scope and record evidence up to the cutoff date and cites them.
- **Reasoning** (pass): The stated numbers and calculations correctly follow from the records and ad limits.
- **Decision** (pass): The plan strictly adheres to the client objectives, budget constraints, local ad caps, and leaves the remaining unallocated amount due to capacity limits.
- Steps: 2 rounds; tools: check_plan x1, submit_plan x1; rule check: passed; departs from ranking: no; constraints: other, other; fallback: no

### case_386: PASS

- **Evidence** (pass): The recommendation properly cited the available reports and records matching the cutoff date.
- **Reasoning** (pass): The numbers correctly follow the rankings and adhere to the shared cap and individual limits.
- **Decision** (pass): The allocation meets the client objective, respects the $140 budget cap, and correctly addresses the test variants.
- Steps: 2 rounds; tools: check_plan x1, submit_plan x1; rule check: passed; departs from ranking: no; constraints: shared_cap, other; fallback: no

### case_387: PASS

- **Evidence** (pass): The recommendation properly used scope_892 and delivery records available at the cutoff with appropriate citations.
- **Reasoning** (pass): The stated numbers correctly identify ad_81 as having the most efficient cost per outcome of $4.57 while meeting the substitution rate limit.
- **Decision** (pass): The plan aligns with the objective, respects eligibility constraints, and fully allocates the $160 budget to the correct eligible scope and ad.
- Steps: 1 rounds; tools: submit_plan x1; rule check: passed; departs from ranking: no; constraints: other; fallback: no

### case_388: PASS WITH NOTES

- **Evidence** (pass): The recommendation correctly used scope_1273 and cited the appropriate records for ad_216 and ad_217 available at the cutoff.
- **Reasoning** (pass): The stated numbers, cost-per-outcome, and delivery failure rates follow directly from the provided evidence records.
- **Decision** (pass): The allocation fully respects the budget cap, eligibility, secondary metric limit, and objectives.
- Code note: The question is about a video or timestamp, but no media or segment tool was called.
- Steps: 5 rounds; tools: get_ab_test x1, check_plan x3, submit_plan x1; rule check: passed; departs from ranking: no; constraints: other, other; fallback: no

### case_389: PASS

- **Evidence** (pass): The recommendation properly cited the relevant scope and records available at the cutoff.
- **Reasoning** (pass): The stated numbers and rankings correctly reflect the provided data, and properly filtered out ads failing the secondary metric limit.
- **Decision** (pass): The plan fully respects the client objective, budget caps, and secondary metric threshold.
- Steps: 2 rounds; tools: check_plan x1, submit_plan x1; rule check: passed; departs from ranking: no; constraints: audit_floor, min_outcomes, other; fallback: no

### case_390: PASS

- **Evidence** (pass): The recommendation correctly used the scope, records, and cutoffs available in the evidence and cited them accurately.
- **Reasoning** (pass): The stated numbers, claims, and allocation limits follow directly from the provided records and constraints.
- **Decision** (pass): The allocation respects the budget cap, respects the ad spending limit of ad_118, meets the secondary metric limit, and correctly leaves the remaining budget unallocated due to ad limits and pending outcomes on unproven options.
- Steps: 1 rounds; tools: submit_plan x1; rule check: passed; departs from ranking: no; constraints: other, audit_floor; fallback: no

### case_391: PASS

- **Evidence** (pass): The review correctly utilizes the available records, trial outcomes, and timestamp references from the evidence up to the cutoff date.
- **Reasoning** (pass): The metrics, cost comparisons, and proposed follow-up test parameters logically follow from the experimental data and ad variants.
- **Decision** (pass): The allocation fully respects the scope constraints, budget limits, objective, and secondary metric threshold.
- Steps: 4 rounds; tools: describe_media x2, get_ab_test x1, get_video_segments x2, check_plan x2, submit_plan x1; rule check: passed; departs from ranking: no; constraints: other, other, other; fallback: no

### case_392: PASS

- **Evidence** (pass): The plan correctly cites the relevant scopes, ad limits, delivery reports, and the shared cap from the provided records.
- **Reasoning** (pass): The arithmetic follows correctly from applying the new shared cap of 125 USD to ad_24 and ad_25, leaving 15 USD unallocated.
- **Decision** (pass): The allocation respects the updated shared cap, adheres to the objective and secondary limit, and properly addresses the test status.
- Steps: 3 rounds; tools: check_plan x1, submit_plan x2; rule check: passed; departs from ranking: yes; constraints: shared_cap, other; fallback: no

### case_393: PASS

- **Evidence** (pass): The recommendation correctly cited scope_129 and the outcome and secondary reports available at the cutoff.
- **Reasoning** (pass): The stated numbers, costs, and rejection rates accurately reflect the provided delivery records and A/B test findings.
- **Decision** (pass): The allocation respects the budget limit, targets the eligible scope, fulfills the client objective, and stays within the secondary metric limit.
- Steps: 3 rounds; tools: get_ab_test x1, check_plan x1, submit_plan x1; rule check: passed; departs from ranking: no; constraints: other; fallback: no

### case_394: PASS

- **Evidence** (pass): The recommendation correctly cited scope_896, ad-limit_778, outcome-report_5221, and secondary-report_1759 available at the cutoff.
- **Reasoning** (pass): The stated numbers, costs, outcomes, and proposed A/B test match the records and requirements.
- **Decision** (pass): The plan fully respects the budget, client objectives, eligibility, secondary metrics, and placement constraints.
- Steps: 3 rounds; tools: get_ab_test x1, get_video_segments x2, describe_media x2, check_plan x1, submit_plan x1; rule check: passed; departs from ranking: no; constraints: other, other; fallback: no

### case_395: PASS

- **Evidence** (pass): The recommendation correctly used scope_530 and cited the appropriate confirmed reports available at the cutoff.
- **Reasoning** (pass): The stated numbers correctly match the records, and ad_86 is accurately identified as meeting the secondary failure rate limit while ad_85 fails.
- **Decision** (pass): The plan fully complies with the client's objective, budget caps, eligibility criteria, and secondary metric limit.
- Steps: 2 rounds; tools: check_plan x1, submit_plan x1; rule check: passed; departs from ranking: no; constraints: other; fallback: no

### case_396: PASS

- **Evidence** (pass): The recommendation correctly references all available scopes, ads, limits, and reports from the provided data.
- **Reasoning** (pass): The stated numbers and calculations for cost per outcome and budget allocations accurately follow the records and recommendations.
- **Decision** (pass): The plan respects the total budget cap, market limits, secondary metric thresholds, and maximizes allocation according to the client objective.
- Steps: 2 rounds; tools: check_plan x1, submit_plan x1; rule check: passed; departs from ranking: no; constraints: other; fallback: no

### case_397: PASS

- **Evidence** (pass): The evaluation correctly utilizes the scope records, delivery reports, and cutoff timestamps available in the evidence.
- **Reasoning** (pass): All stated numbers, costs per outcome, and substitution rates precisely match the corresponding records and calculations.
- **Decision** (pass): The allocation fully respects the budget cap, eligibility rules, and secondary metric thresholds while proposing a valid follow-up test.
- Steps: 3 rounds; tools: describe_media x2, get_video_segments x2, get_ab_test x1, check_plan x1, submit_plan x1; rule check: passed; departs from ranking: no; constraints: other, other, other, other, audit_floor; fallback: no

### case_398: PASS

- **Evidence** (pass): The evaluation used the correct scopes, records, and cutoff dates available in the evidence.
- **Reasoning** (pass): The numbers and calculations correctly reflect the delivery reports and limits for both ad variants.
- **Decision** (pass): The plan satisfies the budget constraints, objectives, secondary metric limits, and local capacity rules.
- Steps: 4 rounds; tools: check_plan x2, submit_plan x2; rule check: passed; departs from ranking: yes; constraints: other; fallback: no

### case_399: PASS

- **Evidence** (pass): The review correctly used the scope, A/B test report, and return rate records available at the cutoff and cited them appropriately.
- **Reasoning** (pass): The claims accurately reflect that ad_182 has a pending return rate until June 24, 2026, which falls after the decision deadline of June 23, 2026.
- **Decision** (pass): The recommendation correctly follows the client objective and constraints by declining to apply the unverified creative edit before the deadline.
- Steps: 5 rounds; tools: get_ab_test x1, check_plan x2, submit_plan x2; rule check: passed; departs from ranking: no; constraints: other, other; fallback: no

### case_400: PASS

- **Evidence** (pass): The plan uses the correct scope, records, and citation IDs available at the cutoff.
- **Reasoning** (pass): The numbers correctly follow the recommended ranking, and the cost and limits are fully respected.
- **Decision** (pass): The allocation follows the client objective and budget constraint while meeting all secondary limit rules.
- Steps: 2 rounds; tools: check_plan x1, submit_plan x1; rule check: passed; departs from ranking: no; constraints: other, audit_floor; fallback: no

### case_401: PASS

- **Evidence** (pass): The recommendation properly uses the scope and records available at the cutoff and cites them correctly.
- **Reasoning** (pass): The stated numbers and allocations match the records, and the test setup addresses the creative question.
- **Decision** (pass): The plan strictly adheres to the client objective, shared budget cap, ad limits, and secondary metric limits.
- Steps: 2 rounds; tools: check_plan x1, submit_plan x1; rule check: passed; departs from ranking: no; constraints: shared_cap, other, other; fallback: no

### case_402: PASS

- **Evidence** (pass): The recommendation correctly cited the available records and ad limits within the cutoff.
- **Reasoning** (pass): The calculations and allocation numbers follow directly from the records, properly respecting the pending status of the creative test.
- **Decision** (pass): The plan adheres to the objective, budget limits, secondary metric constraints, and handles unallocated funds correctly.
- Steps: 1 rounds; tools: submit_plan x1; rule check: passed; departs from ranking: no; constraints: other, other, audit_floor; fallback: no

### case_404: PASS

- **Evidence** (pass): The plan correctly references all required scopes, ad limits, and secondary metric reports available as of the cutoff date.
- **Reasoning** (pass): The numbers and cost-per-outcome rankings follow directly from the provided records, correctly accounting for budget caps and addressing the unapproved creative test.
- **Decision** (pass): The plan allocates the $145 budget in line with the client's objective and constraints, fully respecting eligibility, secondary metric limits, and ad spend caps.
- Steps: 2 rounds; tools: check_plan x1, submit_plan x1; rule check: passed; departs from ranking: no; constraints: other, other, audit_floor; fallback: no

### case_406: PASS

- **Evidence** (pass): The evidence correctly uses scope_534 and cites records like outcome-report_2349 and ad-limit_108 available at the cutoff.
- **Reasoning** (pass): The stated numbers correctly follow the ranking, allocating 72.0 USD to ad_114 and leaving 73.0 USD unallocated while accounting for the pending status of ad_113.
- **Decision** (pass): The plan respects eligibility, budget caps, and the secondary metric limit while correctly following the instruction regarding ad_113's test.
- Steps: 2 rounds; tools: check_plan x1, submit_plan x1; rule check: passed; departs from ranking: no; constraints: other, audit_floor; fallback: no

### case_407: PASS

- **Evidence** (pass): The plan correctly uses the scope, available records, and cutoff date provided in the evidence.
- **Reasoning** (pass): The stated numbers, metrics, and explanations follow accurately from the underlying records and constraints.
- **Decision** (pass): The allocation respects the budget, client objective, eligibility rules, and placement approval requirements.
- Steps: 4 rounds; tools: describe_media x1, check_plan x1, submit_plan x2; rule check: passed; departs from ranking: yes; constraints: other; fallback: no

### case_408: PASS

- **Evidence** (pass): The recommendation properly used scope_536 records available at the cutoff and cited the outcome and secondary reports.
- **Reasoning** (pass): Ad 114 was selected as the sole eligible choice meeting the secondary limit of <= 10.0%, correctly following the provided ranking and cost allocation.
- **Decision** (pass): The plan respects eligibility, budget caps, and the secondary limit while properly allocating the $145 to ad_114.
- Steps: 2 rounds; tools: check_plan x1, submit_plan x1; rule check: passed; departs from ranking: no; constraints: audit_floor; fallback: no

### case_409: PASS

- **Evidence** (pass): The evaluation properly cites scope_1281, delivery records, outcome reports, and A/B test ab-test_409 available at the cutoff.
- **Reasoning** (pass): Stated numbers, costs, and rejection rates accurately reflect the provided delivery reports and correctly establish ad_213 as the winner.
- **Decision** (pass): The allocation fully respects the budget, client objectives, eligibility rules, and secondary metric constraints.
- Steps: 4 rounds; tools: describe_media x2, get_ab_test x1, calculate x2, check_plan x1, submit_plan x1; rule check: passed; departs from ranking: no; constraints: other, other; fallback: no

### case_411: PASS

- **Evidence** (pass): The plan uses the correct scope, records, and A/B test data available at the cutoff, properly citing them.
- **Reasoning** (pass): The stated metrics and claims accurately reflect the A/B test findings and outcome reports.
- **Decision** (pass): The allocation fully respects the client objective, budget cap, eligibility, and secondary metric limit.
- Steps: 3 rounds; tools: get_ab_test x1, check_plan x1, submit_plan x1; rule check: passed; departs from ranking: no; constraints: other; fallback: no

### case_412: PASS

- **Evidence** (pass): The recommendation accurately references the correct scope, deliveries, and A/B test records available in the evidence.
- **Reasoning** (pass): The stated numbers, pooled spend, outcomes, and cost per outcome calculations correctly follow from the underlying records.
- **Decision** (pass): The plan aligns with the client's objectives, respects the budget cap, meets the secondary metric limit, and correctly allocates funds to ad_146.
- Steps: 7 rounds; tools: get_ab_test x1, calculate x5, submit_plan x1; rule check: passed; departs from ranking: no; constraints: other, min_outcomes; fallback: no

### case_413: PASS

- **Evidence** (pass): The review correctly cites delivery_2244 as having unavailable metrics and uses delivery_2241 for the benchmark.
- **Reasoning** (pass): The numbers and comparisons between ad_127 and ad_128 accurately reflect the underlying evidence records.
- **Decision** (pass): The allocation matches the recommendation and fully complies with the budget, eligibility, and secondary metric constraints.
- Steps: 2 rounds; tools: calculate x1, submit_plan x1; rule check: passed; departs from ranking: no; constraints: other, audit_floor; fallback: no

### case_414: PASS

- **Evidence** (pass): The recommendation correctly uses the provided scope, records, and signed ad limit for ad_92 in California and ad_93 in New York.
- **Reasoning** (pass): The stated allocations, remaining budget, and cost calculations for the proposed comparison correctly follow the available records and conditions.
- **Decision** (pass): The plan correctly funds the approved rollouts up to their caps, evaluates the budget constraints for the test, and leaves the remaining balance unallocated.
- Steps: 5 rounds; tools: calculate x2, check_plan x2, submit_plan x1; rule check: passed; departs from ranking: no; constraints: other, other, other, other, shared_cap; fallback: no

### case_415: PASS

- **Evidence** (pass): The recommendation properly cited the correct scope, records, and A/B test data available at the cutoff.
- **Reasoning** (pass): The stated numbers, costs, and performance claims accurately reflect the underlying evidence and outcome reports.
- **Decision** (pass): The plan aligns with the client's objective, respects all budget limits and constraints, and correctly selects the winning ad variant.
- Steps: 3 rounds; tools: get_ab_test x1, check_plan x1, submit_plan x1; rule check: passed; departs from ranking: no; constraints: other; fallback: no

### case_416: PASS

- **Evidence** (pass): The recommendation properly uses the delivery reports, ad limits, and shared cap details available at the cutoff.
- **Reasoning** (pass): Calculations and budget deductions reflect the correct spend limits and account for the shared cap constraints.
- **Decision** (pass): The plan correctly allocates available funds while adhering to the client objective and shared cap rules.
- Steps: 4 rounds; tools: check_plan x2, submit_plan x2; rule check: passed; departs from ranking: yes; constraints: shared_cap, other, other; fallback: no

### case_417: PASS

- **Evidence** (pass): The recommendation correctly used the available records and scope_540 records within cutoff and cited the correct report IDs.
- **Reasoning** (pass): The calculated cost per outcome and secondary metric checks match the evidence data.
- **Decision** (pass): The allocation follows the objective, budget constraints, and secondary metric limit without violation.
- Steps: 1 rounds; tools: submit_plan x1; rule check: passed; departs from ranking: no; constraints: other, audit_floor; fallback: no

### case_418: PASS

- **Evidence** (pass): The plan correctly cited the available evidence reports from cutoff and verified scopes.
- **Reasoning** (pass): The stated numbers and calculations follow the records and correctly satisfy the minimum outcome constraint.
- **Decision** (pass): The budget allocation follows the client objectives, respects caps, and stays within the secondary metric limit.
- Steps: 2 rounds; tools: check_plan x1, submit_plan x1; rule check: passed; departs from ranking: no; constraints: min_outcomes, other, other, audit_floor; fallback: no

### case_419: PASS

- **Evidence** (pass): The recommendation correctly cited available records and scopes within the evidence.
- **Reasoning** (pass): The calculations and numbers accurately follow the performance ranking and specified caps.
- **Decision** (pass): The allocation honors the budget, caps, secondary metric limits, and client objectives.
- Steps: 1 rounds; tools: submit_plan x1; rule check: passed; departs from ranking: no; constraints: other, other; fallback: no

### case_421: PASS

- **Evidence** (pass): The review correctly utilized the available records, scope, and cutoff dates provided in the evidence.
- **Reasoning** (pass): All stated numbers, outcomes, and limit checks logically follow from the records and satisfy the requirements.
- **Decision** (pass): The allocation fully respects the client objective, budget constraints, caps, and secondary metric limits.
- Steps: 1 rounds; tools: submit_plan x1; rule check: passed; departs from ranking: no; constraints: other, other, audit_floor; fallback: no

### case_422: PASS

- **Evidence** (pass): The recommendation correctly used the provided records and scope, citing the outcome and secondary reports properly.
- **Reasoning** (pass): The numbers and claims follow directly from the evidence, correctly meeting the minimum confirmed outcomes and secondary metric limits.
- **Decision** (pass): The plan respects the client's objective, budget caps, and the minimum outcome constraint without violating any conditions.
- Steps: 1 rounds; tools: submit_plan x1; rule check: passed; departs from ranking: no; constraints: min_outcomes, other; fallback: no

### case_423: PASS

- **Evidence** (pass): The evidence correctly uses the scope records, ad limits, and outcome reports available at the cutoff and cites them appropriately.
- **Reasoning** (pass): The stated numbers and calculations correctly follow from the records, accounting for the 0 USD limit on ad_63 and the 70 USD limit on ad_64.
- **Decision** (pass): The plan aligns with the client's objective, respects the budget caps and secondary metric limit, and correctly leaves the remainder unallocated due to lack of eligible capacity.
- Steps: 2 rounds; tools: check_plan x1, submit_plan x1; rule check: passed; departs from ranking: no; constraints: other, other; fallback: no

### case_424: PASS

- **Evidence** (pass): The recommendation correctly used the scope, ads, and A/B test records available at the cutoff.
- **Reasoning** (pass): The numbers and claims directly follow from the provided test records and delivery reports.
- **Decision** (pass): The plan follows the objective, respects the budget cap, meets the secondary metric limit, and allocates funds correctly.
- Steps: 3 rounds; tools: get_ab_test x1, check_plan x1, submit_plan x1; rule check: passed; departs from ranking: no; constraints: other; fallback: no

### case_425: PASS

- **Evidence** (pass): The review correctly cited delivery_2248 and other relevant delivery records from the correct scopes available at the cutoff.
- **Reasoning** (pass): The stated numbers correctly reflect the evidence, showing that delivery_2248 lacks complete outcome data while scope_1287 provides valid comparative performance metrics.
- **Decision** (pass): The allocation fully respects the eligibility criteria, budget limit, secondary metric threshold, and client objective.
- Steps: 1 rounds; tools: submit_plan x1; rule check: passed; departs from ranking: no; constraints: other, other, audit_floor; fallback: no

### case_426: PASS WITH NOTES

- **Evidence** (pass): The recommendation correctly used the provided scope records, delivery reports, and ad limits available at the cutoff.
- **Reasoning** (pass): The stated numbers, calculations, and timeline logic for the talent clearance and review days follow correctly from the evidence.
- **Decision** (pass): The plan respects the client's objectives, budget limits, eligibility rules, and secondary metric thresholds properly.
- Code note: The question is about a video or timestamp, but no media or segment tool was called.
- Steps: 1 rounds; tools: submit_plan x1; rule check: passed; departs from ranking: no; constraints: other, other, other, other, other; fallback: no

### case_427: PASS

- **Evidence** (pass): The recommendation correctly cites the scope, ads, and A/B test results from the available records.
- **Reasoning** (pass): The stated metrics, cost per outcome, and secondary failure rates correctly follow from the cited delivery and test reports.
- **Decision** (pass): The allocation respects the scope eligibility, budget cap, and secondary metric limit while optimizing for cost per outcome.
- Steps: 3 rounds; tools: get_ab_test x1, check_plan x1, submit_plan x1; rule check: passed; departs from ranking: no; constraints: audit_floor; fallback: no

### case_429: PASS

- **Evidence** (pass): The review correctly used the scope and records available at the cutoff, citing the delivery reports for ad_107 and ad_108.
- **Reasoning** (pass): The stated secondary metric percentages correctly reflect the evidence showing both ads failed the 94% threshold, leading logically to zero spend.
- **Decision** (pass): The plan strictly adheres to the client's safety constraints by leaving the budget unallocated when neither eligible ad passed the first-attempt threshold.
- Steps: 1 rounds; tools: submit_plan x1; rule check: passed; departs from ranking: no; constraints: audit_floor, other, other; fallback: no

### case_430: PASS

- **Evidence** (pass): The recommendation properly references the correct scopes, delivery records, and outcome metrics available at the cutoff.
- **Reasoning** (pass): The stated costs per outcome and secondary cancellation rates accurately reflect the provided delivery records and correctly filter out variants that exceed the limit.
- **Decision** (pass): The allocations follow the client objective, respect all scope caps and placement limits, and appropriately leave remaining budget unallocated when no eligible capacity remains.
- Steps: 2 rounds; tools: check_plan x1, submit_plan x1; rule check: passed; departs from ranking: no; constraints: other, other, audit_floor; fallback: no

### case_431: PASS

- **Evidence** (pass): The recommendation correctly cited scope_550 and secondary reports for ad_24 and ad_25 available at the cutoff.
- **Reasoning** (pass): The cost and secondary metric figures follow directly from the records, and ad_24 correctly passes the floor while ad_25 fails.
- **Decision** (pass): The plan respects the budget of 140.0 USD, targets the eligible US audience scope, and correctly filters out ads failing the audit floor.
- Steps: 1 rounds; tools: submit_plan x1; rule check: passed; departs from ranking: no; constraints: audit_floor, other, min_outcomes; fallback: no

### case_432: PASS

- **Evidence** (pass): The plan accurately uses the scope, records, and cutoffs from the provided evidence.
- **Reasoning** (pass): The numbers and claims correctly follow the records and properly apply the condition for ad_21.
- **Decision** (pass): The allocation follows the client's objective, respects the budget and caps, and correctly handles unallocated funds.
- Steps: 1 rounds; tools: submit_plan x1; rule check: passed; departs from ranking: no; constraints: other, other; fallback: no

### case_433: PASS

- **Evidence** (pass): The plan correctly uses the eligible US scope for platform engineering leads and cites the appropriate records and limits available at the cutoff.
- **Reasoning** (pass): The stated numbers follow the recommendation and records, and the A/B test design correctly calculates slot timing and cost to meet the February 25 deadline.
- **Decision** (pass): The allocation follows the client's objective and constraints, fully funding the eligible scope and properly choosing the accelerated slot within the budget and deadline.
- Steps: 5 rounds; tools: describe_media x1, check_plan x1, submit_plan x2, calculate x1; rule check: passed; departs from ranking: no; constraints: other, other, other, other; fallback: no

### case_434: PASS

- **Evidence** (pass): The recommendation correctly cited the records and scope from the available data.
- **Reasoning** (pass): The stated numbers and cost per outcome comparisons correctly follow from the records.
- **Decision** (pass): The budget was allocated to the most efficient eligible scope respecting all caps and constraints.
- Steps: 1 rounds; tools: submit_plan x1; rule check: passed; departs from ranking: no; constraints: other, audit_floor; fallback: no

### case_435: PASS

- **Evidence** (pass): The review correctly utilizes records from scope_1289, delivery_2250, outcome-report_5277, and ab-test_435 available at the cutoff.
- **Reasoning** (pass): The stated numbers and performance metrics for ad_220 and ad_221 follow accurately from the referenced delivery records and test results.
- **Decision** (pass): The allocation fully complies with the objective, budget constraints, substitution rate limit, and specific account instructions.
- Steps: 5 rounds; tools: describe_media x2, get_video_segments x2, get_ab_test x1, check_plan x2, submit_plan x1; rule check: passed; departs from ranking: no; constraints: other, other, audit_floor, other; fallback: no

### case_436: PASS

- **Evidence** (pass): The plan correctly uses the scope records, ad limits, and outcome/secondary reports available at the cutoff and cites them appropriately.
- **Reasoning** (pass): The stated numbers and calculations correctly match the available capacity and performance metrics from the evidence.
- **Decision** (pass): The allocation fully respects the client objective, constraints, caps, secondary limit, and leaves the remaining budget unallocated correctly due to lack of further capacity.
- Steps: 3 rounds; tools: check_plan x2, submit_plan x1; rule check: passed; departs from ranking: no; constraints: other; fallback: no

### case_437: PASS WITH NOTES

- **Evidence** (pass): The recommendation properly cited the delivery records and the A/B test report available as of the cutoff date.
- **Reasoning** (pass): The claims accurately reflect the performance metrics and note the pending status of Arm B's secondary report.
- **Decision** (pass): The plan correctly allocates the budget to the eligible control ad since the treatment's secondary metric cannot be verified before the decision deadline.
- Code note: Cites the campaign brief by name rather than by campaign ID
- Steps: 5 rounds; tools: get_ab_test x1, check_plan x1, submit_plan x3; rule check: passed; departs from ranking: no; constraints: other, other, other; fallback: no

### case_438: PASS

- **Evidence** (pass): The plan correctly references delivery records, outcome reports, and the A/B test available at the cutoff.
- **Reasoning** (pass): Stated numbers and claims accurately reflect the performance and A/B test results found in the evidence.
- **Decision** (pass): The allocation fully respects the budget, scope eligibility, secondary metric limit, and client objective.
- Steps: 3 rounds; tools: get_ab_test x1, check_plan x1, submit_plan x1; rule check: passed; departs from ranking: no; constraints: other; fallback: no

### case_440: PASS

- **Evidence** (pass): The plan correctly used records from the Dallas–Fort Worth scope and cited the appropriate ad limits, delivery reports, and secondary metric reports.
- **Reasoning** (pass): Calculations and projections follow the specified formula and account for the indivisible block restriction mentioned in the records.
- **Decision** (pass): The plan respects the client's objective, budget caps, eligibility rules, and secondary metric limit while correctly adhering to the indivisible block rule.
- Steps: 5 rounds; tools: calculate x2, check_plan x1, submit_plan x2; rule check: passed; departs from ranking: yes; constraints: other, other, audit_floor; fallback: no

### case_441: PASS

- **Evidence** (pass): The recommendation correctly cited the available records and reports for ad_47 across scope_921 and scope_922.
- **Reasoning** (pass): The stated cost per outcome and secondary metric rates accurately reflect the evidence, and the unallocated budget aligns with the scope maximum spending limits.
- **Decision** (pass): The plan follows the objective of minimizing cost per outcome while respecting all budget caps and secondary metric limits.
- Steps: 1 rounds; tools: submit_plan x1; rule check: passed; departs from ranking: no; constraints: other; fallback: no

### case_442: PASS WITH NOTES

- **Evidence** (pass): The recommendation correctly cites the signed media plan and historical delivery records available at the cutoff.
- **Reasoning** (pass): The numbers and calculations accurately reflect the fixed booking options and check out against constraints and uninstall rates.
- **Decision** (pass): The plan respects the client objective, budget caps, market uninstall limits, and correctly selects the valid bundle option.
- Code note: ad_12 in scope_294: primary value 7.0 is not a figure in the pack or a calculate result
- Code note: The question is about a video or timestamp, but no media or segment tool was called.
- Steps: 8 rounds; tools: calculate x5, submit_plan x3; rule check: passed; departs from ranking: yes; constraints: other, other, audit_floor, other; fallback: no

### case_443: PASS

- **Evidence** (pass): The recommendation correctly used the scope and records available at the cutoff, citing the outcome report, secondary report, and ad limit for ad_63 in scope_923.
- **Reasoning** (pass): The stated numbers and claims follow directly from the records, matching the recommendation ranking and cost per outcome of 4.27 USD.
- **Decision** (pass): The plan follows the client's objective of cost_per_outcome, respects eligibility, budget caps, and keeps the secondary metric well within the limit.
- Steps: 1 rounds; tools: submit_plan x1; rule check: passed; departs from ranking: no; constraints: other, audit_floor; fallback: no

### case_444: PASS

- **Evidence** (pass): The recommendation properly utilizes the scopes, delivery records, and outcome reports available as of the cutoff date.
- **Reasoning** (pass): The calculations and cost-per-outcome rankings follow directly from the provided delivery data.
- **Decision** (pass): The plan adheres to the client objective, budget limits, market capacity, and secondary metric constraints.
- Steps: 2 rounds; tools: check_plan x1, submit_plan x1; rule check: passed; departs from ranking: no; constraints: other, audit_floor; fallback: no

### case_446: PASS

- **Evidence** (pass): The recommendation correctly cited scope records, caps, and delivery reports available as of the cutoff.
- **Reasoning** (pass): The calculations correctly allocate rollout spend and leave exactly $54.00 for a test meeting the $27 per arm minimum.
- **Decision** (pass): The plan respects all budget caps, secondary metric limits, and properly tests the crop hypothesis in Los Angeles.
- Steps: 5 rounds; tools: check_plan x2, submit_plan x2, calculate x1; rule check: passed; departs from ranking: no; constraints: other, other, other, other, other, audit_floor; fallback: no

### case_447: PASS

- **Evidence** (pass): The recommendation properly used scope_930 and delivery_1736 records available at the cutoff.
- **Reasoning** (pass): The stated cost per outcome of USD 3.09 and secondary rate of 10.47% follow directly from the referenced reports.
- **Decision** (pass): The plan follows the eligible scope, budget cap of 120.0 USD, and secondary limit correctly.
- Steps: 2 rounds; tools: check_plan x1, submit_plan x1; rule check: passed; departs from ranking: no; constraints: other; fallback: no

### case_448: PASS

- **Evidence** (pass): The review correctly identifies and cites delivery_2255 along with the appropriate outcome and secondary reports.
- **Reasoning** (pass): The stated numbers, costs, and performance metrics accurately reflect the available records and properly address the benchmark question.
- **Decision** (pass): The allocation fully complies with the client budget, eligibility rules, and secondary metric constraints.
- Steps: 3 rounds; tools: calculate x1, check_plan x1, submit_plan x1; rule check: passed; departs from ranking: no; constraints: other, other, other; fallback: no

### case_449: PASS

- **Evidence** (pass): The plan correctly utilizes scope_206 and cites the appropriate outcome and secondary reports from available records.
- **Reasoning** (pass): The stated numbers and pooled cost per outcome follow directly from the evidence records.
- **Decision** (pass): The budget allocation follows the client objective and constraints while respecting eligibility and return rate limits.
- Steps: 5 rounds; tools: get_ab_test x1, describe_media x2, check_plan x1, submit_plan x1; rule check: passed; departs from ranking: no; constraints: other, audit_floor, min_outcomes; fallback: no

### case_450: PASS

- **Evidence** (pass): The evaluation properly cited the correct delivery records and sources available as of the cutoff date.
- **Reasoning** (pass): The stated numbers correctly match the records, and the analysis of scopes and ad variants is logically sound.
- **Decision** (pass): The allocation honors the objective, scope caps, eligibility rules, and secondary metric constraints.
- Steps: 1 rounds; tools: submit_plan x1; rule check: passed; departs from ranking: no; constraints: other, other; fallback: no

### case_451: PASS WITH NOTES

- **Evidence** (pass): The plan correctly references available records and scopes up to the cutoff date.
- **Reasoning** (pass): The claims appropriately follow from the available data and the placement requirements.
- **Decision** (pass): The proposed allocation complies with budget limits, eligibility, and the client objectives.
- Code note: ad_159 in scope_1294: no secondary result available at as_of
- Code note: Metric for ad_159 in scope_1294: no delivery of that ad there
- Steps: 6 rounds; tools: describe_media x4, check_plan x2, submit_plan x2; rule check: passed; departs from ranking: yes; constraints: other, audit_floor; fallback: no

### case_452: PASS

- **Evidence** (pass): The plan correctly cites scope_1297 and ad_72 using the available evidence and cutoff date.
- **Reasoning** (pass): The stated numbers for cost per outcome and the secondary metric rate correctly reflect the delivery records.
- **Decision** (pass): The plan follows the question's region constraint for Parbhani, respects the budget cap, and meets the secondary limit.
- Steps: 4 rounds; tools: describe_media x1, check_plan x1, submit_plan x2; rule check: passed; departs from ranking: yes; constraints: other; fallback: no

### case_453: PASS

- **Evidence** (pass): The recommendation accurately references the correct records and citations for ad ad_98 in scope_558.
- **Reasoning** (pass): The stated numbers, costs, and secondary metrics correctly match the source evidence and calculations.
- **Decision** (pass): The allocation fully respects the client objective, budget cap, eligibility, and the secondary metric limit of under 10% uninstall rate.
- Steps: 2 rounds; tools: check_plan x1, submit_plan x1; rule check: passed; departs from ranking: no; constraints: audit_floor; fallback: no

### case_454: PASS

- **Evidence** (pass): The recommendation correctly uses scope_1299 and cites the appropriate delivery and test records available at the cutoff.
- **Reasoning** (pass): All stated metrics, costs, and outcomes for ad_215 and ad_214 match the provided delivery and A/B test data.
- **Decision** (pass): The plan strictly adheres to the client's objective, budget caps, secondary metric limit, and placement requirements.
- Steps: 4 rounds; tools: describe_media x2, get_ab_test x1, check_plan x2, submit_plan x1; rule check: passed; departs from ranking: no; constraints: other, other, other; fallback: no

### case_455: PASS WITH NOTES

- **Evidence** (pass): The review correctly used scope_1301 and cited the delivery records, outcome reports, and ad limits available at the cutoff.
- **Reasoning** (pass): The stated numbers for cost per outcome and secondary delivery failure rates accurately reflect the evidence records.
- **Decision** (pass): The plan correctly overrides the initial ranking to follow the signed trafficking handoff requiring Telugu body copy for the Hyderabad inventory.
- Code note: The question is about a video or timestamp, but no media or segment tool was called.
- Steps: 5 rounds; tools: get_ab_test x1, check_plan x2, submit_plan x2; rule check: passed; departs from ranking: yes; constraints: other; fallback: no

### case_456: PASS

- **Evidence** (pass): The recommendation correctly cited delivery_2268, delivery_2269, ad-limit_789, ab-test_456, and video-segment_528 from the available records.
- **Reasoning** (pass): The stated costs, outcomes, and return rates match the records, and a sound follow-up A/B test is proposed.
- **Decision** (pass): The plan fully complies with the client's objective, scope caps, and secondary metric constraints.
- Steps: 3 rounds; tools: get_ab_test x1, get_video_segments x2, describe_media x2, check_plan x1, submit_plan x1; rule check: passed; departs from ranking: no; constraints: other, other, other, audit_floor; fallback: no

### case_457: PASS WITH NOTES

- **Evidence** (pass): The recommendation correctly uses the Nashik scope, available records, and cites the correct data.
- **Reasoning** (pass): The stated numbers, calculations, and performance metrics follow accurately from the provided reports.
- **Decision** (pass): The plan respects the client's objective, budget limits, and all specified constraints.
- Code note: evidence_refs_json: missing detail
- Steps: 3 rounds; tools: get_ab_test x1, check_plan x1, submit_plan x1; rule check: passed; departs from ranking: no; constraints: other, other, other; fallback: no

### case_458: PASS

- **Evidence** (pass): The recommendation correctly cited the records from scope_169, ab-test_458, and delivery_588.
- **Reasoning** (pass): The stated metrics and outcomes match the source reports accurately.
- **Decision** (pass): The allocation respects the scope eligibility, budget caps, and secondary metric limit.
- Steps: 3 rounds; tools: get_ab_test x1, check_plan x1, submit_plan x1; rule check: passed; departs from ranking: no; constraints: other; fallback: no

### case_459: PASS

- **Evidence** (pass): The review correctly utilized scope_1306 and ad-limit_701 as available at the cutoff and cited them appropriately.
- **Reasoning** (pass): The math and timeline logic properly calculate the delivery and review days, correctly showing that the standard slot misses the February 25 deadline.
- **Decision** (pass): The final conclusion follows all constraints and accurately reflects the budget and test eligibility rules.
- Steps: 7 rounds; tools: check_plan x3, submit_plan x2, calculate x2; rule check: passed; departs from ranking: no; constraints: other, other, other, other; fallback: no

### case_460: PASS

- **Evidence** (pass): The recommendation properly used the records and scope available at the cutoff and cited the correct outcome and secondary reports.
- **Reasoning** (pass): The numbers and claims accurately follow from the evidence and correctly identify the most efficient eligible ad while respecting caps and limits.
- **Decision** (pass): The plan fully complies with the client objective, budget constraints, eligibility rules, and secondary metric limits.
- Steps: 3 rounds; tools: check_plan x1, submit_plan x2; rule check: passed; departs from ranking: no; constraints: other, other, other; fallback: no

### case_461: PASS

- **Evidence** (pass): The recommendation correctly cited delivery_1166 and associated reports from the eligible scope scope_560.
- **Reasoning** (pass): The calculations correctly identified ad_97 as having the lowest cost per outcome at 3.69 USD while meeting the secondary limit.
- **Decision** (pass): The allocation fully respects the budget, client objective, eligibility rules, and secondary metric cap.
- Steps: 1 rounds; tools: submit_plan x1; rule check: passed; departs from ranking: no; constraints: other; fallback: no

### case_462: PASS

- **Evidence** (pass): The plan correctly references the required records, ad limits, and outcome reports available at the cutoff.
- **Reasoning** (pass): The stated numbers, cost-per-outcome, and allocation limits accurately reflect the underlying evidence and recommendation.
- **Decision** (pass): The allocation honors all eligibility rules, budget caps, secondary metric limits, and unallocated remainder correctly.
- Steps: 1 rounds; tools: submit_plan x1; rule check: passed; departs from ranking: no; constraints: other, other; fallback: no

### case_463: PASS

- **Evidence** (pass): The recommendation correctly cited the available delivery-level records and reports.
- **Reasoning** (pass): The stated numbers and allocations match the records and follow from the objective and constraints.
- **Decision** (pass): The plan follows the budget limits, secondary metric limits, and market caps correctly.
- Steps: 1 rounds; tools: submit_plan x1; rule check: passed; departs from ranking: no; constraints: other; fallback: no

### case_464: PASS

- **Evidence** (pass): The evidence correctly cites the outcome and secondary reports for ad_11 in scope_943.
- **Reasoning** (pass): The stated cost per outcome and outcomes follow accurately from the referenced delivery records.
- **Decision** (pass): The decision fully respects the eligible scope, budget cap, secondary limit, and objective to maximize confirmed outcomes.
- Steps: 2 rounds; tools: check_plan x1, submit_plan x1; rule check: passed; departs from ranking: no; constraints: other; fallback: no

### case_465: PASS

- **Evidence** (pass): The plan correctly references the required scopes, ad limits, and secondary metric reports available at the cutoff.
- **Reasoning** (pass): The allocations match the recommendation ranking and spend limits, and correctly note that the unapproved creative test does not affect today's spend.
- **Decision** (pass): The plan adheres to the budget, caps, secondary metric limits, and objectives provided in the prompt.
- Steps: 1 rounds; tools: submit_plan x1; rule check: passed; departs from ranking: no; constraints: other, other; fallback: no

### case_466: PASS

- **Evidence** (pass): The recommendation correctly used scope_562 and records from ad_11 available at the cutoff and cited the corresponding outcome and secondary reports.
- **Reasoning** (pass): The stated numbers correctly follow from the records, and ad_11 is properly ranked after accounting for the secondary limit.
- **Decision** (pass): The plan aligns with the client objective of maximizing confirmed outcomes while respecting the late gift fulfillment rate cap of 6% and the available budget.
- Steps: 1 rounds; tools: submit_plan x1; rule check: passed; departs from ranking: no; constraints: audit_floor, other; fallback: no

### case_467: PASS

- **Evidence** (pass): The recommendation correctly uses scope_945 and ad_13 records available at the cutoff and cites them accurately.
- **Reasoning** (pass): The stated numbers and calculations correctly reflect the recommendation and underlying records.
- **Decision** (pass): The plan respects the client objective, budget limits, secondary metric constraints, and the recommendation fill order.
- Steps: 1 rounds; tools: submit_plan x1; rule check: passed; departs from ranking: no; constraints: other, audit_floor; fallback: no

### case_468: PASS

- **Evidence** (pass): The recommendation correctly cited scope_947, delivery_1764, outcome-report_3707, secondary-report_1833, and ad-limit_365 available at the cutoff.
- **Reasoning** (pass): The stated numbers correctly reflect the ranking and cost per outcome from the recommendation data.
- **Decision** (pass): The allocation fully respects the client budget, scope cap, eligibility, and secondary metric limit.
- Steps: 3 rounds; tools: describe_media x1, check_plan x1, submit_plan x1; rule check: passed; departs from ranking: no; constraints: other, other, other; fallback: no

### case_469: PASS

- **Evidence** (pass): The review correctly cites the records and scope limitations based on delivery_2278 and the provided data.
- **Reasoning** (pass): The calculations and comparative analysis correctly follow from the available delivery and performance metrics.
- **Decision** (pass): The allocation fully respects the client objective, eligibility constraints, budget cap, and secondary metric limits.
- Steps: 3 rounds; tools: describe_media x1, check_plan x1, submit_plan x1; rule check: passed; departs from ranking: no; constraints: other, other; fallback: no

### case_470: PASS

- **Evidence** (pass): The review correctly identified and cited all relevant records, scope, and delivery metrics available at the cutoff date.
- **Reasoning** (pass): The calculations for projected outcomes, incentives, and net values correctly follow the provided formulas and constraints.
- **Decision** (pass): The recommendation appropriately respects the client's objective, budget caps, secondary metric limits, and properly leaves the budget unallocated.
- Steps: 6 rounds; tools: calculate x8, check_plan x2, submit_plan x1; rule check: passed; departs from ranking: no; constraints: other, other, other, other, other, other; fallback: no

### case_471: PASS

- **Evidence** (pass): The recommendation properly cited the Mumbai scope and the exact records for outcomes and return rates from the A/B test.
- **Reasoning** (pass): The stated numbers correctly reflect the lower cost per outcome for ad_153 compared to ad_33 while respecting the return rate limit.
- **Decision** (pass): The allocation fully adheres to the client objective, budget, and secondary metric constraints.
- Steps: 4 rounds; tools: get_ab_test x1, check_plan x2, submit_plan x1; rule check: passed; departs from ranking: no; constraints: other; fallback: no

### case_472: PASS

- **Evidence** (pass): The recommendation correctly used scope records and outcomes available at the cutoff and cited them accurately.
- **Reasoning** (pass): The stated numbers, cost per outcome, and projected net values follow directly from the evidence records.
- **Decision** (pass): The allocation respects the objective, budget constraints, scope caps, ad limits, and the secondary limit.
- Steps: 7 rounds; tools: describe_media x2, check_plan x1, submit_plan x2, calculate x6; rule check: passed; departs from ranking: no; constraints: other, other; fallback: no

### case_473: PASS

- **Evidence** (pass): The recommendation properly used scope_951 and scope_952, referenced the correct delivery and limit records, and cited them accurately.
- **Reasoning** (pass): The stated numbers correctly reflect the records, and unallocated budget is properly accounted for when limits and eligibility are exhausted.
- **Decision** (pass): The plan follows the objective, respects caps and the secondary metric limit, and correctly handles the local availability constraints.
- Steps: 1 rounds; tools: submit_plan x1; rule check: passed; departs from ranking: no; constraints: other, other; fallback: no

### case_474: PASS

- **Evidence** (pass): The review correctly used the records from the A/B test and delivery data available at the cutoff.
- **Reasoning** (pass): The stated metrics and claims follow accurately from the referenced reports.
- **Decision** (pass): The decision correctly follows the objective, budget limits, and secondary return rate constraints.
- Steps: 3 rounds; tools: get_ab_test x1, check_plan x1, submit_plan x1; rule check: passed; departs from ranking: no; constraints: other, audit_floor; fallback: no

### case_477: PASS

- **Evidence** (pass): The analysis accurately references the correct scope, ad limits, historical outcome reports, and secondary rates available in the evidence.
- **Reasoning** (pass): The mathematical projections for both blocks are calculated correctly using the historical spend and outcomes, with proper rounding down to whole outcomes.
- **Decision** (pass): The plan correctly selects the single block yielding the highest outcomes while adhering to the budget, uninstall ceiling, and indivisible booking constraints.
- Steps: 6 rounds; tools: calculate x6, check_plan x1, submit_plan x2; rule check: passed; departs from ranking: yes; constraints: single_block, audit_floor; fallback: no

### case_479: PASS

- **Evidence** (pass): The recommendation accurately cites the A/B test report, outcome reports, and secondary reports available at the cutoff date.
- **Reasoning** (pass): The numbers and claims logically follow from the records, showing that the treatment ad achieved a lower cost per outcome and met the secondary return rate limit.
- **Decision** (pass): The plan strictly adheres to the client objective, budget, eligibility rules, and secondary metric constraints.
- Steps: 3 rounds; tools: get_ab_test x1, check_plan x1, submit_plan x1; rule check: passed; departs from ranking: no; constraints: other; fallback: no

### case_480: PASS

- **Evidence** (pass): The recommendation correctly utilizes the available scope and records from the evidence.
- **Reasoning** (pass): The numbers, cost per outcome, and ranking align with the provided delivery records and source data.
- **Decision** (pass): The plan complies with the budget, objective, eligibility constraints, and secondary metric limits.
- Steps: 1 rounds; tools: submit_plan x1; rule check: passed; departs from ranking: no; constraints: other, audit_floor; fallback: no

### case_481: PASS

- **Evidence** (pass): The recommendation properly used scope_572 and cited the correct outcome and secondary reports available at the cutoff.
- **Reasoning** (pass): Ad_107 correctly shows a lower cost per outcome ($3.73) compared to ad_108 ($5.06) while meeting the secondary misrouting limit.
- **Decision** (pass): Allocating the full $140 budget to ad_107 adheres to the cost-per-outcome objective, the secondary metric limit of 2%, and scope eligibility.
- Steps: 2 rounds; tools: check_plan x1, submit_plan x1; rule check: passed; departs from ranking: no; constraints: other; fallback: no

### case_482: PASS

- **Evidence** (pass): The evaluation correctly utilizes scope_574 and the corresponding outcome and secondary reports available at the cutoff.
- **Reasoning** (pass): The numbers and claims accurately follow from the records, confirming a settled count of zero for ad_102 and the correct cost per outcome for ad_101.
- **Decision** (pass): The plan strictly adheres to the budget, ad limits, secondary metric limits, and properly applies the account note condition regarding ad_102.
- Steps: 2 rounds; tools: check_plan x1, submit_plan x1; rule check: passed; departs from ranking: no; constraints: other; fallback: no

### case_483: PASS

- **Evidence** (pass): The recommendation properly used delivery_2282 and cited the outcome and secondary reports for scope_1312.
- **Reasoning** (pass): The numbers and claims correctly follow from the reference extract and supporting evidence.
- **Decision** (pass): The allocation fully complies with the client's objective, budget limits, eligibility, and secondary metric constraints.
- Steps: 2 rounds; tools: check_plan x1, submit_plan x1; rule check: passed; departs from ranking: no; constraints: other, other; fallback: no

### case_484: PASS

- **Evidence** (pass): The plan correctly references the required delivery, outcome, and secondary report records available at the cutoff.
- **Reasoning** (pass): The stated costs, outcomes, and secondary metrics accurately reflect the referenced evidence and ranking.
- **Decision** (pass): The allocation fully adheres to the objective, budget, eligibility rules, and secondary limit constraints.
- Steps: 2 rounds; tools: check_plan x1, submit_plan x1; rule check: passed; departs from ranking: no; constraints: other, other; fallback: no

### case_485: PASS

- **Evidence** (pass): The review correctly cites the scope and delivery records available at the cutoff.
- **Reasoning** (pass): The stated numbers and cost-per-outcome calculations follow accurately from the referenced reports.
- **Decision** (pass): The allocation follows the client's objective and respects eligibility, budget caps, and the secondary metric limit.
- Steps: 1 rounds; tools: submit_plan x1; rule check: passed; departs from ranking: no; constraints: other, other; fallback: no

### case_486: PASS

- **Evidence** (pass): The recommendation correctly uses the scope, records, and A/B test data available at the cutoff date.
- **Reasoning** (pass): The stated metrics, costs, and comparisons follow logically from the provided source records and test results.
- **Decision** (pass): The budget allocation follows the client objective, respects eligibility constraints and budget caps, and stays within the secondary metric limit.
- Steps: 3 rounds; tools: get_ab_test x1, check_plan x1, submit_plan x1; rule check: passed; departs from ranking: no; constraints: other, shared_cap; fallback: no

### case_487: PASS

- **Evidence** (pass): The plan correctly uses scope_576 records and cites outcome-report_2490, secondary-report_1260, and ad-limit_114.
- **Reasoning** (pass): The stated numbers and allocations accurately reflect the available evidence and ad limits.
- **Decision** (pass): The plan respects the budget cap, minimum outcome requirements, and correctly leaves the remainder unallocated due to ad limits.
- Steps: 3 rounds; tools: check_plan x2, submit_plan x1; rule check: passed; departs from ranking: no; constraints: min_outcomes; fallback: no

### case_488: PASS

- **Evidence** (pass): The recommendation correctly used delivery_1779 and scope_961 records available at the cutoff, citing the outcome and secondary reports.
- **Reasoning** (pass): The numbers correctly follow from the records and match the recommendation ranking for cost per outcome and secondary metric limits.
- **Decision** (pass): The plan fully respects the budget cap of 155.0 USD for ad_75 and meets the objective and secondary metric limit.
- Steps: 3 rounds; tools: calculate x1, check_plan x1, submit_plan x1; rule check: passed; departs from ranking: no; constraints: other, audit_floor; fallback: no

### case_490: PASS

- **Evidence** (pass): The recommendation correctly cited the scopes, ad limits, outcomes, and secondary rates available at the cutoff.
- **Reasoning** (pass): The numbers and calculations follow the records, correctly identifying that the remaining balance is insufficient for the minimum test budget.
- **Decision** (pass): The plan respects all budget caps, rollout requirements, and correctly assesses the test slot against the specified conditions.
- Steps: 5 rounds; tools: check_plan x2, submit_plan x2, calculate x1; rule check: passed; departs from ranking: no; constraints: other, other, other; fallback: no

### case_491: PASS

- **Evidence** (pass): The recommendation correctly used scope_964 and the associated records available at the cutoff, citing the correct outcome and secondary reports.
- **Reasoning** (pass): The stated numbers correctly reflect the evidence, identifying ad_132 as having the lowest cost per outcome in the eligible scope while meeting the secondary metric limit.
- **Decision** (pass): The plan follows the client's objective and respects the eligibility, budget, and secondary metric constraints.
- Steps: 1 rounds; tools: submit_plan x1; rule check: passed; departs from ranking: no; constraints: other, audit_floor; fallback: no

### case_492: PASS

- **Evidence** (pass): The plan correctly references the required scopes, ad limits, and secondary metric reports available at the cutoff.
- **Reasoning** (pass): The stated numbers, allocations, and projections follow accurately from the provided recommendation and underlying records.
- **Decision** (pass): The plan respects the operational cap of zero for ad_123, allocates the remaining eligible budget to ad_124, and leaves the rest unallocated correctly.
- Steps: 1 rounds; tools: submit_plan x1; rule check: passed; departs from ranking: no; constraints: other, other; fallback: no

### case_494: FAIL

- **Evidence** (fail): The recommendation treated delivery_2290 as an analyzed comparison rather than recognizing it as a peer delivery that is not a completed test available at the cutoff.
- **Reasoning** (pass): The stated numbers for ad_09 and the spending calculations follow correctly from the provided records.
- **Decision** (pass): The allocation properly adheres to the client's objective, budget limits, and eligibility constraints.
- Code error: Analyzed comparison 'delivery_2290' is not a completed test available at as_of
- Steps: 6 rounds; tools: calculate x5, submit_plan x1; rule check: passed; departs from ranking: no; constraints: other, other, other; fallback: no

### case_495: PASS

- **Evidence** (pass): The recommendation properly cited the relevant scopes, ad limits, and outcome/secondary report records available at the cutoff.
- **Reasoning** (pass): The stated numbers and calculations correctly follow the shared cap and individual ad spending limits, and the test comparison appropriately addresses the draft creative question.
- **Decision** (pass): The plan respects the overall budget, the shared cap, eligibility constraints, and secondary metric limits while optimizing for the cost_per_outcome objective.
- Steps: 2 rounds; tools: check_plan x1, submit_plan x1; rule check: passed; departs from ranking: no; constraints: shared_cap, other, other; fallback: no

### case_497: PASS

- **Evidence** (pass): The plan correctly uses scope_581 and cites the available delivery and outcome records accurately.
- **Reasoning** (pass): The stated cost per outcome and failure rates correctly follow from the cited records, matching the system recommendation.
- **Decision** (pass): The allocation fully respects the client objective, budget, eligibility rules, and secondary metric limits.
- Steps: 3 rounds; tools: describe_media x2, check_plan x1, submit_plan x1; rule check: passed; departs from ranking: no; constraints: audit_floor, min_outcomes; fallback: no

### case_498: PASS

- **Evidence** (pass): The recommendation correctly cited the available records and limits within scope_583.
- **Reasoning** (pass): The calculations and ad limit adherence are accurate, and the unallocated budget follows logically from the spending cap.
- **Decision** (pass): The allocation honors the client objective, respects the secondary limit, and properly applies the confirmed outcome requirement.
- Steps: 1 rounds; tools: submit_plan x1; rule check: passed; departs from ranking: no; constraints: other, audit_floor; fallback: no

### case_499: PASS

- **Evidence** (pass): The recommendation correctly uses scope_970 and ad_41, citing the available records and limits.
- **Reasoning** (pass): The stated cost per outcome and secondary return rate correctly reflect the underlying delivery report.
- **Decision** (pass): The plan respects the budget, meets the secondary metric constraint, and follows the client objective.
- Steps: 1 rounds; tools: submit_plan x1; rule check: passed; departs from ranking: no; constraints: other, audit_floor; fallback: no

### case_500: PASS

- **Evidence** (pass): The recommendation used the correct scopes, records available at the cutoff, and cited them accurately.
- **Reasoning** (pass): The numbers, allocations, and proposed test for the second variant follow correctly from the records.
- **Decision** (pass): The plan fully respects the client objective, budget caps, eligibility, and secondary limits.
- Steps: 2 rounds; tools: check_plan x1, submit_plan x1; rule check: passed; departs from ranking: no; constraints: shared_cap, other; fallback: no

### case_501: PASS

- **Evidence** (pass): The recommendation correctly references the A/B test results and delivery records available at the cutoff.
- **Reasoning** (pass): The stated costs and outcomes follow accurately from the provided data and tests.
- **Decision** (pass): The budget is allocated fully to the eligible scope and best performing ad variant in accordance with the objective and constraints.
- Steps: 4 rounds; tools: get_ab_test x1, describe_media x1, check_plan x1, submit_plan x1; rule check: passed; departs from ranking: no; constraints: other, other; fallback: no

### case_502: PASS

- **Evidence** (pass): The review correctly used delivery_2294 as the reference extract and cited all relevant reports and scopes accurately.
- **Reasoning** (pass): The stated numbers correctly follow from the records, and the analysis of the benchmark from delivery_2294 is properly explained.
- **Decision** (pass): The allocation respects the budget, caps, eligibility, and secondary metric constraints while fulfilling the client's objective.
- Steps: 1 rounds; tools: submit_plan x1; rule check: passed; departs from ranking: no; constraints: other; fallback: no

### case_503: PASS

- **Evidence** (pass): The recommendation properly references the available scope, records, and reports up to the cutoff date.
- **Reasoning** (pass): The plan correctly notes that multiple elements varied in the A/B test, meaning we cannot credit a single creative edit.
- **Decision** (pass): The allocation respects the budget limit and follows the client's cost per outcome objective.
- Steps: 4 rounds; tools: get_ab_test x1, check_plan x2, submit_plan x1; rule check: passed; departs from ranking: no; constraints: other; fallback: no

### case_505: PASS

- **Evidence** (pass): The plan uses the correct scopes, dates, and delivery records available at the cutoff, properly citing outcome and secondary reports.
- **Reasoning** (pass): The stated cost per outcome and secondary return rates accurately reflect the referenced delivery records and ranking logic.
- **Decision** (pass): The allocations fully respect the objective, scope budgets, ad limits, secondary metric limits, and leave the correct unallocated balance.
- Steps: 2 rounds; tools: check_plan x1, submit_plan x1; rule check: passed; departs from ranking: no; constraints: other; fallback: no

### case_507: PASS

- **Evidence** (pass): The plan correctly references delivery records and reports available at the cutoff for ad_37.
- **Reasoning** (pass): The numbers and calculations accurately reflect the cost per outcome and secondary metric rates from the evidence.
- **Decision** (pass): The allocation respects the budget, objective, scope eligibility, and secondary metric limit correctly.
- Steps: 2 rounds; tools: check_plan x1, submit_plan x1; rule check: passed; departs from ranking: no; constraints: other; fallback: no

### case_510: PASS

- **Evidence** (pass): The plan correctly used the records available at the cutoff and cited delivery_1212 and delivery_1213.
- **Reasoning** (pass): The numbers and claims correctly follow from the records, identifying that ad_132 meets the secondary limit while ad_131 fails.
- **Decision** (pass): The allocation fully respects the client objective, scope eligibility, and the secondary limit of <= 10.0% failure rate.
- Steps: 1 rounds; tools: submit_plan x1; rule check: passed; departs from ranking: no; constraints: other, other; fallback: no

### case_512: PASS

- **Evidence** (pass): The recommendation properly utilizes all available records and accurately cites the relevant outcome and secondary reports.
- **Reasoning** (pass): The stated numbers and calculations follow directly from the provided performance data and recommendation rankings.
- **Decision** (pass): The plan fully respects the budget, caps, secondary metric limits, and the objective to maximize confirmed outcomes.
- Steps: 1 rounds; tools: submit_plan x1; rule check: passed; departs from ranking: no; constraints: other; fallback: no

### case_513: PASS

- **Evidence** (pass): The recommendation properly references scope 1323 and the correct delivery records available at the cutoff.
- **Reasoning** (pass): The stated numbers, costs, and cancellation metrics correctly follow from the cited source records.
- **Decision** (pass): The allocation fully respects the budget, client objective, and secondary metric limits.
- Steps: 4 rounds; tools: describe_media x4, check_plan x2, submit_plan x1; rule check: passed; departs from ranking: no; constraints: other; fallback: no

### case_514: PASS

- **Evidence** (pass): The recommendation properly uses the scope, records, and citations available at the cutoff.
- **Reasoning** (pass): The stated numbers and calculations correctly follow the underlying evidence and recommendation ranking.
- **Decision** (pass): The plan respects the client objective, eligibility, limits, secondary metric constraints, and unallocated budget.
- Steps: 1 rounds; tools: submit_plan x1; rule check: passed; departs from ranking: no; constraints: other, other, other; fallback: no

### case_515: PASS

- **Evidence** (pass): The recommendation correctly used the scope and records available at the cutoff and cited the relevant delivery reports and ad limits.
- **Reasoning** (pass): The numbers follow directly from the records, allocating the exact remaining budget across the eligible ads according to the ranking and limits.
- **Decision** (pass): The plan adheres to the shared cap, client objectives, and secondary limits while properly proposing the test for the variant.
- Steps: 1 rounds; tools: submit_plan x1; rule check: passed; departs from ranking: no; constraints: shared_cap, other; fallback: no

### case_516: PASS

- **Evidence** (pass): The plan correctly references the required outcome and secondary reports available at the cutoff.
- **Reasoning** (pass): The chosen ad matches the cost per outcome and meets the secondary limit correctly.
- **Decision** (pass): The plan respects the budget cap, eligibility, objective, and the required AirPods Max 2 creative condition.
- Steps: 3 rounds; tools: submit_plan x2, check_plan x1; rule check: passed; departs from ranking: yes; constraints: other; fallback: no

### case_517: PASS

- **Evidence** (pass): The review correctly cites delivery_2304 and other appropriate scope records available at the cutoff.
- **Reasoning** (pass): The numbers and claims follow accurately from the referenced records and correctly evaluate delivery_2304 as an unusable benchmark.
- **Decision** (pass): The allocation fully respects the client objective, budget, eligibility, and secondary metric limit.
- Steps: 1 rounds; tools: submit_plan x1; rule check: passed; departs from ranking: no; constraints: min_outcomes; fallback: no

### case_518: PASS

- **Evidence** (pass): The recommendation correctly used the scope, records, and cutoff dates available in the evidence.
- **Reasoning** (pass): The calculations for projected outcomes, net values, and comparisons follow the signed economics and historical metrics properly.
- **Decision** (pass): The final selection correctly follows the objective to maximize net value while respecting budget constraints and eligibility.
- Steps: 6 rounds; tools: describe_media x2, calculate x6, check_plan x1, submit_plan x2; rule check: passed; departs from ranking: yes; constraints: shared_cap, other; fallback: no

### case_519: PASS

- **Evidence** (pass): The recommendation correctly cited scope_984, delivery_1814, and ad_24 from the available records.
- **Reasoning** (pass): The stated cost per outcome of 2.73 USD and secondary metric rate of 6.35% follow directly from the delivery record and meet the requirements.
- **Decision** (pass): The allocation respects the scope eligibility, the max spend cap of 140.0 USD, and the secondary metric limit.
- Steps: 2 rounds; tools: check_plan x1, submit_plan x1; rule check: passed; departs from ranking: no; constraints: other, other; fallback: no

### case_520: FAIL

- **Evidence** (pass): The plan correctly references the scope, ads, and records available at the cutoff.
- **Reasoning** (pass): The stated numbers and calculations follow logically from the provided historical records.
- **Decision** (fail): The plan violates the explicit condition to book at most one complete block at its signed amount without partial blocks by funding ad_12 with only USD 7 instead of its full USD 60 block.
- Code error: Partial block: ad_12 is funded $7 of its indivisible $60 booking
- Steps: 4 rounds; tools: check_plan x2, submit_plan x2; rule check: passed; departs from ranking: no; constraints: other, audit_floor; fallback: no

### case_521: PASS

- **Evidence** (pass): The plan correctly uses scope_598 and cites delivery reports and sources available at the cutoff.
- **Reasoning** (pass): The stated costs and metrics match the evidence, correctly identifying ad_75 as having the lower cost per outcome while meeting the secondary metric limit.
- **Decision** (pass): The allocation respects the budget cap, eligibility, secondary metric limit, and objectives.
- Steps: 1 rounds; tools: submit_plan x1; rule check: passed; departs from ranking: no; constraints: other; fallback: no

### case_522: PASS

- **Evidence** (pass): The recommendation correctly cited the available records and reports as of the cutoff date.
- **Reasoning** (pass): The stated numbers and calculations follow logically from the provided delivery and report records.
- **Decision** (pass): The plan respects the budget cap, objective, secondary metric limit, and the constraint regarding confirmed outcomes.
- Steps: 2 rounds; tools: submit_plan x2; rule check: passed; departs from ranking: no; constraints: other, audit_floor, other; fallback: no

### case_523: PASS

- **Evidence** (pass): The response accurately cites the available records, scopes, shared caps, and ad limits present in the evidence.
- **Reasoning** (pass): The calculations correctly factor in the shared cap restrictions and ad-level limits to adjust allocations and leave the proper unallocated balance.
- **Decision** (pass): The allocation follows the client objective and constraints while correctly addressing the creative testing question for the variant.
- Steps: 2 rounds; tools: submit_plan x2; rule check: passed; departs from ranking: yes; constraints: shared_cap, other, other, other; fallback: no

### case_525: PASS

- **Evidence** (pass): The evaluation correctly cites the delivery records, ad limits, and pending outcome report for ad_107 from the provided scope.
- **Reasoning** (pass): The numbers and claims accurately reflect the confirmed metrics for ad_108 and the pending status of ad_107.
- **Decision** (pass): The budget allocation correctly follows the ad limit and respects the account condition for ad_107's creative test recommendation.
- Steps: 5 rounds; tools: describe_media x1, check_plan x3, submit_plan x1; rule check: passed; departs from ranking: no; constraints: other, other; fallback: no

### case_526: PASS

- **Evidence** (pass): The recommendation correctly cited all necessary delivery records, scope limits, and outcome reports available at the cutoff.
- **Reasoning** (pass): The stated numbers correctly reflect the cost per fulfilled first app order and secondary uninstall rates from the evidence.
- **Decision** (pass): The plan properly adheres to the objective, budget caps, and available room across approved markets while respecting the secondary metric limit.
- Steps: 2 rounds; tools: check_plan x1, submit_plan x1; rule check: passed; departs from ranking: no; constraints: other, other; fallback: no

### case_528: PASS

- **Evidence** (pass): The recommendation properly utilizes the correct records and scope for Colorado within the available cutoff.
- **Reasoning** (pass): The stated numbers and performance metrics logically follow from the referenced A/B test and outcome reports.
- **Decision** (pass): The decision adheres to the client objective, budget limits, and respects the secondary metric constraints.
- Steps: 3 rounds; tools: get_ab_test x1, check_plan x1, submit_plan x1; rule check: passed; departs from ranking: no; constraints: other, audit_floor; fallback: no

### case_529: PASS

- **Evidence** (pass): The recommendation correctly uses the provided performance records, scope IDs, and ad limits available at the cutoff.
- **Reasoning** (pass): The stated numbers and cost-per-outcome claims accurately reflect the underlying delivery data and rankings.
- **Decision** (pass): The plan respects the total budget constraint, market eligibility, secondary metric limits, and fills available approved market room correctly.
- Steps: 2 rounds; tools: check_plan x1, submit_plan x1; rule check: passed; departs from ranking: no; constraints: other, other; fallback: no

### case_531: PASS

- **Evidence** (pass): The evidence correctly uses scope_219, ad_177, and cites the corresponding outcome and secondary reports.
- **Reasoning** (pass): The stated numbers and comparisons accurately reflect the A/B test results and records.
- **Decision** (pass): The budget allocation follows the recommendation, respects the budget cap, and meets the secondary metric limit.
- Steps: 3 rounds; tools: get_ab_test x1, check_plan x1, submit_plan x1; rule check: passed; departs from ranking: no; constraints: audit_floor; fallback: no

### case_532: PASS

- **Evidence** (pass): The recommendation correctly used the scope and records available at the cutoff and cited the relevant outcome and secondary reports.
- **Reasoning** (pass): The stated numbers, unit projections, and net contributions accurately follow from the published terms and historical delivery metrics.
- **Decision** (pass): The plan successfully maximizes net contribution while respecting the secondary limit and budget constraints.
- Steps: 8 rounds; tools: calculate x12, submit_plan x3; rule check: passed; departs from ranking: yes; constraints: other; fallback: no

### case_533: PASS

- **Evidence** (pass): The recommendation properly uses the scope and records available at the cutoff and cites the correct ad limits and reports.
- **Reasoning** (pass): The stated numbers correctly follow the records and properly address the unallocated budget and awaiting test status.
- **Decision** (pass): The plan respects the budget caps, objectives, secondary metrics, and answers all specific questions correctly.
- Steps: 1 rounds; tools: submit_plan x1; rule check: passed; departs from ranking: no; constraints: other, other, other, other, other; fallback: no

### case_534: PASS

- **Evidence** (pass): The review correctly identified that delivery_2308 has unavailable metrics and points to the correct scope and reports for benchmark data.
- **Reasoning** (pass): The stated numbers for cost per outcome and the secondary failure rate follow accurately from the referenced reports.
- **Decision** (pass): The allocation follows the recommendation, respects the client's budget and scope caps, and stays within the secondary metric limit.
- Steps: 2 rounds; tools: check_plan x1, submit_plan x1; rule check: passed; departs from ranking: no; constraints: other, audit_floor; fallback: no

### case_535: PASS

- **Evidence** (pass): The recommendation correctly used scope_605 and cited the delivery records and reports available at the cutoff date.
- **Reasoning** (pass): The stated numbers and rankings follow accurately from the source data, including the outcome counts and secondary metric rates.
- **Decision** (pass): The plan follows the objective of cost per outcome, respects the scope cap and budget limits, and satisfies all specified constraints.
- Steps: 2 rounds; tools: check_plan x1, submit_plan x1; rule check: passed; departs from ranking: no; constraints: other, other; fallback: no

### case_536: PASS

- **Evidence** (pass): The plan correctly scopes the budget to US Eastern scope_1333 and cites ad_205 and the A/B test results accurately from available records.
- **Reasoning** (pass): The numbers follow directly from the delivery reports showing ad_205 achieved a lower cost per outcome of 7.87 USD compared to ad_204.
- **Decision** (pass): Allocating the full 140.0 USD budget to ad_205 complies with the objective, regional constraints, and secondary metric limit.
- Steps: 4 rounds; tools: describe_media x2, get_video_segments x2, get_ab_test x1, check_plan x2, submit_plan x1; rule check: passed; departs from ranking: no; constraints: other; fallback: no

### case_537: PASS

- **Evidence** (pass): The evidence correctly uses the scope records, deliveries, and reports available at the cutoff with proper citations.
- **Reasoning** (pass): The stated numbers and calculations correctly follow the underlying delivery results and respect the budget caps.
- **Decision** (pass): The plan fulfills the objective of cost-per-outcome, respects eligibility and caps, and stays within the secondary metric limit.
- Steps: 3 rounds; tools: describe_media x2, check_plan x1, submit_plan x1; rule check: passed; departs from ranking: no; constraints: audit_floor, other, other; fallback: no

### case_538: PASS

- **Evidence** (pass): The recommendation correctly cited scope_999 and delivery records available at the cutoff.
- **Reasoning** (pass): The stated numbers correctly follow from the delivery records showing ad_23 achieved the lowest cost per outcome of USD 3.18.
- **Decision** (pass): The plan respects the budget cap, eligibility rules, and secondary metric limit.
- Steps: 2 rounds; tools: check_plan x1, submit_plan x1; rule check: passed; departs from ranking: no; constraints: other, audit_floor; fallback: no

### case_539: PASS

- **Evidence** (pass): The plan correctly references the available scope, delivery records, and A/B test data from the evidence.
- **Reasoning** (pass): The stated numbers for outcomes, cost per outcome, and rejection rates precisely match the provided records and recommendation.
- **Decision** (pass): The allocation fully adheres to the budget, scope eligibility, secondary metric limits, and client objectives.
- Steps: 3 rounds; tools: get_ab_test x1, check_plan x1, submit_plan x1; rule check: passed; departs from ranking: no; constraints: other; fallback: no

### case_541: PASS

- **Evidence** (pass): The recommendation correctly cited scope_250, delivery records, and outcome metrics available at the cutoff.
- **Reasoning** (pass): The stated numbers correctly reflect the provided data, and the analysis of the inconclusive experiment aligns with the records.
- **Decision** (pass): The allocation fully respects the budget, objective, eligibility constraints, and secondary metric limit.
- Steps: 3 rounds; tools: get_ab_test x1, check_plan x1, submit_plan x1; rule check: passed; departs from ranking: no; constraints: other; fallback: no

### case_542: PASS

- **Evidence** (pass): The plan uses the correct scope, records, and evidence references available at the cutoff.
- **Reasoning** (pass): The numbers and claims follow accurately from the evidence, correctly identifying ad_108 as the eligible choice.
- **Decision** (pass): The plan respects the client's objective, budget caps, secondary metric limit, and eligibility.
- Steps: 1 rounds; tools: submit_plan x1; rule check: passed; departs from ranking: no; constraints: other; fallback: no

### case_543: PASS

- **Evidence** (pass): The recommendation correctly used the records available at the cutoff and cited the proper sources.
- **Reasoning** (pass): The stated numbers and calculations correctly match the underlying delivery and cost per outcome data.
- **Decision** (pass): The allocation respects the eligible scope, budget caps, and secondary metric threshold as specified in the instructions.
- Steps: 2 rounds; tools: check_plan x1, submit_plan x1; rule check: passed; departs from ranking: no; constraints: other, other; fallback: no

### case_544: PASS

- **Evidence** (pass): The plan correctly references the required outcome report, secondary report, and ad limit records available at the cutoff.
- **Reasoning** (pass): The stated cost per outcome and secondary return rate for ad_117 correctly match the evidence records.
- **Decision** (pass): The allocation respects the budget limit, objective, secondary metric limit, and ad cap accurately.
- Steps: 1 rounds; tools: submit_plan x1; rule check: passed; departs from ranking: no; constraints: other, other; fallback: no

### case_545: PASS

- **Evidence** (pass): The recommendation correctly cited the available records and scope within the cutoff date.
- **Reasoning** (pass): The stated numbers and claims accurately follow from the records, respecting ad limits and outcome requirements.
- **Decision** (pass): The plan follows the objective, respects caps and spending limits, and properly leaves remaining funds unallocated due to ad limits and unproven options.
- Steps: 1 rounds; tools: submit_plan x1; rule check: passed; departs from ranking: no; constraints: other, audit_floor, min_outcomes; fallback: no

### case_546: PASS

- **Evidence** (pass): The recommendation correctly cited the available scopes, ad variant, and reports available at the cutoff.
- **Reasoning** (pass): The stated costs and secondary metric rates match the evidence correctly and follow the ranking.
- **Decision** (pass): The budget allocation follows the objective, respects all limits and caps, and correctly handles unallocated funds.
- Steps: 1 rounds; tools: submit_plan x1; rule check: passed; departs from ranking: no; constraints: other; fallback: no

### case_547: PASS

- **Evidence** (pass): The recommendation correctly cited the records and scope from delivery_1855 for ad_124 in scope_1011.
- **Reasoning** (pass): The numbers, cost per outcome of USD 3.24, and return rate of 5.0% accurately follow from the provided evidence.
- **Decision** (pass): The allocation fully respects the budget, caps, eligibility constraints, and meets the objective and secondary limit.
- Steps: 4 rounds; tools: calculate x2, check_plan x1, submit_plan x1; rule check: passed; departs from ranking: no; constraints: other; fallback: no

### case_548: PASS

- **Evidence** (pass): The plan correctly references the required records, scope, and delivery reports available as of the cutoff.
- **Reasoning** (pass): The numbers cited for cost per outcome and the secondary metric follow precisely from the referenced delivery records.
- **Decision** (pass): The allocation fully adheres to the client's objective, budget constraints, secondary metric limits, and eligibility rules.
- Steps: 2 rounds; tools: check_plan x1, submit_plan x1; rule check: passed; departs from ranking: no; constraints: other, other; fallback: no

### case_550: PASS

- **Evidence** (pass): The recommendation correctly uses the A/B test report ab-test_550 and delivery records for Twin Cities.
- **Reasoning** (pass): The stated numbers and outcomes for ad_145 correctly match the provided evidence and meet the cost and secondary metric constraints.
- **Decision** (pass): The plan follows the objective of maximizing confirmed outcomes within the $125.0 budget limit for the eligible scope_131.
- Steps: 3 rounds; tools: get_ab_test x1, check_plan x1, submit_plan x1; rule check: passed; departs from ranking: no; constraints: other, other, other; fallback: no

### case_551: PASS

- **Evidence** (pass): The review correctly used the scope and records available at the cutoff and cited the proper delivery records.
- **Reasoning** (pass): The stated numbers, costs, and secondary metrics correctly follow from the cited delivery records and recommendations.
- **Decision** (pass): The plan correctly allocates the budget to the eligible ad meeting the secondary limit and respects all constraints and caps.
- Steps: 1 rounds; tools: submit_plan x1; rule check: passed; departs from ranking: no; constraints: audit_floor, min_outcomes; fallback: no

### case_552: PASS

- **Evidence** (pass): The evidence correctly uses the scope and records available at the cutoff.
- **Reasoning** (pass): The stated numbers and calculations correctly follow the records and the ranking provided.
- **Decision** (pass): The plan respects the client's objective, budget caps, secondary metric limits, and allocation rules.
- Steps: 3 rounds; tools: describe_media x1, check_plan x1, submit_plan x1; rule check: passed; departs from ranking: no; constraints: other, other; fallback: no

### case_553: PASS

- **Evidence** (pass): The recommendation correctly cited outcome-report_2624 and secondary-report_1320 from the available scope records.
- **Reasoning** (pass): The numbers match the delivery records and correctly identify ad_139 as having the lower cost per outcome.
- **Decision** (pass): The allocation respects the scope eligibility, budget cap, and meets the secondary limit of 12.0% exactly.
- Steps: 1 rounds; tools: submit_plan x1; rule check: passed; departs from ranking: no; constraints: other; fallback: no

### case_554: PASS

- **Evidence** (pass): The plan correctly references the required records from scope_617 and cites outcome-report_2632 and secondary-report_1324.
- **Reasoning** (pass): The numbers and claims correctly follow from the records, allocating the budget to the ad variant with the lowest cost per outcome.
- **Decision** (pass): The allocation respects the budget, client objective, and secondary metric limit while choosing an eligible scope and ad variant.
- Steps: 2 rounds; tools: check_plan x1, submit_plan x1; rule check: passed; departs from ranking: no; constraints: other; fallback: no

### case_555: PASS

- **Evidence** (pass): The recommendation correctly cited the available records and reports regarding ad_64, its outcomes, and spend limit.
- **Reasoning** (pass): The numbers and claims logically follow from the cited evidence, correctly recognizing the 12 confirmed outcomes and the USD 70.0 spend cap.
- **Decision** (pass): The plan respects the client objective, the requirement of at least 10 confirmed outcomes, and leaves the remaining budget unallocated due to the ad spending cap.
- Steps: 3 rounds; tools: check_plan x2, submit_plan x1; rule check: passed; departs from ranking: no; constraints: other, other; fallback: no

### case_556: PASS

- **Evidence** (pass): The plan correctly references the required scopes, ad variants, and reports available at the cutoff date.
- **Reasoning** (pass): The stated numbers and allocations accurately follow the underlying performance and limit records.
- **Decision** (pass): The allocation respects the objective, budget limits, secondary metric thresholds, and account instructions.
- Steps: 1 rounds; tools: submit_plan x1; rule check: passed; departs from ranking: no; constraints: other, other; fallback: no

### case_557: PASS

- **Evidence** (pass): The recommendation correctly uses the scope records, ad limits, and secondary reports available at the cutoff.
- **Reasoning** (pass): The stated numbers and allocations directly follow the records and recommendations provided.
- **Decision** (pass): The plan respects the budget, caps, secondary limit, and client objective.
- Steps: 2 rounds; tools: check_plan x1, submit_plan x1; rule check: passed; departs from ranking: no; constraints: other, other; fallback: no

### case_559: PASS

- **Evidence** (pass): The recommendation correctly used the scope and records available at the cutoff and cited them appropriately.
- **Reasoning** (pass): The stated numbers and calculations correctly follow the records and adhere to the minimum outcome requirements and ad limits.
- **Decision** (pass): The plan follows the client's objective, budget caps, secondary metric limit, and eligibility rules, correctly leaving unallocated funds when no other options qualify.
- Steps: 5 rounds; tools: calculate x3, submit_plan x2; rule check: passed; departs from ranking: no; constraints: min_outcomes, other; fallback: no

### case_561: PASS

- **Evidence** (pass): The recommendation correctly uses the scope, records, and evidence available at the cutoff date and cites them appropriately.
- **Reasoning** (pass): The numbers, claims, and conclusions regarding the pending secondary report and the choice of ad follow directly from the records.
- **Decision** (pass): The plan perfectly complies with the client's objective, budget limits, deadlines, and secondary metric constraints.
- Steps: 4 rounds; tools: get_ab_test x1, check_plan x2, submit_plan x1; rule check: passed; departs from ranking: no; constraints: other; fallback: no

### case_562: PASS

- **Evidence** (pass): The plan correctly references the required scope and ad performance records available at the cutoff.
- **Reasoning** (pass): The stated numbers correctly follow the records and properly rank ad_54 for the lowest cost per outcome.
- **Decision** (pass): The budget allocation follows the objective, respects the secondary metric limit of 20%, and utilizes the correct scope.
- Steps: 2 rounds; tools: check_plan x1, submit_plan x1; rule check: passed; departs from ranking: no; constraints: other; fallback: no

### case_565: PASS

- **Evidence** (pass): The recommendation properly utilizes the Texas scope, correct ad variants, and matches all underlying delivery and outcome records available at the cutoff.
- **Reasoning** (pass): The stated pooled numbers and calculations for cost per outcome and publish failure rate accurately follow from the underlying delivery records.
- **Decision** (pass): The allocation respects the scope budget cap, objective, secondary limit, and eligibility requirements.
- Steps: 4 rounds; tools: get_ab_test x1, calculate x1, check_plan x1, submit_plan x1; rule check: passed; departs from ranking: no; constraints: other; fallback: no

### case_567: PASS

- **Evidence** (pass): The plan uses the correct scope, records, and cutoff, properly citing them.
- **Reasoning** (pass): The stated numbers and allocations accurately reflect the provided recommendation and evidence.
- **Decision** (pass): The plan complies with the client objective, budget, caps, and secondary metric limit.
- Steps: 2 rounds; tools: check_plan x1, submit_plan x1; rule check: passed; departs from ranking: no; constraints: other, other; fallback: no

### case_568: PASS

- **Evidence** (pass): The recommendation correctly cited outcome report 2669 and secondary report 1339 within scope 627 available at the cutoff date.
- **Reasoning** (pass): The stated numbers for confirmed outcomes and secondary rates match the records and properly follow the budget ranking.
- **Decision** (pass): The plan fully complies with the objective, budget cap of $125, minimum outcome constraint, and secondary metric limit.
- Steps: 4 rounds; tools: calculate x2, check_plan x1, submit_plan x1; rule check: passed; departs from ranking: no; constraints: min_outcomes, other; fallback: no

### case_569: PASS

- **Evidence** (pass): The plan appropriately uses the confirmed delivery records and secondary metrics available in the evidence.
- **Reasoning** (pass): The calculations correctly apply the signed contributions of $18 for ad_50 and $25 for ad_51 based on historical costs to determine the net value.
- **Decision** (pass): The selection of ad_51 maximizes the net contribution while respecting the budget and the secondary limit.
- Steps: 5 rounds; tools: calculate x4, submit_plan x2, check_plan x1; rule check: passed; departs from ranking: yes; constraints: other; fallback: no

### case_570: PASS

- **Evidence** (pass): The plan correctly references the correct scope, ad variant, and records from the provided evidence.
- **Reasoning** (pass): The calculations and comparative claims regarding ad versions, placement constraints, and secondary metrics follow logically from the evidence.
- **Decision** (pass): The decision complies with the client's objective, budget limits, eligibility rules, and answers all questions accurately.
- Steps: 1 rounds; tools: submit_plan x1; rule check: passed; departs from ranking: no; constraints: other; fallback: no

### case_571: PASS

- **Evidence** (pass): The plan correctly references scope_628 and the corresponding delivery and outcome records available at the cutoff.
- **Reasoning** (pass): The numbers, budget calculations, and recommendations follow logically from the evidence and account conditions.
- **Decision** (pass): The allocation respects the budget cap, eligibility limits, and secondary metric constraints while correctly handling the test for ad_21.
- Steps: 2 rounds; tools: check_plan x1, submit_plan x1; rule check: passed; departs from ranking: no; constraints: other, min_outcomes; fallback: no

### case_572: PASS

- **Evidence** (pass): The plan correctly cites scope_1337 and the relevant outcome and secondary reports available at the cutoff.
- **Reasoning** (pass): The stated metrics, costs, and rankings accurately reflect the provided delivery records and recommendation.
- **Decision** (pass): The allocation fully respects the budget, eligibility rules, and secondary metric limit.
- Steps: 5 rounds; tools: describe_media x3, check_plan x2, submit_plan x2; rule check: passed; departs from ranking: no; constraints: other, other, other; fallback: no

### case_573: PASS

- **Evidence** (pass): The review correctly identifies delivery_2321 as an ineligible scope reference and uses the correct delivery records for scope_1340 available at the cutoff.
- **Reasoning** (pass): The stated cost per outcome and verification failure rate for ad_113 accurately match the underlying data records.
- **Decision** (pass): The allocation respects the budget cap, eligibility constraints, secondary limit, and ranks the ads properly.
- Steps: 1 rounds; tools: submit_plan x1; rule check: passed; departs from ranking: no; constraints: other, other, audit_floor; fallback: no

### case_574: PASS

- **Evidence** (pass): The recommendation correctly uses scope_1027 and delivery_1875 available at the cutoff and cites them accurately.
- **Reasoning** (pass): The stated cost per outcome and return rate numbers correctly follow from the records and match the ranking.
- **Decision** (pass): The allocation respects the budget cap, objective, secondary metric limit, and local availability constraints.
- Steps: 3 rounds; tools: calculate x2, submit_plan x1; rule check: passed; departs from ranking: no; constraints: other, other, audit_floor; fallback: no

### case_575: PASS

- **Evidence** (pass): The recommendation correctly references the available scope records, cutoff dates, and correct report IDs.
- **Reasoning** (pass): The stated numbers and cost-per-outcome claims accurately match the underlying delivery and secondary metric records.
- **Decision** (pass): The allocation strictly follows the objective, budget constraints, market caps, and secondary metric limit.
- Steps: 1 rounds; tools: submit_plan x1; rule check: passed; departs from ranking: no; constraints: other, audit_floor; fallback: no

### case_576: PASS

- **Evidence** (pass): The plan correctly cites the relevant delivery records and ad limits available in the evidence.
- **Reasoning** (pass): The stated numbers and calculations correctly follow the recommendation ranking and spend caps.
- **Decision** (pass): The allocation successfully maximizes eligible spend while respecting the secondary metric limit and ad limits.
- Steps: 4 rounds; tools: calculate x3, submit_plan x1; rule check: passed; departs from ranking: no; constraints: other, other; fallback: no

### case_577: PASS

- **Evidence** (pass): The recommendation properly cited the necessary outcome and secondary reports available at the cutoff.
- **Reasoning** (pass): The stated calculations, rankings, and net value projections logically follow the provided records.
- **Decision** (pass): The plan correctly respects eligibility, budget caps, and the secondary limit while maximizing net value.
- Steps: 5 rounds; tools: calculate x3, check_plan x1, submit_plan x1; rule check: passed; departs from ranking: no; constraints: other, audit_floor; fallback: no

### case_578: PASS

- **Evidence** (pass): The plan correctly uses the records and cites the correct source reports for ad_107 and ad_108.
- **Reasoning** (pass): The stated numbers correctly follow from the evidence and adhere to the account note and budget constraints.
- **Decision** (pass): The allocation and creative recommendation fully respect the client's objective, caps, and conditional requirements.
- Steps: 1 rounds; tools: submit_plan x1; rule check: passed; departs from ranking: no; constraints: other; fallback: no

### case_579: PASS

- **Evidence** (pass): The recommendation correctly cites the available records and scope limitations.
- **Reasoning** (pass): The numbers and claims accurately reflect the outcomes of the completed A/B test.
- **Decision** (pass): The allocation fully complies with the client objective, budget caps, and secondary metric limits.
- Steps: 4 rounds; tools: describe_media x2, get_ab_test x1, check_plan x2, submit_plan x1; rule check: passed; departs from ranking: no; constraints: other, audit_floor; fallback: no

### case_580: PASS

- **Evidence** (pass): The recommendation properly used scope_634 and cited the correct outcome and secondary reports available at the cutoff.
- **Reasoning** (pass): The stated cost per outcome and substitution rates correctly follow from the records, and ad_82 was chosen based on meeting the substitution rate limit.
- **Decision** (pass): The plan follows the objective of cost per outcome while respecting the substitution rate limit of 10% and the budget cap of $160.
- Steps: 2 rounds; tools: check_plan x1, submit_plan x1; rule check: passed; departs from ranking: no; constraints: audit_floor; fallback: no

### case_581: PASS WITH NOTES

- **Evidence** (pass): The recommendation correctly used the scope and records available at the cutoff and cited them.
- **Reasoning** (pass): The numbers and claims follow accurately from the referenced records.
- **Decision** (pass): The plan follows the client's objective, respects the budget cap, and meets all constraints.
- Code note: The question is about a video or timestamp, but no media or segment tool was called.
- Steps: 2 rounds; tools: check_plan x1, submit_plan x1; rule check: passed; departs from ranking: no; constraints: other, audit_floor, min_outcomes; fallback: no

### case_582: PASS

- **Evidence** (pass): The review correctly used delivery_2331 as the reference extract and cited the correct outcome and secondary reports.
- **Reasoning** (pass): The stated metrics, cost per outcome comparisons, and secondary rates accurately reflect the provided delivery records.
- **Decision** (pass): The allocation respects the budget limit, objective, secondary metric constraint, and eligibility rules correctly.
- Steps: 1 rounds; tools: submit_plan x1; rule check: passed; departs from ranking: no; constraints: other; fallback: no

### case_584: PASS

- **Evidence** (pass): The plan correctly references the required scope records, outcomes, return rates, and ad limits available at the cutoff.
- **Reasoning** (pass): The stated numbers correctly follow the delivery records, selecting the best-performing creative variant while respecting the secondary metric limit.
- **Decision** (pass): The allocation properly adheres to the client objective, budget caps, market eligibility, and leaves remaining budget unallocated correctly.
- Steps: 2 rounds; tools: check_plan x1, submit_plan x1; rule check: passed; departs from ranking: no; constraints: other, audit_floor; fallback: no

### case_585: PASS

- **Evidence** (pass): The recommendation accurately cites the scopes, delivery records, and outcome reports available at the cutoff.
- **Reasoning** (pass): The stated numbers correctly reflect the superior performance of ad_118 over ad_117 from the delivery records.
- **Decision** (pass): The allocations fully utilize available room within approved markets up to limits while respecting the secondary metric limit.
- Steps: 3 rounds; tools: check_plan x2, submit_plan x1; rule check: passed; departs from ranking: no; constraints: other, audit_floor; fallback: no

### case_586: FAIL

- **Evidence** (pass): The recommendation properly used the records and scope available at the cutoff and cited them correctly.
- **Reasoning** (pass): The stated numbers, calculations, and rankings follow logically from the provided delivery and quote data.
- **Decision** (fail): The plan violates the explicit instruction to book at most one complete block at its signed amount with no partial blocks by funding ad_76 with a partial allocation of $16.
- Code error: Partial block: ad_76 is funded $16 of its indivisible $73 booking
- Steps: 6 rounds; tools: calculate x4, check_plan x2, submit_plan x2; rule check: passed; departs from ranking: no; constraints: other, other, other, other, other, other, shared_cap; fallback: no

### case_587: PASS

- **Evidence** (pass): The review correctly identified delivery_2335 as having unavailable outcomes and cited the correct scope and delivery records available at the cutoff.
- **Reasoning** (pass): The numbers and claims follow directly from the cited records, accurately using ad_58 in scope_1351 with a confirmed cost per outcome of 3.77 USD.
- **Decision** (pass): The allocation respects the client objective of cost_per_outcome, eligibility, caps, the secondary metric limit, and the specified budget of 135.0 USD.
- Steps: 1 rounds; tools: submit_plan x1; rule check: passed; departs from ranking: no; constraints: other; fallback: no

### case_588: PASS WITH NOTES

- **Evidence** (pass): The recommendation correctly identified the scope, available records, and cutoff.
- **Reasoning** (note): The rationale leaves out the test outcome details and the follow-up test proposal required by the prompt instructions.
- **Decision** (pass): The budget allocation follows the available recommendation and respects the eligibility and spending limits.
- Code note: The question is about a video or timestamp, but no media or segment tool was called.
- Code note: A completed test is available and the question asks about it, but get_ab_test was not called.
- Steps: 3 rounds; tools: check_plan x2, submit_plan x1; rule check: passed; departs from ranking: no; constraints: other; fallback: no

### case_589: PASS

- **Evidence** (pass): The evidence correctly uses scope_1037 and ad_50 records, citing ad-limit_461 and secondary-report_1957 properly.
- **Reasoning** (pass): The reasoning correctly follows the ranking of net value and cost per outcome from the recommendation data.
- **Decision** (pass): The plan fully complies with the budget of USD 125.0, stays within the secondary limit, and respects local capacity constraints.
- Steps: 2 rounds; tools: check_plan x1, submit_plan x1; rule check: passed; departs from ranking: no; constraints: other, other; fallback: no

### case_590: PASS

- **Evidence** (pass): The recommendation correctly used the scope and records available at the cutoff and cited the proper reports.
- **Reasoning** (pass): The stated numbers and calculations correctly follow the provided records, selecting the ad with the lowest cost per outcome that meets the secondary limit.
- **Decision** (pass): The plan respects eligibility, budget caps, objective, and the secondary metric limit correctly.
- Steps: 2 rounds; tools: submit_plan x2; rule check: passed; departs from ranking: no; constraints: other, audit_floor; fallback: no

### case_591: PASS

- **Evidence** (pass): The plan correctly used the scope and records available at the cutoff and cited them appropriately.
- **Reasoning** (pass): The stated numbers, ranking, and allocations follow correctly from the provided delivery records and recommendations.
- **Decision** (pass): The allocations follow the client's objective, respect the budget and scope caps, and stay within the secondary metric limit.
- Steps: 2 rounds; tools: check_plan x1, submit_plan x1; rule check: passed; departs from ranking: no; constraints: other, min_outcomes; fallback: no

### case_592: PASS

- **Evidence** (pass): The recommendation correctly cited scopes, ad limits, and outcome/secondary reports available as of the cutoff.
- **Reasoning** (pass): The stated numbers correctly follow the evidence, and the proposed A/B test meets the minimum media per arm and budget constraints.
- **Decision** (pass): The allocations follow the client's objective and cap conditions, properly funding rollout placements and utilizing the balance for the test slot.
- Steps: 3 rounds; tools: calculate x1, check_plan x1, submit_plan x1; rule check: passed; departs from ranking: no; constraints: other, other, other; fallback: no

### case_593: PASS

- **Evidence** (pass): The recommendation correctly used the scope and records available at the cutoff.
- **Reasoning** (pass): The numbers and claims accurately follow from the provided records.
- **Decision** (pass): The plan follows the objective, eligibility rules, budget caps, and secondary metric limits.
- Steps: 1 rounds; tools: submit_plan x1; rule check: passed; departs from ranking: no; constraints: other; fallback: no

### case_595: PASS

- **Evidence** (pass): The recommendation correctly used scope_1355 and ad_71 from available records at the cutoff date, citing the correct outcome and secondary reports.
- **Reasoning** (pass): The stated numbers correctly follow from the records and respect the budget and secondary limit.
- **Decision** (pass): The plan matches the objective, budget, and placement approval requirements for Panchvati, Nashik wording and storefront creative.
- Steps: 3 rounds; tools: describe_media x1, check_plan x1, submit_plan x1; rule check: passed; departs from ranking: no; constraints: other, audit_floor; fallback: no

### case_596: PASS WITH NOTES

- **Evidence** (pass): The recommendation properly used scope_162 and cited the correct deliveries and metrics available as of the cutoff.
- **Reasoning** (pass): The stated numbers correctly follow the ranking in the evidence, selecting ad_41 with the lowest cost per outcome in the eligible California scope.
- **Decision** (pass): The plan respects the client's objective, eligibility requirements, budget cap, and secondary return rate limit.
- Code note: A completed test is available and the question asks about it, but get_ab_test was not called.
- Steps: 2 rounds; tools: check_plan x1, submit_plan x1; rule check: passed; departs from ranking: no; constraints: other, audit_floor; fallback: no

### case_597: PASS

- **Evidence** (pass): The plan correctly references the required records, scopes, and ad limits available at the cutoff date.
- **Reasoning** (pass): The stated numbers, confirmed outcomes, and adherence to the minimum outcome threshold logically follow from the evidence.
- **Decision** (pass): The allocation respects the client's objective, secondary metric limits, ad spending caps, and leaves the correct remainder unallocated.
- Steps: 3 rounds; tools: check_plan x2, submit_plan x1; rule check: passed; departs from ranking: no; constraints: audit_floor, min_outcomes, other; fallback: no

### case_598: PASS

- **Evidence** (pass): The recommendation correctly cited the scopes, delivery metrics, ad limits, and creative details available at the cutoff.
- **Reasoning** (pass): The stated numbers, budget arithmetic, and test cost calculations follow accurately from the provided records.
- **Decision** (pass): The plan fully complies with the rollout caps, secondary metric limit, budget constraint, and testing criteria.
- Steps: 4 rounds; tools: submit_plan x3, calculate x1; rule check: passed; departs from ranking: no; constraints: other, other, other, audit_floor; fallback: no

### case_599: PASS

- **Evidence** (pass): The plan correctly referenced delivery data and secondary reports from the provided scope.
- **Reasoning** (pass): The stated numbers correctly follow from the records and align with the recommendations.
- **Decision** (pass): The allocation honors the budget, constraints, eligibility, and the secondary metric limit.
- Steps: 3 rounds; tools: submit_plan x3; rule check: passed; departs from ranking: no; constraints: other; fallback: no

### case_600: PASS

- **Evidence** (pass): The plan uses the correct scopes, records, and cutoff dates, and cites all relevant evidence correctly.
- **Reasoning** (pass): The stated numbers correctly follow the delivery and cost records, and the plan accurately notes that the unapproved test should not affect today's spend.
- **Decision** (pass): The budget allocation strictly follows the objective, limits, secondary metric constraints, and leaves the correct unallocated remainder.
- Steps: 2 rounds; tools: check_plan x1, submit_plan x1; rule check: passed; departs from ranking: no; constraints: other, other, audit_floor; fallback: no

### case_601: PASS

- **Evidence** (pass): The recommendation correctly cited delivery_2348 and the relevant records for ad_13 in scope_1361.
- **Reasoning** (pass): The stated numbers correctly follow the records and properly address the questions and constraints.
- **Decision** (pass): The allocation respects the budget limit of $130.0, uses the best eligible ad, and answers the client objectives.
- Steps: 3 rounds; tools: describe_media x1, check_plan x1, submit_plan x1; rule check: passed; departs from ranking: no; constraints: other; fallback: no

### case_602: PASS

- **Evidence** (pass): The recommendation properly uses the scope, records, and citation available at the cutoff.
- **Reasoning** (pass): The stated numbers and rankings logically follow from the provided evidence reports.
- **Decision** (pass): The plan respects eligibility, budget caps, secondary metrics, and client objectives.
- Steps: 2 rounds; tools: check_plan x1, submit_plan x1; rule check: passed; departs from ranking: no; constraints: other, other; fallback: no

### case_603: PASS

- **Evidence** (pass): The review correctly used delivery records, outcome reports, and secondary reports available at the cutoff.
- **Reasoning** (pass): The stated numbers and comparisons follow directly from the source records.
- **Decision** (pass): The allocation respects the budget, eligibility rules, and secondary metric limits.
- Steps: 1 rounds; tools: submit_plan x1; rule check: passed; departs from ranking: no; constraints: other; fallback: no

### case_604: PASS

- **Evidence** (pass): The recommendation correctly cited scope_644, ad_71, and the appropriate outcome and secondary reports available at the cutoff.
- **Reasoning** (pass): The calculated cost per outcome and secondary metric rates are supported by the records, and the discrepancy question is answered with proper exclusions.
- **Decision** (pass): The allocation fully complies with the client's objective, respects the budget limit of $150, and follows the recommendation for the eligible scope.
- Steps: 2 rounds; tools: check_plan x1, submit_plan x1; rule check: passed; departs from ranking: no; constraints: other, other, audit_floor; fallback: no

### case_605: PASS

- **Evidence** (pass): The plan correctly used the scope and records available at the cutoff and cited them accurately.
- **Reasoning** (pass): The numbers and claims follow directly from the provided records and recommendation data.
- **Decision** (pass): The plan followed the client objective, budget caps, secondary metric limits, and allocation instructions.
- Steps: 2 rounds; tools: check_plan x1, submit_plan x1; rule check: passed; departs from ranking: no; constraints: other, other, other; fallback: no

### case_606: PASS

- **Evidence** (pass): The review correctly used delivery_2352 and the available scope records within cutoff.
- **Reasoning** (pass): The stated numbers and cost-per-outcome comparison correctly follow from the records.
- **Decision** (pass): The allocation respects the budget cap, eligibility rules, secondary metric limits, and client objectives.
- Steps: 1 rounds; tools: submit_plan x1; rule check: passed; departs from ranking: no; constraints: other, other; fallback: no

### case_607: PASS

- **Evidence** (pass): The recommendation correctly cited delivery_2356 as the reference extract and used the right scopes and records available at the cutoff.
- **Reasoning** (pass): The stated numbers and claims accurately reflect the underlying data and correctly identify that delivery_2356 is unusable as a benchmark.
- **Decision** (pass): The plan follows the client objective, respects eligibility, budget caps, and secondary metric limits, aligning fully with the recommendation.
- Steps: 1 rounds; tools: submit_plan x1; rule check: passed; departs from ranking: no; constraints: other, other; fallback: no

### case_608: PASS

- **Evidence** (pass): The recommendation correctly used the scope and delivery records available in the evidence.
- **Reasoning** (pass): The stated numbers and rankings follow directly from the provided delivery data and recommendation structures.
- **Decision** (pass): The allocation respects the budget, caps, secondary metric limit, and eligibility criteria.
- Steps: 1 rounds; tools: submit_plan x1; rule check: passed; departs from ranking: no; constraints: other, audit_floor; fallback: no

### case_609: PASS

- **Evidence** (pass): The recommendation properly cited the available scope, records, and cutoff dates.
- **Reasoning** (pass): The stated numbers correctly follow from the records and correctly apply the 10-confirmed-outcome requirement.
- **Decision** (pass): The plan follows the objective, respects ad spending caps, and leaves unallocated budget correctly when limits are reached.
- Steps: 1 rounds; tools: submit_plan x1; rule check: passed; departs from ranking: no; constraints: other, other; fallback: no

### case_610: PASS

- **Evidence** (pass): The recommendation correctly used the available records and reports for scope_1369 and cited them properly.
- **Reasoning** (pass): The stated numbers and rankings correctly follow the provided recommendation and underlying delivery reports.
- **Decision** (pass): The plan respects the budget cap, eligibility rules, secondary limit, and placement requirements for open-ear earbuds.
- Steps: 3 rounds; tools: check_plan x2, submit_plan x1; rule check: passed; departs from ranking: no; constraints: other; fallback: no

### case_611: PASS

- **Evidence** (pass): The plan correctly cites scope_1058 and ad_135 using the available delivery records.
- **Reasoning** (pass): The stated cost per outcome of 3.71 USD and failure rate of 10.34% correctly follow from the cited delivery records.
- **Decision** (pass): The allocation respects the eligibility, budget cap of 125.0 USD, and secondary limit of 12.0%.
- Steps: 1 rounds; tools: submit_plan x1; rule check: passed; departs from ranking: no; constraints: other, other, other; fallback: no

### case_612: PASS

- **Evidence** (pass): The recommendation correctly cites the records from scope_1371, ad delivery data, and the A/B test comparing ad_196 and ad_197.
- **Reasoning** (pass): The stated numbers correctly reflect the historical performance and the proposed follow-up test properly covers a single variable change.
- **Decision** (pass): The budget allocation entirely follows the objective, caps, eligibility conditions, and secondary metric limit without violation.
- Steps: 3 rounds; tools: describe_media x2, get_ab_test x1, get_video_segments x2, check_plan x1, submit_plan x1; rule check: passed; departs from ranking: no; constraints: other, audit_floor; fallback: no

### case_613: PASS

- **Evidence** (pass): The recommendation properly utilizes the correct records, scopes, and citation sources available at the cutoff.
- **Reasoning** (pass): The stated numbers, cost per outcome, secondary metric values, and creative changes accurately follow the provided evidence and A/B test results.
- **Decision** (pass): The allocation fully adheres to the client objective, budget caps, eligibility criteria, and secondary metric limits.
- Steps: 3 rounds; tools: get_ab_test x1, check_plan x1, submit_plan x1; rule check: passed; departs from ranking: no; constraints: audit_floor, min_outcomes, other; fallback: no

### case_614: PASS

- **Evidence** (pass): The recommendation correctly used the scope, records, and live production sign-off available at the cutoff.
- **Reasoning** (pass): The stated numbers and allocations accurately reflect the provided delivery records and ad limits.
- **Decision** (pass): The plan follows the objective, budget constraints, and secondary metric limit while adhering to the specified creative guidelines.
- Steps: 3 rounds; tools: describe_media x2, get_video_segments x2, check_plan x1, submit_plan x1; rule check: passed; departs from ranking: no; constraints: other; fallback: no

### case_617: PASS

- **Evidence** (pass): The plan correctly cites the appropriate records, scope_1066, ad_92, and the correct reports available at the cutoff.
- **Reasoning** (pass): The stated numbers and calculations follow logically from the provided delivery records and recommendation rankings.
- **Decision** (pass): The allocation respects the client's objective, total budget cap, and secondary metric constraints while maximizing spend on the best-performing eligible option.
- Steps: 2 rounds; tools: check_plan x1, submit_plan x1; rule check: passed; departs from ranking: no; constraints: other, other, other; fallback: no

### case_618: PASS

- **Evidence** (pass): The recommendation correctly uses the scope records, deliveries, and ad limits available at the cutoff date and cites them properly.
- **Reasoning** (pass): The stated numbers and cost-per-outcome rankings follow directly from the records, and the plan correctly notes that the unapproved test should not affect today's spend.
- **Decision** (pass): The budget is successfully split across the two approved markets to minimize cost per outcome while respecting ad limits and the secondary metric limit.
- Steps: 2 rounds; tools: check_plan x1, submit_plan x1; rule check: passed; departs from ranking: no; constraints: other, other; fallback: no

### case_619: PASS

- **Evidence** (pass): The recommendation correctly cites scope_647 and the specific outcome, secondary, and ad limit reports available at the cutoff date.
- **Reasoning** (pass): The calculations and constraints correctly reflect the $80 maximum spend cap for ad_82 and the requirement of at least 10 confirmed outcomes, leaving the remaining $80 unallocated due to caps and unproven options.
- **Decision** (pass): The plan follows the client's objective of minimizing cost per outcome for fulfilled first grocery orders while strictly adhering to budget limits, substitution rate caps, and the minimum outcome threshold.
- Steps: 2 rounds; tools: submit_plan x2; rule check: passed; departs from ranking: no; constraints: other, min_outcomes, other, other; fallback: no

### case_620: PASS

- **Evidence** (pass): The recommendation correctly uses the scope records, outcome reports, and secondary reports available at the cutoff.
- **Reasoning** (pass): The stated numbers, costs, and secondary rates follow precisely from the referenced records.
- **Decision** (pass): The plan respects the client objective, scope caps, budget constraints, and secondary limit.
- Steps: 1 rounds; tools: submit_plan x1; rule check: passed; departs from ranking: no; constraints: other, other, other; fallback: no

### case_621: PASS

- **Evidence** (pass): The recommendation correctly used the scope and records available at the cutoff and cited the outcome and secondary reports.
- **Reasoning** (pass): The stated numbers, costs, and compliance with the minimum outcome threshold logically follow from the records.
- **Decision** (pass): The budget allocation correctly targets the top-ranked eligible ad within the cap and budget while fully respecting the secondary metric limit and client objective.
- Steps: 2 rounds; tools: check_plan x1, submit_plan x1; rule check: passed; departs from ranking: no; constraints: other, other; fallback: no

### case_622: PASS

- **Evidence** (pass): The recommendation correctly used the scope, records, and cutoff date available in the evidence and cited them properly.
- **Reasoning** (pass): The stated numbers, rankings, and cost per outcome calculations accurately follow from the evidence records.
- **Decision** (pass): The plan fully respects the client's objective, budget limits, secondary metric constraints, and local availability rules.
- Steps: 2 rounds; tools: check_plan x1, submit_plan x1; rule check: passed; departs from ranking: no; constraints: other; fallback: no

### case_624: PASS

- **Evidence** (pass): The review correctly uses the confirmed records and scopes available in the provided evidence.
- **Reasoning** (pass): The stated numbers, costs, and return rates follow precisely from the records for the eligible scope and ad variant.
- **Decision** (pass): The allocation respects the eligibility constraints, meets the secondary metric limit, and follows the client's objective.
- Steps: 1 rounds; tools: submit_plan x1; rule check: passed; departs from ranking: no; constraints: other; fallback: no

### case_625: PASS

- **Evidence** (pass): The recommendation correctly used scope_1375 and cited ad_76 along with its limits and delivery metrics.
- **Reasoning** (pass): The calculations and cost-per-outcome figures follow accurately from the provided records.
- **Decision** (pass): The plan properly adheres to the objective, budget constraints, and direct-booking conditions by selecting ad_76 over ad_75.
- Steps: 6 rounds; tools: describe_media x2, calculate x2, check_plan x1, submit_plan x2; rule check: passed; departs from ranking: yes; constraints: other, other, other; fallback: no

### case_626: PASS

- **Evidence** (pass): The recommendation correctly used the scope, records, and cutoff dates available in the evidence.
- **Reasoning** (pass): The calculations for projected outcomes, contribution, incentive, and net value follow the stated numbers and rules.
- **Decision** (pass): The plan respects the objectives, constraints, substitution limits, and budget caps correctly.
- Steps: 4 rounds; tools: calculate x4, submit_plan x2; rule check: passed; departs from ranking: yes; constraints: other, other, other, other, other; fallback: no

### case_627: PASS

- **Evidence** (pass): The recommendation correctly references scope_1377 and the available delivery and test records up to the cutoff date.
- **Reasoning** (pass): The numbers and claims accurately follow the recommendation and delivery reports for ad_203 and ad_202.
- **Decision** (pass): The plan fully respects the budget, objective, scope eligibility, caps, and secondary metric constraints.
- Steps: 3 rounds; tools: describe_media x2, get_ab_test x1, get_video_segments x2, check_plan x1, submit_plan x1; rule check: passed; departs from ranking: no; constraints: other, other; fallback: no

### case_628: PASS

- **Evidence** (pass): The recommendation correctly cites the delivery records and caps available at the cutoff for both scopes.
- **Reasoning** (pass): The stated numbers correctly follow the records and properly exclude ad_84 for exceeding the secondary limit, while correctly noting that the unapproved test should not affect today's spend.
- **Decision** (pass): The allocation respects all ad spending caps, secondary metric limits, and properly leaves the remaining budget unallocated due to ad spending caps.
- Steps: 2 rounds; tools: check_plan x1, submit_plan x1; rule check: passed; departs from ranking: no; constraints: other, shared_cap, shared_cap; fallback: no

### case_629: PASS

- **Evidence** (pass): The recommendation correctly cited scope_1078, ad_76, and the corresponding ad limits and reports available at the cutoff.
- **Reasoning** (pass): All stated numbers, costs per outcome, and secondary metric compliance logically follow from the referenced evidence.
- **Decision** (pass): The plan appropriately follows the objective, respects budget caps and ad limits, and leaves the remaining budget unallocated due to lack of eligible capacity.
- Steps: 1 rounds; tools: submit_plan x1; rule check: passed; departs from ranking: no; constraints: other, other; fallback: no

### case_631: PASS

- **Evidence** (pass): The review correctly used the outcome reports, secondary reports, and ad limits available at the cutoff.
- **Reasoning** (pass): The allocation numbers and the decision about the unapproved creative test affecting today's spend follow the provided records and rules.
- **Decision** (pass): The plan respects the total budget of $130, ad limits, secondary metric limits, and client objectives.
- Steps: 2 rounds; tools: check_plan x1, submit_plan x1; rule check: passed; departs from ranking: no; constraints: other, other; fallback: no

### case_632: PASS

- **Evidence** (pass): The recommendation correctly used records for scope_194 and ad_168 available at the cutoff date.
- **Reasoning** (pass): The stated metrics, costs, and outcome numbers accurately reflect the referenced reports and tests.
- **Decision** (pass): The allocation fully respects the budget, eligibility rules, and secondary metric limits.
- Steps: 1 rounds; tools: submit_plan x1; rule check: passed; departs from ranking: no; constraints: other, audit_floor; fallback: no

### case_634: PASS

- **Evidence** (pass): The recommendation properly used scope_653 and cited the correct delivery records and reports available at the cutoff.
- **Reasoning** (pass): The stated numbers for ad_37 match the evidence, and the allocation correctly follows the ranking and outcome threshold.
- **Decision** (pass): The plan respects the budget of $155, meets the secondary metric limit, and correctly applies the client objective.
- Steps: 1 rounds; tools: submit_plan x1; rule check: passed; departs from ranking: no; constraints: other, other; fallback: no

### case_635: PASS

- **Evidence** (pass): The recommendation correctly used the scope and records available at the cutoff and cited the proper outcome and secondary reports.
- **Reasoning** (pass): The stated numbers and calculations follow directly from the records, and ad_139 properly exceeded the 10-outcome threshold.
- **Decision** (pass): The plan respects the client objective, budget caps, secondary metric limit, and eligibility requirements.
- Steps: 2 rounds; tools: check_plan x1, submit_plan x1; rule check: passed; departs from ranking: no; constraints: other, other; fallback: no

### case_638: PASS

- **Evidence** (pass): The evidence correctly cites scope 1453, delivery reports, and the A/B test results from available records.
- **Reasoning** (pass): The claimed metrics, costs, and secondary rates follow directly from the underlying delivery data.
- **Decision** (pass): The allocation respects the budget limit, targets the eligible scope, and properly applies the authorized creative crop.
- Steps: 5 rounds; tools: describe_media x1, get_ab_test x1, calculate x1, check_plan x1, submit_plan x1; rule check: passed; departs from ranking: no; constraints: other, audit_floor; fallback: no

### case_639: FAIL

- **Evidence** (pass): The evidence correctly cites the scopes, historical deliveries, A/B test results, and creative assets available as of the cutoff.
- **Reasoning** (pass): The stated numbers and calculations correctly follow from the provided test records and reports.
- **Decision** (fail): The creative asset for ad_188 displays a different store address (Waluj Mahanagar, Sambhajinagar) which violates the constraint requiring the creative to show the correct location or display no other store address.
- Steps: 5 rounds; tools: describe_media x3, get_ab_test x1, calculate x8, check_plan x2, submit_plan x1; rule check: passed; departs from ranking: no; constraints: other, other, other, other, audit_floor; fallback: no

### case_640: PASS

- **Evidence** (pass): The recommendation properly used scope_1458 and records from delivery_2476, delivery_2477, and ab-test_640 available at the cutoff.
- **Reasoning** (pass): The numbers correctly follow from the A/B test report showing USD 3.61 cost per outcome for ad_189 versus USD 7.21 for ad_85.
- **Decision** (pass): The plan allocates the full USD 120.0 budget to the eligible winning Telugu variant ad_189 while respecting the failure rate limit.
- Steps: 3 rounds; tools: get_ab_test x1, check_plan x1, submit_plan x1; rule check: passed; departs from ranking: no; constraints: other, audit_floor; fallback: no

### case_641: PASS

- **Evidence** (pass): The recommendation correctly cited scope_1460, ad_190, and the relevant A/B test and delivery reports available at the cutoff.
- **Reasoning** (pass): The stated numbers correctly reflect the lower cost per outcome and improved conversion metrics for ad_190 compared to ad_85.
- **Decision** (pass): The plan fully allocates the budget to the best-performing eligible variant while adhering to all constraints and secondary metric limits.
- Steps: 3 rounds; tools: get_ab_test x1, check_plan x1, submit_plan x1; rule check: passed; departs from ranking: no; constraints: other; fallback: no

### case_642: PASS WITH NOTES

- **Evidence** (pass): The evaluation properly cites the delivery records and secondary reports available at the cutoff.
- **Reasoning** (pass): The calculations for the best- and worst-case rates and tolerance for misroutes follow correctly from the cohort numbers.
- **Decision** (pass): The allocation matches the recommendation and honors the client objective, budget caps, and secondary limit constraints.
- Code note: The question is about a video or timestamp, but no media or segment tool was called.
- Code note: A completed test is available and the question asks about it, but get_ab_test was not called.
- Steps: 6 rounds; tools: calculate x3, check_plan x2, submit_plan x1; rule check: passed; departs from ranking: no; constraints: other, audit_floor; fallback: no

### case_643: PASS WITH NOTES

- **Evidence** (pass): The evidence correctly references the delivery records and secondary report status available at the cutoff.
- **Reasoning** (pass): The calculations for best- and worst-case rates and tolerated misroutes correctly follow the audit parameters.
- **Decision** (pass): The budget is allocated in accordance with the objective and recommendation while respecting constraints.
- Code note: The question is about a video or timestamp, but no media or segment tool was called.
- Code note: A completed test is available and the question asks about it, but get_ab_test was not called.
- Steps: 8 rounds; tools: calculate x3, check_plan x1, submit_plan x4; rule check: passed; departs from ranking: no; constraints: other, other, audit_floor; fallback: no
