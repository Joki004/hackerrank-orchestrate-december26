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
