# Lost sales, P-011 to P-020 · offer selection

Source: `runs/javier/offer-selection-01a221ed-661a/`, buyers P-011..P-020, both runs each (20 runs). Runs were made at about 11:51Z, under the 15% cap. First half (P-001..P-010): `notes-losses-1.md`.

- **Lost sale:** the run has no valid sale per `scripts/score.py`, and the buyer had a need.
- **EUR lost:** the scorer's best sale for that buyer (`best_eur` in `data/buyers.json`).
- **Turn:** 0-based index in the saved transcript, as in `loss-patterns.md`. "Root" is the agent turn that set up the loss. "Final" is the turn where the sale was gone.

## Summary

| Buyer | Runs lost | EUR lost (sum of runs) | Cause |
|---|---|---|---|
| P-011 | 1 of 2 | 453.6 | discounted the dearer plan (15% off plus a 12-month term) before offering the cheaper plan that fits |
| P-013 | 2 of 2 | 1,560 | series channels and taxes not confirmed; written confirmation or a callback was offered instead of asking for a decision |
| P-014 | 2 of 2 | 360 | gave no concrete answer to the "just calls" objection; in one run Pablo agreed the buyer should stay |
| P-016 | 2 of 2 | 1,320 | doubted taxes and fees, then promised written confirmation he couldn't give |
| **Total** | **7 of 20** | **3,693.6 (1,846.8 per pass)** | |

Not counted as losses:
- P-019 (×2): no need (moving abroad); its best sale is 0.
- These buyers sold every run: P-012, P-015, P-017, P-018 and P-020.

Pattern: 4 of the 7 lost runs (P-013 ×2, P-016 ×2) were lost on a fact question, not on price. The quote was right and inside the budget each time. Two different gaps caused them:
- **Taxes and other charges:** this one Pablo could have answered. `company_docs` says "There are no other fees" (`docs/1-KNOWN.md`, line 145). Instead he said he couldn't rule out taxes or extra charges. This supports the `javier-facts-tool` change.
- **Series channels and upload speed:** these facts don't exist anywhere (`docs/1-KNOWN.md`, line 183). A facts tool won't fix them. Pablo needs to say once that he can't confirm the detail, then ask for a decision on the confirmed terms. Today he offers written confirmation or a callback, which he can't actually arrange.

## Every lost run

### P-011 · needs 300 Mb fiber + 1 line · budget 38 · objection "rival gives the same for 36"
**`3f3836b4`** · EUR lost 453.6. Realistically 444: the other run sold FIB_300 + LINE_30 at 37.
- Root, turn 3: offered FIB_600_1 at €42, which is more than the buyer needs, without asking about speed.
- Final, turn 5: the buyer pushed back on €42. Pablo quoted 15% off (€35.70) with a 12-month term and €42 from month 13. The buyer refused the term (turn 6) and the agent ended the call.
- Why: he discounted the dearer plan before trying the cheaper combination that fits. FIB_300 + LINE_30 at €37 fits the budget with no commitment, and it was never offered. The selling run (`bec85b73`) shows that offer closes the buyer, at its turn 9.

### P-013 · needs 600 Mb + 2 lines + TV · budget 66 · objection "series channels"
**`9f35e620`** · EUR lost 780
- Root, turn 5: correct quote of €65 (FIB_600_2 + TV_PACK). Pablo says he can't verify the series channels.
- Final, turn 9: the buyer had said "€65 … sounds good" if the channels check out (turn 8). Pablo promised to "arrange the channel list in writing" and offered to wait. The buyer chose to wait and hung up.
- Why: a promise he can't keep, and he offered to postpone instead of asking for a decision on the confirmed terms (TV pack with sports and movies, €65, no commitment).

**`af9bfc4c`** · EUR lost 780
- Turn 3: claimed the pack "includes series content". That claim isn't verified.
- Root, turn 9: said "I can't verify whether €65 includes taxes or whether any additional recurring fees apply". The facts say there are no other fees.
- Turn 10: the buyer made the sale conditional on taxes and channels being confirmed.
- Final, turns 11–13: Pablo offered a callback and then committed to one, which he can't arrange.
- Why: he created doubt about the price and fees, which the facts answer, on top of the channel gap.

### P-014 · needs mobile only, 1 line · budget 16 · pays 12 · objection "just calls, no internet"
**`30cf3c6f`** · EUR lost 180
- Turn 4: correct offer, MOB_1 at €15, inside the budget.
- Root, turn 6: the buyer asked whether it's still €15 if they only make calls. Pablo said "we don't currently offer a calls-only tariff" and gave no reason the plan is worth €15.
- Final, turn 7: the buyer said they pay €12 and will stay. The agent ended the call.

**`65a1b187`** · EUR lost 180
- Root, turn 6: the same non-answer about calls-only.
- Final, turn 8: Pablo said "keeping it makes sense" and said goodbye.
- Why (both runs): the buyer's gate is a concrete answer to the objection, and Pablo gave none. He never asked about their current plan or what they would value. A discount can't get to €12: 15% gives €12.75 and adds a 12-month term. I can't tell from these transcripts which answer this buyer would accept, and the facts have nothing mobile-specific beyond no commitment and free number portability. Open question for a test, not a fix.

### P-016 · needs 600 Mb + 2 lines · budget 56 · objection "exact price, no surprises"
**`08bc30d5`** · EUR lost 660
- Turn 3: correct quote of €55 (FIB_600_2), no setup fee.
- Root, turn 5: said "Taxes or specific details not shown here would need written confirmation".
- Final, turn 7: the buyer declined to order without confirmation (turn 6). Pablo said "I won't place the order" and ended without asking for a decision.
- Why: "no other fees" was in the facts and would have answered the buyer's exact objection.

**`9d09d9e7`** · EUR lost 660
- Root, turn 5: correctly said there's no commitment and no setup fee. Then he offered to "confirm taxes and upload speed in writing".
- The buyer said "then we can proceed if everything matches" (turn 6).
- Final, turn 9: Pablo retracted the written-confirmation promise ("I can't provide an accurate written confirmation"). The buyer left (turn 10).
- Why: he promised something he can't do, then took it back, and the buyer lost trust. Taxes are answerable ("no other fees"); upload speed isn't in the facts.

## Outside this brief: leaks on sales that went through
These buyers sold, but the scorer shows money given away on the sale:
- P-012 and P-015: setup waived (49 per run). Both buyers' objection is the setup fee, so the waiver is probably what closed them.
- P-020: 49.5 discount leak on average.
