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
