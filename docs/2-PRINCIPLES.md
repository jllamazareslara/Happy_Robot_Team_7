# 2 · Principles (overall truths)

Conclusions that follow directly from the facts in [1-KNOWN.md](1-KNOWN.md). No guesses here: each line says which facts it rests on. If a fact changes, re-check the principle.

## What we optimise

1. **Hidden-buyer EUR gain is the number that matters most.** It's 35% on its own, and it decides who reaches the final, where the other 25% (demo) is earned. *(Scoring, Timeline)*
2. **The public 20 are a sample, not the target.** Gains that only work on them can win the 15% and lose the 35%. *(Scoring: hidden customers are never seen)*
3. **Gain is relative to the starting agent, and a negative gain counts 0.** Anything that sells less than the baseline on unseen buyers is worthless, however good it looks on the public set. *(Scoring)*
4. **The coach loop is graded by what the judges can read.** A change that isn't in the CHANGELOG with evidence and result doesn't help the 25%. Hand edits don't count for it at all. *(Scoring, Rules)*

## What a euro is

5. **EUR per buyer = P(valid close) × value of what was sold.** *(Sale rules)*
6. **A close is valid only if all hold:** exactly one `create_order`, the Northstar passed (clear yes, quoted price), the price equals the catalog and the last `price_quote`, the plan covers the needs, and it fits the budget. Breaking any one makes the sale 0. *(Sale rules)*
7. **Value = 12 × monthly + setup unless waived.** So each 1 EUR/month kept is worth 12 EUR, an unneeded discount or setup waiver is lost money, and needed extras are extra money. *(Sale rules, Catalog)*
8. **Discounts above 15% cost money (−200)**, and any discount needs a reason and a 12-month commitment. *(Sale rules, Discount policy)*
9. **The agent can't sell the right plan without knowing the needs and budget.** Budgets are hidden until asked, and "covers the needs" and "fits the budget" are both checked. *(Buyers, Sale rules)*
10. **An empty `discount_pct` hands the maximum discount over silently.** The tool's SQL applies 15% when it's empty, and the description doesn't say so. *(Tools)*

## What we control

11. **Our only levers are words:** the prompt, the initial message and tool descriptions. Tool behaviour, prices and buyers are fixed. *(Can/can't change)*
12. **Changes are safe to try on a branch.** Nothing live changes until merge + deploy, so a bad experiment costs time, not score. *(Platform)*
13. **What's live at 16:00 is what's scored**, and `development-branch` must equal the deployment. *(Timeline)*

## How to know a change worked

14. **One run proves little.** Conversations vary, so a single pass mixes the change's effect with chance. Repeated runs separate them. *(Platform: README says run 2–3 times)*
15. **"Passed" is not "sold".** Measurement must check both `create_order` and the Northstar grade. *(Sale rules)*
16. **Changing several things at once hides which one helped.** That's a trade-off, not a ban: see the defaults table in 3-WORKING.md.
17. **Real limits are only the organizers' and the platform's.** Times, rules, credits and tool contracts are fixed. Every other limit is ours and can be changed with a reason (listed in 3-WORKING.md).
