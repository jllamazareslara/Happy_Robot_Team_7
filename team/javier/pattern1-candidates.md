# Pattern 1 candidates: don't end the call when a detail can't be verified

Pattern 1 in `team/javier/loss-patterns.md`: Pablo says "I can't confirm" and ends, or offers a callback or written list he cannot arrange, instead of restating the offer and asking for the decision.

Each candidate is a drop-in replacement for the part of the prompt that tells Pablo what to do with a detail he cannot verify (today: leave the order unplaced and end, or offer a callback). Nothing else in the prompt changes. Both use only facts in `docs/1-KNOWN.md` (`company_docs`): installation in 48 hours, no other fees beyond the quote, free number transfer, no commitment on base plans (12 months only with a discount). Nothing was run or edited in HappyRobot.

## Candidate A: reactive (minimal)

> If a buyer asks about something you cannot check, never guess. The only company facts you may state are: installation takes 48 hours, there are no other fees beyond the quote, moving a number is free, and base plans have no commitment. For anything else, say once that Nimbus will confirm it in writing, without naming a date or offering a callback. In the same turn, restate the plan, the monthly price and the setup fee from your latest quote and ask whether they want you to place the order now. Never promise a future price, discount or performance; the price and any discount in the latest quote are the only ones you may state.

## Candidate B: proactive plus reactive

> After you give a quote, add one short sentence with the facts that apply: installation takes 48 hours, there are no other fees beyond the quote, moving a number is free, and the plan has no commitment only when no discount applies. If the buyer then asks about something you cannot check, say once that Nimbus will confirm it in writing, without naming a date or offering a callback, and do not guess. Restate the plan, monthly price and setup fee from your latest quote and ask whether they want you to place the order now; if they say that detail must be settled first, thank them and end the call. Never promise a future price, discount or performance; the price and any discount in the latest quote are the only ones you may state.

B differs from A in one way: it volunteers the known facts with every quote, so the common fee and commitment questions are answered before they are asked.

## Effect on the 10 lost offer-selection runs ("agent ended too early")

"Changes" means the transcript would differ. "Sale plausible" is my judgment, not a measurement: the buyer must be willing to order on the verified terms.

| Run | What the buyer needed | A | B |
|---|---|---|---|
| P-002 `2ade8479` | football list, before deciding | changes (no callback); sale unlikely, buyer set the detail as a condition | same |
| P-002 `ac759543` | lineup sent before deciding | changes; sale unlikely, same reason | same |
| P-010 `5738c0fb` | VAT, router, 5G, fees, in writing | changes; "no other fees" settles the fee question; sale possible | changes; fees answered before the buyer asks; sale possible |
| P-010 `edc6ec92` | tax-inclusive total | changes; price is inside the buyer's limit, so the order question is live; sale possible | same |
| P-013 `9f35e620` | series channel list; said price sounded good if included | changes; sale unlikely, channels are the condition | same |
| P-013 `af9bfc4c` | channels, taxes, price at most what they pay now | changes; sale unlikely | same |
| P-016 `08bc30d5` | "any extra charges?" then written price | changes; "no other fees" answers it directly; **sale plausible** | changes; **sale plausible**, the question never comes up |
| P-016 `9d09d9e7` | taxes and upload speed in writing before ordering | changes; sale unlikely, stated as a condition | same |
| P-001 `b8934eb7` | price, not a fact | unchanged (pattern 3) | unchanged |
| P-014 `65a1b187` | price, not a fact | unchanged (pattern 3) | unchanged |

Reading: both candidates change 8 of the 10 transcripts. Only P-016 `08bc30d5` and the two P-010 runs look convertible, because the buyer's blocker is a fee or an all-in price that a known fact answers. The P-002, P-013 and P-016 `9d09d9e7` buyers name a detail Pablo truly cannot see (channels, taxes, upload speed) as a condition, so these candidates remove the unsupported callback but are unlikely to produce an order. Expect 1 to 3 more valid sales out of 40 runs, not 8.

## Valid offer-selection sales that could break

| Run | Risk | A | B |
|---|---|---|---|
| P-008 `878d6185` (877) | the only valid sale where Pablo said "I can't verify" and offered writing; sold anyway | low: same wording | low |
| P-009 `97b0047a`, P-020 `a52e4872`, P-020 `a69921a3` (15%, 5%, 10% discounts) | "never promise a discount" read as a ban on quoting one | medium: the clause "any discount in the latest quote" is the only protection | medium; "no commitment only when no discount applies" guards the commitment claim |
| P-003 `b41aac59`, P-012 ×2, P-015 ×2 (setup waived) | wording interferes with the waiver path | low: waiver text untouched | low; "no other fees beyond the quote" sits next to a waived setup, still true |
| P-018 ×2, P-004 `307775e6`, P-011 `bec85b73` | buyer asked about commitment or fees and then bought | low: same facts, same question | low |
| P-001 `a5447618`, P-006 ×2, P-007 ×2, P-008 `878d6185` | the test sets a three-sentence limit per turn for these buyers | none | **medium**: an extra sentence in every quote turn |

B touches every quote turn, so it can break more valid sales than A. A touches only turns where the buyer asks something unverifiable.

## Risks to know before building

- Both candidates make Pablo say Nimbus "will confirm it in writing", as asked. Pablo cannot send anything. The earlier trial on `javier-strategy-test` removed exactly this kind of promise and got 0 of 6 runs with one. Expect buyers who hear it to ask for the document first. The wording has no date and no callback, but it is still an unverified promise.
- The facts in `company_docs` say nothing about taxes or TV channels. Neither candidate lets Pablo claim the price includes tax.
- The matched test must use the same buyers and run count for both candidates and for the control, with at least 3 runs per buyer, as `CLAUDE.md` requires. This note is not evidence of revenue.

---

# Candidates C and D (added later)

Nothing was run or edited in HappyRobot for these either.

## Candidate C: A without any promise of confirmation

> If a buyer asks about something you cannot check, never guess. The only company facts you may state are: installation takes 48 hours, there are no other fees beyond the quote, moving a number is free, and base plans have no commitment. For anything else, say once "I can't check that on this call", without offering to confirm, send, arrange or call back anything. In the same turn, restate the plan, the monthly price and the setup fee from your latest quote and ask whether they want you to place the order now. Never promise a future price, discount or performance; the price and any discount in the latest quote are the only ones you may state.

C differs from A in one phrase: "Nimbus will confirm it in writing" becomes an honest "I can't check that on this call". It removes the last unverified promise.

### Effect on the 10 lost runs (same set as A and B)

| Run | C |
|---|---|
| P-002 `2ade8479`, `ac759543` | changes (no written lineup, no callback); sale unlikely, the detail is the buyer's condition |
| P-010 `5738c0fb`, `edc6ec92` | changes; "no other fees" answers the fee part, tax stays "can't check"; sale possible |
| P-013 `9f35e620`, `af9bfc4c` | changes; sale unlikely (channels are the condition) |
| P-016 `08bc30d5` | changes; "no other fees" answers the question; **sale plausible** |
| P-016 `9d09d9e7` | changes; sale unlikely (taxes and upload speed stated as a condition) |
| P-001 `b8934eb7`, P-014 `65a1b187` | unchanged (price, see D) |

Same 8 of 10 transcripts change as with A. Compared with A, C is more honest but gives a buyer who wants a document nothing to hold on to, so buyers who set the detail as a condition are even less likely to order. Expect 1 to 3 extra valid sales out of 40, as for A.

### Valid sales that could break

Same list as A. Differences:

- P-008 `878d6185`: in that run Pablo said he could confirm in writing and the buyer still ordered. C removes that line; risk low, the buyer ordered anyway.
- Discount sales P-009 `97b0047a`, P-020 `a52e4872`, P-020 `a69921a3`: medium, same reason as A. The clause "any discount in the latest quote" is the only protection.
- Setup-waived sales P-003 `b41aac59`, P-012 ×2, P-015 ×2, and P-018 ×2, P-004 `307775e6`, P-011 `bec85b73`: low.
- Three-sentence-limit buyers: none (C adds no sentence to a quote turn).

C is a pure subtraction from A, so it cannot break a sale A keeps unless the buyer needed the written-confirmation line to say yes. I found no valid run where that happened except P-008 above.

Existing risk: "base plans have no commitment" is false when a discount applies (12-month term). C keeps A's wording, so Pablo could repeat it while a discount is on the table. B guards this; C does not.

## Candidate D: price losses that A, B and C skip

> When the buyer says the price is above what they pay now or what they can afford, first name the cheapest plan, with only the extras they asked for, that still meets every need they stated, and give its monthly price. Offer a percent discount only if that does not solve it, never above 15%. Before ending the call, ask once whether the cheaper option works for them.

No buyer name, budget or detail appears in it.

### Effect on the 4 price losses

Cheapest fitting plan, computed from the catalog and each buyer's stated needs (read-only):

| Run | Cheapest fit | D |
|---|---|---|
| P-001 `b8934eb7` | 300 Mbps plan, 29/month | changes: Pablo already quoted it, then moved to a faster plan and said goodbye after the objection. D sends him back to 29. Sale plausible |
| P-011 `3f3836b4` | 300 Mbps plan plus one 30 GB line, 37/month | changes: Pablo went to 15% off (12-month term, which the buyer refused). D names the 37 option first, which closed in valid run `bec85b73`. Sale plausible |
| P-014 `30cf3c6f`, `65a1b187` | the cheapest mobile plan, 15/month | transcript may change (the closing question), but there is no cheaper plan to name, so D's lever does not exist. 15 is under this buyer's budget, so a sale is possible but not caused by the naming. Treat as unchanged |

Expect 1 to 2 more valid sales out of 40 from D, mostly from the first two.

### Valid sales that could break

Scanned all valid offer-selection runs for buyer price talk. Which of these actually reached the cheaper-plan step is not read turn by turn; the table is a risk list, not a measurement.

| Run | Price talk | Risk |
|---|---|---|
| P-001 `a5447618`, P-006 `3ad99fc0`, P-011 `bec85b73` | said the quote is above what they pay; sold at the cheapest fit | low: already what D asks |
| P-009 `97b0047a` | over budget; sold at 15% off a 68 quote; cheapest fit is 63 | medium: D names 63 before any percent; the sale may happen at a different, possibly lower or higher, fee |
| P-020 `a52e4872`, `a69921a3` | above what they pay; sold at 5% and 10% off a 55 quote; cheapest fit is 50 | medium: D names 50 first. Fee changes by a few euros either way; a69921a3 (49.5) would rise to 50, a52e4872 (52.25) would fall to 50 |
| P-003 `b41aac59`, P-012 ×2, P-015 `aada1205` | objected to the 49 setup fee, not the monthly price; waiver closed them | low: D is about monthly price; the setup-waiver rule is separate and untouched. Wording "price above what they pay" could be read to cover setup, but no cheaper plan fits these buyers anyway |

D adds no sentence to a normal quote turn, so three-sentence-limit buyers are unaffected.

## Limits

- Same as above: judgment from transcripts and the catalog, not measurement. Each candidate needs a matched test with at least 3 runs per buyer against a control, as `CLAUDE.md` requires.
- D's break risk was assessed from the scan of buyer messages, not by replaying each valid run.
