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
