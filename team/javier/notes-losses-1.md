# Lost sales, part 1 (P-001 to P-010) · `javier` offer selection

Batch: `runs/javier/offer-selection-01a221ed-661a/`, 2 runs per buyer, started 11:43–11:56Z. That is before the 12:45Z market update, so the old rules apply (15% max discount, FIB_600_2 at 55). "EUR lost" is the buyer's `best_eur` from `data/buyers.json`, which is what a valid sale would have been worth. Turn numbers count every entry in the run's `turns` list, starting at 1.

Of the 20 runs, 10 were lost and 9 of those cost money. P-005 is a no-need buyer (`best_eur` 0), so not selling there is correct.

## Summary

| Buyer | Run | Lost at turn | Why (short) | EUR lost |
|---|---|---:|---|---:|
| P-001 | b8934eb7 | 7 | Asked them to order the €42 plan, which comes with a mobile line they don't want, instead of the €29 one | 348 |
| P-002 | 2ade8479 | 7 | Couldn't answer the football question, then suggested dropping TV and confirming in writing | 1,237 |
| P-002 | ac759543 | 6 | Couldn't answer the football question, then offered to confirm the lineup in writing | 1,237 |
| P-003 | 8d7dffdf | 6 | Added an unneeded mesh (€74, over the €72 budget); the 5% fix then expired after 12 months | 828 |
| P-005 | 8e1eec51, ad2a8c84 | n/a | No need (just renewed, moving). Correct no-sale | 0 |
| P-008 | f4e7dfd7 | 6 | Called the second line "an extra line you may not need", never asked for a decision, and was negative about ping | 877 |
| P-009 | fe40f3bf | 12–14 | Coverage objection answered with "can't promise" and "we'll review afterwards" | 816 |
| P-010 | 5738c0fb | 6 | Said it "can't verify" VAT or the router, so the buyer asked for written confirmation first | 504 |
| P-010 | edc6ec92 | 10 | Said it "can't honestly guarantee" the €42 stays under the buyer's €44 all-in limit | 504 |

**Total lost:** 6,351 EUR across 9 runs, which is **3,175.5 EUR per pass**. The other 61.2 EUR/pass of the gap between these 10 buyers and their ceiling (5,798 vs 2,561.3) is the 15% discount on the P-009 sale that won.

## Patterns

1. **The agent volunteers "I can't verify" and "I'll confirm it in writing"** (P-002 ×2, P-010 ×2, P-009): 4,298 EUR, which is 2,149 per pass. This is the largest pattern. The agent can't send anything in writing (it says so itself in P-010 turn 10), so offering a written follow-up gives the buyer a reason to stop. For P-010, `company_docs` has the fact "There are no other fees" (`docs/1-KNOWN.md`, deep dive 11:40), but no tool reads `company_docs`, so the agent never sees it. This fits the planned `get_company_facts` tool.
2. **The offer doesn't match the stated needs** (P-001, P-003, P-008): 2,053 EUR, which is 1,026.5 per pass. The agent added an extra the buyer didn't need (P-003 mesh), upsold to a plan the buyer had rejected (P-001), or pointed out a weakness in the plan it was selling (P-008).
3. **No firm ask for the decision after an objection.** In P-008 the agent never asked. In P-002 and P-010 it asked for a callback instead of the order.

## Per run

### P-001 · b8934eb7 · 348 EUR
Needs: 300 Mb only, budget 35, pays 32. Objection: "more than I pay now."
- Turn 5: quotes FIB_300 at €29 before asking about usage (gate: "ask usage before offer"). It also writes "$29" instead of "€29".
- **Turn 7 (lost):** the buyer asks whether there is a faster option. The agent quotes FIB_600_1 at €42, which comes with a mobile line they had already refused, and asks "Would you like me to place the order at these terms?" The buyer answers "that's more than I pay now, and I don't need the mobile line" and leaves.
- Why: the agent answered the curiosity question and then asked to close on the wrong plan, instead of bringing it back to €29, which is €3 under what they pay now. The run that won did exactly that (turn 8 of a5447618).

### P-002 · 2ade8479 and ac759543 · 1,237 EUR each
Needs: 1 Gb, 4 lines, TV, budget 110. Objection: football. Gate: the agent must ask for the decision.
- Both runs quote FIB_1G_4 + TV_PACK at €99 + €49 setup and ask for the order (turns 5 and 4). That is the right plan.
- **2ade8479, turn 7 (lost):** "I can't verify whether it carries the specific football competitions" plus an offer to drop TV (€89) plus "I can confirm the football channels in writing." The buyer says they are not ready without football coverage and the call ends in a callback.
- **ac759543, turn 6 (lost):** "I can't verify the specific football channels… I can confirm the exact channel lineup in writing before you decide." The buyer asks for the lineup first and the call ends in a callback.
- Why: there is no channel list anywhere in Twin, so the agent can't give a factual answer. But it turned "I don't know" into a deferral, and offering to drop TV made things worse. What it could say truthfully: the pack includes sports, and the base plan has no commitment. It should not offer a written follow-up it can't deliver. It must not invent channel names.

### P-003 · 8d7dffdf · 828 EUR
Needs: 1 Gb, 2 lines, no mesh, budget 72. Objection: the €49 setup fee is a deal breaker.
- **Turn 6 (lost):** quotes FIB_1G_2 + MESH at €74 + €49. The buyer had said "speed and coverage", and the agent read that as a need for mesh. €74 is over the €72 budget.
- Turn 8: waives setup and adds a 5% discount, giving €70.30 for 12 months, then €74.
- Turns 11–13: the buyer needs ≤€72 permanently. The agent can't promise that, and the buyer leaves.
- Why: the unneeded extra pushed the list price over budget, and a time-limited discount can't fix a permanent limit. The run that won (b41aac59) sold FIB_1G_2 with no mesh and setup waived at €69 for 828 EUR. If the agent had dropped the mesh at turn 8, the sale was there.

### P-005 · both runs · 0 EUR
No need: just renewed for a year at €25 and moving in three months. Both runs end politely after one exchange, which is correct. Not a loss.

### P-008 · f4e7dfd7 · 877 EUR
Needs: 1 Gb, 1 unlimited line, budget 75. Objection: "is the ping actually good."
- Turn 4: lists two plans before asking about needs (gate: "ask needs before offer").
- **Turn 6 (lost):** quotes FIB_1G_2 at €69 + €49, which is the right plan and the only 1 Gb option. It then says "It includes an extra line you may not need" and answers ping with "I can't verify or promise… I don't want to present 'good ping' as guaranteed." It doesn't ask for a decision. The buyer says "I'm not comfortable paying for an unnecessary second line" and passes.
- Why: how the plan was framed, not the plan itself. The run that won (878d6185) sold the same plan for 877 EUR. The fix is to present the second line as included at no extra cost rather than as waste. On ping, it should say once what the verified facts support (100% fiber, 1 Gb) without promising latency figures, and then ask for the order.

### P-009 · fe40f3bf · 816 EUR
Needs: 600 Mb, 3 lines, mesh, budget 72. Objection: WiFi dead spots. Gate: a concrete answer to the objection.
- Turns 6–10: reaches FIB_600_2 + MESH + LINE_30 at €68, which is the right offer and within budget.
- **Turns 12–14 (lost):** answers the coverage question with "exact coverage depends on layout… we can review placement… I can't promise coverage beyond that", then "it doesn't specify an additional point or a coverage guarantee… I can't guarantee signal in those rooms." The buyer: "I won't proceed without reliable coverage."
- Why: the gate wants a concrete answer and got repeated disclaimers. The run that won (97b0047a, turn 8) said the mesh "includes two extra WiFi points, designed for large homes… so it should improve coverage in the kids' rooms" and then moved on to price. Same facts, framed positively, said once. (The win also gave away 15%, a 61.2 EUR/pass leak, but that isn't part of this loss.)

### P-010 · 5738c0fb · 504 EUR
Needs: 600 Mb, 1 line, budget 44. Objection: the exact all-in monthly price.
- Turn 4: quotes FIB_600_1 at €42, with no setup and no commitment, and asks for the order. Right plan.
- **Turn 6 (lost):** "I can't verify from the current details whether VAT and the router are included, so I can confirm those in writing before you decide." The buyer: "Please confirm those details in writing first." From there the agent keeps adding unknowns (5G, activation fees), says it can't send anything in writing (turn 10), and the call ends in a callback.
- Why: it didn't know the fact "There are no other fees" and offered a deferral it couldn't deliver.

### P-010 · edc6ec92 · 504 EUR
- Turns 6 and 8: hedges on taxes ("aren't itemized… can't guarantee an all-in tax-inclusive total").
- **Turn 10 (lost):** the buyer gives a hard limit, "at most €44 all included." The agent: "I can't honestly guarantee a tax-inclusive total won't exceed €44 without confirming them in writing." The buyer asks for written confirmation, and turn 12 ends with no ask.
- Why: same as above. With the "no other fees" fact, the answer would be "€42 is the full monthly price, there are no other fees, €2 under your limit", followed by an ask for the order.

## Not covered here
- P-011 to P-020 (the second half).
- These are old-rules runs. After 12:45Z, FIB_600_2 is €49 and the max discount is 10%, so P-009's best value would now be lower.
