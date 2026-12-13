# Evaluation of the scored run

Each case is reviewed twice: by code (output contract, rule check, constraints, citations, reported metrics, tool use) and by an AI judge (gemini-3.5-flash-lite, temperature 0) on a compact evidence summary. **FAIL**: any code error or a judge fail. **PASS WITH NOTES**: any note. **PASS**: neither.

Limits: the judge is the same model as the agent and can share its mistakes, it sees a summary rather than the whole pack, and its grades were not all checked by hand. There are no worked answers for the scored cases.

## Summary

500 cases: 481 PASS, 15 PASS WITH NOTES, 4 FAIL. Cases with a code error: 2.

| Judge grade | pass | note | fail |
|---|---|---|---|
| evidence | 500 | 0 | 0 |
| reasoning | 498 | 1 | 1 |
| decision | 498 | 1 | 1 |

### By objective

| Objective | Cases | PASS | PASS WITH NOTES | FAIL |
|---|---|---|---|---|
| cost_per_outcome | 418 | 405 | 11 | 2 |
| net_value | 52 | 50 | 2 | 0 |
| max_confirmed_outcomes | 30 | 26 | 2 | 2 |

### By question type

| Question type | Cases | PASS | PASS WITH NOTES | FAIL |
|---|---|---|---|---|
| claimed lift or A/B readout | 120 | 113 | 6 | 1 |
| pick a creative and split | 89 | 89 | 0 | 0 |
| commit the remaining budget | 60 | 60 | 0 | 0 |
| peer benchmark | 53 | 53 | 0 | 0 |
| signed contribution value | 34 | 34 | 0 | 0 |
| creative go-live with timestamp | 32 | 31 | 1 | 0 |
| other | 28 | 26 | 2 | 0 |
| placement approval | 21 | 17 | 3 | 1 |
| shared cap | 18 | 17 | 1 | 0 |
| test design | 14 | 13 | 0 | 1 |
| one complete block | 10 | 9 | 0 | 1 |
| full-budget alternatives / net value | 10 | 10 | 0 | 0 |
| audit floor | 9 | 9 | 0 | 0 |
| fixed booking options | 2 | 0 | 2 | 0 |

## Sample accuracy

Exact allocation matches on the 37 worked samples: **36 / 37** (differs: case_09). This is an optimistic figure: the agent's prompt and ranking rules were tuned on these samples. It covers allocations only, not the other output columns.

## Hand check of the submitted run

Written by hand after the run; the verdicts below are left as the evaluator produced them.

### The 4 FAIL verdicts

- **case_63**: judge error. It books the block with more projected households (15 against 9), which is right.
- **case_132**: judge error. ad_145, which the judge prefers, has delivery evidence only in an ineligible market; ad_09 shows the required close-up.
- **case_352, case_437**: false alarms from the code check. The model listed an approved creative the question does not set; the allocations are right.

So none of the 4 is a real error.

### Errors the evaluator passed

Found by comparing the 19 changed allocations with the previous run, not by checking all other cases.

- **case_643**: funds the Spanish variant although its own rationale says the worst-case rate (3%) fails the 2% limit. It should spend nothing today.
- **case_388**: funds the Telugu ad, claiming the handoff requires Telugu. The signed handoff clears English body copy only, so ad_216 is the right ad.
- **case_157, case_451**: fund an ad variant that has no delivery evidence instead of the delivered one that meets the placement condition.
- **case_333**: under the shared cap it gives the cheaper ad less than its limit allows (70 instead of 85) and moves the money to the dearer one.

In the other 14 changed cases this run is right and the previous one was wrong.

## Cases

### case_36: PASS

- **Evidence** (pass): The recommendation correctly used the scope and records available at the cutoff, citing the outcome and secondary reports properly.
- **Reasoning** (pass): The stated numbers and calculations follow from the records, correctly applying the contribution terms to determine net value.
- **Decision** (pass): The plan follows the client's objective to maximize contribution value while respecting the budget, caps, and secondary metric limit.
- Steps: 8 rounds; tools: describe_media x2, calculate x10, check_plan x1, submit_plan x2; rule check: passed; departs from ranking: no; constraints: other; fallback: no

### case_37: PASS

- **Evidence** (pass): The plan correctly references the required records, scope, and metrics available at the cutoff.
- **Reasoning** (pass): All stated numbers, costs, and secondary metrics accurately follow from the underlying records.
- **Decision** (pass): The allocations fully comply with the client's objective, budget caps, market eligibility, and secondary metric limits.
- Steps: 4 rounds; tools: describe_media x2, check_plan x2, submit_plan x1; rule check: passed; departs from ranking: no; constraints: other, other; fallback: no

### case_38: PASS

- **Evidence** (pass): The recommendation properly uses the scope 329 and records available at the cutoff, citing the correct outcome and secondary reports.
- **Reasoning** (pass): The stated numbers correctly follow from the records, showing ad_67 has the lowest cost per outcome of 2.62 while meeting the cancellation rate limit.
- **Decision** (pass): The plan respects the client's objective, budget caps, secondary metric limit, and eligibility constraints by selecting ad_67 in scope_329.
- Steps: 3 rounds; tools: describe_media x1, check_plan x1, submit_plan x1; rule check: passed; departs from ranking: no; constraints: other, other, audit_floor; fallback: no

### case_41: PASS

- **Evidence** (pass): The plan correctly cited scope_140, ad_147, and the relevant outcome and secondary metric reports.
- **Reasoning** (pass): The stated numbers for outcomes, cost per outcome, and secondary rates accurately reflect the A/B test and data records.
- **Decision** (pass): The allocation follows the objective, stays within budget and caps, and respects the secondary metric limit.
- Steps: 6 rounds; tools: describe_media x2, get_ab_test x1, check_plan x1, submit_plan x1; rule check: passed; departs from ranking: no; constraints: other, other; fallback: no

### case_43: PASS

- **Evidence** (pass): The recommendation correctly cited the records and reports for scope_333 and ad_41 available at the cutoff date.
- **Reasoning** (pass): The numbers and claims accurately reflect the underlying evidence, ranking ad_41 correctly by cost per outcome.
- **Decision** (pass): The plan adheres to the budget, objectives, minimum outcome requirements, and secondary metric limits.
- Steps: 2 rounds; tools: describe_media x1, submit_plan x1; rule check: passed; departs from ranking: no; constraints: min_outcomes, approved_creative, other; fallback: no

### case_44: PASS

- **Evidence** (pass): The recommendation correctly used delivery records and outcome reports available at the cutoff for scope_1380.
- **Reasoning** (pass): Calculations and rankings correctly follow the provided records and the instruction to evaluate net value using the signed contribution terms.
- **Decision** (pass): The allocation fully respects the budget cap, objective, and secondary metric limits while maximizing contribution.
- Steps: 3 rounds; tools: describe_media x1, check_plan x1, submit_plan x1; rule check: passed; departs from ranking: no; constraints: other, audit_floor; fallback: no

### case_46: PASS

- **Evidence** (pass): The review correctly evaluates the requested reference extract delivery_1963 as unavailable and cites valid delivery and report records for scope_1082.
- **Reasoning** (pass): The stated numbers for cost per outcome and the publication failure rate accurately follow from the records in delivery_1960.
- **Decision** (pass): The allocation respects the budget cap, eligibility constraints, secondary metric limit, and objective.
- Steps: 3 rounds; tools: describe_media x1, check_plan x1, submit_plan x1; rule check: passed; departs from ranking: no; constraints: other, other; fallback: no

### case_47: PASS

- **Evidence** (pass): The recommendation correctly cites scope_177, ad_162, ab-test_47, and the relevant performance reports.
- **Reasoning** (pass): The stated numbers correctly reflect the outcome cost of USD 4.36 and the failure rate of 10.75% for ad_162 from the records.
- **Decision** (pass): The plan fully respects the budget limit of 135.0 USD, targets the eligible scope, and abides by the secondary metric limit.
- Steps: 3 rounds; tools: get_ab_test x1, check_plan x1, submit_plan x1; rule check: passed; departs from ranking: no; constraints: other; fallback: no

### case_48: PASS

- **Evidence** (pass): The recommendation correctly cited the records from the A/B test, outcome reports, and secondary reports available at the cutoff.
- **Reasoning** (pass): The claims correctly follow from the A/B test data comparing ad_160 and ad_54, showing improvements in demos and cost per outcome while keeping the no-show rate within limits.
- **Decision** (pass): The plan appropriately allocates the budget to the top-performing eligible ad while fully respecting all client objectives, budget constraints, and secondary metric limits.
- Steps: 3 rounds; tools: describe_media x3, get_ab_test x1, check_plan x1, submit_plan x1; rule check: passed; departs from ranking: no; constraints: other; fallback: no

### case_49: PASS

- **Evidence** (pass): The recommendation correctly cited scope_666 and ad_72 using the available delivery and performance records.
- **Reasoning** (pass): The stated numbers and cost per outcome of USD 5.98 accurately reflect the delivery reports.
- **Decision** (pass): The plan fully respects the budget cap, eligibility constraints, and objective of minimizing cost per outcome.
- Steps: 4 rounds; tools: describe_media x2, check_plan x1, submit_plan x1; rule check: passed; departs from ranking: no; constraints: other, other, other; fallback: no

### case_50: PASS WITH NOTES

- **Evidence** (pass): The plan uses the correct scopes, records, and available limits up to the cutoff.
- **Reasoning** (pass): The numbers and allocations align precisely with the provided recommendation and underlying delivery reports.
- **Decision** (note): The plan selects ad_01 which lacks the explicit check copy required by the question constraint, though it follows the system ranking.
- Code note: Fallback plan (ranking): no agent plan was accepted.
- Steps: 8 rounds; tools: describe_media x5, calculate x2, submit_plan x1; rule check: passed; departs from ranking: no; constraints: other, other, other; fallback: yes

### case_52: PASS

- **Evidence** (pass): The evaluation accurately references scope_191, delivery_621, and the correct ad-limit and report sources.
- **Reasoning** (pass): All stated metrics, cost per outcome comparisons, and secondary rates follow directly from the provided records.
- **Decision** (pass): The plan correctly allocates the budget to ad_71 based on performance in scope_191 and adheres to all storefront artwork clearance constraints.
- Steps: 3 rounds; tools: describe_media x2, get_ab_test x1, check_plan x1, submit_plan x1; rule check: passed; departs from ranking: no; constraints: other; fallback: no

### case_54: PASS

- **Evidence** (pass): The recommendation correctly cited ad_41, its signed block quote, scope, and historical delivery records.
- **Reasoning** (pass): The calculations and comparative ranking follow the provided historical spend and outcome metrics.
- **Decision** (pass): The selection satisfies the budget, eligibility limit, and objective to maximize confirmed outcomes.
- Steps: 4 rounds; tools: describe_media x2, check_plan x2, submit_plan x1; rule check: passed; departs from ranking: no; constraints: other; fallback: no

### case_55: PASS

- **Evidence** (pass): The review correctly uses scope_338 records and cites outcome-report_1661, outcome-report_1659, and secondary-report_898.
- **Reasoning** (pass): The stated numbers and conclusions correctly match the provided delivery records and account notes.
- **Decision** (pass): The plan appropriately follows the objective, respects ad caps, and implements the conditional creative test for ad_46.
- Steps: 3 rounds; tools: describe_media x2, submit_plan x1; rule check: passed; departs from ranking: no; constraints: other, other; fallback: no

### case_57: PASS

- **Evidence** (pass): The review correctly identified delivery_1967 as unavailable and ineligible, and utilized the appropriate available scope records.
- **Reasoning** (pass): The stated numbers correctly follow from the records, identifying ad_28 as having the best cost per outcome while meeting the secondary metric limit.
- **Decision** (pass): The allocation respects the budget cap, eligibility constraints, and secondary limit according to the client objective.
- Steps: 3 rounds; tools: describe_media x2, check_plan x1, submit_plan x1; rule check: passed; departs from ranking: no; constraints: other; fallback: no

### case_58: PASS

- **Evidence** (pass): The evaluation correctly utilizes the scope, cutoff date, and available records including the outcome and secondary reports.
- **Reasoning** (pass): The numbers and claims correctly follow from the records, noting that the treatment ad's outcomes are pending while the control has confirmed metrics.
- **Decision** (pass): The allocation respects the budget, client objective, eligibility constraints, and secondary metric limits.
- Steps: 3 rounds; tools: describe_media x2, get_ab_test x1, check_plan x1, submit_plan x1; rule check: passed; departs from ranking: no; constraints: other; fallback: no

### case_59: PASS

- **Evidence** (pass): The recommendation correctly used scope_340 and the available delivery and term records at the cutoff.
- **Reasoning** (pass): All calculations for outcomes, net value, and secondary rates follow the stated records and instructions.
- **Decision** (pass): The selected booking respects the budget, cancellation ceiling, and client objective.
- Steps: 4 rounds; tools: describe_media x2, calculate x6, check_plan x1, submit_plan x1; rule check: passed; departs from ranking: no; constraints: other, other, other, audit_floor; fallback: no

### case_60: PASS

- **Evidence** (pass): The recommendation correctly cited outcome report 1675 and secondary report 904 for ad_71 in scope_343.
- **Reasoning** (pass): The stated numbers correctly follow from the records and correctly filter out ineligible scopes and those failing the secondary metric limit.
- **Decision** (pass): The allocation fully adheres to the client's objective, budget cap of $150, and secondary limit of 10%.
- Steps: 3 rounds; tools: describe_media x1, check_plan x1, submit_plan x1; rule check: passed; departs from ranking: no; constraints: audit_floor; fallback: no

### case_61: PASS

- **Evidence** (pass): The plan correctly cites scope 1087 and ad_64 from the available records.
- **Reasoning** (pass): The cost per outcome and secondary metric figures for ad_64 match the data correctly.
- **Decision** (pass): Allocating to ad_64 follows the placement approval requirement to use the football-season first-app-session explainer despite ad_63 ranking higher on cost.
- Steps: 4 rounds; tools: describe_media x2, check_plan x1, submit_plan x2; rule check: passed; departs from ranking: yes; constraints: other; fallback: no

### case_62: PASS

- **Evidence** (pass): The recommendation properly used scope_675 records and cited the corresponding ad limit and metrics.
- **Reasoning** (pass): The stated numbers and calculations follow correctly from the provided evidence and respect the ad limit.
- **Decision** (pass): The plan follows the objective of cost per outcome while respecting caps, eligibility, and secondary limits.
- Steps: 4 rounds; tools: describe_media x1, check_plan x2, submit_plan x1; rule check: passed; departs from ranking: no; constraints: other, other, other; fallback: no

### case_63: FAIL

- **Evidence** (pass): The response correctly uses the scope, records, and delivery details available at the cutoff.
- **Reasoning** (fail): Ad_29 actually projects 9.58 outcomes which rounds down to 9, while ad_28 projects 15.18 outcomes which rounds down to 15, meaning ad_29 produces more projected outcomes (64 vs 48 raw, or even scaled), but the logic incorrectly prioritized ad_28.
- **Decision** (pass): The allocation respects the budget constraints and eligibility rules.
- Steps: 4 rounds; tools: describe_media x2, check_plan x2, submit_plan x1; rule check: passed; departs from ranking: no; constraints: other, min_outcomes, audit_floor, other, other, other; fallback: no

### case_64: PASS

- **Evidence** (pass): The plan uses the correct scope, records, and cites them accurately based on the available evidence.
- **Reasoning** (pass): The calculations and stated numbers correctly follow from the records and satisfy all constraints.
- **Decision** (pass): The decision adheres to the client's objective, placement approval terms, budget limits, and secondary metric thresholds.
- Steps: 4 rounds; tools: describe_media x2, check_plan x1, submit_plan x2; rule check: passed; departs from ranking: yes; constraints: other, other; fallback: no

### case_65: PASS

- **Evidence** (pass): The recommendation correctly cited the records from the outcome and secondary reports available at the cutoff.
- **Reasoning** (pass): The stated numbers and cost-per-outcome calculations correctly reflect the referenced delivery and report records.
- **Decision** (pass): The budget allocation follows the client objective and respects all eligibility rules, caps, and secondary metric limits.
- Steps: 1 rounds; tools: submit_plan x1; rule check: passed; departs from ranking: no; constraints: other, other; fallback: no

### case_67: PASS

- **Evidence** (pass): The recommendation correctly used delivery records and outcome reports available at the cutoff date and cited them properly.
- **Reasoning** (pass): The numbers and claims follow correctly from the provided records, noting the distinction between orders placed and final retained orders.
- **Decision** (pass): The budget allocation follows the client objective and constraints while respecting eligibility, caps, and secondary metric limits.
- Steps: 4 rounds; tools: describe_media x2, check_plan x1, submit_plan x1; rule check: passed; departs from ranking: no; constraints: other; fallback: no

### case_68: PASS

- **Evidence** (pass): The review correctly used delivery_1977 and the available scopes and records matching the cutoff date.
- **Reasoning** (pass): The calculations and stated claims accurately reflect the underlying evidence and correctly answer the questions regarding spend and engagement targets.
- **Decision** (pass): The plan follows the client objective, stays within budget and scope eligibility constraints, and correctly observes the secondary metric limit.
- Steps: 3 rounds; tools: describe_media x2, submit_plan x1; rule check: passed; departs from ranking: no; constraints: other; fallback: no

### case_70: PASS

- **Evidence** (pass): The recommendation properly references the correct scope, records, and evidence sources available at the cutoff.
- **Reasoning** (pass): The stated numbers, costs per outcome, and return rates accurately reflect the evidence records and correctly apply the threshold rule.
- **Decision** (pass): The budget allocation strictly follows the client's objective, respects caps, meets the secondary metric limit, and conforms to the booking rules.
- Steps: 2 rounds; tools: describe_media x1, submit_plan x1; rule check: passed; departs from ranking: no; constraints: other; fallback: no

### case_71: PASS

- **Evidence** (pass): The recommendation correctly cited scope_1094, delivery reports, and ad limits available at the cutoff date.
- **Reasoning** (pass): The stated numbers correctly reflect the completed A/B test results where ad_201 outperformed ad_200.
- **Decision** (pass): Allocating the full budget to ad_201 respects the client's objective and all stated eligibility constraints.
- Steps: 3 rounds; tools: describe_media x2, get_ab_test x1, get_video_segments x2, check_plan x1, submit_plan x1; rule check: passed; departs from ranking: no; constraints: other; fallback: no

### case_72: PASS

- **Evidence** (pass): The recommendation correctly cited delivery_1984, the available scope records, and used appropriate reports.
- **Reasoning** (pass): The stated numbers, calculations, and the peer creative inspiration follow accurately from the provided data.
- **Decision** (pass): The allocation fully respects the client objective, budget caps, secondary metrics, and eligibility rules.
- Steps: 4 rounds; tools: describe_media x2, check_plan x1, submit_plan x1; rule check: passed; departs from ranking: no; constraints: other; fallback: no

### case_73: PASS

- **Evidence** (pass): The review correctly identifies delivery_1988 as having unavailable metrics and uses the correct scope and recommendation data.
- **Reasoning** (pass): The stated numbers and rankings correctly follow the recommendation and underlying records.
- **Decision** (pass): The allocation respects the budget cap, eligibility rules, and secondary metric constraints.
- Steps: 3 rounds; tools: describe_media x1, check_plan x1, submit_plan x1; rule check: passed; departs from ranking: no; constraints: other, other; fallback: no

### case_74: PASS

- **Evidence** (pass): The plan correctly used scope_352 and delivery records available at the cutoff, citing delivery_848.
- **Reasoning** (pass): Stated numbers and cost-per-outcome claims accurately match the referenced delivery and recommendation data.
- **Decision** (pass): The allocation respects the budget, meets the outcome minimums and secondary metric limits, and follows the objective.
- Steps: 3 rounds; tools: describe_media x1, check_plan x1, submit_plan x1; rule check: passed; departs from ranking: no; constraints: other, min_outcomes, audit_floor; fallback: no

### case_75: PASS

- **Evidence** (pass): The recommendation correctly used the scope and records available at the cutoff and cited the right evidence references.
- **Reasoning** (pass): The stated numbers, ad selection, and compliance with the placement note follow logically from the provided records.
- **Decision** (pass): The plan respects the client's objective, budget caps, secondary metric limits, and eligibility criteria.
- Steps: 3 rounds; tools: describe_media x2, check_plan x1, submit_plan x1; rule check: passed; departs from ranking: no; constraints: other; fallback: no

### case_76: PASS

- **Evidence** (pass): The recommendation correctly used the data from scope_353 and cited the corresponding audit reports.
- **Reasoning** (pass): The numbers and calculations accurately reflect the source audit data and appropriately filter out the non-compliant ad_21.
- **Decision** (pass): The plan fully complies with the client's objective, budget limits, and the secondary metric threshold.
- Steps: 3 rounds; tools: describe_media x1, check_plan x1, submit_plan x1; rule check: passed; departs from ranking: no; constraints: audit_floor; fallback: no

### case_77: PASS

- **Evidence** (pass): The recommendation properly references the correct records, scope, and test findings available at the cutoff.
- **Reasoning** (pass): The stated numbers, costs, outcomes, and test comparisons follow accurately from the provided evidence.
- **Decision** (pass): The allocation fully respects the budget, client objective, and secondary metric threshold requirements.
- Steps: 3 rounds; tools: describe_media x2, get_ab_test x1, check_plan x1, submit_plan x1; rule check: passed; departs from ranking: no; constraints: audit_floor; fallback: no

### case_78: PASS

- **Evidence** (pass): The recommendation correctly used scope_1104, referenced the available delivery records (delivery_1992 and delivery_1993), and cited the trafficking handoff and return rate reports.
- **Reasoning** (pass): The stated numbers for outcomes, costs, and return rates accurately reflect the test records, and the proposed follow-up test properly covers cost and timing parameters.
- **Decision** (pass): The budget plan correctly allocates the full USD 125.0 to the winning ad variant ad_219, respecting all caps, eligibility rules, and the secondary metric limit.
- Steps: 4 rounds; tools: describe_media x2, get_ab_test x1, check_plan x1, submit_plan x2; rule check: passed; departs from ranking: no; constraints: other, approved_creative, audit_floor, min_outcomes; fallback: no

### case_80: PASS WITH NOTES

- **Evidence** (pass): The recommendation properly references the A/B test and performance records available in the scope and evidence.
- **Reasoning** (pass): The calculated cost per outcome and secondary metric rates accurately reflect the provided source reports.
- **Decision** (pass): The allocation respects the budget constraints, targets the most efficient eligible ad variant, and stays within the secondary limit.
- Code note: comparisons_json: missing held_fixed
- Steps: 4 rounds; tools: describe_media x1, get_ab_test x1, check_plan x1, submit_plan x1; rule check: passed; departs from ranking: no; constraints: shared_cap; fallback: no

### case_81: PASS

- **Evidence** (pass): The plan correctly used the scope and records available at the cutoff and cited the outcome and secondary reports.
- **Reasoning** (pass): The numbers and claims correctly follow from the records and satisfy the minimum outcome and cost constraints.
- **Decision** (pass): The budget allocation follows the client objective, scope caps, and secondary metric limit.
- Steps: 3 rounds; tools: describe_media x1, check_plan x1, submit_plan x1; rule check: passed; departs from ranking: no; constraints: min_outcomes; fallback: no

### case_82: PASS

- **Evidence** (pass): The recommendation correctly cited scopes, records, and limits available at the cutoff.
- **Reasoning** (pass): The numbers and claims follow correctly from the records, and the proposed test correctly covers the question.
- **Decision** (pass): The plan appropriately incorporates the shared budget cap and respects all constraints and secondary metric limits.
- Steps: 6 rounds; tools: describe_media x2, check_plan x2, submit_plan x2; rule check: passed; departs from ranking: yes; constraints: shared_cap, other; fallback: no

### case_83: PASS

- **Evidence** (pass): The plan correctly uses scope_356 and cites the confirmed outcome report, secondary report, and ad limit for ad_76.
- **Reasoning** (pass): The figures follow the recommendation and records, correctly noting that ad_75's cohort count is pending and not settled at zero.
- **Decision** (pass): The plan adheres to all client constraints, budget caps, and properly refrains from recommending a follow-up test for ad_75.
- Steps: 4 rounds; tools: describe_media x2, check_plan x1, submit_plan x1; rule check: passed; departs from ranking: no; constraints: other; fallback: no

### case_85: PASS

- **Evidence** (pass): The review correctly utilizes the A/B report, outcome reports, and secondary reports available in scope 213 as of the cutoff date.
- **Reasoning** (pass): All stated numbers, including costs per outcome and the pending status of the secondary metric for ad_174, accurately reflect the source records.
- **Decision** (pass): The recommendation correctly follows constraints and objectives by refusing to apply the creative edit due to the pending secondary metric exceeding the decision deadline.
- Steps: 6 rounds; tools: get_ab_test x1, describe_media x2, check_plan x2, submit_plan x1; rule check: passed; departs from ranking: no; constraints: other, other; fallback: no

### case_86: PASS

- **Evidence** (pass): The recommendation correctly cites the appropriate records, scope, and cutoff data for scope_1106.
- **Reasoning** (pass): The stated numbers correctly follow from delivery and A/B test reports, and the proposed test addresses cost and timing appropriately.
- **Decision** (pass): The allocation respects the budget cap, eligibility, and secondary metric limits while directly supporting the client objective.
- Steps: 3 rounds; tools: describe_media x2, get_ab_test x1, get_video_segments x2, check_plan x1, submit_plan x1; rule check: passed; departs from ranking: no; constraints: other; fallback: no

### case_87: PASS

- **Evidence** (pass): The recommendation correctly cited the available evidence reports and ad limits for scope_360.
- **Reasoning** (pass): The math and claims follow directly from the records, allocating the maximum allowed budget to the only ad meeting the outcome threshold.
- **Decision** (pass): The plan follows the objective, respects caps, leaves unallocated budget correctly, and adheres to the minimum confirmed outcomes requirement.
- Steps: 4 rounds; tools: describe_media x1, check_plan x2, submit_plan x1; rule check: passed; departs from ranking: no; constraints: other, shared_cap; fallback: no

### case_88: PASS

- **Evidence** (pass): The plan accurately cites the delivery records and signed clearance details available at the cutoff.
- **Reasoning** (pass): The stated numbers, budget calculations, and test cost logic follow correctly from the records and constraints.
- **Decision** (pass): The allocations and conclusions correctly adhere to the client's objective, budget limits, and deadline constraints.
- Steps: 3 rounds; tools: describe_media x2, calculate x1, check_plan x1, submit_plan x1; rule check: passed; departs from ranking: no; constraints: other, other; fallback: no

### case_89: PASS

- **Evidence** (pass): The review correctly used the scope and records available at the cutoff, citing the appropriate outcome and secondary reports.
- **Reasoning** (pass): The stated numbers and findings logically follow from the A/B test report and correctly recognize that the secondary report is pending until past the decision deadline.
- **Decision** (pass): The plan follows the objective, budget constraints, and safety rules by correctly allocating funds to the eligible control ad since the treatment ad's metrics are incomplete.
- Steps: 5 rounds; tools: describe_media x2, get_ab_test x1, check_plan x1, submit_plan x1; rule check: passed; departs from ranking: no; constraints: other; fallback: no

### case_90: PASS

- **Evidence** (pass): The plan correctly cites delivery records and outcome reports available at the cutoff for scope_683 and ad_09.
- **Reasoning** (pass): The stated cost per outcome, outcome counts, and secondary metric values match the referenced delivery records.
- **Decision** (pass): The allocation respects the budget limit, targets the only eligible scope with the most efficient ad, and satisfies the secondary metric constraint.
- Steps: 5 rounds; tools: describe_media x2, check_plan x1, submit_plan x2; rule check: passed; departs from ranking: no; constraints: other, other; fallback: no

### case_91: PASS

- **Evidence** (pass): The recommendation correctly uses scope_313 and scope_314 records available at the cutoff, citing delivery and limit sources.
- **Reasoning** (pass): The stated numbers and calculations follow from the records, and the test allocation fulfills the minimum budget requirement.
- **Decision** (pass): The plan respects the overall budget, caps, secondary metric limit, and objectives.
- Steps: 5 rounds; tools: describe_media x2, check_plan x1, submit_plan x2, calculate x1; rule check: passed; departs from ranking: no; constraints: other, other, audit_floor, min_outcomes; fallback: no

### case_93: PASS

- **Evidence** (pass): The review accurately cites scope_1108, the records in delivery_1998 and delivery_1999, and the ad limits.
- **Reasoning** (pass): The numbers and claims correctly follow the provided records and properly account for the ad-limit constraint overriding raw cost per outcome rankings.
- **Decision** (pass): The plan correctly adheres to the client objective, budget limits, secondary metric constraint, and creative compliance rules.
- Steps: 4 rounds; tools: describe_media x2, get_ab_test x1, check_plan x1, submit_plan x2; rule check: passed; departs from ranking: yes; constraints: shared_cap, approved_creative, other; fallback: no

### case_94: PASS

- **Evidence** (pass): The plan correctly utilizes scope_692 and cites the relevant outcome and secondary metric reports available in the evidence.
- **Reasoning** (pass): The stated numbers and cost per outcome for ad_71 in scope_692 accurately reflect the records.
- **Decision** (pass): The allocation respects the budget cap, eligibility, objective, and secondary metric limit.
- Steps: 3 rounds; tools: describe_media x1, check_plan x1, submit_plan x1; rule check: passed; departs from ranking: no; constraints: other; fallback: no

### case_99: PASS

- **Evidence** (pass): The review correctly identified that delivery_2004 lacks outcome data and used scope_1111 records available at the cutoff.
- **Reasoning** (pass): The cost per outcome and secondary metric rates match the records for ad_67 and correctly follow the recommendation ranking.
- **Decision** (pass): The allocation respects the eligible scope cap of USD 145.0, meets the secondary metric limit, and targets the objective correctly.
- Steps: 1 rounds; tools: submit_plan x1; rule check: passed; departs from ranking: no; constraints: other, audit_floor; fallback: no

### case_100: PASS

- **Evidence** (pass): The recommendation accurately uses the approved markets and records available at the cutoff.
- **Reasoning** (pass): The stated numbers and calculations correctly follow from the records and campaign recommendations.
- **Decision** (pass): The plan successfully adheres to the client's objective, budget caps, and secondary metric limit.
- Steps: 3 rounds; tools: describe_media x3, check_plan x1, submit_plan x1; rule check: passed; departs from ranking: no; constraints: other, other; fallback: no

### case_101: PASS

- **Evidence** (pass): The recommendation properly references the correct Los Angeles scope records, ad limits, and outcome/cancellation reports available at the cutoff.
- **Reasoning** (pass): The numbers and claims match the records, correctly shifting budget away from the matcha hero ad due to the store ops limit restricting ads to Da Hong Pao with Cap.
- **Decision** (pass): The plan correctly allocates the budget to ad_102, adhering to the secondary metric limit and honoring the operational ad limit constraints.
- Steps: 6 rounds; tools: describe_media x2, check_plan x2, submit_plan x2; rule check: passed; departs from ranking: yes; constraints: other; fallback: no

### case_102: PASS

- **Evidence** (pass): The recommendation correctly cited scope_361, delivery_863, and the appropriate report IDs.
- **Reasoning** (pass): The calculations and stated outcomes for ad_13 accurately reflect the provided delivery records and constraints.
- **Decision** (pass): The allocation fully commits the $130 budget to the best performing ad that meets the minimum outcome threshold and secondary metric limit.
- Steps: 3 rounds; tools: describe_media x1, check_plan x1, submit_plan x1; rule check: passed; departs from ranking: no; constraints: min_outcomes, other, audit_floor, other; fallback: no

### case_103: PASS

- **Evidence** (pass): The evaluation correctly utilizes scope_1115 records and ad limits available at the cutoff date.
- **Reasoning** (pass): The stated numbers, cost-per-outcome, and secondary rates match the supplied delivery reports.
- **Decision** (pass): The plan appropriately selects ad_55 due to ad limits and respects the budget cap and secondary metric limits.
- Steps: 4 rounds; tools: describe_media x2, check_plan x1, submit_plan x2; rule check: passed; departs from ranking: yes; constraints: other; fallback: no

### case_106: PASS

- **Evidence** (pass): The recommendation correctly references the specified extracts, records, and campaign scopes available at the cutoff date.
- **Reasoning** (pass): The stated numbers, cost-per-outcome calculations, and secondary limit checks follow accurately from the provided data.
- **Decision** (pass): The allocation respects the budget limit, targets the most efficient eligible ad variant, and properly addresses all client questions.
- Steps: 3 rounds; tools: describe_media x1, check_plan x1, submit_plan x1; rule check: passed; departs from ranking: no; constraints: other, other, other, other, other; fallback: no

### case_107: PASS WITH NOTES

- **Evidence** (pass): The plan correctly scopes the analysis to California and cites the confirmed outcome and secondary reports.
- **Reasoning** (pass): The stated numbers correctly follow from the provided recommendation and delivery records.
- **Decision** (pass): The allocation respects the budget limit, objective, secondary metric constraint, and eligibility criteria.
- Code note: A completed test is available and the question asks about it, but get_ab_test was not called.
- Steps: 4 rounds; tools: describe_media x2, check_plan x1, submit_plan x1; rule check: passed; departs from ranking: no; constraints: other, audit_floor; fallback: no

### case_109: PASS

- **Evidence** (pass): The review correctly used scope_366 records, outcome reports, and ad limits available at the cutoff.
- **Reasoning** (pass): The calculations and stated numbers accurately reflect the performance data and account notes.
- **Decision** (pass): The allocation respects budget caps, eligibility rules, and successfully addresses the creative test instruction.
- Steps: 4 rounds; tools: describe_media x2, check_plan x1, submit_plan x1; rule check: passed; departs from ranking: no; constraints: other; fallback: no

### case_111: PASS

- **Evidence** (pass): The recommendation properly cited the necessary outcome and secondary reports from the available records.
- **Reasoning** (pass): The numbers and claims follow correctly from the evidence, correctly identifying that ad_139 failed the secondary limit while ad_140 met it.
- **Decision** (pass): The allocation fully respects the client objective, budget limit, and secondary metric cap.
- Steps: 2 rounds; tools: describe_media x1, submit_plan x1; rule check: passed; departs from ranking: no; constraints: other; fallback: no

### case_112: PASS

- **Evidence** (pass): The recommendation properly cited the necessary scope, delivery records, and outcome reports available at the cutoff.
- **Reasoning** (pass): The stated numbers and cost per outcome claims correctly follow from the provided records and ranking.
- **Decision** (pass): The plan aligns with the objective, respects scope eligibility, stays within budget caps, and maintains the secondary metric limit.
- Steps: 3 rounds; tools: describe_media x1, check_plan x1, submit_plan x1; rule check: passed; departs from ranking: no; constraints: other, other; fallback: no

### case_113: PASS

- **Evidence** (pass): The plan correctly uses the mature evidence to fund rollout placements in US Eastern and US Pacific up to their applicable caps, and cites the proper reports.
- **Reasoning** (pass): The numbers, budget calculations, and test cost parameters follow the provided evidence and constraints correctly.
- **Decision** (pass): The plan respects the objectives, caps, secondary metric limit, and test requirements for the text-only A/B test.
- Steps: 5 rounds; tools: describe_media x2, calculate x2, check_plan x1, submit_plan x1; rule check: passed; departs from ranking: no; constraints: other, other, other; fallback: no

### case_114: PASS

- **Evidence** (pass): The recommendation correctly used scope_372 and cited the delivery and outcome report records available at the cutoff.
- **Reasoning** (pass): The stated numbers for cost per outcome and substitution rate follow directly from the delivery records, and ad_81 exceeds the minimum 10 confirmed outcomes requirement.
- **Decision** (pass): The allocation respects the scope budget cap of $160, targets the correct objective and success event, and adheres to the secondary metric limit.
- Steps: 2 rounds; tools: describe_media x1, submit_plan x1; rule check: passed; departs from ranking: no; constraints: other, min_outcomes; fallback: no

### case_115: PASS

- **Evidence** (pass): The plan correctly references delivery_1391, ad-limit_155, and the associated reports available at the cutoff.
- **Reasoning** (pass): The stated numbers and cost-per-outcome calculations follow directly from the records, allocating to the most cost-efficient option.
- **Decision** (pass): The allocation respects the budget limit of 125.0 USD, follows the objective to maximize outcomes, and stays within the secondary metric limit.
- Steps: 2 rounds; tools: describe_media x1, submit_plan x1; rule check: passed; departs from ranking: no; constraints: other; fallback: no

### case_116: PASS

- **Evidence** (pass): The recommendation accurately utilized the scope and delivery records for ad_72 in scope_373, citing the correct outcome and secondary reports available at the cutoff.
- **Reasoning** (pass): The stated cost per outcome of USD 6.52 and the invalid campaign-code rate of 10.0% directly follow from the referenced evidence and properly meet the secondary metric limit.
- **Decision** (pass): The allocation correctly follows the objective to minimize cost per outcome while respecting the secondary metric limit, budget cap, and scope eligibility.
- Steps: 2 rounds; tools: describe_media x1, submit_plan x1; rule check: passed; departs from ranking: no; constraints: none listed; fallback: no

### case_117: PASS

- **Evidence** (pass): The recommendation correctly used the scope and delivery records available at the cutoff and cited them.
- **Reasoning** (pass): The stated numbers and efficiency rankings directly follow from the provided delivery data and recommendation rules.
- **Decision** (pass): The plan strictly adheres to the client objective, budget, eligibility rules, and secondary metric limit.
- Steps: 3 rounds; tools: describe_media x1, check_plan x1, submit_plan x1; rule check: passed; departs from ranking: no; constraints: other, other, other; fallback: no

### case_118: PASS

- **Evidence** (pass): The recommendation accurately uses the provided outcome reports, secondary reports, and ad limits available at the cutoff.
- **Reasoning** (pass): The stated numbers and allocations properly follow from the records and respect the ad limit and unproven option requirements.
- **Decision** (pass): The plan correctly adheres to the client's objective, budget caps, and leaves the remaining budget unallocated due to ad limits.
- Steps: 2 rounds; tools: describe_media x1, submit_plan x1; rule check: passed; departs from ranking: no; constraints: other, other; fallback: no

### case_119: PASS

- **Evidence** (pass): The evaluation correctly cites the delivery records and account notes for scope_377.
- **Reasoning** (pass): The stated numbers correctly reflect zero outcomes for ad_54 and confirm valid performance for ad_55.
- **Decision** (pass): The plan respects the budget limit, targets eligible scopes, and follows the conditional test recommendation.
- Steps: 3 rounds; tools: describe_media x2, check_plan x1, submit_plan x1; rule check: passed; departs from ranking: no; constraints: other, audit_floor; fallback: no

### case_121: PASS

- **Evidence** (pass): The recommendation correctly cited scopes, ad limits, and delivery records available at the cutoff date.
- **Reasoning** (pass): The stated numbers correctly follow the records and the test cost calculation accurately includes media and setup fees.
- **Decision** (pass): The rollout and test allocations respect the client objective, budget caps, and secondary metric return rate limits.
- Steps: 7 rounds; tools: describe_media x2, calculate x3, check_plan x1, submit_plan x2; rule check: passed; departs from ranking: no; constraints: other, other, other, other, other; fallback: no

### case_122: PASS

- **Evidence** (pass): The recommendation correctly cited all the available records, scope IDs, and caps present at the cutoff date.
- **Reasoning** (pass): The stated numbers, calculations, and the conclusion regarding insufficient budget for the test follow logically from the records.
- **Decision** (pass): The rollout allocations fully respect the caps, objective, secondary metric limits, and leftover budget handling.
- Steps: 8 rounds; tools: describe_media x6, calculate x3, check_plan x1, submit_plan x2; rule check: passed; departs from ranking: no; constraints: other, other, other, other; fallback: no

### case_123: PASS

- **Evidence** (pass): The plan correctly cites outcome and secondary reports for ad_176 and ad_102.
- **Reasoning** (pass): The stated metrics, costs, and outcome counts correctly follow the provided records.
- **Decision** (pass): The allocation fully respects the budget, client objective, and secondary limit constraints.
- Steps: 4 rounds; tools: describe_media x2, check_plan x1, submit_plan x1; rule check: passed; departs from ranking: no; constraints: audit_floor; fallback: no

### case_124: PASS

- **Evidence** (pass): The plan correctly references the correct scope, ad limits, and outcome reports available at the cutoff date.
- **Reasoning** (pass): The stated numbers and calculations follow directly from the records, and the creative recommendation correctly follows the account note for ad_113.
- **Decision** (pass): The plan respects the client objectives, budget caps, and secondary metric limits while properly leaving unallocated funds.
- Steps: 2 rounds; tools: describe_media x2, submit_plan x1; rule check: passed; departs from ranking: no; constraints: other; fallback: no

### case_126: PASS

- **Evidence** (pass): The plan correctly references delivery records, outcome counts, and the A/B test between ad_198 and ad_199.
- **Reasoning** (pass): The performance metrics and cost comparisons are accurately drawn from the provided report and support the selection of ad_199.
- **Decision** (pass): Allocating the budget to ad_199 fulfills the objective of minimizing cost per outcome while respecting eligibility and secondary metric caps.
- Steps: 3 rounds; tools: describe_media x2, get_video_segments x2, get_ab_test x1, check_plan x1, submit_plan x1; rule check: passed; departs from ranking: no; constraints: other, audit_floor; fallback: no

### case_127: PASS

- **Evidence** (pass): The recommendation correctly cited the Dallas-Fort Worth scope, ad limits, and outcome reports available at the cutoff.
- **Reasoning** (pass): The numbers and performance comparisons between ad_196 and ad_197 follow directly from the provided delivery records and A/B test data.
- **Decision** (pass): Allocating the full budget to ad_197 meets the objective of minimizing cost per outcome while adhering to all caps and secondary metric limits.
- Steps: 3 rounds; tools: describe_media x2, get_ab_test x1, get_video_segments x2, check_plan x1, submit_plan x1; rule check: passed; departs from ranking: no; constraints: shared_cap, other; fallback: no

### case_128: PASS

- **Evidence** (pass): The evaluation correctly utilizes the scope, cutoff date, and records from the A/B test and secondary reports.
- **Reasoning** (pass): The claims accurately reflect that ad_145's secondary metrics are pending past the decision deadline, making ad_09 the valid choice.
- **Decision** (pass): The decision adheres to the client's objective and constraints by funding the eligible ad with confirmed metrics.
- Steps: 5 rounds; tools: describe_media x2, get_ab_test x1, check_plan x2, submit_plan x1; rule check: passed; departs from ranking: no; constraints: approved_creative, other; fallback: no

### case_129: PASS

- **Evidence** (pass): The plan correctly references the required outcome reports, secondary reports, and ad limits from the available scope records.
- **Reasoning** (pass): The stated numbers and allocations properly follow the recommendations and respect the ad limit for ad_25 and the unproven status of ad_24.
- **Decision** (pass): The plan adheres to the client objective, leaves unallocated budget correctly due to ad caps, and meets all specified constraints.
- Steps: 3 rounds; tools: describe_media x1, check_plan x1, submit_plan x1; rule check: passed; departs from ranking: no; constraints: other, other; fallback: no

### case_131: PASS

- **Evidence** (pass): The recommendation properly cited delivery_2021 and delivery_2024 records available at cutoff.
- **Reasoning** (pass): The stated numbers and cost-per-outcome calculations correctly follow from the reference data.
- **Decision** (pass): The allocation honors client budget limits, maximizes confirmed outcomes, and respects the secondary metric ceiling.
- Steps: 6 rounds; tools: describe_media x2, calculate x2, check_plan x1, submit_plan x1; rule check: passed; departs from ranking: no; constraints: other, other, other, other, other; fallback: no

### case_132: FAIL

- **Evidence** (pass): The evidence correctly references outcome and secondary reports for ad_09 within scope_1127.
- **Reasoning** (pass): The calculations and ranking properly follow the provided records, allocating the full budget to ad_09.
- **Decision** (fail): The question asks whether holiday pickup availability should lead the ad, and ad_145 includes this text while ad_09 does not, making ad_145 the correct choice under the placement review requirements.
- Steps: 6 rounds; tools: describe_media x3, check_plan x2, submit_plan x1; rule check: passed; departs from ranking: no; constraints: other, other; fallback: no

### case_133: PASS

- **Evidence** (pass): The review correctly identified and cited delivery_2031 along with the appropriate records for ad_54.
- **Reasoning** (pass): The numbers and claims logically follow from the records, supporting the selection of ad_54.
- **Decision** (pass): The allocation respects the budget, eligibility constraints, secondary metric limits, and the client's objective.
- Steps: 2 rounds; tools: describe_media x2, submit_plan x1; rule check: passed; departs from ranking: no; constraints: other, other; fallback: no

### case_134: PASS

- **Evidence** (pass): The recommendation correctly cites scope_142, ad_148, and ab-test_134 from available records at the cutoff.
- **Reasoning** (pass): The stated numbers for outcomes, costs, and secondary rates precisely follow the A/B test results and delivery reports.
- **Decision** (pass): The allocation respects the budget, eligibility, secondary metric limit, and objective to minimize cost per outcome.
- Steps: 4 rounds; tools: describe_media x2, get_ab_test x1, submit_plan x1; rule check: passed; departs from ranking: no; constraints: other, audit_floor; fallback: no

### case_135: PASS

- **Evidence** (pass): The recommendation correctly cited outcome-report_1826, outcome-report_1825, and secondary-report_968 available in the records at the cutoff.
- **Reasoning** (pass): The stated numbers for ad_61 in scope_384 match the delivery records precisely and correctly follow the cost_per_outcome ranking.
- **Decision** (pass): The allocation respects the scope eligibility, budget limit of $135.0, and secondary metric threshold.
- Steps: 1 rounds; tools: submit_plan x1; rule check: passed; departs from ranking: no; constraints: other; fallback: no

### case_138: PASS

- **Evidence** (pass): The recommendation properly uses scopes, ad variants, and limits from the available records.
- **Reasoning** (pass): Allocations, pricing, and settlement timeline calculations follow accurately from the provided data and notes.
- **Decision** (pass): The plan follows the objective, respects budget constraints and secondary limits, and correctly answers all prompt questions.
- Steps: 6 rounds; tools: describe_media x2, check_plan x2, submit_plan x2, calculate x1; rule check: passed; departs from ranking: no; constraints: other, other, other; fallback: no

### case_139: PASS

- **Evidence** (pass): The plan correctly used the available records and reports up to the cutoff date and cited them properly.
- **Reasoning** (pass): The stated numbers, outcomes, and spending limits follow accurately from the evidence and support the allocation.
- **Decision** (pass): The decision respects the budget caps, ad limits, secondary metrics, and the requirement for confirmed outcomes.
- Steps: 2 rounds; tools: check_plan x1, submit_plan x1; rule check: passed; departs from ranking: no; constraints: other, other; fallback: no

### case_140: PASS

- **Evidence** (pass): The review correctly references delivery_2035 and the scope records as provided in the evidence.
- **Reasoning** (pass): The stated numbers correctly reflect that delivery_2035 has unavailable metrics and cannot serve as a benchmark, leading to the selection of scope_1133.
- **Decision** (pass): The plan allocates the full budget to the eligible scope and best-performing ad variant while respecting all constraints and limits.
- Steps: 3 rounds; tools: describe_media x1, check_plan x1, submit_plan x1; rule check: passed; departs from ranking: no; constraints: other, other; fallback: no

### case_141: PASS

- **Evidence** (pass): The recommendation correctly cited the records from scope_387 for ad_101 and ad_102 available at the cutoff date.
- **Reasoning** (pass): The calculations correctly reflect that ad_101 met the cancellation rate limit of 8.0% while ad_102 exceeded it.
- **Decision** (pass): The allocation fully respects the objective, the secondary metric cap, and the budget constraints.
- Steps: 2 rounds; tools: describe_media x1, submit_plan x1; rule check: passed; departs from ranking: no; constraints: audit_floor; fallback: no

### case_142: PASS

- **Evidence** (pass): The recommendation correctly cited delivery_2039 as having status unavailable and used scope_1136 with its correct records.
- **Reasoning** (pass): All stated numbers, costs, outcomes, and substitution rates follow accurately from the referenced records.
- **Decision** (pass): The plan successfully aligns with the client objective, respects eligibility constraints and budget caps, and stays within the secondary metric limit.
- Steps: 3 rounds; tools: describe_media x1, check_plan x1, submit_plan x1; rule check: passed; departs from ranking: no; constraints: other, audit_floor; fallback: no

### case_143: PASS

- **Evidence** (pass): The plan correctly references the required scopes, ad limits, and outcome reports available at the cutoff.
- **Reasoning** (pass): The numbers correctly follow from the records and ranking, and the comparison is properly detailed.
- **Decision** (pass): The allocations respect the shared budget cap, secondary metric limits, and client objectives.
- Steps: 4 rounds; tools: describe_media x2, check_plan x1, submit_plan x1; rule check: passed; departs from ranking: no; constraints: shared_cap; fallback: no

### case_145: PASS

- **Evidence** (pass): The recommendation properly used the correct scope, records, and citation limits available at the cutoff.
- **Reasoning** (pass): All calculations for projected outcomes, signed contributions, incentive costs, and net values follow correctly from the provided records.
- **Decision** (pass): The plan successfully aligns with the client's objective of maximizing net value, adheres to budget constraints, and respects eligibility and secondary metric limits.
- Steps: 5 rounds; tools: describe_media x2, calculate x4, check_plan x1, submit_plan x1; rule check: passed; departs from ranking: no; constraints: single_block, full_budget_alternatives, audit_floor, approved_creative; fallback: no

### case_147: PASS

- **Evidence** (pass): The recommendation correctly cited scope_391, delivery_910, outcome-report_1850, and secondary-report_979.
- **Reasoning** (pass): The calculations and filtering correctly eliminated ad_54 due to violating the 20% no-show rate limit, selecting ad_55 which met the limit.
- **Decision** (pass): The plan fully respects the objective, budget cap of $130, and the secondary metric limit.
- Steps: 3 rounds; tools: describe_media x1, check_plan x1, submit_plan x1; rule check: passed; departs from ranking: no; constraints: audit_floor; fallback: no

### case_148: PASS

- **Evidence** (pass): The plan correctly uses the scopes, records, and cutoff dates available in the evidence and cites the proper report and limit sources.
- **Reasoning** (pass): The stated numbers, limits, and calculations accurately follow from the records and the recommendation structure.
- **Decision** (pass): The allocation respects the budget constraints, ad caps, secondary metric limit, and leaves the correct remaining amount unallocated.
- Steps: 3 rounds; tools: describe_media x1, check_plan x1, submit_plan x1; rule check: passed; departs from ranking: no; constraints: other, other; fallback: no

### case_149: PASS

- **Evidence** (pass): The recommendation correctly cited scope_393, ad_131, and the delivery records available at the cutoff.
- **Reasoning** (pass): The stated numbers and calculations follow accurately from the referenced outcome and secondary reports.
- **Decision** (pass): The plan respects the budget cap, meets the minimum outcome constraint, and follows the optimization objective correctly.
- Steps: 2 rounds; tools: describe_media x1, submit_plan x1; rule check: passed; departs from ranking: no; constraints: min_outcomes; fallback: no

### case_150: PASS

- **Evidence** (pass): The plan correctly references the delivery records, ad limits, and scope caps available at the cutoff.
- **Reasoning** (pass): The stated allocations and projected outcomes accurately follow from the referenced delivery performance data and constraints.
- **Decision** (pass): The budget allocation correctly maximizes the objective within the specified scope caps, ad limits, and secondary metric limits.
- Steps: 3 rounds; tools: describe_media x4, check_plan x1, submit_plan x1; rule check: passed; departs from ranking: no; constraints: other, other; fallback: no

### case_151: PASS

- **Evidence** (pass): The plan correctly used scope_394 and cited the appropriate outcome and secondary metric reports available at the cutoff.
- **Reasoning** (pass): The calculations and filtering correctly identified ad_124 as meeting the return rate limit while ad_123 failed it.
- **Decision** (pass): The budget was correctly allocated entirely to ad_124 within the specified cap, satisfying all client constraints and objectives.
- Steps: 4 rounds; tools: describe_media x2, check_plan x1, submit_plan x1; rule check: passed; departs from ranking: no; constraints: other, audit_floor; fallback: no

### case_152: PASS

- **Evidence** (pass): The review correctly cites delivery_2043 as the reference extract and uses the appropriate scope and record sources available at the cutoff.
- **Reasoning** (pass): The stated numbers, costs, and return rates are accurately pulled from the records and correctly follow the recommendation.
- **Decision** (pass): The allocation respects client eligibility, caps, the secondary metric limit, and the requested objective.
- Steps: 5 rounds; tools: describe_media x2, check_plan x2, submit_plan x1; rule check: passed; departs from ranking: no; constraints: other, audit_floor; fallback: no

### case_153: PASS

- **Evidence** (pass): The recommendation correctly cited the records and scope from available reports up to the cutoff.
- **Reasoning** (pass): The stated numbers, costs, and calculations accurately reflect the underlying data and correctly follow budget constraints.
- **Decision** (pass): The plan follows the objective, honors caps, addresses the secondary limit correctly, and adheres to all conditions.
- Steps: 5 rounds; tools: describe_media x2, check_plan x1, submit_plan x2, calculate x1; rule check: passed; departs from ranking: no; constraints: other, other, other, other, other, audit_floor; fallback: no

### case_155: PASS

- **Evidence** (pass): The recommendation correctly uses the scope and records available at the cutoff, citing outcome and secondary reports accurately.
- **Reasoning** (pass): The numbers and claims correctly follow the source records, explaining the discrepancy between gross orders and final retained eligible orders.
- **Decision** (pass): The plan follows the objective, answers the client's question, respects the budget cap and eligibility, and complies with the secondary metric limit.
- Steps: 2 rounds; tools: describe_media x1, submit_plan x1; rule check: passed; departs from ranking: no; constraints: other; fallback: no

### case_156: PASS

- **Evidence** (pass): The recommendation correctly cited the available delivery records, scopes, and ad limits from the provided evidence.
- **Reasoning** (pass): The stated numbers, costs per outcome, and calculations follow directly from the source data.
- **Decision** (pass): The plan respects the client's objective, budget caps, secondary metrics, and market allocation rules.
- Steps: 3 rounds; tools: describe_media x2, check_plan x1, submit_plan x1; rule check: passed; departs from ranking: no; constraints: other, other; fallback: no

### case_157: PASS WITH NOTES

- **Evidence** (pass): The plan correctly references the delivery records and outcome reports available at the cutoff for scope_1141.
- **Reasoning** (pass): The stated cost per outcome and metrics align with the delivery records for ad_97 and the chosen variant ad_174.
- **Decision** (pass): The allocation respects the budget cap, eligibility, and the placement approval requirement to use first app order wording.
- Code note: ad_174 in scope_1141: no secondary result available at as_of
- Code note: Metric for ad_174 in scope_1141: no delivery of that ad there
- Steps: 7 rounds; tools: describe_media x3, check_plan x2, submit_plan x2; rule check: passed; departs from ranking: yes; constraints: other; fallback: no

### case_158: PASS

- **Evidence** (pass): The recommendation correctly uses scope_1387 and historical delivery data available at the cutoff.
- **Reasoning** (pass): Calculations for outcomes and net value correctly follow the provided contribution values and historical costs per outcome.
- **Decision** (pass): The selected ad maximizes net value while respecting the budget cap and secondary return rate limit.
- Steps: 4 rounds; tools: describe_media x1, calculate x4, check_plan x1, submit_plan x1; rule check: passed; departs from ranking: no; constraints: other; fallback: no

### case_160: PASS

- **Evidence** (pass): The recommendation correctly used delivery_2050 and other specified records available at the cutoff.
- **Reasoning** (pass): All stated numbers, calculations, and creative details accurately follow from the provided records.
- **Decision** (pass): The allocation respects the scope eligibility, budget caps, and secondary metric limits.
- Steps: 5 rounds; tools: describe_media x2, calculate x1, check_plan x1, submit_plan x1; rule check: passed; departs from ranking: no; constraints: other, other; fallback: no

### case_161: PASS

- **Evidence** (pass): The recommendation correctly cited the available records and reports within the specified California scope.
- **Reasoning** (pass): The numbers and claims follow accurately from the A/B test results and returns reviews.
- **Decision** (pass): The allocation respects the budget, meets the secondary return rate limit constraint, and follows the objective.
- Steps: 4 rounds; tools: get_ab_test x1, describe_media x1, check_plan x1, submit_plan x1; rule check: passed; departs from ranking: no; constraints: other; fallback: no

### case_162: PASS

- **Evidence** (pass): The plan correctly scopes to Greater London (scope_1146) and utilizes ad_75 based on the provided records and limits.
- **Reasoning** (pass): The numbers and claims follow directly from the delivery and performance reports, matching the required cost per outcome and secondary metrics.
- **Decision** (pass): The allocation respects the budget cap, objective, secondary limit, and creative conditions for the selected slot.
- Steps: 6 rounds; tools: describe_media x5, submit_plan x1; rule check: passed; departs from ranking: no; constraints: other, other; fallback: no

### case_164: PASS

- **Evidence** (pass): The recommendation correctly uses scope_400 and cites the appropriate outcome and secondary report records.
- **Reasoning** (pass): The stated numbers and cost per outcome comparisons accurately reflect the underlying evidence.
- **Decision** (pass): The allocation respects the budget limit and correctly chooses the best performing ad variant for the New York City cohort.
- Steps: 2 rounds; tools: describe_media x1, submit_plan x1; rule check: passed; departs from ranking: no; constraints: other; fallback: no

### case_165: PASS

- **Evidence** (pass): The recommendation correctly used the available scopes, limits, and records cutoff.
- **Reasoning** (pass): The stated numbers correctly follow the records and the test properly addresses the question.
- **Decision** (pass): The plan follows the objective, budget limits, caps, and secondary metric constraints.
- Steps: 3 rounds; tools: describe_media x2, check_plan x1, submit_plan x1; rule check: passed; departs from ranking: no; constraints: shared_cap; fallback: no

### case_166: PASS

- **Evidence** (pass): The plan correctly cites the source records and uses the exact scope, ad variants, and delivery data provided.
- **Reasoning** (pass): All numbers, claims, and comparisons accurately follow from the provided A/B test results and outcome reports.
- **Decision** (pass): The allocation fully respects the budget, scope eligibility, caps, and secondary verification limit.
- Steps: 2 rounds; tools: get_ab_test x1, describe_media x2, submit_plan x1; rule check: passed; departs from ranking: no; constraints: none listed; fallback: no

### case_168: PASS

- **Evidence** (pass): The recommendation correctly cited all relevant outcome reports, failure rates, and ad limits available at the cutoff.
- **Reasoning** (pass): The stated calculations, allocations, and unallocated amounts follow accurately from the provided evidence and constraints.
- **Decision** (pass): The plan appropriately addresses the client's objective, respects ad caps and eligibility rules, and follows the condition regarding the follow-up creative test for ad_28.
- Steps: 4 rounds; tools: describe_media x1, check_plan x1, submit_plan x2; rule check: passed; departs from ranking: no; constraints: other; fallback: no

### case_169: PASS

- **Evidence** (pass): The evidence correctly cites the outcome and secondary report IDs for ad_47 in scope_733.
- **Reasoning** (pass): The stated numbers and rankings follow directly from the provided delivery records.
- **Decision** (pass): The allocation respects the eligible scope, budget limit, and secondary metric threshold.
- Steps: 3 rounds; tools: describe_media x1, check_plan x1, submit_plan x1; rule check: passed; departs from ranking: no; constraints: other; fallback: no

### case_170: PASS

- **Evidence** (pass): The recommendation properly used delivery_2057 and checked available scope and delivery records at the cutoff date.
- **Reasoning** (pass): The stated numbers and rankings follow from the reference data, and the peer creative insight correctly cites ad_110.
- **Decision** (pass): The allocation respects the budget cap, eligibility, and secondary metric limits while answering all client constraints.
- Steps: 3 rounds; tools: describe_media x1, check_plan x1, submit_plan x1; rule check: passed; departs from ranking: no; constraints: other, other, other, other, other; fallback: no

### case_171: PASS

- **Evidence** (pass): The plan accurately cites delivery and performance records available in the evidence.
- **Reasoning** (pass): The claims correctly follow from the records and properly account for the placement review creative criteria.
- **Decision** (pass): The selection correctly follows the client objective and respects the placement approval requirement for the weekend retailer availability video.
- Steps: 4 rounds; tools: describe_media x2, check_plan x1, submit_plan x2; rule check: passed; departs from ranking: yes; constraints: other, other; fallback: no

### case_172: PASS

- **Evidence** (pass): The recommendation properly references the correct records, scope, and cutoffs from the available evidence.
- **Reasoning** (pass): The stated numbers, calculations, and the creative test recommendation based on ad_75's zero outcome count are fully supported by the evidence.
- **Decision** (pass): The plan aligns with the client's objective, respects all budget caps and eligibility criteria, and correctly handles unallocated funds.
- Steps: 4 rounds; tools: describe_media x2, check_plan x1, submit_plan x1; rule check: passed; departs from ranking: no; constraints: other; fallback: no

### case_173: PASS

- **Evidence** (pass): The recommendation accurately uses the records for scope_736 and ad_68, citing delivery_1437 and related reports available at the cutoff.
- **Reasoning** (pass): The stated cost per outcome of 4.43 USD and secondary cancellation rate of 5.38% correctly reflect the data for ad_68 in scope_736.
- **Decision** (pass): The plan correctly allocates the 145.0 USD budget to the only eligible scope and most efficient qualified ad while respecting the secondary metric limit.
- Steps: 2 rounds; tools: describe_media x1, submit_plan x1; rule check: passed; departs from ranking: no; constraints: other, audit_floor; fallback: no

### case_175: PASS

- **Evidence** (pass): The recommendation accurately references the correct scope, ad variant, and delivery reports available in the evidence.
- **Reasoning** (pass): The calculations and cost-per-outcome rankings match the provided delivery records exactly.
- **Decision** (pass): The allocation fully respects the eligible scope, budget cap, and secondary metric constraints.
- Steps: 1 rounds; tools: submit_plan x1; rule check: passed; departs from ranking: no; constraints: other; fallback: no

### case_176: PASS

- **Evidence** (pass): The recommendation correctly uses delivery_2064 as the reference extract and cites appropriate records.
- **Reasoning** (pass): Calculations, cost per outcome, and return rates are accurately cited from the records and follow logically.
- **Decision** (pass): The allocation strictly respects the budget, scope eligibility, caps, and secondary metric limits.
- Steps: 3 rounds; tools: describe_media x3, check_plan x1, submit_plan x1; rule check: passed; departs from ranking: no; constraints: other; fallback: no

### case_177: PASS

- **Evidence** (pass): The recommendation correctly cited outcome and secondary reports for ad_50 in scope_408.
- **Reasoning** (pass): The stated numbers, outcome counts, and secondary metrics match the records and follow the recommendation ranking.
- **Decision** (pass): The plan respects the budget limit, satisfies the minimum confirmed outcomes requirement, and meets the secondary limit.
- Steps: 2 rounds; tools: describe_media x1, submit_plan x1; rule check: passed; departs from ranking: no; constraints: min_outcomes, other; fallback: no

### case_178: PASS

- **Evidence** (pass): The review correctly used scope_744 and ad_46 records available at the cutoff and cited the appropriate outcome and secondary report IDs.
- **Reasoning** (pass): The stated numbers and cost per outcome follow directly from the delivery records and match the recommendation ranking.
- **Decision** (pass): The allocation respects the budget, scope caps, eligibility rules, and secondary metric limit as requested.
- Steps: 3 rounds; tools: describe_media x1, check_plan x1, submit_plan x1; rule check: passed; departs from ranking: no; constraints: other, other, other; fallback: no

### case_179: PASS

- **Evidence** (pass): The recommendation properly cited the correct records and scope available at the cutoff date.
- **Reasoning** (pass): The stated numbers and cost per outcome correctly follow from the underlying delivery records.
- **Decision** (pass): The plan respects the budget, client objective, and secondary metric limit while selecting the optimal ad.
- Steps: 2 rounds; tools: describe_media x1, submit_plan x1; rule check: passed; departs from ranking: no; constraints: audit_floor; fallback: no

### case_180: PASS

- **Evidence** (pass): The recommendation properly used available delivery and secondary records from scope_411.
- **Reasoning** (pass): Ad ad_50 has a lower cost per outcome ($5.01) than ad_51 ($6.81) and meets the secondary limit of exactly 8.0%.
- **Decision** (pass): Allocating the full $125 to ad_50 strictly follows the net value optimization objective and adheres to the budget and secondary limit.
- Steps: 3 rounds; tools: describe_media x1, check_plan x1, submit_plan x1; rule check: passed; departs from ranking: no; constraints: other; fallback: no

### case_182: PASS

- **Evidence** (pass): The recommendation correctly cites delivery and ad-limit records available as of the cutoff date.
- **Reasoning** (pass): The numbers, test conditions, and calculations follow directly from the provided evidence.
- **Decision** (pass): The budget allocation, scope caps, and test setup fully comply with the client's objectives and constraints.
- Steps: 3 rounds; tools: describe_media x2, calculate x1, check_plan x1, submit_plan x1; rule check: passed; departs from ranking: no; constraints: other, other, other, other; fallback: no

### case_183: PASS

- **Evidence** (pass): The recommendation accurately cited the correct delivery records, scope limits, and outcome metrics available at the cutoff.
- **Reasoning** (pass): The stated costs per outcome, delivery rates, and ranking follow directly from the provided evidence.
- **Decision** (pass): The plan aligns with the objective of maximizing net value while strictly adhering to budget limits, eligibility, and the secondary metric ceiling.
- Steps: 2 rounds; tools: describe_media x1, submit_plan x1; rule check: passed; departs from ranking: no; constraints: other, other, other, other, other; fallback: no

### case_184: PASS

- **Evidence** (pass): The evaluation correctly utilizes delivery and outcome records for ad_169 from scope_196.
- **Reasoning** (pass): All numbers, claims, and calculations follow directly from the provided delivery and test records.
- **Decision** (pass): The budget allocation adheres strictly to the client's objective, budget caps, and secondary metric limits.
- Steps: 6 rounds; tools: describe_media x5, submit_plan x1; rule check: passed; departs from ranking: no; constraints: other; fallback: no

### case_188: PASS

- **Evidence** (pass): The recommendation correctly used scope_1156 and records available at the cutoff for Mumbai, citing ad_34 and its corresponding metrics.
- **Reasoning** (pass): The stated numbers correctly reflect the metrics from the records, and the allocation respects the ad limit cap of USD 118.0 for ad_34.
- **Decision** (pass): The plan appropriately follows the objective and constraints by selecting the eligible ad variant matching the signed render while leaving the remaining budget unallocated due to ad limits.
- Steps: 3 rounds; tools: describe_media x2, submit_plan x2; rule check: passed; departs from ranking: yes; constraints: other; fallback: no

### case_189: PASS

- **Evidence** (pass): The recommendation correctly cited the Northeast scope and the records for ad_139 and ad_140 available at the cutoff.
- **Reasoning** (pass): The stated numbers correctly follow the source data, including the cost per outcome and secondary metric rate.
- **Decision** (pass): The plan appropriately deferred ad_140 due to its pending audit and correctly funded ad_139 within budget constraints and the 82% floor.
- Steps: 4 rounds; tools: describe_media x2, check_plan x1, submit_plan x1; rule check: passed; departs from ranking: no; constraints: other, audit_floor; fallback: no

### case_190: PASS

- **Evidence** (pass): The recommendation correctly cited scope_1159 and the corresponding delivery and outcome records available at the cutoff.
- **Reasoning** (pass): The stated numbers correctly follow from the records and accurately apply the peer inspiration without inventing unsupported targets.
- **Decision** (pass): The allocation complies with all budget limits, client objectives, and secondary metric constraints.
- Steps: 5 rounds; tools: describe_media x2, calculate x1, check_plan x1, submit_plan x1; rule check: passed; departs from ranking: no; constraints: other; fallback: no

### case_191: PASS

- **Evidence** (pass): The recommendation correctly cited scope_757 and ad_118 along with the proper reports available at the cutoff.
- **Reasoning** (pass): The stated figures and calculations align with the underlying delivery records and respect the specified ad limits.
- **Decision** (pass): The plan follows the objective, respects all budget caps and secondary metric limits, and handles unallocated budget correctly.
- Steps: 2 rounds; tools: describe_media x1, submit_plan x1; rule check: passed; departs from ranking: no; constraints: other, other, audit_floor; fallback: no

### case_192: PASS

- **Evidence** (pass): The plan correctly scopes the analysis to California open-ear placement scope_1161 and cites the appropriate delivery, outcome, and test reports.
- **Reasoning** (pass): Stated metrics, costs, and outcomes correctly match the records for ad_201 and ad_200, and the proposed A/B test appropriately specifies cost, timing, and constraints.
- **Decision** (pass): The decision allocates the full $150 budget to the winning ad variant ad_201 while fully respecting the secondary limit and client objectives.
- Steps: 3 rounds; tools: describe_media x2, get_video_segments x2, get_ab_test x1, check_plan x1, submit_plan x1; rule check: passed; departs from ranking: no; constraints: other, other; fallback: no

### case_193: PASS

- **Evidence** (pass): The review correctly cites delivery_2078 and the appropriate records available at the cutoff.
- **Reasoning** (pass): The stated numbers and rankings follow directly from the records, and the peer creative inspiration accurately references ad_105.
- **Decision** (pass): The plan adheres to the client objective, budget caps, and secondary metric limit while properly allocating funds.
- Steps: 4 rounds; tools: describe_media x2, check_plan x1, submit_plan x1; rule check: passed; departs from ranking: no; constraints: other, other; fallback: no

### case_195: PASS

- **Evidence** (pass): The plan correctly used the available scopes, limits, and records, citing the correct ad limits and outcome reports.
- **Reasoning** (pass): The stated allocations, costs, and secondary metrics follow accurately from the provided evidence and respect the ad spending caps.
- **Decision** (pass): The plan complies with the budget, objective, secondary limit, and correctly leaves unallocated funds due to ad limits while addressing the creative question.
- Steps: 4 rounds; tools: describe_media x2, check_plan x1, submit_plan x1; rule check: passed; departs from ranking: no; constraints: other, other; fallback: no

### case_196: PASS

- **Evidence** (pass): The evaluation correctly utilizes the scope, records, and cutoff dates available in the evidence.
- **Reasoning** (pass): The stated numbers and claims accurately follow from the A/B test report and performance metrics.
- **Decision** (pass): The proposed allocation adheres to the budget, client objective, and secondary metric limits.
- Steps: 4 rounds; tools: get_ab_test x1, describe_media x1, check_plan x1, submit_plan x1; rule check: passed; departs from ranking: no; constraints: other; fallback: no

### case_197: PASS

- **Evidence** (pass): The recommendation correctly used scope_417 for Greater London and cited the appropriate records for ad_75 and ad_76.
- **Reasoning** (pass): Calculations correctly followed the formula, dividing the block price by historical spend and multiplying by historical outcomes, yielding 32 outcomes for ad_76.
- **Decision** (pass): The plan maximized confirmed outcomes by picking the highest-yielding eligible block while respecting the secondary metric limit and budget constraint.
- Steps: 6 rounds; tools: calculate x2, describe_media x2, check_plan x1, submit_plan x1; rule check: passed; departs from ranking: no; constraints: other, audit_floor; fallback: no

### case_198: PASS

- **Evidence** (pass): The recommendation accurately references delivery_2082 and the relevant delivery and report records for scope_1167.
- **Reasoning** (pass): The calculations and claims regarding ad_81's cost per outcome and secondary substitution rate accurately follow the evidence records.
- **Decision** (pass): The budget allocation respects the client objective, scope eligibility, caps, and secondary metric limit.
- Steps: 2 rounds; tools: describe_media x1, submit_plan x1; rule check: passed; departs from ranking: no; constraints: other; fallback: no

### case_199: PASS

- **Evidence** (pass): The plan correctly uses scope_419 records available at the cutoff and cites delivery_953 and secondary-report_1022.
- **Reasoning** (pass): The stated numbers and ranking follow the recommendation and evidence accurately.
- **Decision** (pass): The allocation fully respects the objective, budget cap of 125 USD, and secondary metric limit.
- Steps: 7 rounds; tools: describe_media x1, check_plan x1, submit_plan x2, calculate x3; rule check: passed; departs from ranking: no; constraints: shared_cap, audit_floor; fallback: no

### case_200: PASS

- **Evidence** (pass): The recommendation correctly cites the secondary report and outcome data available at the cutoff.
- **Reasoning** (pass): The stated numbers and findings logically follow from the records and accurately describe the pending status of the test arm.
- **Decision** (pass): The plan correctly follows the client objective and budget constraints while properly withholding the creative edit due to the pending secondary metric.
- Steps: 5 rounds; tools: get_ab_test x1, describe_media x1, check_plan x2, submit_plan x1; rule check: passed; departs from ranking: no; constraints: other; fallback: no

### case_201: PASS

- **Evidence** (pass): The analysis correctly cites delivery, outcome, and secondary metric records from the provided scopes.
- **Reasoning** (pass): The calculations and allocations follow the provided recommendation ranking and constraints.
- **Decision** (pass): The plan respects the budget, approved markets, secondary metric limits, and client objectives.
- Steps: 3 rounds; tools: describe_media x2, check_plan x1, submit_plan x1; rule check: passed; departs from ranking: no; constraints: other, other; fallback: no

### case_202: PASS

- **Evidence** (pass): The recommendation correctly uses the scope and records available at the cutoff and cites them accurately.
- **Reasoning** (pass): The stated numbers and claims follow directly from the provided records and answer the client's questions about funnel discrepancies.
- **Decision** (pass): The plan fully respects the client's objective, budget caps, eligibility criteria, and secondary metric limits.
- Steps: 3 rounds; tools: describe_media x1, check_plan x1, submit_plan x1; rule check: passed; departs from ranking: no; constraints: other; fallback: no

### case_205: PASS

- **Evidence** (pass): The recommendation properly used all delivery records, scope limits, and available metrics up to the cutoff date.
- **Reasoning** (pass): The stated numbers, budget allocations, and performance metrics follow correctly from the provided records.
- **Decision** (pass): The plan matches the objective, respects budget caps and secondary metric limits, and correctly handles the unapproved test.
- Steps: 3 rounds; tools: describe_media x3, check_plan x1, submit_plan x1; rule check: passed; departs from ranking: no; constraints: other, other; fallback: no

### case_207: PASS

- **Evidence** (pass): The recommendation correctly used the available scopes, records, and cutoff dates, and cited them accurately.
- **Reasoning** (pass): The stated metrics, cost per outcome, secondary limits, and the proposed A/B test setup follow correctly from the records and guidelines.
- **Decision** (pass): The allocation properly respects the shared cap constraint and client objectives while fulfilling the test design parameters.
- Steps: 5 rounds; tools: describe_media x3, submit_plan x4; rule check: passed; departs from ranking: yes; constraints: shared_cap, other, other, other; fallback: no

### case_208: PASS

- **Evidence** (pass): The recommendation correctly cited scope_766 and the appropriate outcome and secondary report IDs available at the cutoff.
- **Reasoning** (pass): The stated numbers correctly reflect the lowest cost per outcome for ad_28 in scope_766 while satisfying the secondary limit.
- **Decision** (pass): The plan fully complies with the client objective, budget caps, eligibility criteria, and secondary metric limits.
- Steps: 2 rounds; tools: describe_media x1, submit_plan x1; rule check: passed; departs from ranking: no; constraints: other; fallback: no

### case_209: PASS

- **Evidence** (pass): The plan correctly references scope_425, ad_55, and cites the appropriate reports available in the evidence.
- **Reasoning** (pass): The numbers and claims accurately follow from the records, picking the most efficient eligible ad that satisfies the 80% secondary metric floor.
- **Decision** (pass): The plan adheres to the objective, budget constraints, eligibility, and secondary metric limits specified in the prompt.
- Steps: 3 rounds; tools: describe_media x1, check_plan x1, submit_plan x1; rule check: passed; departs from ranking: no; constraints: audit_floor; fallback: no

### case_210: PASS

- **Evidence** (pass): The evaluation correctly references the recommendation and source records available at the cutoff date.
- **Reasoning** (pass): The numbers and claims accurately follow the provided delivery reports and the stated condition for ad_135.
- **Decision** (pass): The budget allocation aligns with the client's objective, remaining within caps and adhering to the test criteria.
- Steps: 4 rounds; tools: describe_media x2, check_plan x1, submit_plan x1; rule check: passed; departs from ranking: no; constraints: other; fallback: no

### case_211: PASS

- **Evidence** (pass): The recommendation correctly cited the records and scope from the evidence available at the cutoff.
- **Reasoning** (pass): The stated numbers, costs per outcome, and calculations correctly follow the records and recommendations.
- **Decision** (pass): The allocation respects the budget limit, objectives, eligibility, and secondary metric constraints.
- Steps: 7 rounds; tools: describe_media x1, check_plan x1, submit_plan x2, calculate x3; rule check: passed; departs from ranking: no; constraints: other, other; fallback: no

### case_212: PASS

- **Evidence** (pass): The plan accurately uses the scope and records available at the cutoff, citing the correct outcome reports and secondary reports.
- **Reasoning** (pass): The stated numbers and allocations correctly follow the provided recommendation and ranking based on cost per outcome and return rates.
- **Decision** (pass): The allocation respects the client's budget, caps, approved markets, and secondary metric limit while optimizing for net value.
- Steps: 7 rounds; tools: describe_media x2, check_plan x1, submit_plan x2, calculate x6; rule check: passed; departs from ranking: no; constraints: other, audit_floor; fallback: no

### case_213: PASS

- **Evidence** (pass): The plan correctly uses the records available at the cutoff and cites the required outcome and secondary reports.
- **Reasoning** (pass): The stated numbers accurately reflect the records and correctly identify ad_58 as the most efficient qualified delivery.
- **Decision** (pass): The plan follows the objective, respects eligibility and budget caps, and properly stays within the secondary metric limit.
- Steps: 3 rounds; tools: describe_media x1, check_plan x1, submit_plan x1; rule check: passed; departs from ranking: no; constraints: other, other; fallback: no

### case_214: PASS

- **Evidence** (pass): The recommendation correctly used all scope and delivery records available at the cutoff and cited delivery_1508.
- **Reasoning** (pass): The numbers and claims follow directly from the records, identifying the most efficient qualified ad within the eligible scope.
- **Decision** (pass): The plan strictly adheres to eligibility constraints, the total budget cap of 120 USD, and satisfies the secondary metric limit.
- Steps: 3 rounds; tools: describe_media x1, check_plan x1, submit_plan x1; rule check: passed; departs from ranking: no; constraints: other; fallback: no

### case_215: PASS

- **Evidence** (pass): The recommendation properly cited the eligible scope and delivery records available at the cutoff.
- **Reasoning** (pass): The stated numbers correctly reflect delivery records and accurately follow the cost-per-outcome ranking.
- **Decision** (pass): The plan completely respects budget constraints, eligibility criteria, and secondary metric limits.
- Steps: 3 rounds; tools: describe_media x1, check_plan x1, submit_plan x1; rule check: passed; departs from ranking: no; constraints: other, other, other; fallback: no

### case_216: PASS WITH NOTES

- **Evidence** (pass): The recommendation properly uses scopes, cutoff dates, and cites records like outcome-report_5222 and video-segment_522.
- **Reasoning** (pass): The stated numbers correctly follow from the delivery records and propose a logical A/B test covering the parameters.
- **Decision** (pass): The plan respects the client's objective, budget limits, secondary return rate threshold, and product support requirements.
- Code note: A completed test is available and the question asks about it, but get_ab_test was not called.
- Steps: 5 rounds; tools: describe_media x2, get_video_segments x2, check_plan x2, submit_plan x2; rule check: passed; departs from ranking: no; constraints: other, approved_creative; fallback: no

### case_217: PASS

- **Evidence** (pass): The review correctly identified the reference extract delivery_2089 and used scope_1172 with its matching delivery reports.
- **Reasoning** (pass): The stated numbers for cost per outcome and secondary failure rate are consistent with the referenced records.
- **Decision** (pass): The allocation follows the budget, eligibility rules, and secondary metric limit correctly.
- Steps: 2 rounds; tools: describe_media x2, submit_plan x1; rule check: passed; departs from ranking: no; constraints: other, audit_floor; fallback: no

### case_218: PASS

- **Evidence** (pass): The recommendation properly used scope_429 and the correct delivery records for ad_81 and ad_82 available at the cutoff.
- **Reasoning** (pass): The stated numbers correctly follow the delivery records, identifying ad_81 as having the lower cost per outcome ($5.08) while meeting the substitution rate cap of 10.0%.
- **Decision** (pass): The plan respects the objective, eligibility, budget caps, secondary metric limit, and correctly allocates the entire $160 budget to ad_81.
- Steps: 2 rounds; tools: describe_media x1, submit_plan x1; rule check: passed; departs from ranking: no; constraints: other; fallback: no

### case_219: PASS

- **Evidence** (pass): The recommendation correctly used the scope, records, and cutoff dates provided in the evidence.
- **Reasoning** (pass): The numbers and claims correctly follow from the delivery records and ranking logic.
- **Decision** (pass): The allocation strictly adheres to the budget, client objective, and scope eligibility.
- Steps: 4 rounds; tools: describe_media x2, check_plan x1, submit_plan x1; rule check: passed; departs from ranking: no; constraints: other, other; fallback: no

### case_221: PASS

- **Evidence** (pass): The recommendation properly utilizes the available delivery and limit reports to ground its scope and allocations.
- **Reasoning** (pass): The stated calculations logically follow the records and properly address the shared cap constraint.
- **Decision** (pass): The plan strictly adheres to the client's objective, budget caps, and properly handles the unallocated budget and test proposal.
- Steps: 5 rounds; tools: describe_media x3, check_plan x2, submit_plan x2; rule check: passed; departs from ranking: yes; constraints: shared_cap, other; fallback: no

### case_222: PASS

- **Evidence** (pass): The recommendation correctly cited delivery records, A/B test reports, and secondary reports available at the cutoff.
- **Reasoning** (pass): The numbers and claims correctly match the provided test results and explain why the pending secondary metric prevents adoption.
- **Decision** (pass): The budget allocation follows the rules and correctly answers the question regarding the creative edit deadline.
- Steps: 4 rounds; tools: get_ab_test x1, check_plan x2, submit_plan x1; rule check: passed; departs from ranking: no; constraints: other; fallback: no

### case_224: PASS

- **Evidence** (pass): The recommendation correctly uses the scope records, deliveries, and ad limits available at the cutoff.
- **Reasoning** (pass): All numbers and claims accurately follow from the records, properly identifying valid ads and unallocated budget.
- **Decision** (pass): The plan adheres to the client objective, budget caps, secondary metric limits, and handles the unapproved creative test correctly.
- Steps: 4 rounds; tools: describe_media x2, check_plan x1, submit_plan x1; rule check: passed; departs from ranking: no; constraints: other, other, other, audit_floor; fallback: no

### case_225: PASS

- **Evidence** (pass): The plan correctly used the scope and records available at the cutoff and cited them accurately.
- **Reasoning** (pass): The numbers and claims follow directly from the records and respect the ad spending limit.
- **Decision** (pass): The allocation follows the client objective, respects eligibility constraints, and correctly leaves unallocated budget where no capacity remains.
- Steps: 5 rounds; tools: describe_media x3, check_plan x1, submit_plan x1; rule check: passed; departs from ranking: no; constraints: min_outcomes, other; fallback: no

### case_226: PASS

- **Evidence** (pass): The review correctly used delivery_973 and scope_433 records available at the cutoff date.
- **Reasoning** (pass): The numbers and claims follow directly from the delivery records and meet the secondary metric criteria.
- **Decision** (pass): The allocation respects the budget cap, eligibility, and the 18% secondary limit for the dealer no-show rate.
- Steps: 2 rounds; tools: describe_media x1, submit_plan x1; rule check: passed; departs from ranking: no; constraints: other, audit_floor; fallback: no

### case_227: PASS

- **Evidence** (pass): The recommendation correctly cited the available records and reports regarding Ad 124 and Ad 123.
- **Reasoning** (pass): The stated numbers and allocations properly follow from the records and ad limits.
- **Decision** (pass): The plan respects the client objectives, budget constraints, caps, and secondary metric limits while leaving unallocated money correctly.
- Steps: 3 rounds; tools: describe_media x1, check_plan x1, submit_plan x1; rule check: passed; departs from ranking: no; constraints: other, other; fallback: no

### case_228: PASS

- **Evidence** (pass): The review accurately utilized the scope, records, and cutoff dates available in the system logs.
- **Reasoning** (pass): The calculations, cost comparisons, and proposed test structure follow directly from the experimental data and records.
- **Decision** (pass): The budget allocation strictly adheres to the client objective, budget limits, caps, and secondary metric thresholds.
- Steps: 3 rounds; tools: describe_media x2, get_video_segments x2, get_ab_test x1, check_plan x1, submit_plan x1; rule check: passed; departs from ranking: no; constraints: shared_cap, other; fallback: no

### case_229: PASS

- **Evidence** (pass): The review correctly cites delivery_2096 and relevant historical performance data available at the cutoff.
- **Reasoning** (pass): The calculations and claims accurately follow from the records and properly address the prompt's creative and spending questions.
- **Decision** (pass): The allocation respects the scope limits, budget caps, and secondary metric constraints while fulfilling the objective.
- Steps: 4 rounds; tools: describe_media x2, check_plan x1, submit_plan x1; rule check: passed; departs from ranking: no; constraints: other; fallback: no

### case_231: PASS

- **Evidence** (pass): The recommendation correctly used scope_438 and cited the appropriate outcome and secondary report records available at the cutoff.
- **Reasoning** (pass): The numbers and claims directly follow from the provided records, correctly identifying ad_25 within the budget.
- **Decision** (pass): The plan respects the client objective, budget, eligibility constraints, and keeps the secondary metric below the 8% limit.
- Steps: 3 rounds; tools: describe_media x1, check_plan x1, submit_plan x1; rule check: passed; departs from ranking: no; constraints: other, audit_floor; fallback: no

### case_232: PASS

- **Evidence** (pass): The plan correctly references scope_440 and the appropriate delivery and limit records available at the cutoff.
- **Reasoning** (pass): All stated numbers, costs, and the rationale regarding ad_102 pending report follow directly from the evidence records.
- **Decision** (pass): The allocation honors the budget, caps, secondary metric limit, and the account condition regarding ad_102 appropriately.
- Steps: 3 rounds; tools: describe_media x1, check_plan x1, submit_plan x1; rule check: passed; departs from ranking: no; constraints: other; fallback: no

### case_233: PASS

- **Evidence** (pass): The recommendation correctly cited delivery data and ad limits from the records available at the cutoff.
- **Reasoning** (pass): The stated numbers and calculations correctly follow the rollout allocations, remaining balance, and test requirements.
- **Decision** (pass): The plan fulfills the client's objective, respects caps, budget limits, and correctly sets up the requested test slot.
- Steps: 7 rounds; tools: describe_media x2, calculate x5, check_plan x1, submit_plan x2; rule check: passed; departs from ranking: no; constraints: other, other, min_outcomes; fallback: no

### case_234: PASS

- **Evidence** (pass): The recommendation properly cited the relevant scopes, deliveries, and reports available at the cutoff date.
- **Reasoning** (pass): The numbers and calculations correctly follow the provided records, identifying the lowest cost per outcome meeting the secondary metric.
- **Decision** (pass): The plan respects all client objectives, budget caps, eligibility rules, and secondary metric constraints.
- Steps: 3 rounds; tools: describe_media x1, check_plan x1, submit_plan x1; rule check: passed; departs from ranking: no; constraints: other; fallback: no

### case_235: PASS

- **Evidence** (pass): The recommendation correctly used the scope and records available at the cutoff date and cited them properly.
- **Reasoning** (pass): The stated numbers and claims logically follow from the records, and correctly applied the account note condition regarding ad_54.
- **Decision** (pass): The allocation fully adheres to the client's objective, eligibility constraints, budget, and secondary metric limits.
- Steps: 3 rounds; tools: describe_media x1, check_plan x1, submit_plan x1; rule check: passed; departs from ranking: no; constraints: other, other; fallback: no

### case_236: PASS

- **Evidence** (pass): The plan correctly references the required records, scope, and ad limit for Seattle mobile video clearance.
- **Reasoning** (pass): The stated numbers, video segment performance, and budget calculations accurately follow the provided data and constraint requirements.
- **Decision** (pass): The decision appropriately selects the eligible video ad variant adhering to clearance rules and secondary metric limits.
- Steps: 4 rounds; tools: describe_media x3, get_video_segments x1, check_plan x1, submit_plan x2; rule check: passed; departs from ranking: yes; constraints: other; fallback: no

### case_237: PASS

- **Evidence** (pass): The plan correctly uses scope records and cites ad-limit_674, outcome-report_4414, and secondary-report_2150.
- **Reasoning** (pass): The numbers and claims follow correctly from the evidence, choosing ad_23 which complies with the silent graphic cut requirements.
- **Decision** (pass): The decision properly allocates the budget to ad_23 within Greater London adhering to caps and secondary limits.
- Steps: 5 rounds; tools: describe_media x2, check_plan x1, submit_plan x2; rule check: passed; departs from ranking: yes; constraints: other; fallback: no

### case_238: PASS

- **Evidence** (pass): The recommendation correctly cited scope_444 and the required outcome and secondary report records available at the cutoff.
- **Reasoning** (pass): The stated numbers for ad_97 follow from the records and correctly confirm more than 9 outcomes.
- **Decision** (pass): The plan fully allocates the remaining $130 budget to the proven option meeting all constraints and client objectives.
- Steps: 2 rounds; tools: describe_media x1, submit_plan x1; rule check: passed; departs from ranking: no; constraints: min_outcomes; fallback: no

### case_240: PASS

- **Evidence** (pass): The recommendation properly cited the relevant scopes, ads, and reports available at the cutoff.
- **Reasoning** (pass): The stated numbers correctly reflect the historical performance metrics and rankings for the eligible scope.
- **Decision** (pass): The plan respects eligibility constraints, budget caps, and objectives while maximizing efficient spend.
- Steps: 3 rounds; tools: describe_media x1, check_plan x1, submit_plan x1; rule check: passed; departs from ranking: no; constraints: other, other; fallback: no

### case_241: PASS

- **Evidence** (pass): The plan correctly scopes the US engineering audience and cites the active handoff and delivery records.
- **Reasoning** (pass): The numerical claims and comparisons follow the provided report data and properly handle the handoff restriction.
- **Decision** (pass): The allocation honors the handoff restriction by selecting ad_211 instead of the cheaper ad_210 while respecting the budget and secondary limit.
- Steps: 5 rounds; tools: describe_media x2, get_ab_test x1, calculate x1, check_plan x1, submit_plan x2; rule check: passed; departs from ranking: yes; constraints: other; fallback: no

### case_242: PASS

- **Evidence** (pass): The recommendation correctly used scope_1188 and cited the appropriate outcome and secondary report records.
- **Reasoning** (pass): The stated numbers and claims follow directly from the evidence records, and the text correctly notes that no A_B test is available to answer the specific creative comparison question.
- **Decision** (pass): The plan follows the objective, respects the budget cap of 130.00 USD for scope_1188, meets the secondary metric limit, and verifies the placement approval requirement.
- Steps: 3 rounds; tools: describe_media x2, submit_plan x1; rule check: passed; departs from ranking: no; constraints: other, other; fallback: no

### case_243: PASS

- **Evidence** (pass): The plan uses the correct scope and records available at the cutoff, citing the outcome and secondary reports properly.
- **Reasoning** (pass): The stated numbers and rankings follow from the evidence records, correctly identifying ad_123 as having the better net contribution.
- **Decision** (pass): The plan aligns with the client objective, budget caps, and respects the secondary return rate limit of 8.0%.
- Steps: 2 rounds; tools: describe_media x1, submit_plan x1; rule check: passed; departs from ranking: no; constraints: audit_floor; fallback: no

### case_244: PASS

- **Evidence** (pass): The plan accurately relies on the provided records and cites outcome and secondary reports as well as the A/B test.
- **Reasoning** (pass): The stated numbers and claims logically follow from the records, correctly identifying the performance improvements from ad_150.
- **Decision** (pass): The budget allocation respects the objective, eligibility, and secondary metric limits while allocating the full budget correctly.
- Steps: 6 rounds; tools: describe_media x1, get_ab_test x1, calculate x5, check_plan x1, submit_plan x1; rule check: passed; departs from ranking: no; constraints: none listed; fallback: no

### case_245: PASS

- **Evidence** (pass): The recommendation correctly cited scope_449, ad_33, ad_34, and the appropriate financial limits and secondary reports available in the evidence.
- **Reasoning** (pass): The calculations for projected outcomes, total contribution, and net value for both ad variants follow correctly from the historical records and given formulas.
- **Decision** (pass): The decision correctly funds ad_33 to maximize net value while respecting the budget cap, eligibility, and the secondary metric limit.
- Steps: 4 rounds; tools: calculate x4, check_plan x1, submit_plan x1; rule check: passed; departs from ranking: no; constraints: single_block, full_budget_alternatives, shared_cap, audit_floor; fallback: no

### case_246: PASS

- **Evidence** (pass): The recommendation properly references scope_1190, delivery records, and outcome reports available at the cutoff.
- **Reasoning** (pass): All metrics, cost per outcome figures, and failure rates logically follow from the provided data and support the selected ad variant.
- **Decision** (pass): The plan adheres to the client's objective of minimizing cost per outcome while respecting the budget cap and secondary metric limits.
- Steps: 3 rounds; tools: describe_media x2, get_ab_test x1, get_video_segments x2, check_plan x1, submit_plan x1; rule check: passed; departs from ranking: no; constraints: other, other; fallback: no

### case_247: PASS

- **Evidence** (pass): The recommendation correctly cited the records and scope available at the cutoff.
- **Reasoning** (pass): The calculations and stated claims accurately follow from the historical data and formulas.
- **Decision** (pass): The plan satisfies all client objectives, budget caps, and secondary limit constraints.
- Steps: 2 rounds; tools: describe_media x2, submit_plan x1; rule check: passed; departs from ranking: no; constraints: other, min_outcomes; fallback: no

### case_249: PASS

- **Evidence** (pass): The evaluation correctly utilizes the scope, cutoff date, and available records, citing the correct source IDs.
- **Reasoning** (pass): The stated numbers, cost-per-outcome metrics, and comparison findings follow directly from the provided delivery and test records.
- **Decision** (pass): The budget allocation correctly follows the client's objective and constraints, funding the eligible ad within limits while respecting the secondary metric limit.
- Steps: 3 rounds; tools: describe_media x1, get_video_segments x1, get_ab_test x1, check_plan x1, submit_plan x1; rule check: passed; departs from ranking: no; constraints: other, other, audit_floor; fallback: no

### case_250: PASS

- **Evidence** (pass): The recommendation correctly uses scope_175 and ad_161 based on available records at the cutoff.
- **Reasoning** (pass): The stated numbers, claims, and comparison findings follow accurately from the A/B test and outcome reports.
- **Decision** (pass): The plan follows the client's cost_per_outcome objective, respects the budget cap, and meets the secondary metric limit.
- Steps: 3 rounds; tools: get_ab_test x1, describe_media x2, check_plan x1, submit_plan x1; rule check: passed; departs from ranking: no; constraints: other, shared_cap; fallback: no

### case_251: PASS

- **Evidence** (pass): The review correctly utilizes the outcome reports, A/B test results, and delivery logs available as of the cutoff date.
- **Reasoning** (pass): The stated numbers, costs per outcome, and secondary substitution rates accurately reflect the provided records and A/B test comparison.
- **Decision** (pass): The allocation and conclusion follow the objective, budget limits, and secondary metric constraints.
- Steps: 3 rounds; tools: get_ab_test x1, describe_media x2, check_plan x1, submit_plan x1; rule check: passed; departs from ranking: no; constraints: other, other; fallback: no

### case_253: PASS

- **Evidence** (pass): The recommendation correctly cited delivery records and outcome reports available at the cutoff.
- **Reasoning** (pass): The stated numbers and calculations correctly follow from the provided evidence and meet the minimum outcome threshold.
- **Decision** (pass): The plan fulfills the objective, respects the budget cap, and complies with all constraints and secondary metric limits.
- Steps: 2 rounds; tools: describe_media x1, submit_plan x1; rule check: passed; departs from ranking: no; constraints: min_outcomes, other; fallback: no

### case_254: PASS

- **Evidence** (pass): The recommendation accurately cited delivery_1006, ad-limit_97, and delivery_1005 from the available records at the cutoff.
- **Reasoning** (pass): The numbers and claims correctly follow from the records, allocating $80 to ad_128 while respecting its spend cap and excluding ad_127 due to pending outcomes.
- **Decision** (pass): The plan follows the client's objective and constraints, correctly leaving the remaining $80 unallocated due to ad limits and eligibility requirements.
- Steps: 2 rounds; tools: describe_media x1, submit_plan x1; rule check: passed; departs from ranking: no; constraints: other, min_outcomes, other, other; fallback: no

### case_255: PASS

- **Evidence** (pass): The recommendation properly uses the correct scope, records, and cutoff date while citing the necessary delivery reports.
- **Reasoning** (pass): The stated numbers accurately reflect the delivery reports, identifying ad_61 in scope_798 with a cost per outcome of $2.79 and a failure rate of 9.88%.
- **Decision** (pass): The plan aligns with the client's objective and eligibility constraints, allocating the budget correctly within the specified cap.
- Steps: 3 rounds; tools: describe_media x1, check_plan x1, submit_plan x1; rule check: passed; departs from ranking: no; constraints: other; fallback: no

### case_256: PASS

- **Evidence** (pass): The recommendation properly used the records and scopes available at the cutoff and cited the correct reports.
- **Reasoning** (pass): The stated numbers and cost-per-outcome claims accurately match the delivery records and rankings.
- **Decision** (pass): The allocation follows the objective, budget limits, caps, and secondary metric constraints.
- Steps: 3 rounds; tools: describe_media x2, check_plan x1, submit_plan x1; rule check: passed; departs from ranking: no; constraints: other, other, approved_creative, approved_creative; fallback: no

### case_257: PASS

- **Evidence** (pass): The recommendation correctly uses the scope, records, and cutoff date available.
- **Reasoning** (pass): The stated numbers and claims follow accurately from the delivery and outcome records.
- **Decision** (pass): The plan strictly adheres to the client's objective, budget limits, and eligibility criteria.
- Steps: 5 rounds; tools: describe_media x2, calculate x1, check_plan x1, submit_plan x1; rule check: passed; departs from ranking: no; constraints: other, audit_floor, min_outcomes; fallback: no

### case_258: PASS

- **Evidence** (pass): The recommendation correctly used available records and scope data from the provided evidence.
- **Reasoning** (pass): The stated numbers and allocations accurately follow from the delivery reports and ranking.
- **Decision** (pass): The plan strictly adheres to the client's objective, budget limits, caps, and secondary metrics.
- Steps: 3 rounds; tools: describe_media x1, check_plan x1, submit_plan x1; rule check: passed; departs from ranking: no; constraints: other, other; fallback: no

### case_260: PASS

- **Evidence** (pass): The evaluation properly cites scope 457, delivery records, and outcome reports available at the cutoff.
- **Reasoning** (pass): The numbers correctly reflect the 5.29 USD cost per outcome for ad_47 and account for the pending status of ad_46.
- **Decision** (pass): Allocating to ad_47 and recommending a follow-up test for ad_46 strictly follows the account notes and budget limits.
- Steps: 4 rounds; tools: describe_media x2, check_plan x1, submit_plan x1; rule check: passed; departs from ranking: no; constraints: other, other; fallback: no

### case_261: PASS

- **Evidence** (pass): The evaluation correctly utilizes the scope records, deliveries, and recommendation data available at the cutoff.
- **Reasoning** (pass): The stated numbers and performance metrics properly match the source delivery reports.
- **Decision** (pass): The plan strictly adheres to the client's objective, budget caps, and secondary metric limitations.
- Steps: 3 rounds; tools: describe_media x1, check_plan x1, submit_plan x1; rule check: passed; departs from ranking: no; constraints: other; fallback: no

### case_263: PASS

- **Evidence** (pass): The plan accurately cites the correct records from the evidence including outcome-report_2089 and ad-limit_99.
- **Reasoning** (pass): The calculations and stated claims accurately reflect the data, correctly identifying that ad_58's current cohort status is pending.
- **Decision** (pass): The plan correctly follows the client's objectives, adheres to the budget limits, and respects the conditional instruction regarding ad_58.
- Steps: 4 rounds; tools: describe_media x2, check_plan x1, submit_plan x1; rule check: passed; departs from ranking: no; constraints: other, other, audit_floor; fallback: no

### case_264: PASS

- **Evidence** (pass): The recommendation correctly cited scope, records, and limits available at the cutoff.
- **Reasoning** (pass): The calculations and numbers follow directly from the provided delivery and cost reports.
- **Decision** (pass): The allocation respects the client's budget, caps, eligibility, and secondary metric limits.
- Steps: 5 rounds; tools: describe_media x2, submit_plan x2, calculate x2; rule check: passed; departs from ranking: no; constraints: shared_cap; fallback: no

### case_265: PASS

- **Evidence** (pass): The plan correctly references the required delivery records, scopes, and reports available at the cutoff.
- **Reasoning** (pass): The stated costs per outcome and return rates accurately follow from the provided records.
- **Decision** (pass): The allocations respect market eligibility, caps, the total budget, secondary metric limits, and client objectives.
- Steps: 5 rounds; tools: describe_media x3, check_plan x1, submit_plan x1; rule check: passed; departs from ranking: no; constraints: other, audit_floor; fallback: no

### case_266: PASS

- **Evidence** (pass): The evaluation correctly utilizes the provided scope delivery records, performance metrics, and outcome reports available as of the cutoff date.
- **Reasoning** (pass): The stated numbers, costs per outcome, and secondary metric compliance directly match the records and follow the budget recommendation logic.
- **Decision** (pass): The allocation plan follows the client's objective to minimize cost per outcome while respecting all market limits, budget constraints, and secondary metric thresholds.
- Steps: 3 rounds; tools: describe_media x2, submit_plan x2; rule check: passed; departs from ranking: no; constraints: min_outcomes; fallback: no

### case_267: PASS

- **Evidence** (pass): The plan correctly references the outcome and secondary reports available at the cutoff for scope_1194 and ad_47.
- **Reasoning** (pass): The numeric values for cost per outcome and failed guide delivery rate match the records, and the departure from the raw ranking is correctly justified by placement approval requirements.
- **Decision** (pass): The allocation respects the budget cap, eligibility, and secondary limit while fulfilling the client's objective and placement approval constraint.
- Steps: 3 rounds; tools: describe_media x2, submit_plan x2; rule check: passed; departs from ranking: yes; constraints: other, other; fallback: no

### case_268: PASS

- **Evidence** (pass): The recommendation properly utilizes scope_1196 records, delivery reports, and ad limits available at the cutoff.
- **Reasoning** (pass): All calculations, performance metrics, and comparative arms from the A/B test align precisely with the provided data.
- **Decision** (pass): The budget allocation, objective adherence, and creative optimization plan fully follow the specified constraints and client rules.
- Steps: 3 rounds; tools: describe_media x2, get_ab_test x1, get_video_segments x2, check_plan x1, submit_plan x1; rule check: passed; departs from ranking: no; constraints: other, other, other, other, other, other, shared_cap; fallback: no

### case_270: PASS

- **Evidence** (pass): The recommendation correctly cited the available delivery records and reports from the provided scope.
- **Reasoning** (pass): The numbers and claims directly follow from the evidence showing ad_102 with an efficient cost per outcome of $8.92.
- **Decision** (pass): The plan respects eligibility, caps, the secondary metric limit, and the objective to minimize cost per outcome.
- Steps: 1 rounds; tools: submit_plan x1; rule check: passed; departs from ranking: no; constraints: other; fallback: no

### case_272: PASS

- **Evidence** (pass): The recommendation properly cited the correct scopes, records, and reports available at the cutoff.
- **Reasoning** (pass): The stated numbers correctly reflect the cost per outcome, outcomes, and secondary metrics from the records.
- **Decision** (pass): The budget was fully allocated to the correct eligible ad following the objective and respecting all constraints.
- Steps: 2 rounds; tools: describe_media x1, submit_plan x1; rule check: passed; departs from ranking: no; constraints: none listed; fallback: no

### case_273: PASS

- **Evidence** (pass): The review correctly cites the requested reference extract delivery_2128 along with scope and delivery records.
- **Reasoning** (pass): The claims and calculations accurately follow the provided data and correctly rank ad_50.
- **Decision** (pass): The allocation perfectly respects the client objective, budget, eligibility rules, and secondary limit.
- Steps: 8 rounds; tools: describe_media x2, calculate x5, check_plan x1, submit_plan x2; rule check: passed; departs from ranking: no; constraints: audit_floor; fallback: no

### case_274: PASS

- **Evidence** (pass): The review correctly cites the scope, records, and reference extracts available at the cutoff.
- **Reasoning** (pass): The stated numbers, claims, and conclusions follow directly from the provided delivery records and recommendation rankings.
- **Decision** (pass): The allocation strictly follows the client objective, budget limits, eligibility criteria, and secondary metric constraints.
- Steps: 2 rounds; tools: describe_media x1, submit_plan x1; rule check: passed; departs from ranking: no; constraints: other; fallback: no

### case_275: PASS

- **Evidence** (pass): The review accurately cites scope_257 records, delivery data for ad_76 and ad_75, and Ford Pro UK ad_78.
- **Reasoning** (pass): All calculations, performance metrics, and the creative comparison follow correctly from the provided records and data.
- **Decision** (pass): The allocation fully complies with the budget, caps, secondary limit constraints, and objectives.
- Steps: 3 rounds; tools: describe_media x4, check_plan x1, submit_plan x1; rule check: passed; departs from ranking: no; constraints: audit_floor, other; fallback: no

### case_276: PASS

- **Evidence** (pass): The recommendation properly used scope_1204 and cited the correct outcome and secondary report records.
- **Reasoning** (pass): The stated numbers for cost per outcome and failed guide delivery rate are accurate according to the provided evidence.
- **Decision** (pass): The funding correctly allocates the budget to ad_46 within the specified limit and satisfies all constraints and the objective.
- Steps: 3 rounds; tools: describe_media x2, check_plan x1, submit_plan x1; rule check: passed; departs from ranking: no; constraints: other, approved_creative; fallback: no

### case_277: PASS

- **Evidence** (pass): The review correctly cites delivery_2139 and other required scope and record sources available at the cutoff.
- **Reasoning** (pass): The stated numbers and claims accurately follow from the records and match the recommendation ranking.
- **Decision** (pass): The plan respects the client objective, eligibility, budget caps, and the secondary metric limit correctly.
- Steps: 3 rounds; tools: describe_media x1, check_plan x1, submit_plan x1; rule check: passed; departs from ranking: no; constraints: other, audit_floor; fallback: no

### case_281: PASS

- **Evidence** (pass): The review correctly utilizes the scope and records available at the cutoff, citing the correct delivery and report IDs.
- **Reasoning** (pass): The stated numbers and calculations correctly follow from the records and align with the recommendation.
- **Decision** (pass): The plan respects the client's objective, budget limits, and correctly implements the conditional creative recommendation for ad_135.
- Steps: 4 rounds; tools: describe_media x2, check_plan x1, submit_plan x1; rule check: passed; departs from ranking: no; constraints: other; fallback: no

### case_282: PASS

- **Evidence** (pass): The analysis correctly incorporates the records for Mumbai and uses the appropriate historical outcomes, spend, and terms for ad_34 and ad_33 available at the cutoff.
- **Reasoning** (pass): The projected outcomes, net contributions, and deductions for incentives and reservation costs were calculated correctly and follow from the provided data.
- **Decision** (pass): The allocation fully respects the client objective of maximizing net value, adheres to budget caps and eligibility criteria, and selects the variant yielding the stronger net contribution.
- Steps: 5 rounds; tools: describe_media x3, check_plan x1, submit_plan x1; rule check: passed; departs from ranking: no; constraints: other, other, audit_floor; fallback: no

### case_283: PASS

- **Evidence** (pass): The recommendation properly utilized scope_1210 and delivery_2143 as requested.
- **Reasoning** (pass): The stated metrics, costs, and returned percentages are accurate according to the provided report extracts.
- **Decision** (pass): The plan respects the budget, meets the secondary metric constraint, and appropriately follows the client objective.
- Steps: 3 rounds; tools: describe_media x2, submit_plan x1; rule check: passed; departs from ranking: no; constraints: other; fallback: no

### case_285: PASS

- **Evidence** (pass): The recommendation correctly cited delivery_2147 to show that outcomes and return rates were unavailable.
- **Reasoning** (pass): The numbers and rankings correctly follow the provided recommendation and underlying evidence.
- **Decision** (pass): The budget was fully allocated to the top-ranked eligible ad within the specified constraints and limits.
- Steps: 3 rounds; tools: describe_media x1, check_plan x1, submit_plan x1; rule check: passed; departs from ranking: no; constraints: other, other; fallback: no

### case_287: PASS

- **Evidence** (pass): The plan correctly cites delivery records and reports from the provided evidence available at the cutoff.
- **Reasoning** (pass): The stated numbers and rankings logically follow from the records and accurately reflect the cost per outcome.
- **Decision** (pass): The budget allocation strictly follows the recommendation and respects eligibility, budget caps, and secondary limits.
- Steps: 4 rounds; tools: describe_media x2, check_plan x1, submit_plan x1; rule check: passed; departs from ranking: no; constraints: other, other, other; fallback: no

### case_288: PASS

- **Evidence** (pass): The plan correctly references delivery_2155 and points out its ineligibility and lack of confirmed outcomes.
- **Reasoning** (pass): The stated cost per outcome and secondary failure rates correctly align with the records for scope_1220.
- **Decision** (pass): The allocation respects the budget limit, targets the only eligible scope, and selects the top-ranked ad meeting constraints.
- Steps: 2 rounds; tools: describe_media x1, submit_plan x1; rule check: passed; departs from ranking: no; constraints: other; fallback: no

### case_289: PASS

- **Evidence** (pass): The recommendation correctly cited scope_822 and ad_136 from the available records.
- **Reasoning** (pass): The stated numbers correctly follow from the reports, showing the lowest cost per outcome of 3.11 USD within the secondary limit.
- **Decision** (pass): The allocation respects the budget limit of 125.00 USD, eligibility rules, and secondary metric constraints.
- Steps: 3 rounds; tools: describe_media x1, check_plan x1, submit_plan x1; rule check: passed; departs from ranking: no; constraints: other, other; fallback: no

### case_290: PASS

- **Evidence** (pass): The plan correctly used the scope and records available at the cutoff and properly cited them.
- **Reasoning** (pass): The stated numbers and claims follow directly from the records and ad limits.
- **Decision** (pass): The plan respects the client's objective, budget caps, and retailer stock limitations.
- Steps: 2 rounds; tools: describe_media x1, submit_plan x1; rule check: passed; departs from ranking: no; constraints: other; fallback: no

### case_291: PASS

- **Evidence** (pass): The recommendation correctly used the scope, historical delivery records, and finance terms available at the cutoff.
- **Reasoning** (pass): The projected outcomes, net value, and secondary rates are accurately calculated from the source data.
- **Decision** (pass): The selected plan maximizes net value within the budget constraint and adheres to all eligibility rules and limits.
- Steps: 6 rounds; tools: calculate x4, describe_media x1, submit_plan x1; rule check: passed; departs from ranking: no; constraints: single_block, other, audit_floor; fallback: no

### case_293: PASS WITH NOTES

- **Evidence** (pass): The recommendation correctly references the booking options, spend, installs, orders, and uninstalls provided in the question and historical reports.
- **Reasoning** (pass): The math correctly evaluates the standalone options versus the bundle, calculating uninstall rates and comparing outcomes to identify the valid maximum.
- **Decision** (pass): The chosen two-market bundle maximizes expected outcomes within the $120 budget while meeting the 10% secondary uninstall limit.
- Code note: The booking options are defined in the question text: code cannot verify the choice.
- Code note: ad_13 in scope_291: primary value 10 is not a figure in the pack or a calculate result
- Code note: ad_12 in scope_292: primary value 7 is not a figure in the pack or a calculate result
- Steps: 8 rounds; tools: describe_media x2, calculate x4, submit_plan x2; rule check: passed; departs from ranking: no; constraints: other, other; fallback: no

### case_294: PASS

- **Evidence** (pass): The recommendation properly utilizes the Dallas-Fort Worth scope and records from the A/B test and delivery reports available at the cutoff.
- **Reasoning** (pass): The stated numbers for cost per outcome, outcomes, and failure rates precisely match the provided report and test data.
- **Decision** (pass): The allocation respects the budget, eligibility constraints, and secondary metric limits while fully supporting the objective.
- Steps: 3 rounds; tools: get_ab_test x1, describe_media x1, check_plan x1, submit_plan x1; rule check: passed; departs from ranking: no; constraints: other; fallback: no

### case_295: PASS

- **Evidence** (pass): The recommendation correctly used the scope and records available at the cutoff and cited the right delivery and reports.
- **Reasoning** (pass): The numbers and claims accurately follow the records, selecting the most efficient qualified delivery.
- **Decision** (pass): The plan respects eligibility, budget caps, and the secondary metric limit according to the client's objective.
- Steps: 2 rounds; tools: describe_media x1, submit_plan x1; rule check: passed; departs from ranking: no; constraints: other; fallback: no

### case_296: PASS

- **Evidence** (pass): The recommendation correctly uses the scope, records, and cutoff dates available in the evidence.
- **Reasoning** (pass): The stated numbers and preference for ad_124 follow properly from the given contribution and performance metrics.
- **Decision** (pass): The plan fully respects the objective, budget constraints, secondary metric limit, and eligibility requirements.
- Steps: 4 rounds; tools: describe_media x2, check_plan x2, submit_plan x1; rule check: passed; departs from ranking: no; constraints: other, audit_floor; fallback: no

### case_297: PASS

- **Evidence** (pass): The recommendation correctly cited delivery_1592, outcome-report_3349, and secondary-report_1661 for scope_831.
- **Reasoning** (pass): Stated numbers and cost per outcome follow directly from the cited records, matching the system recommendation.
- **Decision** (pass): The plan respects eligibility, budget caps, secondary metric limits, and client objectives correctly.
- Steps: 3 rounds; tools: describe_media x1, check_plan x1, submit_plan x1; rule check: passed; departs from ranking: no; constraints: other; fallback: no

### case_298: PASS

- **Evidence** (pass): The recommendation correctly cited the available evidence and records up to the cutoff date.
- **Reasoning** (pass): The numbers and claims logically follow from the data, respecting the minimum outcome constraints and ad spending caps.
- **Decision** (pass): The plan fully complies with the client's objective, secondary metric limits, and budget constraints.
- Steps: 3 rounds; tools: describe_media x1, check_plan x1, submit_plan x1; rule check: passed; departs from ranking: no; constraints: min_outcomes, other; fallback: no

### case_299: PASS

- **Evidence** (pass): The recommendation correctly uses the scope and records available at the cutoff and cites them.
- **Reasoning** (pass): The stated numbers and rankings follow directly from the provided delivery reports and recommendations.
- **Decision** (pass): The plan respects the client's objective, budget caps, and secondary metric limit.
- Steps: 3 rounds; tools: describe_media x1, check_plan x1, submit_plan x1; rule check: passed; departs from ranking: no; constraints: other; fallback: no

### case_300: PASS

- **Evidence** (pass): The recommendation correctly cited delivery_2159, outcome-report_4529, and secondary-report_2197 from the available records.
- **Reasoning** (pass): The stated numbers and cost-per-outcome calculations follow directly from the cited records, and the creative recommendation properly references ad_110.
- **Decision** (pass): The allocation fully respects the budget, scope eligibility, and the secondary metric limit while correctly answering the user's questions.
- Steps: 3 rounds; tools: describe_media x3, check_plan x1, submit_plan x1; rule check: passed; departs from ranking: no; constraints: other; fallback: no

### case_302: PASS

- **Evidence** (pass): The review correctly utilizes the available scope, A/B test report, and delivery records up to the cutoff date.
- **Reasoning** (pass): The stated outcome numbers, costs, and pending status of the secondary metric follow accurately from the provided data.
- **Decision** (pass): The plan correctly adheres to the decision deadline by refusing the edit due to the pending secondary metric and allocating the budget to the control ad.
- Steps: 4 rounds; tools: get_ab_test x1, describe_media x1, check_plan x1, submit_plan x1; rule check: passed; departs from ranking: no; constraints: other; fallback: no

### case_303: PASS

- **Evidence** (pass): The plan correctly scopes the Mumbai slot using ad_33 and references the accurate ad limits and delivery records.
- **Reasoning** (pass): The numbers, budget allocation, and creative recommendations logically follow from the evidence and placement restrictions.
- **Decision** (pass): The choice of ad_33 adheres to the objective, eligibility limits, budget constraints, and secondary metric threshold.
- Steps: 2 rounds; tools: describe_media x2, submit_plan x1; rule check: passed; departs from ranking: no; constraints: other, other; fallback: no

### case_304: PASS

- **Evidence** (pass): The recommendation correctly identified ad_124 and scope_1227 from the available records and cited them accurately.
- **Reasoning** (pass): The net value and return rate calculations properly follow the delivery records, and the creative recommendation directly answers the prompt.
- **Decision** (pass): Allocating the budget to ad_124 complies with the placement approval requirement to use QuietComfort Coastal Collection headphones creative while staying within budget and meeting the secondary metric limit.
- Steps: 8 rounds; tools: describe_media x2, get_video_segments x1, calculate x3, submit_plan x2; rule check: passed; departs from ranking: yes; constraints: approved_creative, audit_floor, min_outcomes, other; fallback: no

### case_305: PASS

- **Evidence** (pass): The recommendation properly used scope_1229 and records available as of the cutoff, citing the correct delivery, test, and report IDs.
- **Reasoning** (pass): The stated numbers and claims accurately reflect the records, and the proposed A/B test logically follows from the comparison and maintains the required fixed elements.
- **Decision** (pass): The allocation follows the client objective of cost per outcome within budget and secondary limits while obeying all trafficking and eligibility constraints.
- Steps: 3 rounds; tools: describe_media x2, get_ab_test x1, check_plan x1, submit_plan x1; rule check: passed; departs from ranking: no; constraints: other, other; fallback: no

### case_306: PASS

- **Evidence** (pass): The recommendation correctly cited delivery_2172 and delivery_2169 to support its findings.
- **Reasoning** (pass): The stated numbers accurately reflect the records and properly determine that delivery_2172 lacks outcome data.
- **Decision** (pass): The plan fully respects the budget cap, eligibility, and secondary metric limit.
- Steps: 3 rounds; tools: describe_media x2, check_plan x1, submit_plan x1; rule check: passed; departs from ranking: no; constraints: other; fallback: no

### case_307: PASS

- **Evidence** (pass): The recommendation correctly used scope_480 records and cited the appropriate sources for ad_42.
- **Reasoning** (pass): The calculations correctly applied the historical spend and outcomes to project the integer outcome count.
- **Decision** (pass): The plan selected the correct booking within budget and respected the secondary metric limit.
- Steps: 5 rounds; tools: describe_media x2, calculate x4, check_plan x1, submit_plan x1; rule check: passed; departs from ranking: no; constraints: other, other, other, other; fallback: no

### case_308: PASS

- **Evidence** (pass): The recommendation correctly uses the Texas scope records and quotes available at the cutoff.
- **Reasoning** (pass): The stated numbers, projected outcomes, and comparisons follow accurately from the historical delivery data.
- **Decision** (pass): The plan strictly adheres to the client objective, budget caps, indivisible block rules, and secondary metric limit.
- Steps: 4 rounds; tools: describe_media x2, check_plan x1, submit_plan x1; rule check: passed; departs from ranking: no; constraints: other, audit_floor, min_outcomes, single_block, other; fallback: no

### case_309: PASS

- **Evidence** (pass): The recommendation correctly cited delivery records, outcome reports, and secondary reports from available scope data.
- **Reasoning** (pass): Ad ad_38 correctly respects the secondary limit of <= 8% with a 6.0% invalid estimate rate while eliminating ad_37 which failed the secondary threshold.
- **Decision** (pass): The entire $155 budget was allocated properly to ad_38 within the eligible scope respecting all constraints and client objectives.
- Steps: 2 rounds; tools: describe_media x1, submit_plan x1; rule check: passed; departs from ranking: no; constraints: audit_floor; fallback: no

### case_311: PASS

- **Evidence** (pass): The plan correctly cited scope_486, the correct ad limits, and outcome/secondary reports available at the cutoff date.
- **Reasoning** (pass): The calculations and stated metrics for ad_132 match the evidence precisely, noting 10 confirmed outcomes and an 8.14% failure rate.
- **Decision** (pass): Allocating USD 60.0 respects the ad limit ceiling, honors the minimum outcomes threshold, and leaves the remaining USD 60.0 unallocated correctly.
- Steps: 3 rounds; tools: describe_media x1, check_plan x1, submit_plan x1; rule check: passed; departs from ranking: no; constraints: shared_cap, min_outcomes; fallback: no

### case_312: PASS

- **Evidence** (pass): The recommendation correctly cited scope_838, ad_67, the outcome report, and ad limit ad-limit_269.
- **Reasoning** (pass): The stated cost per outcome and secondary metric values correctly match the evidence records.
- **Decision** (pass): The budget allocation correctly respects the ad limit cap, secondary limit, and objective.
- Steps: 3 rounds; tools: describe_media x1, check_plan x1, submit_plan x1; rule check: passed; departs from ranking: no; constraints: other; fallback: no

### case_313: PASS

- **Evidence** (pass): The recommendation accurately cites the delivery reports and ad limits available as of the cutoff.
- **Reasoning** (pass): The calculations match the system recommendation, correctly allocating up to the ad limits and leaving no unallocated budget.
- **Decision** (pass): The plan respects all budget caps, eligibility criteria, and secondary metric limits while correctly noting the test is awaiting approval.
- Steps: 4 rounds; tools: describe_media x2, check_plan x1, submit_plan x1; rule check: passed; departs from ranking: no; constraints: other; fallback: no

### case_314: PASS

- **Evidence** (pass): The review accurately cites delivery_2176 as the reference extract showing unavailable metrics and references delivery_2173 for ad_139.
- **Reasoning** (pass): The numbers and claims correctly follow from the records, noting that delivery_2176 has unavailable outcome and secondary metrics and therefore does not provide a usable benchmark.
- **Decision** (pass): The allocation properly targets the eligible scope_1235 and allocates the full $130.0 budget to the top-ranked ad_139 meeting all constraints and limits.
- Steps: 3 rounds; tools: describe_media x1, check_plan x1, submit_plan x1; rule check: passed; departs from ranking: no; constraints: other, other; fallback: no

### case_315: PASS

- **Evidence** (pass): The review correctly utilized available delivery reports and scope information up to the cutoff date.
- **Reasoning** (pass): The calculations, cost-per-outcome ranking, and outcome counts correctly follow the source data.
- **Decision** (pass): The allocation honors the client objective, budget limits, constraints, and secondary return rate limits.
- Steps: 2 rounds; tools: describe_media x1, submit_plan x1; rule check: passed; departs from ranking: no; constraints: other, audit_floor; fallback: no

### case_316: PASS

- **Evidence** (pass): The recommendation correctly used the scope and delivery records available at the cutoff and cited the right sources.
- **Reasoning** (pass): The stated numbers and cost-per-outcome calculations correctly follow from the records and align with the provided recommendation rankings.
- **Decision** (pass): The plan respects eligibility, budget caps, and the secondary metric limit while fully aligning with the client objective.
- Steps: 3 rounds; tools: describe_media x1, check_plan x1, submit_plan x1; rule check: passed; departs from ranking: no; constraints: other; fallback: no

### case_317: PASS

- **Evidence** (pass): The recommendation correctly uses the scope, delivery records, and A/B test reports available at the cutoff date.
- **Reasoning** (pass): The stated numbers, costs per outcome, and failure rates accurately reflect the provided source data and test results.
- **Decision** (pass): The plan aligns with the specified objective, budget constraints, and secondary metric limit.
- Steps: 4 rounds; tools: describe_media x2, get_ab_test x1, submit_plan x1; rule check: passed; departs from ranking: no; constraints: audit_floor, min_outcomes, approved_creative; fallback: no

### case_318: PASS

- **Evidence** (pass): The recommendation correctly uses scope_156 and references delivery_568, secondary-report_659, outcome-report_1192, and ab-test_318 available at the cutoff.
- **Reasoning** (pass): The stated numbers and claims accurately reflect the A/B test results showing increased completions and lower cost per outcome.
- **Decision** (pass): The plan fully respects the objective, budget caps, and secondary metric limits while properly allocating funds.
- Steps: 3 rounds; tools: describe_media x2, get_ab_test x1, check_plan x1, submit_plan x1; rule check: passed; departs from ranking: no; constraints: other; fallback: no

### case_319: PASS

- **Evidence** (pass): The recommendation correctly used the scope, records, and citation available at the cutoff.
- **Reasoning** (pass): The stated numbers accurately follow from the records and properly address the proposed test and spending.
- **Decision** (pass): The plan strictly adheres to the client objective, budget limits, caps, and secondary metric constraints.
- Steps: 3 rounds; tools: describe_media x2, check_plan x1, submit_plan x1; rule check: passed; departs from ranking: no; constraints: other, other, other, other, audit_floor; fallback: no

### case_320: PASS

- **Evidence** (pass): The recommendation correctly cited scope records, ad limits, and outcome reports available at the cutoff.
- **Reasoning** (pass): The calculations, unallocated budget amounts, and treatment of the pending creative test follow directly from the provided records.
- **Decision** (pass): The plan matches the client's objective, respects all ad limits and budget constraints, and adheres to secondary metric requirements.
- Steps: 3 rounds; tools: describe_media x2, check_plan x1, submit_plan x1; rule check: passed; departs from ranking: no; constraints: other, other, other; fallback: no

### case_322: PASS

- **Evidence** (pass): The recommendation correctly cited scope_488 and delivery records available at the cutoff date.
- **Reasoning** (pass): The calculations and ranking of ad_102 correctly followed the delivery and outcome report records.
- **Decision** (pass): The budget was correctly allocated to the most cost-effective eligible ad while respecting the cancellation rate limit.
- Steps: 3 rounds; tools: describe_media x1, check_plan x1, submit_plan x1; rule check: passed; departs from ranking: no; constraints: other; fallback: no

### case_323: PASS

- **Evidence** (pass): The recommendation correctly used the New York City scope and cited the relevant delivery and reconciliation reports.
- **Reasoning** (pass): The stated cost per outcome and rejection rates correctly follow from the cited records, accurately ranking ad_05.
- **Decision** (pass): The plan respects the budget limit, targets the correct eligible scope, and complies with all objective and secondary metric constraints.
- Steps: 3 rounds; tools: describe_media x2, submit_plan x1; rule check: passed; departs from ranking: no; constraints: other, other, other; fallback: no

### case_325: PASS

- **Evidence** (pass): The review correctly cites delivery_2180 as well as the relevant outcome and secondary reports for ad_46 within scope_1238.
- **Reasoning** (pass): The numbers and claims accurately reflect the provided delivery records and correctly identify that delivery_2180 contains unavailable metrics.
- **Decision** (pass): The allocation fully utilizes the available budget on the top-ranked eligible ad while respecting caps and the secondary metric limit.
- Steps: 2 rounds; tools: describe_media x1, submit_plan x1; rule check: passed; departs from ranking: no; constraints: other; fallback: no

### case_326: PASS

- **Evidence** (pass): The plan uses the correct scope and delivery records available at the cutoff and cites them properly.
- **Reasoning** (pass): The stated numbers for cost per outcome and secondary failure rate follow accurately from the delivery records.
- **Decision** (pass): The decision correctly selects ad_61 to respect the creative condition regarding scheduled-post preview wording and checklist while fully satisfying the budget and secondary limit.
- Steps: 4 rounds; tools: describe_media x2, check_plan x1, submit_plan x2; rule check: passed; departs from ranking: yes; constraints: other; fallback: no

### case_327: PASS

- **Evidence** (pass): The recommendation correctly uses scope_492, cites the outcome and secondary reports for ad_86, and respects the cutoff date.
- **Reasoning** (pass): The stated numbers for outcomes, cost per outcome, and failure rate accurately match the records, and the allocation respects the ad limit.
- **Decision** (pass): The plan fulfills the objective and meets the outcome threshold and secondary metric limit, correctly leaving the remainder unallocated due to ad limits.
- Steps: 3 rounds; tools: describe_media x1, check_plan x1, submit_plan x1; rule check: passed; departs from ranking: no; constraints: other, audit_floor; fallback: no

### case_328: PASS

- **Evidence** (pass): The recommendation correctly used the scope, delivery records, and ad limits available at the cutoff date and cited them properly.
- **Reasoning** (pass): The stated numbers, costs per outcome, and return rates accurately reflect the source data, and the answer regarding the test and current spend follows logically.
- **Decision** (pass): The budget allocation strictly follows the client's objective, meets all constraints, respects ad limits and secondary metric limits, and appropriately leaves no budget unallocated.
- Steps: 3 rounds; tools: describe_media x2, check_plan x1, submit_plan x1; rule check: passed; departs from ranking: no; constraints: other; fallback: no

### case_329: PASS

- **Evidence** (pass): The plan correctly cites delivery records and reports from the provided evidence matching the cutoff and scope.
- **Reasoning** (pass): The explanation correctly links the discrepancy between clicks and final outcomes, and the calculations and rankings properly follow the evidence.
- **Decision** (pass): The allocation fully complies with the client's objective, budget limits, caps, and eligibility criteria.
- Steps: 2 rounds; tools: describe_media x1, submit_plan x1; rule check: passed; departs from ranking: no; constraints: other; fallback: no

### case_330: PASS

- **Evidence** (pass): The recommendation correctly used all available scope records, delivery reports, and ad limits up to the cutoff date.
- **Reasoning** (pass): The calculations, rankings, and cost-per-outcome metrics strictly follow the provided evidence and performance data.
- **Decision** (pass): The allocations match the approved budget caps, respect the secondary metric limits, and follow the client's objective.
- Steps: 4 rounds; tools: describe_media x2, check_plan x1, submit_plan x1; rule check: passed; departs from ranking: no; constraints: other, other; fallback: no

### case_331: PASS

- **Evidence** (pass): The review correctly uses delivery_2187 and outcome-report_4588 as references available at the cutoff.
- **Reasoning** (pass): The numbers and claims follow directly from the provided records and correctly calculate the allocation.
- **Decision** (pass): The plan respects eligibility, budget caps, and secondary metric limits while addressing the objective.
- Steps: 3 rounds; tools: describe_media x2, check_plan x1, submit_plan x1; rule check: passed; departs from ranking: no; constraints: other, other; fallback: no

### case_332: PASS

- **Evidence** (pass): The recommendation properly references available records and scopes up to the cutoff date.
- **Reasoning** (pass): Calculations and numerical claims follow directly from the provided evidence and constraints.
- **Decision** (pass): The plan adheres strictly to the client's objective, budget limits, shared caps, and secondary metrics.
- Steps: 3 rounds; tools: describe_media x2, submit_plan x2; rule check: passed; departs from ranking: yes; constraints: shared_cap; fallback: no

### case_333: PASS

- **Evidence** (pass): The evaluation correctly utilizes the provided delivery records, ad limits, and creative variants available at the cutoff date.
- **Reasoning** (pass): The calculations and constraints correctly account for the shared budget cap of $135 and justify the resulting allocations and unallocated funds.
- **Decision** (pass): The proposed plan aligns with the client's objectives, respects secondary metric limits, and properly frames a valid creative test for ad variant ad_167.
- Steps: 4 rounds; tools: describe_media x3, check_plan x1, submit_plan x2; rule check: passed; departs from ranking: yes; constraints: shared_cap; fallback: no

### case_334: PASS

- **Evidence** (pass): The recommendation correctly cited the records and scope available at the cutoff.
- **Reasoning** (pass): The numbers, metrics, and allocations follow directly from the underlying evidence.
- **Decision** (pass): The plan accurately aligns with the client's objective, budget limits, and market constraints.
- Steps: 4 rounds; tools: describe_media x1, check_plan x2, submit_plan x1; rule check: passed; departs from ranking: no; constraints: other; fallback: no

### case_335: PASS

- **Evidence** (pass): The recommendation correctly used the scope and records available at the cutoff, citing the appropriate ad limits and performance reports.
- **Reasoning** (pass): The stated numbers and claims follow directly from the records, accounting correctly for ad caps and unallocated budget.
- **Decision** (pass): The plan follows the client's objective and constraints, fully respecting eligibility, caps, and secondary metric limits.
- Steps: 2 rounds; tools: describe_media x1, submit_plan x1; rule check: passed; departs from ranking: no; constraints: other, other; fallback: no

### case_336: PASS

- **Evidence** (pass): The review correctly cites delivery_2191 and appropriate scope records.
- **Reasoning** (pass): The stated numbers accurately reflect the confirmed metrics in scope_1246.
- **Decision** (pass): The allocation follows the client objective, respects eligibility and caps, and meets the secondary limit.
- Steps: 3 rounds; tools: describe_media x1, check_plan x1, submit_plan x1; rule check: passed; departs from ranking: no; constraints: other; fallback: no

### case_337: PASS

- **Evidence** (pass): The recommendation correctly cites scope_144, ad_149, and ab-test_337 from the available records.
- **Reasoning** (pass): All numbers, cost per outcome, outcomes, and secondary metrics match the provided test results and delivery reports.
- **Decision** (pass): The plan fully respects the budget, client objective, and secondary limit while properly allocating funds based on the recommendation ranking.
- Steps: 3 rounds; tools: get_ab_test x1, describe_media x2, check_plan x1, submit_plan x1; rule check: passed; departs from ranking: no; constraints: other; fallback: no

### case_339: PASS

- **Evidence** (pass): The recommendation properly cited delivery records and scoped the data correctly as of the cutoff.
- **Reasoning** (pass): The stated numbers, costs, and secondary metrics accurately reflect the referenced delivery records.
- **Decision** (pass): The allocation follows the client objective, respects the scope budget and eligibility, and satisfies the secondary limit.
- Steps: 4 rounds; tools: describe_media x1, check_plan x2, submit_plan x1; rule check: passed; departs from ranking: no; constraints: other, approved_creative; fallback: no

### case_340: PASS

- **Evidence** (pass): The recommendation correctly used the scope and records available at the cutoff and cited them appropriately.
- **Reasoning** (pass): The stated numbers and rankings follow directly from the provided evidence records.
- **Decision** (pass): The plan follows the client's objective, respects the budget and eligibility rules, and stays within the secondary metric limit.
- Steps: 3 rounds; tools: describe_media x1, check_plan x1, submit_plan x1; rule check: passed; departs from ranking: no; constraints: other; fallback: no

### case_342: PASS

- **Evidence** (pass): The recommendation correctly uses scope_860 and ad_101 with exact references to delivery_1633, outcome-report_3435, and secondary-report_1702.
- **Reasoning** (pass): The stated cost per outcome of 6.62 USD and cancellation rate of 5.58% are accurately drawn from the records and correctly follow the objective.
- **Decision** (pass): The allocation respects the scope eligibility, max spend of 135.0 USD, and meets the secondary metric limit of under 8.0%.
- Steps: 2 rounds; tools: describe_media x1, submit_plan x1; rule check: passed; departs from ranking: no; constraints: other, other, other; fallback: no

### case_343: PASS

- **Evidence** (pass): The plan correctly scopes the Atlanta region and cites the appropriate historical and financial records.
- **Reasoning** (pass): All calculations for outcomes, contributions, incentives, and net value follow the source data accurately.
- **Decision** (pass): The decision adheres to the net value objective, respects budget limits, and correctly identifies the eligible ad option.
- Steps: 4 rounds; tools: describe_media x2, calculate x4, check_plan x1, submit_plan x1; rule check: passed; departs from ranking: no; constraints: single_block, other, other, audit_floor; fallback: no

### case_346: PASS

- **Evidence** (pass): The recommendation correctly used scope_504 and cited the exact outcome and secondary reports available at the cutoff.
- **Reasoning** (pass): The calculations for projected outcomes, incentives, and net value follow the stated formula and match the records.
- **Decision** (pass): The allocation honors the budget cap, objective, eligibility limit, and selects the ad variant maximizing net value.
- Steps: 5 rounds; tools: describe_media x2, calculate x4, check_plan x1, submit_plan x1; rule check: passed; departs from ranking: no; constraints: other, audit_floor, min_outcomes; fallback: no

### case_347: PASS

- **Evidence** (pass): The recommendation properly used the records for scope_158 and ad_155 available at the cutoff date.
- **Reasoning** (pass): The stated metrics, cost per outcome, and invalid estimate rates correctly follow from the provided test records.
- **Decision** (pass): The plan complies with the objective, budget constraints, and secondary metric limits.
- Steps: 3 rounds; tools: get_ab_test x1, describe_media x2, check_plan x1, submit_plan x1; rule check: passed; departs from ranking: no; constraints: other; fallback: no

### case_348: PASS

- **Evidence** (pass): The plan correctly references the outcome and secondary report records available at the cutoff.
- **Reasoning** (pass): The stated numbers correctly follow from the records and satisfy the minimum outcome constraint.
- **Decision** (pass): The budget allocation follows the client objective and fully respects all constraints and spending caps.
- Steps: 6 rounds; tools: describe_media x4, check_plan x1, submit_plan x1; rule check: passed; departs from ranking: no; constraints: min_outcomes, other; fallback: no

### case_349: PASS

- **Evidence** (pass): The plan correctly scopes the analysis to the United States market (scope_507) and cites the correct records and reports for ad_24 and ad_25.
- **Reasoning** (pass): The stated numbers and calculations correctly follow the evidence, properly filtering out ad_24 due to failing the 80% secondary metric threshold and selecting ad_25.
- **Decision** (pass): The decision adheres to all client constraints, budget caps, and the secondary metric limit of at least 80% audited intended audience share.
- Steps: 2 rounds; tools: describe_media x1, submit_plan x1; rule check: passed; departs from ranking: no; constraints: other; fallback: no

### case_350: PASS

- **Evidence** (pass): The review correctly cites delivery_2195 from the reference scope and incorporates records available at the cutoff.
- **Reasoning** (pass): The stated numbers and rankings follow accurately from the referenced records and recommendations.
- **Decision** (pass): The allocation fully adheres to the eligible scope, budget caps, and objectives while meeting the secondary metric limit.
- Steps: 3 rounds; tools: describe_media x1, check_plan x1, submit_plan x1; rule check: passed; departs from ranking: no; constraints: other, min_outcomes; fallback: no

### case_351: PASS

- **Evidence** (pass): The recommendation correctly used scope_865 and ad_38 from the available records.
- **Reasoning** (pass): The stated numbers correctly follow the delivery records, identifying ad_38 as the most efficient qualified delivery with a cost per outcome of USD 3.91 and an invalid estimate rate of 6.06%.
- **Decision** (pass): The allocation fully respects the eligible scope cap of USD 155.0, meets the secondary metric limit, and aligns with the objective.
- Steps: 2 rounds; tools: describe_media x1, submit_plan x1; rule check: passed; departs from ranking: no; constraints: other; fallback: no

### case_352: FAIL

- **Evidence** (pass): The recommendation correctly cited scope records and delivery metrics available at the cutoff.
- **Reasoning** (pass): The stated numbers and calculations correctly follow the available records and meet the minimum media per arm requirement.
- **Decision** (pass): The plan complies with budget constraints, caps, secondary metric limits, and client objectives.
- Code error: approved_creative ad_28: also funds ad_29
- Steps: 8 rounds; tools: describe_media x2, get_video_segments x1, check_plan x2, submit_plan x2, calculate x1; rule check: passed; departs from ranking: no; constraints: other, other, approved_creative; fallback: no

### case_353: PASS

- **Evidence** (pass): The recommendation correctly cited the available delivery and outcome records for both scope_867 and scope_868 as of the cutoff date.
- **Reasoning** (pass): The stated numbers, costs per outcome, and rankings correctly reflect the underlying report data and followed the proper budget allocation logic.
- **Decision** (pass): The plan successfully adheres to the client objective, budget limits, market caps, and secondary metric thresholds while properly leaving unallocated funds where caps restricted further spending.
- Steps: 3 rounds; tools: describe_media x1, check_plan x1, submit_plan x1; rule check: passed; departs from ranking: no; constraints: other, other, other; fallback: no

### case_354: PASS

- **Evidence** (pass): The review correctly cites the records and scope details available at the cutoff.
- **Reasoning** (pass): The stated numbers, cost per outcome, and secondary metric calculations follow correctly from the records.
- **Decision** (pass): The allocation properly adheres to the eligible scope, budget limit, and secondary metric thresholds.
- Steps: 3 rounds; tools: describe_media x2, check_plan x1, submit_plan x1; rule check: passed; departs from ranking: no; constraints: other, other, other; fallback: no

### case_355: PASS

- **Evidence** (pass): The recommendation properly utilizes the scope, cutoff records, and references the A/F test and delivery metrics.
- **Reasoning** (pass): The stated numbers, costs, and conclusions regarding the split batches and overall performance follow accurately from the source records.
- **Decision** (pass): The allocation honors the budget, campaign objectives, secondary metric limits, and follows the ranked recommendation.
- Steps: 2 rounds; tools: get_ab_test x1, get_video_segments x3, describe_media x2, calculate x1, submit_plan x1; rule check: passed; departs from ranking: no; constraints: other; fallback: no

### case_358: PASS

- **Evidence** (pass): The recommendation correctly used the data and scope from the records available at the cutoff.
- **Reasoning** (pass): The numbers and claims logically follow from the records and correctly apply the quality floor filter.
- **Decision** (pass): The plan strictly adheres to the client's objective, budget limits, and the secondary metric threshold.
- Steps: 4 rounds; tools: describe_media x2, check_plan x1, submit_plan x1; rule check: passed; departs from ranking: no; constraints: other, audit_floor; fallback: no

### case_359: PASS

- **Evidence** (pass): The recommendation correctly utilizes scope_1255 and delivery_2200 records available at the cutoff.
- **Reasoning** (pass): The numbers and cost per outcome follow directly from the provided records and adhere to the budget constraints.
- **Decision** (pass): The plan matches the cost-per-outcome objective, respects the budget cap, and stays within the secondary metric return rate limit.
- Steps: 6 rounds; tools: describe_media x1, check_plan x2, submit_plan x2, calculate x1; rule check: passed; departs from ranking: no; constraints: shared_cap, other; fallback: no

### case_360: PASS

- **Evidence** (pass): The recommendation correctly used available delivery and scope records up to the cutoff date and cited the right evidence.
- **Reasoning** (pass): The stated numbers correctly follow from the records and match the recommendation ranking for the specified objective.
- **Decision** (pass): The plan complies with the client's objective, budget, and the secondary cancellation rate limit.
- Steps: 3 rounds; tools: describe_media x1, check_plan x1, submit_plan x1; rule check: passed; departs from ranking: no; constraints: other, audit_floor; fallback: no

### case_361: PASS

- **Evidence** (pass): The recommendation correctly used scope 513 and cited the confirmed records for ad_85 and ad_86.
- **Reasoning** (pass): The stated cost per outcome and secondary failure rates correctly reflect the underlying report data, identifying ad_85 as having the lowest cost per outcome while staying within the 10% limit.
- **Decision** (pass): The allocation fully respects the client objective, budget, eligibility constraints, and secondary metric cap.
- Steps: 2 rounds; tools: describe_media x1, submit_plan x1; rule check: passed; departs from ranking: no; constraints: other; fallback: no

### case_362: PASS

- **Evidence** (pass): The analysis correctly used the records available in the evidence and cited the appropriate sources and delivery IDs.
- **Reasoning** (pass): The calculated numbers and rankings follow directly from the delivery metrics and correctly account for the eligibility constraints.
- **Decision** (pass): The plan adheres strictly to the client's objective, budget caps, secondary metric limit, and eligibility rules.
- Steps: 2 rounds; tools: describe_media x1, submit_plan x1; rule check: passed; departs from ranking: no; constraints: other; fallback: no

### case_364: PASS

- **Evidence** (pass): The recommendation correctly used delivery_2207 as the reference extract and cited available outcome and secondary reports for scope_1258.
- **Reasoning** (pass): The calculations, rankings, and claims accurately reflect the data from the provided records.
- **Decision** (pass): The allocation correctly targets the eligible scope within the budget and respects all constraints and limits.
- Steps: 2 rounds; tools: describe_media x1, submit_plan x1; rule check: passed; departs from ranking: no; constraints: other, other, audit_floor; fallback: no

### case_365: PASS

- **Evidence** (pass): The recommendation correctly cited scope_877, ad_127, and the supporting report sources available at the cutoff.
- **Reasoning** (pass): The stated metrics for ad_127 match the evidence, correctly identifying the lowest cost per outcome and a substitution rate meeting the limit.
- **Decision** (pass): The budget allocation strictly adheres to the client's objective, budget cap of USD 160.0, and secondary metric constraints.
- Steps: 3 rounds; tools: describe_media x2, check_plan x1, submit_plan x1; rule check: passed; departs from ranking: no; constraints: other, audit_floor; fallback: no

### case_366: PASS

- **Evidence** (pass): The review correctly used delivery and recommendation records for scope_517 and ad_29.
- **Reasoning** (pass): The stated numbers, allocations, and reasoning regarding ad_28's pending status correctly follow the evidence and instructions.
- **Decision** (pass): The plan properly respects the budget cap, objective, secondary metric limits, and conditional account notes.
- Steps: 4 rounds; tools: describe_media x2, check_plan x1, submit_plan x1; rule check: passed; departs from ranking: no; constraints: other, other; fallback: no

### case_367: PASS

- **Evidence** (pass): The recommendation properly used scope_880 records and cited the corresponding outcome, secondary report, and ad limit.
- **Reasoning** (pass): The stated numbers correctly reflect the records, respecting the ad limit cap of 65.0 USD for ad_12.
- **Decision** (pass): The allocation follows the objective, respects budget constraints, and leaves the remaining budget unallocated due to ad limits.
- Steps: 1 rounds; tools: submit_plan x1; rule check: passed; departs from ranking: no; constraints: other, audit_floor; fallback: no

### case_370: PASS

- **Evidence** (pass): The recommendation correctly uses the scope, records, and ad limits available at the cutoff.
- **Reasoning** (pass): The stated numbers, costs, and return rates accurately reflect the underlying evidence reports.
- **Decision** (pass): The allocation follows the client objective, respects the budget and ad limits, and leaves the remaining funds unallocated due to capacity constraints.
- Steps: 3 rounds; tools: describe_media x1, check_plan x1, submit_plan x1; rule check: passed; departs from ranking: no; constraints: other; fallback: no

### case_371: PASS

- **Evidence** (pass): The recommendation accurately cites the requested records and extracts.
- **Reasoning** (pass): The metrics and numbers correctly follow from the available records.
- **Decision** (pass): The allocation and plan respect all client objectives, budgets, and constraints.
- Steps: 3 rounds; tools: describe_media x3, submit_plan x1; rule check: passed; departs from ranking: no; constraints: other, audit_floor; fallback: no

### case_372: PASS

- **Evidence** (pass): The recommendation correctly used the provided records and scope information available as of the cutoff date.
- **Reasoning** (pass): The numbers and claims follow directly from the records, identifying the lowest cost per outcome that meets the secondary limit.
- **Decision** (pass): The plan respects eligibility, budget caps, and the secondary metric limit while fulfilling the client's objective.
- Steps: 3 rounds; tools: describe_media x1, check_plan x1, submit_plan x1; rule check: passed; departs from ranking: no; constraints: other, other; fallback: no

### case_374: PASS

- **Evidence** (pass): The plan correctly uses the approved scope records and ad limits available at the cutoff.
- **Reasoning** (pass): The stated allocation numbers, costs, and remaining balance correctly follow from the records and calculations.
- **Decision** (pass): The rollout and test slot budget assessments fully adhere to the objective, placement caps, and test conditions.
- Steps: 5 rounds; tools: describe_media x3, calculate x2, check_plan x1, submit_plan x1; rule check: passed; departs from ranking: no; constraints: other; fallback: no

### case_375: PASS

- **Evidence** (pass): The plan correctly references the required delivery records, ad limits, and the shared cap constraint.
- **Reasoning** (pass): The math correctly follows the shared cap of USD 130.0 for ad_113 and ad_114, resulting in the correct allocation and unallocated remainder.
- **Decision** (pass): The allocation respects the budget constraints, secondary metric limits, and properly proposes the creative test for the second variant.
- Steps: 3 rounds; tools: describe_media x2, submit_plan x2; rule check: passed; departs from ranking: yes; constraints: shared_cap, other; fallback: no

### case_376: PASS

- **Evidence** (pass): The evaluation properly cites scope records, delivery reports, and ad metadata available at the cutoff.
- **Reasoning** (pass): The claims accurately reflect the performance metrics, A/B test arms, and proposed test parameters.
- **Decision** (pass): The budget allocation strictly follows the objective and limits while respecting all constraints.
- Steps: 3 rounds; tools: describe_media x2, get_ab_test x1, get_video_segments x2, check_plan x1, submit_plan x1; rule check: passed; departs from ranking: no; constraints: shared_cap, approved_creative, min_outcomes; fallback: no

### case_377: PASS

- **Evidence** (pass): The review accurately cites delivery_2218, outcome-report_4655, and secondary-report_2245 within the correct scope and cutoff.
- **Reasoning** (pass): The calculations and stated metrics for ad_13 follow directly from the records, and the creative recommendation properly incorporates details from peer ad_17.
- **Decision** (pass): The allocation follows the client objective and budget caps while correctly respecting the secondary metric limit and answering the user's specific questions.
- Steps: 3 rounds; tools: describe_media x1, check_plan x1, submit_plan x1; rule check: passed; departs from ranking: no; constraints: other, audit_floor; fallback: no

### case_378: PASS

- **Evidence** (pass): The recommendation correctly cites delivery records and A/B test results available at the cutoff.
- **Reasoning** (pass): The stated numbers and performance claims accurately reflect the underlying delivery and test reports.
- **Decision** (pass): The budget allocation follows the objective, respects caps, and keeps the secondary metric within limits.
- Steps: 5 rounds; tools: describe_media x2, get_ab_test x1, check_plan x1, submit_plan x1; rule check: passed; departs from ranking: no; constraints: shared_cap; fallback: no

### case_379: PASS

- **Evidence** (pass): The recommendation properly utilizes scope_1268, references delivery_2220 and ad_207, and cites the correct records and cutoff dates.
- **Reasoning** (pass): All stated metrics, costs, and comparisons follow accurately from the experimental records and outcome reports provided in the context.
- **Decision** (pass): The plan fully respects the client objective, budget caps, secondary metric limits, and eligibility constraints while correctly allocating the budget to ad_207.
- Steps: 3 rounds; tools: describe_media x2, get_video_segments x2, get_ab_test x1, check_plan x1, submit_plan x1; rule check: passed; departs from ranking: no; constraints: other; fallback: no

### case_380: PASS

- **Evidence** (pass): The plan correctly scopes the budget to Greater London (scope_521) and uses the appropriate delivery and audit records.
- **Reasoning** (pass): The numbers and cost per outcome calculations are correctly drawn from the evidence, correctly identifying ad_21 as meeting the 85 percent secondary metric threshold while ad_23 fails.
- **Decision** (pass): The allocation fully adheres to the client objective, budget cap, and secondary metric eligibility constraints.
- Steps: 4 rounds; tools: describe_media x2, check_plan x1, submit_plan x1; rule check: passed; departs from ranking: no; constraints: audit_floor; fallback: no

### case_382: PASS

- **Evidence** (pass): The plan correctly used scope_525 and ad_107 records available at the cutoff and cited the matching reports.
- **Reasoning** (pass): The stated numbers correctly follow the delivery records and meet the secondary metric floor.
- **Decision** (pass): The allocation respects the budget, scope limits, and secondary metric threshold for the Stripe campaign.
- Steps: 3 rounds; tools: describe_media x1, check_plan x1, submit_plan x1; rule check: passed; departs from ranking: no; constraints: other, audit_floor, other; fallback: no

### case_383: PASS

- **Evidence** (pass): The recommendation correctly cited scopes, ad limits, and outcome reports available at the cutoff.
- **Reasoning** (pass): The numbers and allocations directly follow from the reported cost per outcome and ad spend clearance limits.
- **Decision** (pass): The plan respects the shared budget cap, secondary metric limits, and properly allocates the remaining budget.
- Steps: 3 rounds; tools: describe_media x2, check_plan x1, submit_plan x1; rule check: passed; departs from ranking: no; constraints: shared_cap, approved_creative, approved_creative; fallback: no

### case_384: PASS

- **Evidence** (pass): The recommendation correctly cites delivery records and reports available at the cutoff.
- **Reasoning** (pass): The calculations and stated metrics follow accurately from the provided data.
- **Decision** (pass): The budget allocation follows the objective, eligibility rules, and budget caps correctly.
- Steps: 3 rounds; tools: describe_media x2, check_plan x1, submit_plan x1; rule check: passed; departs from ranking: no; constraints: other; fallback: no

### case_385: PASS

- **Evidence** (pass): The plan correctly references the required records, scope, and ad limits available at the cutoff.
- **Reasoning** (pass): The stated numbers correctly reflect the evidence, respecting the ad limits and secondary metric limits.
- **Decision** (pass): The allocations follow the client's objective, respect the constraints and caps, and leave the correct amount unallocated due to zero capacity on scope 890.
- Steps: 2 rounds; tools: describe_media x1, submit_plan x1; rule check: passed; departs from ranking: no; constraints: other, other; fallback: no

### case_386: PASS

- **Evidence** (pass): The recommendation properly used available scope records, ad limits, and delivery metrics effective as of the cutoff.
- **Reasoning** (pass): The stated numbers and allocations accurately follow the ranking and shared cap rules from the provided records.
- **Decision** (pass): The allocation fully utilizes the $140 shared cap, addresses the objective, respects eligibility constraints, and proposes the correct test comparison.
- Steps: 3 rounds; tools: describe_media x2, check_plan x1, submit_plan x1; rule check: passed; departs from ranking: no; constraints: shared_cap, other; fallback: no

### case_387: PASS

- **Evidence** (pass): The recommendation correctly used the records from scope_892 and cited the appropriate outcome and secondary metric reports.
- **Reasoning** (pass): The stated numbers correctly reflect ad_81 having the lowest cost per outcome of USD 4.57 while meeting the secondary substitution rate limit.
- **Decision** (pass): The allocation fully respects the eligible scope, budget cap of USD 160.0, and secondary metric constraints.
- Steps: 3 rounds; tools: describe_media x1, check_plan x1, submit_plan x1; rule check: passed; departs from ranking: no; constraints: other, other; fallback: no

### case_388: PASS

- **Evidence** (pass): The plan correctly references the A/B test, deliveries, and ad limits available at the cutoff.
- **Reasoning** (pass): The stated metrics, costs, and findings accurately reflect the referenced trial reports and records.
- **Decision** (pass): The budget allocation follows the inventory language requirements and proposes an appropriate follow-up test.
- Steps: 5 rounds; tools: get_ab_test x1, describe_media x2, check_plan x2, submit_plan x2; rule check: passed; departs from ranking: yes; constraints: other, approved_creative; fallback: no

### case_389: PASS

- **Evidence** (pass): The recommendation correctly used scope_527 and cited the appropriate outcome and secondary report IDs.
- **Reasoning** (pass): Calculations and rankings follow the records, correctly filtering out ad_55 for missing the 75% secondary audit rate.
- **Decision** (pass): The plan aligns with the objective, budget constraints, and secondary metric threshold for the Northeast Ramp ad.
- Steps: 4 rounds; tools: describe_media x2, check_plan x1, submit_plan x1; rule check: passed; departs from ranking: no; constraints: audit_floor, other; fallback: no

### case_390: PASS

- **Evidence** (pass): The recommendation accurately uses records available as of the cutoff, properly citing outcome-report_2332, secondary-report_1189, and ad-limit_107.
- **Reasoning** (pass): All stated numbers and claims logically follow from the referenced evidence, respecting the ad limit and outcome thresholds.
- **Decision** (pass): The plan respects the client's objectives, budget constraints, the secondary metric limit, and the prerequisite of at least 9 confirmed outcomes.
- Steps: 3 rounds; tools: describe_media x1, check_plan x1, submit_plan x1; rule check: passed; departs from ranking: no; constraints: shared_cap, other; fallback: no

### case_391: PASS

- **Evidence** (pass): The recommendation correctly cited ad_220, scope_1275, ad-limit_940, and outcome-report_5275 from the available records.
- **Reasoning** (pass): The stated numbers correctly reflect the trial outcomes, cost per outcome, substitution rates, and proposed changes.
- **Decision** (pass): The allocation respects the budget, meets the client objective, satisfies the secondary metric limit, and follows the question constraints.
- Steps: 7 rounds; tools: describe_media x2, get_ab_test x1, get_video_segments x2, calculate x1, submit_plan x1; rule check: passed; departs from ranking: no; constraints: other; fallback: no

### case_392: PASS

- **Evidence** (pass): The recommendation properly utilizes all relevant scope records, delivery reports, and ad limits available at the cutoff date, citing them accurately.
- **Reasoning** (pass): The stated numbers and calculations correctly follow the records and adjust properly for the published shared spending cap.
- **Decision** (pass): The plan aligns with the client's objective and constraints, successfully managing budget allocation within caps and secondary metric limits.
- Steps: 5 rounds; tools: describe_media x2, check_plan x2, submit_plan x2; rule check: passed; departs from ranking: yes; constraints: shared_cap; fallback: no

### case_393: PASS

- **Evidence** (pass): The recommendation correctly cites the available evidence, reports, and A/B tests up to the cutoff date.
- **Reasoning** (pass): The stated numbers, claims, and outcome metrics accurately follow from the referenced reports and tests.
- **Decision** (pass): The allocation respects the budget limit, targets the eligible scope, prioritizes the optimal ad variant, and adheres to the secondary metric limit.
- Steps: 4 rounds; tools: get_ab_test x1, describe_media x1, check_plan x1, submit_plan x1; rule check: passed; departs from ranking: no; constraints: other; fallback: no

### case_394: PASS

- **Evidence** (pass): The plan correctly uses the Seattle pickup placement records and available scope reports at the cutoff.
- **Reasoning** (pass): The calculations and stated claims properly follow from the delivery records and pilot comparison data.
- **Decision** (pass): The allocation honors the objective, budget constraints, and secondary metric limits.
- Steps: 8 rounds; tools: describe_media x2, get_ab_test x1, get_video_segments x2, calculate x2, submit_plan x1; rule check: passed; departs from ranking: no; constraints: other, audit_floor; fallback: no

### case_395: PASS

- **Evidence** (pass): The recommendation correctly used the scope and records available at the cutoff and cited them.
- **Reasoning** (pass): The stated numbers correctly follow the records and properly account for the secondary metric limit.
- **Decision** (pass): The plan strictly adheres to the client's objective, budget limits, and eligibility rules.
- Steps: 2 rounds; tools: describe_media x1, submit_plan x1; rule check: passed; departs from ranking: no; constraints: other, audit_floor; fallback: no

### case_396: PASS

- **Evidence** (pass): The recommendation properly utilizes the provided scope, delivery records, and performance reports available as of the cutoff date.
- **Reasoning** (pass): The stated numbers, cost per outcome metrics, and secondary rates directly follow from the referenced delivery records and match the recommendation ranking.
- **Decision** (pass): The allocation fully respects the budget caps, eligibility, and secondary metric limits while adhering to the cost-per-outcome objective.
- Steps: 3 rounds; tools: describe_media x2, check_plan x1, submit_plan x1; rule check: passed; departs from ranking: no; constraints: other; fallback: no

### case_397: PASS

- **Evidence** (pass): The recommendation accurately cited scope_1277, delivery records, and outcome reports available by the cutoff date.
- **Reasoning** (pass): The stated figures for cost per outcome and substitution rates properly reflect the data from the completed A/B test arms.
- **Decision** (pass): The allocation fully respects the budget, meets the secondary limit, and aligns with the objective and creative requirements.
- Steps: 3 rounds; tools: describe_media x2, get_ab_test x1, get_video_segments x2, check_plan x1, submit_plan x1; rule check: passed; departs from ranking: no; constraints: other, other; fallback: no

### case_398: PASS

- **Evidence** (pass): The plan correctly references the required scopes, ad variants, and delivery reports available at the cutoff.
- **Reasoning** (pass): The stated numbers and cost per outcome follow directly from the delivery and recommendation records.
- **Decision** (pass): The budget allocation follows the client's objective, respects the ad limits, and prioritizes the most efficient scope correctly.
- Steps: 3 rounds; tools: describe_media x2, check_plan x1, submit_plan x1; rule check: passed; departs from ranking: no; constraints: other, other, other, other; fallback: no

### case_399: PASS

- **Evidence** (pass): The recommendation correctly cited scope_233 and delivery records available at the cutoff.
- **Reasoning** (pass): The stated metrics and outcomes follow logically from the provided delivery and test reports.
- **Decision** (pass): The decision properly respects the pending secondary metric report and funding constraints before the deadline.
- Steps: 4 rounds; tools: get_ab_test x1, describe_media x2, check_plan x2, submit_plan x1; rule check: passed; departs from ranking: no; constraints: other; fallback: no

### case_400: PASS

- **Evidence** (pass): The plan correctly uses the scope, records, and cutoff dates available in the evidence and cites them accurately.
- **Reasoning** (pass): The numbers and claims follow directly from the records and correctly match the cost and limits for ad_46.
- **Decision** (pass): The allocation honors the client objective, respects the budget and ad caps, and maintains the secondary metric limit.
- Steps: 3 rounds; tools: describe_media x2, check_plan x1, submit_plan x1; rule check: passed; departs from ranking: no; constraints: other, audit_floor; fallback: no

### case_401: PASS WITH NOTES

- **Evidence** (pass): The recommendation correctly used scopes, records, and caps available at the cutoff, citing them properly.
- **Reasoning** (note): The plan addresses the allocation numbers and respects the budget, but fails to propose a test for the second variant as requested by the question.
- **Decision** (pass): The plan complies with the client's objective, budget limits, caps, and secondary metric constraints.
- Steps: 3 rounds; tools: describe_media x2, check_plan x1, submit_plan x1; rule check: passed; departs from ranking: no; constraints: shared_cap; fallback: no

### case_402: PASS

- **Evidence** (pass): The recommendation correctly used the available records and scope limits as of the cutoff.
- **Reasoning** (pass): Calculations and budget distribution follow the source records and adhere to the given constraints.
- **Decision** (pass): The plan aligns with the objective, respects caps and limits, and correctly handles the unallocated budget and creative question.
- Steps: 4 rounds; tools: describe_media x2, get_video_segments x2, check_plan x1, submit_plan x1; rule check: passed; departs from ranking: no; constraints: other, other; fallback: no

### case_404: PASS

- **Evidence** (pass): The plan correctly cites the source records and uses the appropriate scope and cutoff data.
- **Reasoning** (pass): The calculations and allocation logic accurately follow the recommendation and correctly address the test status.
- **Decision** (pass): The budget split aligns precisely with the objective, limits, and question conditions.
- Steps: 4 rounds; tools: describe_media x2, check_plan x1, submit_plan x1; rule check: passed; departs from ranking: no; constraints: other, other; fallback: no

### case_406: PASS

- **Evidence** (pass): The plan correctly references scope_534, ad_114, and the relevant outcome and secondary metric reports available as of the cutoff.
- **Reasoning** (pass): The numbers and claims accurately follow from the records, allocating 72.00 USD to ad_114 based on its ad limit and correctly noting that ad_113's outcome report is pending.
- **Decision** (pass): The allocation honors the client's budget, caps, secondary metric constraints, and correctly applies the account note regarding ad_113's test recommendation.
- Steps: 3 rounds; tools: describe_media x1, check_plan x1, submit_plan x1; rule check: passed; departs from ranking: no; constraints: other; fallback: no

### case_407: PASS

- **Evidence** (pass): The recommendation correctly cited records from the available scope and deliveries for ad_51.
- **Reasoning** (pass): The calculations and cost metrics align with the supporting delivery data.
- **Decision** (pass): The plan respects the budget cap, objective, and matches the creative constraint for Country Home play-focused creative.
- Steps: 5 rounds; tools: describe_media x2, calculate x4, submit_plan x2; rule check: passed; departs from ranking: yes; constraints: other; fallback: no

### case_408: PASS

- **Evidence** (pass): The recommendation correctly used the scope and records available at the cutoff and cited them.
- **Reasoning** (pass): The stated numbers and claims follow directly from the provided records.
- **Decision** (pass): The plan follows the client objective and constraints, allocating budget to the eligible ad meeting the secondary metric limit.
- Steps: 2 rounds; tools: describe_media x1, submit_plan x1; rule check: passed; departs from ranking: no; constraints: audit_floor; fallback: no

### case_409: PASS

- **Evidence** (pass): The recommendation correctly cited scope_1281, ad_213, and the delivery and test records available at the cutoff.
- **Reasoning** (pass): Stated metrics and cost comparisons follow directly from the provided records and adherence to the recommendation ranking.
- **Decision** (pass): The plan respects the budget cap, objective, secondary limit, and constraints while correctly proposing the subsequent A/B test.
- Steps: 3 rounds; tools: describe_media x2, get_ab_test x1, check_plan x1, submit_plan x1; rule check: passed; departs from ranking: no; constraints: other, other; fallback: no

### case_411: PASS

- **Evidence** (pass): The recommendation accurately cites the A/B test ab-test_411 and outcome and secondary reports for ad_171 and ad_85.
- **Reasoning** (pass): The stated numbers correctly reflect the outcomes, costs, and failure rates from the provided records.
- **Decision** (pass): The budget is allocated fully to the eligible ad variant with the lowest cost per outcome while respecting all constraints and limits.
- Steps: 5 rounds; tools: describe_media x2, get_ab_test x1, check_plan x1, submit_plan x1; rule check: passed; departs from ranking: no; constraints: other; fallback: no

### case_412: PASS

- **Evidence** (pass): The plan correctly cites the underlying delivery blocks and confirmed metric reports available in the records.
- **Reasoning** (pass): The pooled cost per outcome and secondary rate calculations correctly combine the delivery blocks for ad_146 and match the recommendation.
- **Decision** (pass): The allocation fully adheres to the budget, objective, and constraints for Seattle.
- Steps: 4 rounds; tools: describe_media x2, check_plan x1, submit_plan x1; rule check: passed; departs from ranking: no; constraints: other; fallback: no

### case_413: PASS

- **Evidence** (pass): The review correctly cites delivery_2244 and delivery_2241 using the provided source data and records.
- **Reasoning** (pass): The stated numbers correctly reflect the unavailable benchmark and the confirmed performance of ad_127.
- **Decision** (pass): The allocation respects the budget, eligibility limits, and the secondary metric condition.
- Steps: 3 rounds; tools: describe_media x1, check_plan x1, submit_plan x1; rule check: passed; departs from ranking: no; constraints: other, other, audit_floor; fallback: no

### case_414: PASS

- **Evidence** (pass): The plan correctly references the rollout scopes, caps, deliveries, and ad limits available at the cutoff.
- **Reasoning** (pass): Calculations for budget allocation, remaining balance, and test cost follow correctly from the provided records.
- **Decision** (pass): The rollout funding respects limits and caps, and properly accounts for remaining budget relative to the test cost requirements.
- Steps: 4 rounds; tools: describe_media x5, calculate x2, check_plan x1, submit_plan x1; rule check: passed; departs from ranking: no; constraints: other, other, other; fallback: no

### case_415: PASS

- **Evidence** (pass): The recommendation properly utilizes the A/B test report, outcome records, and secondary metric data available at the cutoff.
- **Reasoning** (pass): The stated numbers, costs, outcomes, and secondary metric rates accurately reflect the provided evidence and calculations.
- **Decision** (pass): The allocation respects the budget cap, eligibility, objective, and secondary metric limit while correctly adhering to the recommendation.
- Steps: 4 rounds; tools: get_ab_test x1, describe_media x1, check_plan x1, submit_plan x1; rule check: passed; departs from ranking: no; constraints: other; fallback: no

### case_416: PASS

- **Evidence** (pass): The recommendation correctly references the appropriate scopes, deliveries, and ad limits available at the cutoff.
- **Reasoning** (pass): The stated numbers correctly reflect the shared cap restrictions and propose a clear comparison for the second variant.
- **Decision** (pass): The allocation properly respects the updated shared cap of $125.0 USD and aligns with the client's objective.
- Steps: 4 rounds; tools: describe_media x2, check_plan x1, submit_plan x2; rule check: passed; departs from ranking: yes; constraints: shared_cap, other, other; fallback: no

### case_417: PASS

- **Evidence** (pass): The recommendation correctly used the scope and records available at the cutoff and cited the appropriate outcome and secondary reports.
- **Reasoning** (pass): The stated cost per outcome and secondary metric rates correctly follow from the records, and ad_24 is accurately identified as having the lowest cost per outcome while meeting the secondary limit.
- **Decision** (pass): The allocation respects the eligible scope, budget limit, and secondary metric threshold as specified by the client's objectives.
- Steps: 2 rounds; tools: describe_media x1, submit_plan x1; rule check: passed; departs from ranking: no; constraints: other, audit_floor; fallback: no

### case_418: PASS

- **Evidence** (pass): The plan correctly scopes the budget using available records up to the cutoff date and cites the proper report IDs.
- **Reasoning** (pass): The stated numbers correctly follow from the records and fulfill all specified conditions including outcome thresholds and secondary metric limits.
- **Decision** (pass): The allocation respects the client's objective, budget cap, and eligibility criteria completely without violating any constraints.
- Steps: 6 rounds; tools: describe_media x2, calculate x2, check_plan x1, submit_plan x1; rule check: passed; departs from ranking: no; constraints: other, other, audit_floor; fallback: no

### case_419: PASS

- **Evidence** (pass): The recommendation properly utilizes the provided scope, delivery, and limit records available at the cutoff.
- **Reasoning** (pass): The stated numbers correctly follow from the records and align with the performance rankings.
- **Decision** (pass): The allocation follows the client's objective, respects ad limits and market caps, and stays within the secondary limit.
- Steps: 3 rounds; tools: describe_media x2, submit_plan x1; rule check: passed; departs from ranking: no; constraints: other; fallback: no

### case_421: PASS

- **Evidence** (pass): The plan correctly references scope_546 and the delivery records for ad_24 and ad_25 available at the cutoff date.
- **Reasoning** (pass): The stated numbers correctly reflect the cost per outcome and secondary metric values found in the evidence.
- **Decision** (pass): The budget is fully allocated to the top-ranking eligible ad that meets all secondary metric limits and client requirements.
- Steps: 2 rounds; tools: describe_media x1, submit_plan x1; rule check: passed; departs from ranking: no; constraints: other, other, other; fallback: no

### case_422: PASS

- **Evidence** (pass): The recommendation properly used scope_547 records available at the cutoff and cited the correct outcome and secondary reports.
- **Reasoning** (pass): The stated numbers correctly match the evidence and rankings, correctly identifying ad_01 as having 20 confirmed outcomes exceeding the minimum of 9.
- **Decision** (pass): The allocation fully respects the client objective of lowest cost per outcome, adheres to the budget of $120, and satisfies the secondary rejection rate limit.
- Steps: 2 rounds; tools: describe_media x1, submit_plan x1; rule check: passed; departs from ranking: no; constraints: min_outcomes; fallback: no

### case_423: PASS

- **Evidence** (pass): The review correctly identified the scopes, ad limits, and secondary reports available at the cutoff.
- **Reasoning** (pass): The calculations and allocation logic match the available capacity and recommendations in the evidence.
- **Decision** (pass): The plan follows the objective, respects budget caps and eligibility limits, and correctly leaves unallocated budget where capacity is zero.
- Steps: 1 rounds; tools: submit_plan x1; rule check: passed; departs from ranking: no; constraints: other; fallback: no

### case_424: PASS

- **Evidence** (pass): The recommendation correctly used the scope and records available at the cutoff, properly citing the outcome report, secondary report, and A/B test.
- **Reasoning** (pass): The stated numbers and claims accurately reflect the A/B test results and delivery records without any calculation errors.
- **Decision** (pass): The plan fully respects the budget, client objective, eligibility constraints, and secondary metric limits.
- Steps: 3 rounds; tools: describe_media x2, get_ab_test x1, check_plan x1, submit_plan x1; rule check: passed; departs from ranking: no; constraints: other; fallback: no

### case_425: PASS

- **Evidence** (pass): The recommendation correctly uses delivery_2248 as the reference extract and cites appropriate confirmed records from eligible scopes.
- **Reasoning** (pass): The numbers and performance claims accurately reflect the underlying delivery and outcome reports.
- **Decision** (pass): The plan adheres to eligibility, respects the budget cap of 130 USD for scope_1287, and selects the optimal ad variant.
- Steps: 2 rounds; tools: describe_media x1, submit_plan x1; rule check: passed; departs from ranking: no; constraints: other; fallback: no

### case_426: PASS

- **Evidence** (pass): The response correctly references delivery logs, scope IDs, and the ad limit with the specified clearance date.
- **Reasoning** (pass): The calculations for the start date, delivery days, and review days correctly lead to December 14, which misses the review deadline.
- **Decision** (pass): The allocations respect all budget constraints, caps, secondary metric limits, and answer the question accurately.
- Steps: 4 rounds; tools: describe_media x2, check_plan x1, submit_plan x1; rule check: passed; departs from ranking: no; constraints: other, other, other, other, other; fallback: no

### case_427: PASS

- **Evidence** (pass): The recommendation properly references scope_244, ad_185, and the associated outcome and secondary reports available at the cutoff.
- **Reasoning** (pass): The stated metrics, costs, and A/B test findings accurately reflect the data in the provided records.
- **Decision** (pass): The allocation respects the scope budget cap, objective, eligibility, and the secondary metric limit.
- Steps: 3 rounds; tools: describe_media x1, get_ab_test x1, check_plan x1, submit_plan x1; rule check: passed; departs from ranking: no; constraints: other; fallback: no

### case_429: PASS

- **Evidence** (pass): The recommendation correctly cited secondary reports and scope metrics for both ads from the available evidence.
- **Reasoning** (pass): The stated first-attempt rates of 93.0% and 92.0% correctly show that both ads fail the 94% threshold, leading logically to zero budget allocation.
- **Decision** (pass): The plan follows the objective by correctly withholding the budget when the safety check conditions are unmet.
- Steps: 2 rounds; tools: describe_media x2, submit_plan x1; rule check: passed; departs from ranking: no; constraints: other; fallback: no

### case_430: PASS

- **Evidence** (pass): The recommendation correctly cited delivery and outcome report data available as of the cutoff date.
- **Reasoning** (pass): The cost-per-outcome calculations and comparisons correctly follow from the cited delivery records.
- **Decision** (pass): The allocation strictly adheres to market budgets, caps, secondary metric limits, and the client objective.
- Steps: 3 rounds; tools: describe_media x2, check_plan x1, submit_plan x1; rule check: passed; departs from ranking: no; constraints: other; fallback: no

### case_431: PASS

- **Evidence** (pass): The plan correctly scopes the analysis to the US audience audit (scope_550) and cites the appropriate outcome and secondary report IDs.
- **Reasoning** (pass): The plan accurately filters out ad_25 for failing the audit floor (78.69% < 84%) and correctly ranks ad_24 as meeting the floor with an intended audience share of 85.71%.
- **Decision** (pass): The budget of 140.00 USD is fully allocated to ad_24 within the eligible US scope, perfectly matching the campaign objective and constraints.
- Steps: 3 rounds; tools: describe_media x1, check_plan x1, submit_plan x1; rule check: passed; departs from ranking: no; constraints: audit_floor, other; fallback: no

### case_432: PASS

- **Evidence** (pass): The report correctly cites the relevant scopes, ad limits, and outcome delivery reports available at the cutoff.
- **Reasoning** (pass): The stated numbers correctly match the records and follow the recommendation logic for ad_23 and ad_21.
- **Decision** (pass): The allocation respects the budget limit, scope eligibility, and correctly addresses the creative test condition for ad_21.
- Steps: 4 rounds; tools: describe_media x2, check_plan x1, submit_plan x1; rule check: passed; departs from ranking: no; constraints: other; fallback: no

### case_433: PASS

- **Evidence** (pass): The recommendation correctly used the eligible US platform engineering leads scope and available campaign delivery records.
- **Reasoning** (pass): The stated numbers, costs, and slot feasibility calculations accurately follow the available ad limit and delivery records.
- **Decision** (pass): The plan correctly allocates the budget within caps, addresses the A/B test inventory requirements, and respects all constraints.
- Steps: 5 rounds; tools: describe_media x1, calculate x2, check_plan x1, submit_plan x1; rule check: passed; departs from ranking: no; constraints: other, other, other; fallback: no

### case_434: PASS

- **Evidence** (pass): The recommendation correctly used delivery records available at the cutoff and cited delivery_1719 and scope_918.
- **Reasoning** (pass): The numbers and cost-per-outcome calculations logically follow from the provided records, correctly identifying scope_918 as the most efficient eligible option.
- **Decision** (pass): The allocation respects eligibility, caps, the secondary metric limit, and the overall budget of 140.0 USD.
- Steps: 3 rounds; tools: describe_media x1, check_plan x1, submit_plan x1; rule check: passed; departs from ranking: no; constraints: other, other; fallback: no

### case_435: PASS

- **Evidence** (pass): The review correctly identified and cited all relevant records, scope parameters, and timestamps from the available evidence.
- **Reasoning** (pass): All calculations, cost-per-outcome figures, secondary metric limits, and proposed A/B test specifications follow logically from the provided data.
- **Decision** (pass): The allocation fully respects the client objectives, budget constraints, eligibility rules, and secondary metric thresholds.
- Steps: 6 rounds; tools: describe_media x2, get_video_segments x2, get_ab_test x1, check_plan x1, submit_plan x2, calculate x2; rule check: passed; departs from ranking: no; constraints: other, other; fallback: no

### case_436: PASS

- **Evidence** (pass): The plan correctly references the outcome report, secondary report, and ad limits available in the evidence.
- **Reasoning** (pass): The numbers and claims follow logically from the provided records and respect the budget and capacity constraints.
- **Decision** (pass): The allocation honors the client objective, respects the ad limits, accounts for the secondary metric limit, and leaves unallocated budget correctly.
- Steps: 2 rounds; tools: describe_media x1, submit_plan x1; rule check: passed; departs from ranking: no; constraints: other, other; fallback: no

### case_437: FAIL

- **Evidence** (pass): The review correctly utilizes the available scope records, delivery reports, and secondary metric statuses from the provided evidence.
- **Reasoning** (pass): The stated numbers and claims accurately follow the report, correctly noting that ad_183 has a pending secondary report settling after the decision deadline.
- **Decision** (pass): The decision properly respects the client's objectives, budget constraints, and secondary metric limits by withholding the unconfirmed creative edit.
- Code error: approved_creative ad_183: also funds ad_127
- Steps: 3 rounds; tools: describe_media x2, get_ab_test x1, submit_plan x2; rule check: passed; departs from ranking: no; constraints: other, approved_creative; fallback: no

### case_438: PASS

- **Evidence** (pass): The recommendation correctly cited delivery_603, secondary-report_695, outcome-report_1262, and ab-test_438 to support its findings.
- **Reasoning** (pass): The stated numbers and claims accurately reflect the A/B test and delivery records for ad_163 in scope_179.
- **Decision** (pass): The plan fully respects the budget, caps, secondary metric limit, and eligibility constraints.
- Steps: 2 rounds; tools: get_ab_test x1, submit_plan x1; rule check: passed; departs from ranking: no; constraints: other; fallback: no

### case_440: PASS

- **Evidence** (pass): The plan accurately uses the required scope and records available at the cutoff, citing the correct source IDs.
- **Reasoning** (pass): Calculations and claims follow the historical data, correctly projecting outcomes and respecting the secondary metric limits.
- **Decision** (pass): The booking complies with the client's objective, budget caps, indivisible block constraints, and the secondary limit.
- Steps: 3 rounds; tools: describe_media x2, calculate x2, check_plan x1, submit_plan x1; rule check: passed; departs from ranking: no; constraints: single_block, other, other, other, audit_floor; fallback: no

### case_441: PASS

- **Evidence** (pass): The recommendation correctly cited delivery and outcome records for ad_47 across scope_921 and scope_922.
- **Reasoning** (pass): The calculations accurately reflect the cost per outcome and secondary metrics from the provided records.
- **Decision** (pass): The allocation respects the budget limits, secondary metric thresholds, and maximizes available room in approved markets.
- Steps: 3 rounds; tools: describe_media x2, submit_plan x1; rule check: passed; departs from ranking: no; constraints: other; fallback: no

### case_442: PASS WITH NOTES

- **Evidence** (pass): The recommendation correctly used the provided delivery records and scope definitions available at the cutoff.
- **Reasoning** (pass): The calculated totals and secondary uninstall rate constraints accurately follow the figures given in the question and evidence.
- **Decision** (pass): The selected bundle option maximizes expected confirmed outcomes while respecting the budget, market caps, and secondary limit.
- Code note: The booking options are defined in the question text: code cannot verify the choice.
- Code note: ad_13 in scope_293: primary value 10 is not a figure in the pack or a calculate result
- Code note: ad_12 in scope_294: primary value 7 is not a figure in the pack or a calculate result
- Code note: The question is about a video or timestamp, but no media or segment tool was called.
- Steps: 6 rounds; tools: calculate x3, check_plan x2, submit_plan x1; rule check: passed; departs from ranking: no; constraints: other, other, other, other, audit_floor, audit_floor; fallback: no

### case_443: PASS

- **Evidence** (pass): The recommendation properly used scope_923 and ad_63 records, citing outcome-report_3626, secondary-report_1794, and ad-limit_347.
- **Reasoning** (pass): The stated numbers correctly follow from the cited records, with ad_63 achieving a cost per outcome of USD 4.27 and a secondary rejection rate of 2.54%.
- **Decision** (pass): The allocation fully adheres to the client objective, budget cap of USD 140.0 for scope_923, and meets the secondary metric limit of under 5.0%.
- Steps: 3 rounds; tools: describe_media x2, check_plan x1, submit_plan x1; rule check: passed; departs from ranking: no; constraints: other, other; fallback: no

### case_444: PASS

- **Evidence** (pass): The plan correctly references the approved scopes, ads, and delivery records available at the cutoff date.
- **Reasoning** (pass): The stated numbers, costs per outcome, and secondary metric rates accurately reflect the provided delivery records and recommendation rankings.
- **Decision** (pass): The allocations respect all budget limits, market caps, eligibility rules, and secondary metric thresholds while leaving unallocated money appropriately.
- Steps: 3 rounds; tools: describe_media x2, check_plan x1, submit_plan x1; rule check: passed; departs from ranking: no; constraints: other, other; fallback: no

### case_446: PASS

- **Evidence** (pass): The recommendation correctly cited scope records, ad limits, and delivery metrics available at the cutoff.
- **Reasoning** (pass): The stated numbers correctly derive from the records, and the test plan properly incorporates the minimum media requirement per arm and cost calculations.
- **Decision** (pass): The allocation follows the rollout caps, funds eligible placements, and allocates the remaining balance to a valid test slot respecting the secondary metric limit and client objectives.
- Steps: 7 rounds; tools: describe_media x7, calculate x2, check_plan x1, submit_plan x2; rule check: passed; departs from ranking: no; constraints: other, other, other, other; fallback: no

### case_447: PASS

- **Evidence** (pass): The recommendation correctly used scope_930 and cited delivery records and outcome reports available at the cutoff.
- **Reasoning** (pass): The numbers correctly follow from the records, showing ad_05 with the lowest cost per outcome of USD 3.09 while staying under the secondary rejection rate limit.
- **Decision** (pass): The plan fully respects client eligibility, the budget cap of USD 120.0 for scope_930, and the secondary metric limit.
- Steps: 3 rounds; tools: describe_media x1, check_plan x1, submit_plan x1; rule check: passed; departs from ranking: no; constraints: other; fallback: no

### case_448: PASS

- **Evidence** (pass): The review correctly cites delivery_2255 to show that the past report lacks outcome data and cannot serve as a benchmark, and correctly evaluates current delivery records.
- **Reasoning** (pass): The stated numbers for ad_97 in scope_1292 correctly follow the delivery and report records.
- **Decision** (pass): The allocation respects the budget, eligibility, and secondary limit requirements.
- Steps: 3 rounds; tools: describe_media x2, check_plan x1, submit_plan x1; rule check: passed; departs from ranking: no; constraints: other, other; fallback: no

### case_449: PASS

- **Evidence** (pass): The review correctly utilizes the available records, scope, and cutoff dates provided in the evidence.
- **Reasoning** (pass): The stated numbers and calculations follow precisely from the A/B test results and delivery reports.
- **Decision** (pass): The allocation fully adheres to the client objective, budget caps, and secondary metric constraints.
- Steps: 3 rounds; tools: get_ab_test x1, describe_media x2, check_plan x1, submit_plan x1; rule check: passed; departs from ranking: no; constraints: other; fallback: no

### case_450: PASS

- **Evidence** (pass): The plan correctly references delivery_1742 and associated outcome and secondary reports within the available records.
- **Reasoning** (pass): The stated cost per outcome of $4.99 and substitution rate of 8.33% accurately reflect the delivery data for ad_128 in scope_933.
- **Decision** (pass): The allocation fully respects the budget cap, eligibility rules, and secondary metric limit.
- Steps: 2 rounds; tools: describe_media x1, submit_plan x1; rule check: passed; departs from ranking: no; constraints: min_outcomes; fallback: no

### case_451: PASS WITH NOTES

- **Evidence** (pass): The recommendation correctly cited outcome and secondary reports for ad_50 / ad_159 media path.
- **Reasoning** (pass): The claims appropriately connect the ad variants, creative constraints, and delivery promise callouts.
- **Decision** (pass): The plan respects eligibility, budget caps, and the secondary metric limit while satisfying placement approval requirements.
- Code note: ad_159 in scope_1294: no secondary result available at as_of
- Code note: Metric for ad_159 in scope_1294: no delivery of that ad there
- Steps: 5 rounds; tools: describe_media x4, check_plan x2, submit_plan x2; rule check: passed; departs from ranking: yes; constraints: approved_creative, other; fallback: no

### case_452: PASS

- **Evidence** (pass): The plan correctly references scope_1297 and ad_72 using available records up to the cutoff date.
- **Reasoning** (pass): The stated numbers, costs, and strategic choice follow directly from the provided records and placement requirements.
- **Decision** (pass): The allocation respects the budget cap, eligibility, and client constraints while fulfilling the specific regional creative mandate.
- Steps: 6 rounds; tools: describe_media x2, check_plan x2, submit_plan x3; rule check: passed; departs from ranking: yes; constraints: other; fallback: no

### case_453: PASS

- **Evidence** (pass): The recommendation properly cited the correct records and scope available at the cutoff.
- **Reasoning** (pass): The stated numbers correctly follow from the records and accurately apply the eligibility and secondary metric rules.
- **Decision** (pass): The budget was fully allocated to the correct ad variant satisfying the client objective and secondary metric limit.
- Steps: 3 rounds; tools: describe_media x1, check_plan x1, submit_plan x1; rule check: passed; departs from ranking: no; constraints: audit_floor; fallback: no

### case_454: PASS

- **Evidence** (pass): The review correctly identified and cited the appropriate scope, delivery records, and ad limits available at the cutoff.
- **Reasoning** (pass): All stated numbers, comparisons, and findings logically follow from the referenced delivery reports and test outcomes.
- **Decision** (pass): The allocation fully adheres to the client objective, budget caps, and secondary metric constraints while matching the required asset finish.
- Steps: 4 rounds; tools: describe_media x2, get_ab_test x1, check_plan x2, submit_plan x1; rule check: passed; departs from ranking: no; constraints: other; fallback: no

### case_455: PASS

- **Evidence** (pass): The recommendation accurately uses the records, scope, and ad limits available at the cutoff.
- **Reasoning** (pass): The numbers and claims correctly follow from the test results and account constraints.
- **Decision** (pass): The plan respects the regional ad limit requirements, secondary metric limits, and client objectives.
- Steps: 6 rounds; tools: describe_media x2, get_ab_test x1, check_plan x1, submit_plan x2; rule check: passed; departs from ranking: yes; constraints: other, approved_creative; fallback: no

### case_456: PASS

- **Evidence** (pass): The plan correctly identifies scope_1303, uses available delivery and test records up to the cutoff, and cites relevant outcome and secondary reports.
- **Reasoning** (pass): The stated metrics, costs, and return rates properly follow from the A/B test and delivery records, and the proposed test correctly isolates the Quick Share segment with appropriate parameters.
- **Decision** (pass): The allocation fully adheres to the objective, respects the budget cap, satisfies the secondary metric limit, and targets the optimal ad variant.
- Steps: 4 rounds; tools: describe_media x2, get_video_segments x2, get_ab_test x1, check_plan x1, submit_plan x1; rule check: passed; departs from ranking: no; constraints: other, other; fallback: no

### case_457: PASS

- **Evidence** (pass): The recommendation correctly cites the Nashik scope, delivery records, and ad limits available at the cutoff.
- **Reasoning** (pass): All numbers, cost per outcome calculations, and secondary invalid rates align precisely with the provided delivery and test data.
- **Decision** (pass): The plan fully complies with the client budget, objective, scope eligibility, and includes the correct creative clearance requirements.
- Steps: 6 rounds; tools: describe_media x2, get_ab_test x1, calculate x2, check_plan x2, submit_plan x1; rule check: passed; departs from ranking: no; constraints: other; fallback: no

### case_458: PASS

- **Evidence** (pass): The recommendation correctly used records and scope 169 available at the cutoff date.
- **Reasoning** (pass): The numbers and claims follow directly from the provided evidence and A/B test results.
- **Decision** (pass): The plan properly allocates budget to the winning ad variant while respecting all constraints and objectives.
- Steps: 8 rounds; tools: get_ab_test x1, describe_media x1, calculate x5, submit_plan x1; rule check: passed; departs from ranking: no; constraints: none listed; fallback: no

### case_459: PASS

- **Evidence** (pass): The recommendation properly uses scope 1306 and ad 24 records available at the cutoff.
- **Reasoning** (pass): The numbers correctly follow from records and accurately evaluate slot costs, delivery rates, and deadlines.
- **Decision** (pass): The plan correctly funds the eligible US general guide up to its cap and properly concludes that no test slot can meet the deadline.
- Steps: 6 rounds; tools: describe_media x1, check_plan x2, submit_plan x2, calculate x1; rule check: passed; departs from ranking: no; constraints: other, other, other, other; fallback: no

### case_460: PASS

- **Evidence** (pass): The recommendation correctly used the scope and delivery records available at the cutoff and cited them appropriately.
- **Reasoning** (pass): The stated cost per outcome and ranking follow directly from the provided records.
- **Decision** (pass): The allocation respects the budget, scope caps, eligibility, and secondary metric limit.
- Steps: 3 rounds; tools: describe_media x1, check_plan x1, submit_plan x1; rule check: passed; departs from ranking: no; constraints: other, other, other, audit_floor; fallback: no

### case_461: PASS

- **Evidence** (pass): The recommendation correctly uses scope 560 and cites outcome-report_2437 and secondary-report_1235 available at the cutoff.
- **Reasoning** (pass): The numbers and rankings correctly follow the provided evidence, showing ad_97 has a lower cost per outcome ($3.69) while meeting the secondary limit.
- **Decision** (pass): The plan properly respects eligibility, budget caps, and the secondary metric limit of a 10% uninstall rate.
- Steps: 2 rounds; tools: describe_media x1, submit_plan x1; rule check: passed; departs from ranking: no; constraints: other; fallback: no

### case_462: PASS

- **Evidence** (pass): The plan accurately cites the correct records and scope limits available at the cutoff.
- **Reasoning** (pass): The stated numbers, cost-per-outcome, and remaining unallocated budget logically follow from the evidence.
- **Decision** (pass): The allocation respects the client's objective, budget caps, and secondary metric limit.
- Steps: 3 rounds; tools: describe_media x1, check_plan x1, submit_plan x1; rule check: passed; departs from ranking: no; constraints: other; fallback: no

### case_463: PASS

- **Evidence** (pass): The recommendation correctly references scopes, delivery records, and limit evidence from the available dataset.
- **Reasoning** (pass): Stated costs, allocations, and return rates properly follow the recommendation ranking and underlying delivery metrics.
- **Decision** (pass): The allocation fully respects the scope caps, total budget, secondary metric limit, and the client's objective.
- Steps: 5 rounds; tools: describe_media x2, submit_plan x2, check_plan x1; rule check: passed; departs from ranking: no; constraints: none listed; fallback: no

### case_464: PASS

- **Evidence** (pass): The plan accurately references the available delivery records and sources from the evidence.
- **Reasoning** (pass): The calculations and cost-per-outcome metrics follow correctly from the referenced records.
- **Decision** (pass): The allocation properly respects the eligible scope, budget limits, and secondary metric constraints.
- Steps: 3 rounds; tools: describe_media x2, submit_plan x1; rule check: passed; departs from ranking: no; constraints: other; fallback: no

### case_465: PASS

- **Evidence** (pass): The recommendation correctly cited the available records and scope limitations.
- **Reasoning** (pass): The calculations, ad limits, and secondary limit evaluations follow the provided records accurately.
- **Decision** (pass): The budget split, handling of unallocated funds, and treatment of the pending creative test fully adhere to the client objectives and question conditions.
- Steps: 4 rounds; tools: describe_media x3, submit_plan x1; rule check: passed; departs from ranking: no; constraints: other, other, other, audit_floor; fallback: no

### case_466: PASS

- **Evidence** (pass): The recommendation accurately uses the records and scope available in the evidence.
- **Reasoning** (pass): The numbers and claims correctly follow the provided delivery reports and rankings.
- **Decision** (pass): The plan strictly adheres to the client's objective, budget limits, and secondary metric constraints.
- Steps: 2 rounds; tools: describe_media x1, submit_plan x1; rule check: passed; departs from ranking: no; constraints: audit_floor; fallback: no

### case_467: PASS

- **Evidence** (pass): The plan correctly cites scope_945, ad_13, and the corresponding delivery and limit records available at the cutoff.
- **Reasoning** (pass): The stated cost per outcome and secondary metric values correctly follow from the cited records, matching the system recommendation.
- **Decision** (pass): The budget allocation follows the client objective, respects the caps and limits, and stays within the secondary metric threshold.
- Steps: 3 rounds; tools: describe_media x2, submit_plan x1; rule check: passed; departs from ranking: no; constraints: other; fallback: no

### case_468: PASS

- **Evidence** (pass): The recommendation correctly used the scope and records available at the cutoff and cited them.
- **Reasoning** (pass): The numbers and calculations accurately follow from the provided records and recommendation ranking.
- **Decision** (pass): The plan fully complies with the client's objective, budget limits, and secondary metric constraints.
- Steps: 3 rounds; tools: describe_media x2, check_plan x1, submit_plan x1; rule check: passed; departs from ranking: no; constraints: other; fallback: no

### case_469: PASS

- **Evidence** (pass): The review correctly used delivery_2278 as the reference extract and cited the correct scope and records.
- **Reasoning** (pass): All stated numbers, rankings, and claims follow directly from the provided evidence.
- **Decision** (pass): The allocation follows the client's objective, respects the budget cap, and honors the secondary metric limit.
- Steps: 2 rounds; tools: describe_media x1, submit_plan x1; rule check: passed; departs from ranking: no; constraints: other, other, audit_floor; fallback: no

### case_470: PASS

- **Evidence** (pass): The review correctly used scope_564 records and cited the appropriate outcome and secondary metric reports.
- **Reasoning** (pass): Calculations correctly project qualifying outcomes, contribution, and incentives, following the required formulas.
- **Decision** (pass): The final decision properly leaves the budget unallocated since neither booking offers a positive net value.
- Steps: 6 rounds; tools: describe_media x2, calculate x4, check_plan x2, submit_plan x1; rule check: passed; departs from ranking: no; constraints: other, other, full_budget_alternatives, audit_floor, other; fallback: no

### case_471: PASS

- **Evidence** (pass): The recommendation properly utilizes the A/B test report, outcome records, and secondary metric reports available at the cutoff date.
- **Reasoning** (pass): The claims and calculations correctly follow from the provided test data, showing lower cost per outcome and adherence to the secondary limit.
- **Decision** (pass): The proposed allocation strictly follows the client's objective, budget caps, and secondary metric limits without violating any constraints.
- Steps: 5 rounds; tools: get_ab_test x1, describe_media x2, check_plan x1, submit_plan x1; rule check: passed; departs from ranking: no; constraints: other, audit_floor; fallback: no

### case_472: PASS

- **Evidence** (pass): The plan correctly cites the performance records and reports available at the cutoff for ad_51 across the relevant scopes.
- **Reasoning** (pass): The calculations correctly follow the delivery data and ranking to allocate the maximum allowable budget to ad_51.
- **Decision** (pass): The allocation respects the budget limit, scope caps, and satisfies the secondary metric limits while maximizing net value.
- Steps: 8 rounds; tools: describe_media x2, calculate x10, check_plan x1, submit_plan x2; rule check: passed; departs from ranking: no; constraints: other, audit_floor; fallback: no

### case_473: PASS

- **Evidence** (pass): The plan correctly cites all relevant outcome, secondary, and ad limit reports available as of the cutoff.
- **Reasoning** (pass): The numbers and claims accurately follow from the records, allocating the maximum available limit for ad_38 while respecting the zero limit for ad_37.
- **Decision** (pass): The allocation honors all eligibility rules, secondary metric limits, and ad limits, leaving the correct unallocated budget.
- Steps: 3 rounds; tools: describe_media x1, check_plan x1, submit_plan x1; rule check: passed; departs from ranking: no; constraints: shared_cap, other; fallback: no

### case_474: PASS

- **Evidence** (pass): The recommendation correctly utilized the delivery and A/B testing records from New York and cited the appropriate sources.
- **Reasoning** (pass): The projected net values, costs per outcome, and return rates align accurately with the provided metrics.
- **Decision** (pass): The allocation fully adheres to the client's budget, eligibility criteria, secondary limit, and net value objective.
- Steps: 4 rounds; tools: get_ab_test x1, describe_media x1, check_plan x1, submit_plan x1; rule check: passed; departs from ranking: no; constraints: other, min_outcomes; fallback: no

### case_477: PASS

- **Evidence** (pass): The recommendation correctly used delivery records and ad limits available at the cutoff for Seattle scope.
- **Reasoning** (pass): The projected outcome calculations and secondary rate checks for both ads follow accurately from the historical records.
- **Decision** (pass): The allocation chose the single eligible block that maximizes confirmed outcomes within the budget and uninstall ceiling.
- Steps: 5 rounds; tools: calculate x3, describe_media x2, check_plan x1, submit_plan x1; rule check: passed; departs from ranking: no; constraints: other, min_outcomes, audit_floor; fallback: no

### case_479: PASS

- **Evidence** (pass): The recommendation properly utilizes the A/B test report, delivery stats, and outcome data available at the cutoff date.
- **Reasoning** (pass): All stated numbers, costs per outcome, and secondary metric return rates accurately reflect the provided source records.
- **Decision** (pass): The proposed allocation follows the client's objective and budget constraints while satisfying all eligibility rules and secondary caps.
- Steps: 6 rounds; tools: get_ab_test x1, describe_media x1, calculate x2, check_plan x1, submit_plan x1; rule check: passed; departs from ranking: no; constraints: other; fallback: no

### case_480: PASS

- **Evidence** (pass): The recommendation properly used scope_955 records and cited available delivery, ad limit, and report sources.
- **Reasoning** (pass): The numbers and claims correctly follow from the provided records and respect the budget limit.
- **Decision** (pass): The plan aligns with the objective, respects caps, and obeys eligibility constraints.
- Steps: 5 rounds; tools: describe_media x2, check_plan x2, submit_plan x1; rule check: passed; departs from ranking: no; constraints: other; fallback: no

### case_481: PASS

- **Evidence** (pass): The recommendation properly used scope_572 and cited the correct outcome and secondary metric reports.
- **Reasoning** (pass): The stated numbers and costs correctly follow the evidence and recommendations.
- **Decision** (pass): The allocation respects the budget, objectives, secondary metric limits, and eligibility constraints.
- Steps: 1 rounds; tools: submit_plan x1; rule check: passed; departs from ranking: no; constraints: other, audit_floor, min_outcomes; fallback: no

### case_482: PASS

- **Evidence** (pass): The recommendation accurately cites delivery records, outcome reports, and ad limits available at the cutoff.
- **Reasoning** (pass): The calculated cost per outcome, secondary metrics, and unallocated budget follow correctly from the provided data.
- **Decision** (pass): The plan adheres to the client objective, budget caps, and properly follows the account note condition regarding ad_102.
- Steps: 4 rounds; tools: describe_media x2, check_plan x1, submit_plan x1; rule check: passed; departs from ranking: no; constraints: other, other; fallback: no

### case_483: PASS

- **Evidence** (pass): The review correctly utilizes delivery_2282 and identifies that it lacks outcome data to serve as a usable benchmark.
- **Reasoning** (pass): The calculated cost per outcome and secondary metric numbers accurately reflect the records for ad_67 in scope_1312.
- **Decision** (pass): The allocation respects the budget cap, eligibility rules, and secondary metric limit while optimizing for the objective.
- Steps: 3 rounds; tools: describe_media x1, check_plan x1, submit_plan x1; rule check: passed; departs from ranking: no; constraints: other; fallback: no

### case_484: PASS

- **Evidence** (pass): The evaluation accurately cited the delivery records and reports available at the cutoff.
- **Reasoning** (pass): The stated cost per outcome and secondary metric values correctly follow from the selected scope and ad variant.
- **Decision** (pass): The budget was correctly allocated to the eligible scope with the most efficient qualified delivery respecting all constraints.
- Steps: 2 rounds; tools: describe_media x1, submit_plan x1; rule check: passed; departs from ranking: no; constraints: other; fallback: no

### case_485: PASS

- **Evidence** (pass): The recommendation correctly cited delivery_2286 and other relevant reports from the evidence.
- **Reasoning** (pass): The stated numbers, costs, and outcomes correctly follow from the referenced records.
- **Decision** (pass): The plan respects the client objective, budget caps, and secondary metric limits while allocating correctly.
- Steps: 3 rounds; tools: describe_media x1, check_plan x1, submit_plan x1; rule check: passed; departs from ranking: no; constraints: other; fallback: no

### case_486: PASS

- **Evidence** (pass): The recommendation properly used scope_183 records and cited ab-test_486 and related outcome reports correctly.
- **Reasoning** (pass): The stated numbers and cost-per-outcome figures accurately reflect the provided A/B test data.
- **Decision** (pass): The allocation fully respects the budget, objective, and secondary metric limits.
- Steps: 3 rounds; tools: get_ab_test x1, describe_media x2, check_plan x1, submit_plan x1; rule check: passed; departs from ranking: no; constraints: other; fallback: no

### case_487: PASS

- **Evidence** (pass): The recommendation properly used scope_576 records, available cutoff data, and correctly cited outcome-report_2490, secondary-report_1260, and ad-limit_114.
- **Reasoning** (pass): The numbers and claims follow directly from the cited records, successfully funding ad_05 up to its limit of USD 60.0 after verifying it met the confirmed outcome threshold of at least 9 outcomes.
- **Decision** (pass): The plan follows the client objective and question constraints, respecting the ad spend cap of USD 60.0 for ad_05 and leaving the remainder unallocated due to lack of other eligible options.
- Steps: 3 rounds; tools: describe_media x1, check_plan x1, submit_plan x1; rule check: passed; departs from ranking: no; constraints: other, other, other; fallback: no

### case_488: PASS

- **Evidence** (pass): The recommendation correctly used scope_961 and records available at the cutoff, citing the appropriate delivery and limit sources.
- **Reasoning** (pass): The numbers and claims follow correctly from the evidence, allocating the exact remaining budget cap of 155.0 USD to ad_75.
- **Decision** (pass): The plan strictly adheres to the client objective, budget, caps, secondary metric limits, and eligibility criteria.
- Steps: 5 rounds; tools: describe_media x2, check_plan x2, submit_plan x1; rule check: passed; departs from ranking: no; constraints: other, other, other; fallback: no

### case_490: PASS

- **Evidence** (pass): The plan correctly references the delivery reports, ad limits, and rollout placements available as of the cutoff date.
- **Reasoning** (pass): The stated numbers and calculations properly account for the budget allocation and the minimum spend required per test arm.
- **Decision** (pass): The allocations adhere to the geographic caps, budget limits, secondary metric constraints, and client objectives.
- Steps: 5 rounds; tools: describe_media x4, calculate x2, check_plan x1, submit_plan x1; rule check: passed; departs from ranking: no; constraints: other, other; fallback: no

### case_491: PASS

- **Evidence** (pass): The recommendation properly used the records and scopes available in the evidence and cited them correctly.
- **Reasoning** (pass): The stated cost per outcome and failure rates accurately reflect the underlying delivery data.
- **Decision** (pass): The plan respects eligibility, budget caps, and the secondary metric limit while optimizing for cost per outcome.
- Steps: 3 rounds; tools: describe_media x1, check_plan x1, submit_plan x1; rule check: passed; departs from ranking: no; constraints: other, shared_cap; fallback: no

### case_492: PASS

- **Evidence** (pass): The recommendation properly references the available scopes, ad limits, and outcome reports.
- **Reasoning** (pass): The stated calculations and allocation logic match the recommendation and constraints.
- **Decision** (pass): The plan respects the budget, caps, return rate limit, and leaves unallocated budget correctly when capacity is exhausted.
- Steps: 2 rounds; tools: describe_media x1, submit_plan x1; rule check: passed; departs from ranking: no; constraints: other; fallback: no

### case_494: PASS

- **Evidence** (pass): The recommendation correctly cited delivery_2290 and the available records for scope_1318 and ad_09.
- **Reasoning** (pass): The projected outcomes and cost calculations follow logically from the provided delivery and cost records.
- **Decision** (pass): The budget allocation maximizes outcomes within the specified limits and complies with all constraints.
- Steps: 7 rounds; tools: describe_media x3, calculate x3, submit_plan x1; rule check: passed; departs from ranking: no; constraints: none listed; fallback: no

### case_495: PASS

- **Evidence** (pass): The recommendation correctly used available records and scope up to the cutoff date.
- **Reasoning** (pass): The stated numbers correctly follow the records and respect the budget and caps.
- **Decision** (pass): The plan fully aligns with the client's objective and satisfies all conditions and limits.
- Steps: 3 rounds; tools: describe_media x3, check_plan x1, submit_plan x1; rule check: passed; departs from ranking: no; constraints: shared_cap, other, other; fallback: no

### case_497: PASS

- **Evidence** (pass): The recommendation properly used scope_581 and records for ad_113 and ad_114.
- **Reasoning** (pass): The stated costs per outcome and failure rates correctly match the provided evidence and ranking.
- **Decision** (pass): Allocating the full $145 budget to ad_113 correctly follows the objective and meets the secondary metric limit.
- Steps: 3 rounds; tools: describe_media x1, check_plan x1, submit_plan x1; rule check: passed; departs from ranking: no; constraints: other, audit_floor; fallback: no

### case_498: PASS

- **Evidence** (pass): The recommendation correctly cited records and sources available at the cutoff date, including outcome and secondary reports.
- **Reasoning** (pass): The stated numbers and claims follow directly from the records, properly respecting the ad limit and outcome thresholds.
- **Decision** (pass): The plan respects the client's objective, budget constraints, caps, and secondary metric limits while correctly leaving remaining funds unallocated due to ad limits.
- Steps: 3 rounds; tools: describe_media x1, check_plan x1, submit_plan x1; rule check: passed; departs from ranking: no; constraints: min_outcomes, other; fallback: no

### case_499: PASS

- **Evidence** (pass): The evaluation correctly utilizes scope_970 and ad_41 with the records available at the cutoff.
- **Reasoning** (pass): The numbers and cost per outcome follow directly from the delivery report and recommendation.
- **Decision** (pass): The plan respects the budget, meets the secondary metric limit, and follows the client's objective.
- Steps: 2 rounds; tools: describe_media x1, submit_plan x1; rule check: passed; departs from ranking: no; constraints: other, other, audit_floor; fallback: no

### case_500: PASS

- **Evidence** (pass): The recommendation correctly uses the scopes, ad limits, and delivery records available as of the cutoff.
- **Reasoning** (pass): The numbers, allocations, and proposed test details follow logically from the provided evidence and constraints.
- **Decision** (pass): The budget allocation complies fully with the shared caps, limits, objective, and secondary metric conditions.
- Steps: 4 rounds; tools: describe_media x2, check_plan x1, submit_plan x1; rule check: passed; departs from ranking: no; constraints: shared_cap, other; fallback: no

### case_501: PASS

- **Evidence** (pass): The recommendation accurately cites delivery records, outcome counts, secondary metric reports, and A/B test results available at the cutoff.
- **Reasoning** (pass): The stated numbers, costs, and performance improvements for ad_164 versus ad_63 follow directly from the provided test and delivery records.
- **Decision** (pass): The allocation respects the client objective, budget caps, secondary metric limit, and scope eligibility rules.
- Steps: 3 rounds; tools: get_ab_test x1, describe_media x2, check_plan x1, submit_plan x1; rule check: passed; departs from ranking: no; constraints: other; fallback: no

### case_502: PASS

- **Evidence** (pass): The recommendation correctly cited delivery_2294 as having unavailable outcomes and being from an ineligible scope, and referenced outcome-report_4812 and secondary-report_2311 correctly.
- **Reasoning** (pass): The stated numbers and claims follow directly from the cited records, accurately identifying ad_01 performance in scope_1321.
- **Decision** (pass): The plan respects eligibility rules, caps, the secondary metric limit, and the client's objective by allocating the $120 budget entirely to the eligible ad_01 in scope_1321.
- Steps: 2 rounds; tools: describe_media x1, submit_plan x1; rule check: passed; departs from ranking: no; constraints: other; fallback: no

### case_503: PASS

- **Evidence** (pass): The evaluation properly utilizes the available outcome reports, secondary reports, and A/B test data for scope_246.
- **Reasoning** (pass): The numbers and claims accurately reflect the recorded performance differences between ad_186 and ad_135.
- **Decision** (pass): The plan correctly allocates the budget to the best-performing eligible ad while respecting all limits and constraints.
- Steps: 4 rounds; tools: get_ab_test x1, describe_media x1, check_plan x1, submit_plan x1; rule check: passed; departs from ranking: no; constraints: other; fallback: no

### case_505: PASS

- **Evidence** (pass): The recommendation correctly references the source reports and accurate figures for outcomes and return rates.
- **Reasoning** (pass): Calculations and rankings follow the available market data and correctly respect spending caps and budget limits.
- **Decision** (pass): The allocation honors the client's objective and constraints, funding the top-performing variants within available room.
- Steps: 3 rounds; tools: describe_media x2, check_plan x1, submit_plan x1; rule check: passed; departs from ranking: no; constraints: other, other, other; fallback: no

### case_507: PASS

- **Evidence** (pass): The recommendation correctly used the available records and scope from the evidence and cited the correct reports.
- **Reasoning** (pass): The numbers and claims correctly follow from the records, identifying ad_37 with a cost per outcome of $5.47.
- **Decision** (pass): The plan respects the client objective, eligibility, budget, and the secondary limit of an 8% invalid estimate rate.
- Steps: 2 rounds; tools: describe_media x1, submit_plan x1; rule check: passed; departs from ranking: no; constraints: other; fallback: no

### case_510: PASS

- **Evidence** (pass): The recommendation correctly cited outcome and secondary report IDs for ad_132 in scope_590.
- **Reasoning** (pass): The stated cost per outcome of 6.05 and failure rate of 8.0 percent correctly match the records in scope_590.
- **Decision** (pass): Ad ad_132 adheres to the failure rate cap of 10 percent and fully respects the shared cap and budget limits.
- Steps: 4 rounds; tools: describe_media x2, check_plan x1, submit_plan x1; rule check: passed; departs from ranking: no; constraints: other, shared_cap; fallback: no

### case_512: PASS

- **Evidence** (pass): The recommendation correctly cited the available delivery records and outcome reports up to the cutoff date.
- **Reasoning** (pass): The numbers and claims follow directly from the records, correctly identifying ad_11 as yielding higher net fulfilled featured Apple units.
- **Decision** (pass): The plan respects the client objective of maximizing confirmed outcomes, adheres to budget caps and limits, and correctly targets eligible markets.
- Steps: 7 rounds; tools: describe_media x2, check_plan x2, submit_plan x3; rule check: passed; departs from ranking: no; constraints: none listed; fallback: no

### case_513: PASS

- **Evidence** (pass): The evaluation correctly references the latest closed cancellation cohort and ad limit source records.
- **Reasoning** (pass): The stated numbers and cancellation rates follow from the source records, justifying the zero-allocation decision.
- **Decision** (pass): The decision respects the secondary metric limit failure and properly leaves the budget unallocated.
- Steps: 7 rounds; tools: describe_media x4, check_plan x1, submit_plan x2; rule check: passed; departs from ranking: yes; constraints: other; fallback: no

### case_514: PASS

- **Evidence** (pass): The recommendation correctly cited the available records and scope limits from the evidence.
- **Reasoning** (pass): The numbers and claims follow directly from the confirmed costs, return rates, and ad limits.
- **Decision** (pass): The plan respects all budget caps, eligibility constraints, and secondary metric limits.
- Steps: 2 rounds; tools: describe_media x1, submit_plan x1; rule check: passed; departs from ranking: no; constraints: other; fallback: no

### case_515: PASS

- **Evidence** (pass): The recommendation correctly cited the available delivery records, spend limits, and reports for ad_72 and ad_71 as of the cutoff date.
- **Reasoning** (pass): The stated numbers and cost-per-outcome calculations follow directly from the evidence records, and the testing plan addresses the creative question.
- **Decision** (pass): The allocation respects the $150 shared cap, meets the client objective, and stays within the secondary metric limits.
- Steps: 6 rounds; tools: describe_media x5, submit_plan x1; rule check: passed; departs from ranking: no; constraints: shared_cap, approved_creative, approved_creative, min_outcomes; fallback: no

### case_516: PASS

- **Evidence** (pass): The plan correctly uses the records from scope_1325 and cites the appropriate outcome and secondary reports.
- **Reasoning** (pass): The numbers and claims correctly follow the records and address the prompt's creative requirement.
- **Decision** (pass): The plan adheres to the placement review requirement for AirPods Max 2 creative, respects the budget cap, and meets the secondary limit.
- Steps: 4 rounds; tools: describe_media x2, submit_plan x2; rule check: passed; departs from ranking: yes; constraints: approved_creative, other; fallback: no

### case_517: PASS

- **Evidence** (pass): The evaluation correctly identifies delivery_2304 from scope_1327 as having unavailable outcomes and secondary metrics, and uses the recommendation framework for eligible scope_1328.
- **Reasoning** (pass): The text accurately cites the numbers from delivery_2301 and delivery_2302, noting the cost per outcome and secondary return rate for ad_33.
- **Decision** (pass): The allocation respects the budget of 150.0 USD, targets the only eligible scope (scope_1328), and satisfies the secondary metric constraint.
- Steps: 5 rounds; tools: describe_media x3, check_plan x1, submit_plan x1; rule check: passed; departs from ranking: no; constraints: other; fallback: no

### case_518: PASS

- **Evidence** (pass): The recommendation correctly used scope_594 and cited the appropriate outcome, secondary, and ad-limit records available at the cutoff.
- **Reasoning** (pass): All calculations for projected outcomes, incentives, contributions, and net values follow the stated formulas and match the available records.
- **Decision** (pass): The plan successfully followed the client objective to maximize net value, adhered to all budget constraints and secondary rate limits, and properly selected the option offering the larger positive contribution.
- Steps: 6 rounds; tools: describe_media x2, calculate x4, check_plan x2, submit_plan x2; rule check: passed; departs from ranking: no; constraints: single_block, full_budget_alternatives, audit_floor, min_outcomes, approved_creative, approved_creative; fallback: no

### case_519: PASS

- **Evidence** (pass): The recommendation correctly used the scope and delivery records available at the cutoff and cited them.
- **Reasoning** (pass): The stated numbers and cost-per-outcome rankings directly follow from the referenced evidence.
- **Decision** (pass): The plan respects the eligibility rules, budget caps, secondary metric limits, and client objective.
- Steps: 2 rounds; tools: describe_media x1, submit_plan x1; rule check: passed; departs from ranking: no; constraints: other, other, audit_floor; fallback: no

### case_520: PASS

- **Evidence** (pass): The recommendation accurately used the records available in scope_596 and cited the appropriate ad limits and historical delivery sources.
- **Reasoning** (pass): The math for projected outcomes follows the formula correctly, and the remaining budget calculation accurately accounts for the single chosen block.
- **Decision** (pass): The plan maximizes confirmed outcomes under the budget and respects the secondary metric limit and booking constraints.
- Steps: 5 rounds; tools: describe_media x2, calculate x1, check_plan x1, submit_plan x1; rule check: passed; departs from ranking: no; constraints: other, other, audit_floor; fallback: no

### case_521: PASS

- **Evidence** (pass): The response used the correct scope, records, and citations available at the cutoff.
- **Reasoning** (pass): The numbers and claims follow correctly from the records, identifying the lowest cost per outcome that meets the secondary limit.
- **Decision** (pass): The plan complies with the objective, budget cap, secondary metric limit, and eligibility requirements.
- Steps: 2 rounds; tools: describe_media x1, submit_plan x1; rule check: passed; departs from ranking: no; constraints: other; fallback: no

### case_522: PASS

- **Evidence** (pass): The evidence uses the correct scope and records available at the cutoff, properly citing outcome and secondary reports.
- **Reasoning** (pass): The stated numbers and claims accurately follow from the records and ad limits.
- **Decision** (pass): The plan complies with the client's objective, budget limits, ad spending caps, and the secondary metric limit while leaving unallocated funds correctly.
- Steps: 3 rounds; tools: describe_media x1, check_plan x1, submit_plan x1; rule check: passed; departs from ranking: no; constraints: shared_cap, min_outcomes, other, other; fallback: no

### case_523: PASS

- **Evidence** (pass): The response correctly uses scopes, ad limits, and delivery records available at the cutoff date.
- **Reasoning** (pass): The allocation numbers and shared cap constraints are accurately calculated and follow the provided records.
- **Decision** (pass): The proposed plan and test successfully meet the objective, respect budget caps, and properly address the creative question.
- Steps: 5 rounds; tools: describe_media x3, check_plan x2, submit_plan x2; rule check: passed; departs from ranking: yes; constraints: shared_cap, other; fallback: no

### case_525: PASS

- **Evidence** (pass): The recommendation properly uses the delivery and report records available at the cutoff date and correctly cites them.
- **Reasoning** (pass): The stated numbers and conditional creative recommendation logic follow accurately from the provided data and account rules.
- **Decision** (pass): The budget allocation and handling of the test follow the client's objective, budget caps, and specific instructions.
- Steps: 5 rounds; tools: describe_media x2, check_plan x2, submit_plan x1; rule check: passed; departs from ranking: no; constraints: shared_cap, other; fallback: no

### case_526: PASS

- **Evidence** (pass): The recommendation correctly references all relevant scopes, reports, and delivery records available as of the cutoff date.
- **Reasoning** (pass): The stated numbers, costs, and secondary metrics correctly follow from the underlying records and ranking logic.
- **Decision** (pass): The allocation fully adheres to the client's objective, market limits, budget caps, and secondary metric constraints.
- Steps: 3 rounds; tools: describe_media x2, check_plan x1, submit_plan x1; rule check: passed; departs from ranking: no; constraints: other, other; fallback: no

### case_528: PASS

- **Evidence** (pass): The recommendation correctly cited scope_211, ad_174, and the relevant outcome and secondary metric reports available at the cutoff.
- **Reasoning** (pass): The stated metrics for cost per outcome and uninstall rate match the provided evidence records accurately.
- **Decision** (pass): The plan respects the client objective, budget caps, and secondary limit while aligning with the recommendation.
- Steps: 4 rounds; tools: get_ab_test x1, describe_media x1, check_plan x1, submit_plan x1; rule check: passed; departs from ranking: no; constraints: approved_creative; fallback: no

### case_529: PASS

- **Evidence** (pass): The recommendation properly cited all necessary scope and delivery records for ad_93 within the available cutoff.
- **Reasoning** (pass): The stated cost per outcome and return rates accurately reflect the source records and correctly follow the ranking to allocate the budget.
- **Decision** (pass): The plan respects all market caps, eligibility rules, secondary metric limits, and properly leaves unallocated funds where capacity is exhausted.
- Steps: 3 rounds; tools: describe_media x1, check_plan x1, submit_plan x1; rule check: passed; departs from ranking: no; constraints: other, other; fallback: no

### case_531: PASS

- **Evidence** (pass): The recommendation correctly cited scope_219, ad_177, outcome reports, and ab-test_531.
- **Reasoning** (pass): The numbers and claims accurately follow from the A/B test results showing a reduction in cost per outcome and increased completions.
- **Decision** (pass): The plan aligns with the objective, respects the budget cap, and maintains the secondary metric within limits.
- Steps: 5 rounds; tools: describe_media x2, get_ab_test x1, check_plan x1, submit_plan x1; rule check: passed; departs from ranking: no; constraints: other; fallback: no

### case_532: PASS

- **Evidence** (pass): The recommendation properly used scope_1441 and cited the correct deliveries and outcome reports available at the cutoff.
- **Reasoning** (pass): The calculations and stated net values align directly with the projected net values provided in the underlying recommendation.
- **Decision** (pass): The allocation correctly follows the objective to maximize net value while meeting the secondary service limit constraint.
- Steps: 6 rounds; tools: describe_media x2, calculate x4, check_plan x2, submit_plan x2; rule check: passed; departs from ranking: no; constraints: other; fallback: no

### case_533: PASS

- **Evidence** (pass): The recommendation correctly used the scope records, deliveries, and ad limits available at the cutoff date and cited them properly.
- **Reasoning** (pass): The numbers and allocations follow directly from the provided recommendation and limits, and it correctly answers the question about the unapproved creative test.
- **Decision** (pass): The budget split respects the client's objective, budget caps, market eligibility, and secondary metric constraints.
- Steps: 3 rounds; tools: describe_media x2, check_plan x1, submit_plan x1; rule check: passed; departs from ranking: no; constraints: other, audit_floor; fallback: no

### case_534: PASS

- **Evidence** (pass): The recommendation correctly cited delivery_2308 as requested and accurately used the available records and scope limitations.
- **Reasoning** (pass): The numbers and claims correctly follow from the recommendation ranking and source reports, choosing the lowest cost per outcome that meets the secondary limit.
- **Decision** (pass): The plan follows the objective, respects the budget cap of $120.0 for the only eligible scope, and stays within the secondary limit.
- Steps: 2 rounds; tools: describe_media x1, submit_plan x1; rule check: passed; departs from ranking: no; constraints: other; fallback: no

### case_535: PASS

- **Evidence** (pass): The recommendation correctly used scope_605 and cited the appropriate outcome and secondary metric reports available at the cutoff.
- **Reasoning** (pass): All stated numbers, costs, and outcome counts follow directly from the records, and the minimum outcome threshold was respected.
- **Decision** (pass): The plan fully meets the objective, stays within the budget cap, respects the secondary limit, and aligns with the client's guidelines.
- Steps: 2 rounds; tools: describe_media x1, submit_plan x1; rule check: passed; departs from ranking: no; constraints: other; fallback: no

### case_536: PASS

- **Evidence** (pass): The plan correctly uses scope_1333 and delivery records from the provided data.
- **Reasoning** (pass): The stated metrics, costs per outcome, and A/B test results correctly reflect the underlying reports.
- **Decision** (pass): The allocation respects the budget cap, objective, and secondary metric constraints.
- Steps: 4 rounds; tools: describe_media x2, get_video_segments x2, get_ab_test x1, check_plan x1, submit_plan x1; rule check: passed; departs from ranking: no; constraints: other, other; fallback: no

### case_537: PASS

- **Evidence** (pass): The plan correctly references all the delivery and secondary metric reports available in the evidence.
- **Reasoning** (pass): The cost-per-outcome and secondary no-show rate calculations accurately reflect the underlying evidence.
- **Decision** (pass): The allocations adhere to the budget, market caps, secondary metric limits, and client objective.
- Steps: 3 rounds; tools: describe_media x2, submit_plan x1; rule check: passed; departs from ranking: no; constraints: other; fallback: no

### case_538: PASS

- **Evidence** (pass): The recommendation correctly used scope_999 and ad_23 records available at the cutoff.
- **Reasoning** (pass): The stated cost per outcome of 3.18 USD and secondary rate of 3.51% accurately reflect the evidence for ad_23 in scope_999.
- **Decision** (pass): The allocation respects the budget, eligibility rules, and secondary metric limits while optimizing for cost per outcome.
- Steps: 2 rounds; tools: check_plan x1, submit_plan x1; rule check: passed; departs from ranking: no; constraints: other, other, other; fallback: no

### case_539: PASS

- **Evidence** (pass): The recommendation correctly cited the records from scope_127, delivery_524, and ab-test_539 available at the cutoff.
- **Reasoning** (pass): The stated numbers for outcomes, cost per outcome, and secondary metrics accurately follow from the provided reports and test results.
- **Decision** (pass): The budget was correctly allocated to ad_143 based on the objective and eligibility constraints while meeting the secondary metric limit.
- Steps: 5 rounds; tools: describe_media x2, get_ab_test x1, check_plan x1, submit_plan x1; rule check: passed; departs from ranking: no; constraints: other; fallback: no

### case_541: PASS

- **Evidence** (pass): The recommendation properly cited delivery reports and scope details available at the cutoff.
- **Reasoning** (pass): The stated numbers and comparisons follow directly from the provided records.
- **Decision** (pass): The budget allocation correctly targets the best performing eligible ad within the specified caps and constraints.
- Steps: 3 rounds; tools: get_ab_test x1, describe_media x2, check_plan x1, submit_plan x1; rule check: passed; departs from ranking: no; constraints: other; fallback: no

### case_542: PASS

- **Evidence** (pass): The evaluation correctly utilizes scope_606 and cites the confirmed outcome and secondary reports for ad_108 and ad_107 available at the cutoff.
- **Reasoning** (pass): The metrics and filtering are correctly applied, identifying that ad_107 fails the secondary limit while ad_108 meets it with a 0.0% misrouting rate.
- **Decision** (pass): The plan appropriately allocates the full budget to ad_108, satisfying the objective, budget constraints, and the secondary limit cap of 2%.
- Steps: 3 rounds; tools: describe_media x1, check_plan x1, submit_plan x1; rule check: passed; departs from ranking: no; constraints: other, audit_floor; fallback: no

### case_543: PASS

- **Evidence** (pass): The recommendation correctly uses the scope records and cutoff dates available in the evidence.
- **Reasoning** (pass): All numbers, cost per outcome calculations, and secondary metric limits follow directly from the provided records.
- **Decision** (pass): The plan fully complies with the client's objective, budget limits, and eligibility constraints.
- Steps: 2 rounds; tools: describe_media x1, submit_plan x1; rule check: passed; departs from ranking: no; constraints: other; fallback: no

### case_544: PASS

- **Evidence** (pass): The recommendation correctly used the scope and records available at the cutoff and cited the proper sources.
- **Reasoning** (pass): The stated numbers, costs, and return rates directly follow from the provided evidence records.
- **Decision** (pass): The plan follows the objective, respects budget constraints, and properly allocates the maximum allowed spend to the eligible ad.
- Steps: 3 rounds; tools: describe_media x1, check_plan x1, submit_plan x1; rule check: passed; departs from ranking: no; constraints: other; fallback: no

### case_545: PASS

- **Evidence** (pass): The recommendation correctly cited the available records and reports within the specified scope.
- **Reasoning** (pass): The numbers and claims are consistent with the referenced evidence, respecting the ad limit and outcome requirements.
- **Decision** (pass): The plan respects the budget cap, eligibility limits, and secondary metric threshold, correctly leaving unallocated funds due to the ad spending ceiling.
- Steps: 2 rounds; tools: describe_media x1, submit_plan x1; rule check: passed; departs from ranking: no; constraints: other; fallback: no

### case_546: PASS

- **Evidence** (pass): The recommendation properly uses the scope and records available at the cutoff, citing the correct reports and limits.
- **Reasoning** (pass): All numbers, cost-per-outcome values, and secondary metric compliance follow logically from the provided delivery records.
- **Decision** (pass): The allocation perfectly respects the client's objective, budget caps, market eligibility, and secondary metric limits.
- Steps: 3 rounds; tools: describe_media x1, check_plan x1, submit_plan x1; rule check: passed; departs from ranking: no; constraints: other; fallback: no

### case_547: PASS

- **Evidence** (pass): The plan correctly references the delivery records and outcome reports for scope_1011 and ad_124.
- **Reasoning** (pass): The cost per outcome, return rate, and projected net value calculations match the provided evidence and ranking.
- **Decision** (pass): The allocation follows the client's objective, respects the scope eligibility and budget cap, and meets the secondary metric limit.
- Steps: 4 rounds; tools: describe_media x1, calculate x2, submit_plan x1; rule check: passed; departs from ranking: no; constraints: other, other; fallback: no

### case_548: PASS

- **Evidence** (pass): The recommendation correctly used scope_609 records available at the cutoff and cited the right evidence sources.
- **Reasoning** (pass): The stated numbers and claims accurately follow from the records, picking the lowest cost per outcome that meets the secondary limit.
- **Decision** (pass): The plan respects eligibility, budget, caps, and the secondary metric limit while adhering to the client's objective.
- Steps: 3 rounds; tools: describe_media x1, check_plan x1, submit_plan x1; rule check: passed; departs from ranking: no; constraints: other; fallback: no

### case_550: PASS

- **Evidence** (pass): The report accurately utilizes the correct scope, records, and cutoff dates provided in the evidence.
- **Reasoning** (pass): The stated numbers, outcomes, and cost metrics correctly follow from the A/B test results and delivery reports.
- **Decision** (pass): The allocation respects the budget constraints, eligibility, and secondary metric limit while fulfilling the objective.
- Steps: 3 rounds; tools: get_ab_test x1, describe_media x1, check_plan x1, submit_plan x1; rule check: passed; departs from ranking: no; constraints: other; fallback: no

### case_551: PASS

- **Evidence** (pass): The recommendation properly utilizes the delivery reports and records from scope_613 available at the cutoff date.
- **Reasoning** (pass): The numbers and claims correctly follow from the records, identifying ad_136 as meeting the secondary limit while ad_135 fails.
- **Decision** (pass): The plan follows the objective of cost per outcome within the budget and respects the secondary metric limit and scope eligibility.
- Steps: 3 rounds; tools: describe_media x1, check_plan x1, submit_plan x1; rule check: passed; departs from ranking: no; constraints: other, other, other; fallback: no

### case_552: PASS

- **Evidence** (pass): The recommendation correctly cited the delivery reports and ad limits available at the cutoff.
- **Reasoning** (pass): The stated metrics and cost-per-outcome numbers correctly match the delivery data and ranking.
- **Decision** (pass): The allocations follow the client objectives, adhere to the budget caps, and respect secondary metric limits.
- Steps: 4 rounds; tools: describe_media x2, check_plan x1, submit_plan x1; rule check: passed; departs from ranking: no; constraints: other; fallback: no

### case_553: PASS

- **Evidence** (pass): The recommendation correctly used scope_615 and cited delivery_1251 for ad_139 along with its outcome and secondary reports.
- **Reasoning** (pass): The stated cost per outcome of $4.60 and secondary metric failure rate of 12.0% are accurate, and ad_139 properly ranks first based on cost among eligible ads meeting the secondary limit.
- **Decision** (pass): Allocating the full $130 budget to ad_139 correctly matches the objective, respects the secondary limit of 12.0%, and complies with the scope cap.
- Steps: 3 rounds; tools: describe_media x1, check_plan x1, submit_plan x1; rule check: passed; departs from ranking: no; constraints: other, shared_cap; fallback: no

### case_554: PASS

- **Evidence** (pass): The recommendation properly used scope_617 and cited the correct outcome and secondary reports for ad_114.
- **Reasoning** (pass): The calculations accurately follow the delivery metrics, picking the lowest cost per outcome that meets the secondary limit.
- **Decision** (pass): The budget allocation strictly complies with the eligible scope, budget limit, and secondary metric constraints.
- Steps: 3 rounds; tools: describe_media x1, check_plan x1, submit_plan x1; rule check: passed; departs from ranking: no; constraints: other; fallback: no

### case_555: PASS

- **Evidence** (pass): The recommendation accurately uses scope_619 and references the correct delivery records and ad limits available at the cutoff.
- **Reasoning** (pass): The stated numbers correctly follow from the reports, respecting the ad limit for ad_64 and excluding ad_63 due to pending outcomes.
- **Decision** (pass): The allocation follows the client's objective within budget constraints and correctly leaves the remaining funds unallocated due to ad limits and eligibility requirements.
- Steps: 3 rounds; tools: describe_media x1, check_plan x1, submit_plan x1; rule check: passed; departs from ranking: no; constraints: other, other, other; fallback: no

### case_556: PASS WITH NOTES

- **Evidence** (pass): The recommendation correctly used the scope and delivery records available in the evidence.
- **Reasoning** (pass): All stated numbers and cost-per-outcome claims accurately reflect the underlying data and respect secondary metric limits.
- **Decision** (pass): The allocation plan follows the client's objective, budget limits, and market eligibility rules.
- Code note: evidence_refs_json: missing detail
- Steps: 4 rounds; tools: describe_media x2, check_plan x1, submit_plan x1; rule check: passed; departs from ranking: no; constraints: other, audit_floor; fallback: no

### case_557: PASS

- **Evidence** (pass): The plan correctly uses the records for scope_1017 and scope_1018 available at the cutoff and cites the appropriate reports.
- **Reasoning** (pass): The numbers and claims follow directly from the provided records and correctly account for the ad limits.
- **Decision** (pass): The allocation follows the client's objective, respects the budget constraints, and leaves the remaining funds unallocated due to zero capacity on the other ad.
- Steps: 3 rounds; tools: describe_media x1, check_plan x1, submit_plan x1; rule check: passed; departs from ranking: no; constraints: other; fallback: no

### case_559: PASS

- **Evidence** (pass): The recommendation properly utilizes the scope records, available cutoff data, and cites all relevant sources.
- **Reasoning** (pass): The numbers and claims follow logically from the cited records, accurately accounting for spend caps and outcome minimums.
- **Decision** (pass): The plan respects the client's objective, budget caps, secondary metric limits, and eligibility criteria correctly.
- Steps: 7 rounds; tools: describe_media x1, check_plan x1, submit_plan x2, calculate x3; rule check: passed; departs from ranking: no; constraints: shared_cap, min_outcomes, other; fallback: no

### case_561: PASS

- **Evidence** (pass): The review correctly cites the A/B report records and outcome metrics available at the cutoff.
- **Reasoning** (pass): The stated numbers and findings logically follow from the test records.
- **Decision** (pass): The plan appropriately follows the client objective and constraints by withholding the creative edit until secondary metrics settle.
- Steps: 6 rounds; tools: get_ab_test x1, describe_media x2, check_plan x2, submit_plan x1; rule check: passed; departs from ranking: no; constraints: other, other; fallback: no

### case_562: PASS

- **Evidence** (pass): The recommendation correctly cited scope_623 and ad_54 records available in the evidence.
- **Reasoning** (pass): The calculations and ranking follow the evidence, placing ad_54 ahead of ad_55 due to a lower cost per outcome.
- **Decision** (pass): The plan respects the client's objective, budget, eligibility, and secondary metric limit of <= 20.0%.
- Steps: 2 rounds; tools: describe_media x1, submit_plan x1; rule check: passed; departs from ranking: no; constraints: min_outcomes; fallback: no

### case_565: PASS WITH NOTES

- **Evidence** (pass): The plan correctly references the scope, deliveries, and A/B test records available at the cutoff.
- **Reasoning** (pass): The pooled numbers, costs, and failure rates match the underlying delivery records and correctly compute the outcomes.
- **Decision** (pass): The allocation fully respects the budget, eligibility, objective, and secondary limit.
- Code note: evidence_refs_json: missing detail
- Steps: 4 rounds; tools: describe_media x1, get_ab_test x1, check_plan x1, submit_plan x1; rule check: passed; departs from ranking: no; constraints: other, audit_floor; fallback: no

### case_567: PASS

- **Evidence** (pass): The recommendation properly uses the scope, records, and cutoff dates available in the evidence.
- **Reasoning** (pass): The numbers and claims correctly follow from the provided reports and ad limit constraints.
- **Decision** (pass): The allocation accurately aligns with the client's objective, budget constraints, and eligibility limits.
- Steps: 3 rounds; tools: describe_media x2, check_plan x1, submit_plan x1; rule check: passed; departs from ranking: no; constraints: other, other; fallback: no

### case_568: PASS

- **Evidence** (pass): The plan uses the correct scope, records, and citation available at the cutoff.
- **Reasoning** (pass): The stated numbers and calculations follow accurately from the provided evidence and ranking.
- **Decision** (pass): The allocation respects the budget, client objective, and secondary metric limits.
- Steps: 2 rounds; tools: describe_media x1, submit_plan x1; rule check: passed; departs from ranking: no; constraints: other, audit_floor; fallback: no

### case_569: PASS

- **Evidence** (pass): The recommendation correctly cited scope_1444 and delivery reports for ad_50 and ad_51 available at the cutoff.
- **Reasoning** (pass): The calculation correctly accounts for the signed contribution values per unit, ranking ad_51 above ad_50 as projected in the recommendation.
- **Decision** (pass): The allocation fully utilizes the $125 budget for ad_51 within scope_1444 while respecting the late gift delivery rate limit.
- Steps: 3 rounds; tools: describe_media x2, check_plan x1, submit_plan x1; rule check: passed; departs from ranking: no; constraints: other; fallback: no

### case_570: PASS

- **Evidence** (pass): The recommendation correctly used the scope and records available for Seattle and cited the proper ad limits and reports.
- **Reasoning** (pass): The stated numbers and choice of ad_12 over ad_13 logically follow from the records and match the placement note for a caption-only asset.
- **Decision** (pass): The plan fully respects the budget, client objective, eligibility rules, and secondary metric limits.
- Steps: 3 rounds; tools: describe_media x2, check_plan x1, submit_plan x1; rule check: passed; departs from ranking: no; constraints: other; fallback: no

### case_571: PASS

- **Evidence** (pass): The plan correctly uses the records available at the cutoff and cites the appropriate outcome reports and ad limits.
- **Reasoning** (pass): The numbers and claims correctly follow the evidence, including the zero settled count for ad_21 and the valid cost per outcome for ad_23.
- **Decision** (pass): The plan follows the objective, respects eligibility and caps, and correctly triggers the follow-up test for ad_21 per the account note.
- Steps: 5 rounds; tools: calculate x2, check_plan x2, submit_plan x1; rule check: passed; departs from ranking: no; constraints: other; fallback: no

### case_572: PASS

- **Evidence** (pass): The recommendation properly used scope_1337 and ad_131 from the available records.
- **Reasoning** (pass): The numbers and calculations accurately reflect the source data and respect the secondary limit.
- **Decision** (pass): The budget allocation adheres to the client objective, constraints, and eligibility rules.
- Steps: 5 rounds; tools: describe_media x3, check_plan x1, submit_plan x1; rule check: passed; departs from ranking: no; constraints: other; fallback: no

### case_573: PASS

- **Evidence** (pass): The analysis correctly references delivery_2321 to show that it lacks a settled outcome report and therefore cannot serve as a usable benchmark.
- **Reasoning** (pass): The budget allocation aligns precisely with the available data and rankings for scope_1340, meeting all secondary metric limits.
- **Decision** (pass): The allocation respects the budget cap, eligibility rules, and objective constraints completely.
- Steps: 3 rounds; tools: describe_media x1, check_plan x1, submit_plan x1; rule check: passed; departs from ranking: no; constraints: other, other; fallback: no

### case_574: PASS

- **Evidence** (pass): The plan correctly utilized the scope, records, and citation references available at the cutoff.
- **Reasoning** (pass): The stated numbers, costs per outcome, and secondary metric compliance logically follow from the referenced evidence.
- **Decision** (pass): The allocation respects the client's budget, eligibility, caps, and secondary metric limit without exceeding constraints.
- Steps: 4 rounds; tools: describe_media x3, check_plan x1, submit_plan x1; rule check: passed; departs from ranking: no; constraints: other; fallback: no

### case_575: PASS

- **Evidence** (pass): The plan correctly uses the delivery records and ad limits available at the cutoff and cites them appropriately.
- **Reasoning** (pass): The stated metrics, cost per outcome, and return rates accurately follow from the referenced delivery records.
- **Decision** (pass): The budget allocation follows the client objective and correctly respects market caps, eligibility, and return rate limits.
- Steps: 5 rounds; tools: describe_media x3, check_plan x1, submit_plan x1; rule check: passed; departs from ranking: no; constraints: other; fallback: no

### case_576: PASS

- **Evidence** (pass): The plan correctly uses the records available at the cutoff and cites the appropriate ad limits and reports.
- **Reasoning** (pass): The numbers and claims correctly follow the evidence, properly addressing the ad limits and unallocated budget.
- **Decision** (pass): The allocation follows the client objective, respects the caps and ad limits, and properly leaves unallocated budget where capacity is restricted.
- Steps: 1 rounds; tools: submit_plan x1; rule check: passed; departs from ranking: no; constraints: other, audit_floor; fallback: no

### case_577: PASS

- **Evidence** (pass): The recommendation correctly used scope_630 and cited records from the available delivery and outcome reports.
- **Reasoning** (pass): The numbers and claims follow directly from the provided recommendation and underlying records.
- **Decision** (pass): The plan fully complies with the client's objective, budget caps, and secondary metric limit.
- Steps: 3 rounds; tools: describe_media x1, check_plan x1, submit_plan x1; rule check: passed; departs from ranking: no; constraints: other; fallback: no

### case_578: PASS

- **Evidence** (pass): The recommendation properly cited the delivery and outcome report records available as of the cutoff date.
- **Reasoning** (pass): The calculations and stated numbers correctly follow from the referenced evidence and ranking criteria.
- **Decision** (pass): The plan respects the client objective, budget caps, secondary metric limit, and the account note condition.
- Steps: 4 rounds; tools: describe_media x2, check_plan x1, submit_plan x1; rule check: passed; departs from ranking: no; constraints: shared_cap, min_outcomes, approved_creative, other; fallback: no

### case_579: PASS

- **Evidence** (pass): The recommendation correctly scoped to scope_1342, utilized available records for ad_210 and ad_211, and properly cited the respective delivery and secondary report sources.
- **Reasoning** (pass): The stated numbers correctly reflect the completed test arm metrics from the evidence, and the proposed test addresses the necessary creative variation while maintaining constraints.
- **Decision** (pass): The allocation respects the budget cap, objective, secondary limit, and accurately selects the top-performing ad variant.
- Steps: 3 rounds; tools: describe_media x2, get_ab_test x1, check_plan x1, submit_plan x1; rule check: passed; departs from ranking: no; constraints: other, other, other; fallback: no

### case_580: PASS

- **Evidence** (pass): The recommendation properly referenced scope_634 and outcome/secondary reports for ad_82 available at cutoff.
- **Reasoning** (pass): The stated cost per outcome and substitution rates correctly reflect the underlying evidence records.
- **Decision** (pass): The allocation respects the budget of $160, the secondary substitution limit of 10%, and selects the eligible ad correctly.
- Steps: 2 rounds; tools: describe_media x1, submit_plan x1; rule check: passed; departs from ranking: no; constraints: min_outcomes; fallback: no

### case_581: PASS

- **Evidence** (pass): The plan correctly scopes the budget to scope_1344 and uses the available records for ad_67.
- **Reasoning** (pass): The stated cost per outcome and secondary metric rate follow directly from the delivery reports.
- **Decision** (pass): The allocation respects the scope eligibility, maximum spend, and secondary limit.
- Steps: 4 rounds; tools: describe_media x2, check_plan x1, submit_plan x1; rule check: passed; departs from ranking: no; constraints: other, min_outcomes; fallback: no

### case_582: PASS

- **Evidence** (pass): The review correctly identified delivery_2331 as an ineligible past extract and utilized the appropriate scope records available at the cutoff.
- **Reasoning** (pass): The stated cost per outcome and secondary metric numbers follow directly from the delivery records and match the recommendation ranking.
- **Decision** (pass): The allocation fully respects the client objective, budget caps, and the secondary metric limit.
- Steps: 3 rounds; tools: describe_media x1, check_plan x1, submit_plan x1; rule check: passed; departs from ranking: no; constraints: other; fallback: no

### case_584: PASS

- **Evidence** (pass): The recommendation correctly uses scope and record details available in the evidence.
- **Reasoning** (pass): The stated numbers and calculations follow directly from the provided delivery and performance records.
- **Decision** (pass): The plan follows the objective, respects budget caps and secondary limits, and allocates funds according to available room.
- Steps: 3 rounds; tools: describe_media x1, check_plan x1, submit_plan x1; rule check: passed; departs from ranking: no; constraints: other, other; fallback: no

### case_585: PASS

- **Evidence** (pass): The plan correctly uses the approved scope and records available at the cutoff and cites them accurately.
- **Reasoning** (pass): The stated numbers, rankings, and allocations follow correctly from the recommendation and underlying records.
- **Decision** (pass): The plan complies with the objective, budget limits, market caps, and secondary metric constraints.
- Steps: 6 rounds; tools: describe_media x2, check_plan x2, submit_plan x3; rule check: passed; departs from ranking: no; constraints: other; fallback: no

### case_586: PASS

- **Evidence** (pass): The recommendation properly used scope_638 within Greater London and cited the correct ad limits, delivery reports, and secondary reports available at the cutoff.
- **Reasoning** (pass): The projected outcome calculations for both ad variants followed the specified formula, correctly scaling historical spend and outcomes by the quoted budget and rounding down.
- **Decision** (pass): The plan selected the ad yielding the higher qualifying count while respecting the budget, no-show ceiling, and single-booking constraints.
- Steps: 4 rounds; tools: calculate x4, describe_media x2, check_plan x1, submit_plan x1; rule check: passed; departs from ranking: no; constraints: other, other, other, audit_floor; fallback: no

### case_587: PASS

- **Evidence** (pass): The recommendation correctly identified delivery_2335 as having unavailable status and cited the correct alternative records.
- **Reasoning** (pass): The numbers, ranking, and eligibility checks follow accurately from the provided evidence.
- **Decision** (pass): The plan respects the client objective, budget caps, eligibility criteria, and secondary metric limits.
- Steps: 1 rounds; tools: submit_plan x1; rule check: passed; departs from ranking: no; constraints: other; fallback: no

### case_588: PASS

- **Evidence** (pass): The review correctly cites scope_1353, the available records at cutoff, and ad limits restricting the placement.
- **Reasoning** (pass): All stated numbers, outcomes, costs, and return rates accurately reflect the provided records and AB test findings.
- **Decision** (pass): The allocation correctly honors the retailer inventory reservation and trafficking handoffs by selecting ad_218 while meeting all budget caps and secondary metric limits.
- Steps: 4 rounds; tools: describe_media x2, get_ab_test x1, check_plan x1, submit_plan x2; rule check: passed; departs from ranking: yes; constraints: other, other, other; fallback: no

### case_589: PASS

- **Evidence** (pass): The plan correctly uses scope_1037 and ad_50 as supported by the provided records and recommendation.
- **Reasoning** (pass): The stated metrics, costs, and projected net values follow directly from the evidence report.
- **Decision** (pass): The allocation respects the budget cap, eligibility, and secondary metric constraints.
- Steps: 3 rounds; tools: describe_media x2, check_plan x1, submit_plan x1; rule check: passed; departs from ranking: no; constraints: other, other, other, other, other; fallback: no

### case_590: PASS

- **Evidence** (pass): The recommendation properly used scope_640 records available at the cutoff and cited the outcome and secondary reports.
- **Reasoning** (pass): The stated cost per outcome and secondary failure rates correctly match the evidence for ad_131 and ad_132.
- **Decision** (pass): Ad ad_131 correctly wins the allocation by offering the lowest cost per outcome while fully meeting the secondary failure rate limit of 10% and respecting the scope budget cap.
- Steps: 3 rounds; tools: describe_media x1, check_plan x1, submit_plan x1; rule check: passed; departs from ranking: no; constraints: other, min_outcomes; fallback: no

### case_591: PASS

- **Evidence** (pass): The recommendation correctly cited all necessary scopes, delivery records, and outcome reports available at the cutoff.
- **Reasoning** (pass): The stated numbers and calculations correctly follow from the records, identifying ad_124 as the top performer based on cost per outcome and return rates.
- **Decision** (pass): The allocation respects budget limits, eligibility, secondary metric constraints, and fully adheres to the client objective.
- Steps: 4 rounds; tools: describe_media x1, check_plan x2, submit_plan x1; rule check: passed; departs from ranking: no; constraints: audit_floor; fallback: no

### case_592: PASS

- **Evidence** (pass): The recommendation properly uses the mature evidence, scope records, and signed placement limits available at the cutoff.
- **Reasoning** (pass): The stated numbers, budget calculations, and test arm split follow the records and respect the minimum media cost per arm.
- **Decision** (pass): The plan aligns with the client's cost-per-outcome objective, follows all region and cap constraints, and respects the secondary limit.
- Steps: 6 rounds; tools: describe_media x2, check_plan x2, submit_plan x2, calculate x1; rule check: passed; departs from ranking: no; constraints: other, other, other; fallback: no

### case_593: PASS

- **Evidence** (pass): The recommendation properly uses the correct scope, records, and citation as available at the cutoff.
- **Reasoning** (pass): The stated numbers correctly reflect the evidence for cost per outcome and secondary metric limits.
- **Decision** (pass): The allocation strictly adheres to the client objective, budget caps, and secondary metric threshold.
- Steps: 3 rounds; tools: describe_media x1, check_plan x1, submit_plan x1; rule check: passed; departs from ranking: no; constraints: other; fallback: no

### case_595: PASS

- **Evidence** (pass): The plan correctly references delivery records and outcome reports available at the cutoff.
- **Reasoning** (pass): The stated numbers and cost per outcome align correctly with the provided records.
- **Decision** (pass): The allocation respects the budget cap, eligibility, and secondary metric limits.
- Steps: 3 rounds; tools: describe_media x1, submit_plan x2; rule check: passed; departs from ranking: no; constraints: other; fallback: no

### case_596: PASS WITH NOTES

- **Evidence** (pass): The recommendation properly utilizes the delivery reports and outcome metrics available for scope_162.
- **Reasoning** (pass): Calculations and rankings follow the recorded cost per outcome and secondary return rates.
- **Decision** (pass): The allocation respects the specified budget, eligibility, and secondary limit requirements.
- Code note: A completed test is available and the question asks about it, but get_ab_test was not called.
- Steps: 4 rounds; tools: describe_media x2, check_plan x1, submit_plan x1; rule check: passed; departs from ranking: no; constraints: other, other; fallback: no

### case_597: PASS

- **Evidence** (pass): The review correctly used scope_642 and cited delivery records delivery_1294 and ad limit ad-limit_125 available at the cutoff.
- **Reasoning** (pass): The claimed numbers and calculations follow logically from the provided delivery data and ad limits.
- **Decision** (pass): The plan respects all budget constraints, eligibility rules, spending caps, and secondary metric limits.
- Steps: 5 rounds; tools: describe_media x3, check_plan x1, submit_plan x1; rule check: passed; departs from ranking: no; constraints: other, other; fallback: no

### case_598: PASS

- **Evidence** (pass): The recommendation correctly cites the delivery records and caps for Mumbai and Delhi NCR available at the cutoff.
- **Reasoning** (pass): Calculations for rollout allocations, test costs, and remaining budget correctly follow the provided rules and constraints.
- **Decision** (pass): The plan successfully adheres to the objective, budget limits, secondary metric thresholds, and test slot requirements.
- Steps: 8 rounds; tools: describe_media x4, check_plan x1, submit_plan x2, calculate x2; rule check: passed; departs from ranking: no; constraints: other, other, other, audit_floor; fallback: no

### case_599: PASS

- **Evidence** (pass): The review correctly used the available records and cited the appropriate reports for ad_58 in scope_1358.
- **Reasoning** (pass): The calculations, ranking, and compliance with the secondary metric limit follow correctly from the provided data.
- **Decision** (pass): The allocation respects the budget, client objective, and placement approval requirements regarding calendar-first text proof with no checklist.
- Steps: 3 rounds; tools: describe_media x2, submit_plan x2; rule check: passed; departs from ranking: no; constraints: other; fallback: no

### case_600: PASS

- **Evidence** (pass): The recommendation properly used the scope records, deliveries, and ad limits available at the cutoff.
- **Reasoning** (pass): The numbers and allocations directly follow the recommendation and adhere to the budget, limits, and cost metrics.
- **Decision** (pass): The plan respects the client objective, budget constraints, caps, secondary metric limits, and correctly excludes the pending creative test from today's spend.
- Steps: 3 rounds; tools: describe_media x3, check_plan x1, submit_plan x1; rule check: passed; departs from ranking: no; constraints: other, other, other, other; fallback: no

### case_601: PASS

- **Evidence** (pass): The recommendation correctly used delivery_2348 and scope_1361 records available at cutoff and cited them appropriately.
- **Reasoning** (pass): All stated numbers, costs, and creative inspiration follow directly from the provided evidence records.
- **Decision** (pass): The allocation respects the budget, caps, secondary metric limit, and client objective.
- Steps: 4 rounds; tools: describe_media x2, check_plan x1, submit_plan x1; rule check: passed; departs from ranking: no; constraints: other, shared_cap; fallback: no

### case_602: PASS

- **Evidence** (pass): The recommendation correctly used scope_1047 and ad_131 based on the available records at the cutoff and cited the correct reports.
- **Reasoning** (pass): The stated cost per outcome and failure rate correctly reflect the records for scope_1047 and ad_131, matching the budget constraints.
- **Decision** (pass): The plan follows the client's objective of cost_per_outcome, respects eligibility and max spend, and stays within the secondary metric limit.
- Steps: 3 rounds; tools: describe_media x1, check_plan x1, submit_plan x1; rule check: passed; departs from ranking: no; constraints: other, other; fallback: no

### case_603: PASS

- **Evidence** (pass): The recommendation correctly used the scope and records available at the cutoff and cited the proper reports.
- **Reasoning** (pass): The stated numbers, costs, and outcomes correctly follow from the records and match the recommendation ranking.
- **Decision** (pass): The plan follows the client's objective of cost_per_outcome, respects eligibility constraints, caps, and secondary metric limits.
- Steps: 3 rounds; tools: describe_media x1, check_plan x1, submit_plan x1; rule check: passed; departs from ranking: no; constraints: other; fallback: no

### case_604: PASS

- **Evidence** (pass): The evidence correctly uses scope_644 and the appropriate outcome and secondary report records.
- **Reasoning** (pass): The numbers and claims correctly follow from the records and accurately answer the user question.
- **Decision** (pass): The plan respects all eligibility rules, constraints, secondary limits, and allocates the full budget correctly.
- Steps: 4 rounds; tools: describe_media x2, check_plan x1, submit_plan x1; rule check: passed; departs from ranking: no; constraints: other, other, other; fallback: no

### case_605: PASS

- **Evidence** (pass): The recommendation correctly uses scope and delivery records available at the cutoff and cites them accurately.
- **Reasoning** (pass): All stated numbers and claims follow directly from the cited delivery and outcome reports.
- **Decision** (pass): The allocation properly follows the client's objective, respects all scope caps and secondary metric limits, and leaves remaining budget unallocated correctly.
- Steps: 4 rounds; tools: describe_media x2, check_plan x1, submit_plan x1; rule check: passed; departs from ranking: no; constraints: other, other; fallback: no

### case_606: PASS

- **Evidence** (pass): The review correctly identifies delivery_2352 as coming from an ineligible scope with no settled outcome report.
- **Reasoning** (pass): The stated numbers and claims follow directly from the provided recommendation and report records.
- **Decision** (pass): The plan respects eligibility, budget caps, and secondary metric limits while allocating fully to the best performing eligible ad.
- Steps: 3 rounds; tools: describe_media x1, check_plan x1, submit_plan x1; rule check: passed; departs from ranking: no; constraints: other; fallback: no

### case_607: PASS

- **Evidence** (pass): The recommendation properly used delivery_2356 as the reference extract and cited the correct scope and report records.
- **Reasoning** (pass): The stated numbers and claims correctly follow from the records, noting that delivery_2356 lacks usable quantitative metrics.
- **Decision** (pass): The plan correctly allocates the budget to the eligible scope respecting caps, limits, and the secondary metric condition.
- Steps: 3 rounds; tools: describe_media x1, check_plan x1, submit_plan x1; rule check: passed; departs from ranking: no; constraints: other, other; fallback: no

### case_608: PASS

- **Evidence** (pass): The recommendation correctly used the scope and records available at the cutoff and cited the right source reports.
- **Reasoning** (pass): The stated numbers correctly follow from the delivery records and align with the ranking for cost per outcome.
- **Decision** (pass): The plan follows the objective, stays within the specified budget cap for scope_1056, respects eligibility, and keeps the secondary metric below the limit.
- Steps: 3 rounds; tools: describe_media x1, check_plan x1, submit_plan x1; rule check: passed; departs from ranking: no; constraints: other, other, other; fallback: no

### case_609: PASS

- **Evidence** (pass): The recommendation properly utilizes the exact records from scope_646 and ad_140 available at the cutoff date.
- **Reasoning** (pass): The stated numbers correctly reflect the outcome report and secondary metrics, and the remaining budget correctly accounts for ad caps.
- **Decision** (pass): The plan respects the spending cap, eligibility, secondary metric limit, and the condition requiring at least 10 confirmed outcomes.
- Steps: 3 rounds; tools: describe_media x1, check_plan x1, submit_plan x1; rule check: passed; departs from ranking: no; constraints: other, other, other, other; fallback: no

### case_610: PASS WITH NOTES

- **Evidence** (pass): The plan correctly references scope_1369 and delivery records for ad_123 available at the cutoff.
- **Reasoning** (pass): The stated net value, budget, and performance metrics properly follow from the underlying records.
- **Decision** (pass): The recommendation satisfies the client's objective and accommodates the creative adjustment while adhering to all constraints.
- Code note: ad_182 in scope_1369: no secondary result available at as_of
- Code note: Metric for ad_182 in scope_1369: no delivery of that ad there
- Steps: 8 rounds; tools: describe_media x3, calculate x3, submit_plan x2; rule check: passed; departs from ranking: yes; constraints: other; fallback: no

### case_611: PASS

- **Evidence** (pass): The recommendation correctly cited the records and scope matching the eligibility and cutoff criteria.
- **Reasoning** (pass): The numbers and rankings follow directly from the outcome and secondary report data provided in the evidence.
- **Decision** (pass): The plan successfully meets the client's objective, respects the budget cap, and honors the secondary metric limit.
- Steps: 3 rounds; tools: describe_media x1, check_plan x1, submit_plan x1; rule check: passed; departs from ranking: no; constraints: other, other; fallback: no

### case_612: PASS

- **Evidence** (pass): The recommendation correctly cited scope_1371, ad-limit_802, outcome-report_5229, and secondary-report_2372 from available cutoff records.
- **Reasoning** (pass): The stated outcome numbers and cost calculations match the historical delivery and A/B test data for ad_197 and ad_196.
- **Decision** (pass): Allocating the full $145.00 budget to ad_197 follows the objective of minimizing cost per outcome while respecting eligibility and caps.
- Steps: 2 rounds; tools: describe_media x2, get_ab_test x1, get_video_segments x2, submit_plan x1; rule check: passed; departs from ranking: no; constraints: other, other, shared_cap; fallback: no

### case_613: PASS

- **Evidence** (pass): The plan correctly references the A/B test ab-test_613 and outcome reports for scope_225 available at the cutoff.
- **Reasoning** (pass): The numbers and performance claims correctly reflect the A/B test results comparing ad_113 and ad_180.
- **Decision** (pass): The allocation perfectly follows the recommendation to allocate the available budget to ad_180 in the eligible scope_225 while respecting the secondary metric limit.
- Steps: 3 rounds; tools: get_ab_test x1, describe_media x2, check_plan x1, submit_plan x1; rule check: passed; departs from ranking: no; constraints: min_outcomes; fallback: no

### case_614: PASS

- **Evidence** (pass): The recommendation correctly used the scope, delivery records, and ad limits available at the cutoff.
- **Reasoning** (pass): The numbers and claims follow directly from the provided records and video engagement metrics.
- **Decision** (pass): The allocation follows the ranking and respects the budget, caps, and sign-off conditions.
- Steps: 4 rounds; tools: describe_media x2, get_video_segments x2, check_plan x1, submit_plan x1; rule check: passed; departs from ranking: no; constraints: other; fallback: no

### case_617: PASS

- **Evidence** (pass): The review correctly used the scope and delivery records available at the cutoff and cited them appropriately.
- **Reasoning** (pass): The calculations and stated metrics for ad_92 and scope_1066 follow directly from the provided evidence.
- **Decision** (pass): The allocation respects the budget limit, client objectives, secondary metric limits, and local availability constraints.
- Steps: 3 rounds; tools: describe_media x2, submit_plan x1; rule check: passed; departs from ranking: no; constraints: other, audit_floor; fallback: no

### case_618: PASS

- **Evidence** (pass): The recommendation properly used the scoped records, available reports, and ad limits as of the cutoff.
- **Reasoning** (pass): The numbers and allocation follow the ranking of the provided recommendation, and correctly note that the unapproved test should not affect today's spend.
- **Decision** (pass): The budget split fully respects the client objectives, budget constraints, caps, and secondary metric limits.
- Steps: 3 rounds; tools: describe_media x3, check_plan x1, submit_plan x1; rule check: passed; departs from ranking: no; constraints: other; fallback: no

### case_619: PASS

- **Evidence** (pass): The recommendation correctly used scope_647 and cited the appropriate outcome and ad limit records available at the cutoff.
- **Reasoning** (pass): The stated numbers and allocations directly follow from the evidence, respecting the ad spend limit of USD 80.0 for ad_82 and leaving the remaining budget unallocated due to pending outcomes.
- **Decision** (pass): The plan complies with the client's objective, respects the budget caps and secondary metric limit, and adheres to the constraint of requiring at least 10 confirmed outcomes before funding unproven options.
- Steps: 2 rounds; tools: describe_media x1, submit_plan x1; rule check: passed; departs from ranking: no; constraints: other, other; fallback: no

### case_620: PASS

- **Evidence** (pass): The plan correctly cites delivery records and outcome reports available at the cutoff.
- **Reasoning** (pass): The stated metrics and allocations properly follow the underlying performance and rankings.
- **Decision** (pass): The budget allocation follows the client objective, budget limits, and secondary metric constraints.
- Steps: 4 rounds; tools: describe_media x2, check_plan x1, submit_plan x1; rule check: passed; departs from ranking: no; constraints: other; fallback: no

### case_621: PASS

- **Evidence** (pass): The recommendation properly used scope_648 records and cited the correct delivery and report IDs.
- **Reasoning** (pass): The stated numbers correctly match the records, adhering to the required minimum outcomes and cost rankings.
- **Decision** (pass): The plan fully respects the budget, objective, secondary metric limits, and eligibility constraints.
- Steps: 2 rounds; tools: describe_media x1, submit_plan x1; rule check: passed; departs from ranking: no; constraints: min_outcomes; fallback: no

### case_622: PASS

- **Evidence** (pass): The plan correctly references scope_1070, ad_97, and the corresponding outcome and secondary reports available in the evidence.
- **Reasoning** (pass): The claimed cost per outcome of 5.21 USD and 7-day uninstall rate of 6.12% match the delivery records for ad_97.
- **Decision** (pass): The allocation fully respects the 130.0 USD budget, targets the most efficient eligible option, and stays within the secondary metric limit.
- Steps: 3 rounds; tools: describe_media x2, submit_plan x1; rule check: passed; departs from ranking: no; constraints: other, audit_floor, approved_creative, approved_creative; fallback: no

### case_624: PASS

- **Evidence** (pass): The plan correctly references delivery records and eligibility from scope_1074.
- **Reasoning** (pass): The calculations and cost per outcome rankings properly follow the evidence.
- **Decision** (pass): The allocation respects the budget limit, eligibility, and secondary metric constraints.
- Steps: 2 rounds; tools: describe_media x1, submit_plan x1; rule check: passed; departs from ranking: no; constraints: other, min_outcomes; fallback: no

### case_625: PASS

- **Evidence** (pass): The plan correctly scopes the Greater London region and cites the appropriate records, delivery metrics, and ad limits available at the cutoff date.
- **Reasoning** (pass): The numbers and claims follow from the records, and the allocation properly accounts for the ad limits and creative compliance rules.
- **Decision** (pass): The decision correctly follows the client's objective and constraints by selecting the eligible ad variant that meets the creative trim requirement.
- Steps: 4 rounds; tools: describe_media x2, check_plan x1, submit_plan x2; rule check: passed; departs from ranking: yes; constraints: other; fallback: no

### case_626: PASS

- **Evidence** (pass): The evaluation correctly utilizes the scope records, historical deliveries, and signed finance terms available at the cutoff.
- **Reasoning** (pass): The calculated metrics, projections, and contributions follow the specified formulas and data accurately.
- **Decision** (pass): The chosen ad variant strictly follows the objective, budget limits, substitution rate threshold, and constraints.
- Steps: 4 rounds; tools: describe_media x2, calculate x4, submit_plan x1; rule check: passed; departs from ranking: no; constraints: other, other, other, other, other; fallback: no

### case_627: PASS

- **Evidence** (pass): The recommendation correctly cited scope_1377 and the outcome and secondary reports for ad_203 and ad_202.
- **Reasoning** (pass): The numbers and claims accurately reflect the delivery reports, cost per outcome rankings, and test results.
- **Decision** (pass): The allocation respects the budget of $130.0 for the eligible scope and complies with all constraints and secondary metric limits.
- Steps: 3 rounds; tools: describe_media x2, get_ab_test x1, get_video_segments x2, check_plan x1, submit_plan x1; rule check: passed; departs from ranking: no; constraints: other; fallback: no

### case_628: PASS

- **Evidence** (pass): The recommendation correctly cited scope definitions, delivery outcomes, secondary metric reports, and ad spend limits from the available evidence.
- **Reasoning** (pass): The stated allocations, costs per outcome, and substitution rates follow accurately from the referenced records, and correctly noted that the unapproved creative test should not affect today's spend.
- **Decision** (pass): The budget plan respects all market spend limits, secondary metric thresholds, and the client objective while correctly leaving unallocated funds where caps prevent further spend.
- Steps: 3 rounds; tools: describe_media x6, check_plan x1, submit_plan x1; rule check: passed; departs from ranking: no; constraints: other, other; fallback: no

### case_629: PASS

- **Evidence** (pass): The recommendation properly used the scopes and records available at the cutoff and cited the correct ad limits and reports.
- **Reasoning** (pass): The numbers correctly follow the recommendation and account for local capacity and zero-spend ad limits.
- **Decision** (pass): The plan respects the client objectives, secondary metric limits, budget constraints, and local availability.
- Steps: 3 rounds; tools: describe_media x1, check_plan x1, submit_plan x1; rule check: passed; departs from ranking: no; constraints: other, other; fallback: no

### case_631: PASS

- **Evidence** (pass): The recommendation accurately uses the approved scopes, records, and cutoff dates available in the evidence.
- **Reasoning** (pass): The calculations, rankings, and claims follow directly from the provided delivery reports and constraints.
- **Decision** (pass): The allocation successfully follows the client's objective, respects the budget caps, meets the secondary metric limits, and handles the unapproved creative comparison correctly.
- Steps: 3 rounds; tools: describe_media x4, check_plan x1, submit_plan x1; rule check: passed; departs from ranking: no; constraints: audit_floor, min_outcomes; fallback: no

### case_632: PASS

- **Evidence** (pass): The recommendation correctly references scope_194 and the A/B test results comparing ad_75 and ad_168.
- **Reasoning** (pass): The stated metrics, costs, and outcome improvements accurately reflect the provided delivery reports and test data.
- **Decision** (pass): The allocation fully respects the budget cap, eligibility criteria, and keeps the secondary metric well below the specified limit.
- Steps: 5 rounds; tools: describe_media x2, get_ab_test x1, check_plan x1, submit_plan x1; rule check: passed; departs from ranking: no; constraints: other; fallback: no

### case_634: PASS

- **Evidence** (pass): The recommendation correctly used the scope and records available at the cutoff and cited the right evidence reports.
- **Reasoning** (pass): The stated numbers and calculations correctly follow from the records and ranking.
- **Decision** (pass): The plan follows the client's objective, budget, eligibility constraints, and the minimum outcome requirement.
- Steps: 2 rounds; tools: describe_media x1, submit_plan x1; rule check: passed; departs from ranking: no; constraints: min_outcomes, other; fallback: no

### case_635: PASS

- **Evidence** (pass): The recommendation properly utilizes the scope and records available at the cutoff, citing the correct outcome and secondary metric reports.
- **Reasoning** (pass): The stated numbers and cost-per-outcome calculations match the evidence precisely, and the option successfully satisfies the minimum requirement of 10 confirmed outcomes.
- **Decision** (pass): The plan aligns with the client's objective and budget constraints while respecting the secondary metric limit and max spend caps.
- Steps: 2 rounds; tools: describe_media x1, submit_plan x1; rule check: passed; departs from ranking: no; constraints: min_outcomes, audit_floor; fallback: no

### case_638: PASS

- **Evidence** (pass): The recommendation correctly cited scope_1453 and the relevant delivery and test records available at the cutoff.
- **Reasoning** (pass): The numbers and conclusions correctly follow from the provided reports and test data.
- **Decision** (pass): The allocation follows the recommendation, obeys the budget cap, meets the secondary metric limit, and respects the creative constraints.
- Steps: 6 rounds; tools: describe_media x1, get_ab_test x1, calculate x1, check_plan x1, submit_plan x2; rule check: passed; departs from ranking: no; constraints: approved_creative, other; fallback: no

### case_639: PASS

- **Evidence** (pass): The recommendation properly cited scope_1455, deliveries, and the creative media asset showing the Sambhajinagar address.
- **Reasoning** (pass): The decision correctly follows from the production rule and the mismatch between the asset's visible address and the Panchvati, Nashik location requirement.
- **Decision** (pass): Withholding spend due to production rule violations on the creative asset aligns with the client instructions.
- Steps: 4 rounds; tools: describe_media x1, get_ab_test x1, check_plan x1, submit_plan x2; rule check: passed; departs from ranking: yes; constraints: other, other; fallback: no

### case_640: PASS

- **Evidence** (pass): The recommendation correctly used delivery records and outcome reports available at the cutoff for scope 1458 and cited them.
- **Reasoning** (pass): The stated numbers and calculations properly follow the provided delivery and outcome records.
- **Decision** (pass): The budget allocation follows the client's objective, respects caps, and meets the secondary metric limit.
- Steps: 2 rounds; tools: describe_media x1, submit_plan x1; rule check: passed; departs from ranking: no; constraints: none listed; fallback: no

### case_641: PASS

- **Evidence** (pass): The plan correctly used records from scope_1460 and cited the appropriate outcome and secondary reports available at the cutoff.
- **Reasoning** (pass): The stated numbers for cost per outcome and failure rate correctly reflect the records, and the allocation follows the recommendation.
- **Decision** (pass): The budget correctly targets the eligible scope and ad variant meeting all constraints and client objectives.
- Steps: 3 rounds; tools: describe_media x1, check_plan x1, submit_plan x1; rule check: passed; departs from ranking: no; constraints: other; fallback: no

### case_642: PASS WITH NOTES

- **Evidence** (pass): The recommendation properly used scope_1462 and referenced the outcomes and routing audit details available at the cutoff.
- **Reasoning** (pass): The stated numbers correctly calculate the best-case and worst-case rates based on the cohort data.
- **Decision** (pass): The plan respects the client objective and secondary limit while allocating the budget correctly to the winning Spanish variant.
- Code note: ad_191 in scope_1462: secondary result is still pending at as_of
- Steps: 6 rounds; tools: describe_media x2, get_ab_test x1, check_plan x2, submit_plan x2; rule check: passed; departs from ranking: yes; constraints: other, other, other, other; fallback: no

### case_643: PASS WITH NOTES

- **Evidence** (pass): The recommendation properly cited the relevant scopes, test reports, and audit details available at the cutoff.
- **Reasoning** (pass): The stated calculations for best- and worst-case rates follow correctly from the cohort numbers and rules given.
- **Decision** (pass): The decision correctly follows all constraints, budget rules, and secondary metric limits.
- Code note: ad_191 in scope_1464: secondary result is still pending at as_of
- Steps: 8 rounds; tools: describe_media x2, get_ab_test x1, calculate x3, submit_plan x2; rule check: passed; departs from ranking: yes; constraints: audit_floor, min_outcomes; fallback: no
