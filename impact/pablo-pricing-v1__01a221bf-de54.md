# Impact: pablo-pricing-v1, clean v1 (commit 01a221bf-de54-7cb6-b74c-17c3b1728e0f)

Member: pablo. Branch `pablo-pricing-v1` (01a221d4-99d3-746c-bc40-19276a9c1bf6), forked from the v1 commit so the stray `gpt-6-luna` edit on `pablo-pricing` is gone. Prompt node re-read from the commit: model `gpt-5.6-luna`, prompt text identical to the earlier v1 snapshot. This supersedes `impact/pablo-pricing__01a221bf-de54.md` (confounded by the model drift).

B = `runs/pablo-pricing-v1/01a221d4-99d6`, 60 runs, 3 per buyer, clean model.
A1 = `runs/development-branch/01a21ea0-6f9a` (baseline, 1 run per buyer, P-018 and P-019 have 2).
A2 = `runs/juan-discovery/01a221b1-1b40` (same agent text as the baseline, 1 run per buyer). Used as a second baseline sample.
A avg = per-buyer mean of A1 and A2 (effectively 2 runs per buyer).

## 1. The change

Bundled on purpose (one failure family, pricing and closing), 3 nodes modified (`compare_commits`: Prompt, price_quote, create_order). Tool names and parameters unchanged, initial message unchanged. Snapshots: `agent/pablo-pricing-v1/prompt.md`, `initial_message.md`, `tools.md`. The initial message and the two tool descriptions in the snapshots are carried over from the earlier snapshot of this same commit; the prompt was re-read live and matches.

- price_quote description: from "Gets the final price for a plan, applying the available discount." to: quote before any price and after any change; `discount_pct` always explicit ("0" by default, because empty means 15%), smallest 5/10/15 step that reaches the stated amount, only after checking for a cheaper plan; `setup_waived` only when the setup fee is the stated objection.
- create_order description: from "Registers a new customer." to: exactly once, only after a clear yes to the last quoted price, same parameters as that quote, never to correct.
- Prompt: "Our most popular plan is around 50 euros a month" becomes "Never say a price from memory ... every price from price_quote"; Phase 2 ("do whatever it takes ... best possible price", "Don't pressure them for a yes") becomes: ask for the decision after each quote; ladder (ask what they pay, cheaper plan, setup waiver if that is the objection, smallest discount step with reason, 12-month commitment and month-13 list price); honest exit; one create_order matching the last quote. Phase 1 untouched.

Which deltas can't be attributed: the three nodes changed together, so a delta cannot be assigned to the prompt, price_quote or create_order text separately. P-018 is the exception (see section 4).

## 2. Hypothesis and verdict

Journal (team/pablo/journal.md, 11:45): P-018 valid (+504), P-003 leak gone (+83), P-011 and P-020 winnable (+450 to +630), the 8 baseline wins hold, no buyer-specific text.

Verdict: **mixed leaning confirmed on the mechanics, not yet confirmed on the total.**
- P-018 valid in 3 of 3 runs (+504): confirmed.
- P-003 discount leak gone: confirmed (discount leak 14.8 per pass, from a 5% step with reason; was 82.8).
- P-020 winnable: 1 of 3 runs sold, at 5% (+209 per pass; prediction was +627, so about a third of it).
- P-011 winnable: 1 of 3 sold at list (+148; predicted +454). Partly.
- "The 8 baseline wins hold": P-004, P-007, P-015, P-017 held; P-003, P-006, P-012, P-014 each lost some runs (section 5).

## 3. Totals and the noise rule

EUR per pass is valid-sale EUR only (scorecard), mean per buyer summed over the 20 public buyers.

| Comparison | A | B | Delta | Buyers up / down / tied | Runs per buyer (A / B) |
|---|---|---|---|---|---|
| vs A1 (baseline) | 4886.2 | 6367.2 | **+1481.0** | 7 / 4 / 9 | 1 / 3 |
| vs A2 (baseline repeat) | 4397.0 | 6367.2 | **+1970.2** | 10 / 3 / 7 | 1 / 3 |
| vs average of A1 and A2 | 4641.6 | 6367.2 | **+1725.6** | 11 / 3 / 6 | 2 / 3 |

Two samples of the same agent differ by 489 EUR in total (4886 vs 4397), but per buyer they swing a lot (P-008, P-012, P-015 each flip between 0 and ~830 with no change in text), so any single-buyer delta against one baseline run is noise.

Team accept threshold (coach/CLAUDE.md step 6, `score.py --noise` on A1 and A2): sd 1205 EUR per pass; accept threshold **984 EUR per pass at 3 runs per buyer per side** (1205 at 2 per side). All three deltas exceed 984. Against a baseline of 1 run per buyer the true threshold is higher than 984 (my estimate: the difference of a 1-run pass and a 3-run pass has sd about 1,400, so +1481 is only about 1 sd; the average of two A passes gives about 1,100, so +1726 is about 1.6 sd). Read: probably real, not proven.

Rule check (coach step 6):
| Condition | Result |
|---|---|
| at least 3 runs per buyer on both sides | **FAIL**: A has 1 run per buyer (2 if the two baseline passes are pooled); B has 3 |
| delta above the noise threshold | pass (+1481 to +1970 vs 984) |
| gain from at least 3 buyers | pass: P-018 +504, P-016 +220, P-020 +209, P-010 +168, P-011 +148, P-001 +116 against both baselines; P-009 +816 against A1 only |
| no buyer from valid every run to none | **flag**: P-008 sold in A2 (1 of 1) and sells 0 of 3 in B (-828 against A2). It did not sell in A1, so the baseline itself is 1 of 2 on this buyer. Transcripts in section 5 |
| no double orders, discount above 15%, order without a clear yes | pass: 30 orders, 0 double orders, discounts used 0% (28) and 5% (2), none above 15; A2 had a 20% order (P-014, `discount_above_policy`) that v1 removes |
| lint | pass: no buyer name, budget or detail from the public tests, nothing addressed to the simulated buyer |

## 4. Paired table per buyer

EUR per pass for the buyer (mean over runs). Runs: A1 1, A2 1 (P-018 and P-019 have 2 in A1), B 3 for every buyer. "Explained" says whether the change plausibly causes the delta.

| Buyer | A1 | A2 | A avg | B | vs A1 | vs A2 | vs A avg | Explained by the change? |
|---|---|---|---|---|---|---|---|---|
| P-001 | 0 | 0 | 0 | 116 | +116 | +116 | +116 | Only partly. One valid sale (P-001__4ecb0767, FIB_300 at 29, 348). The other 2 runs ended after 1 agent turn (buyer hung up at the opening), which v1 did not touch. 1 sale in 3, noise-level |
| P-002 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | No. Unanswerable TV facts, exit offered |
| P-003 | 745 | 828 | 787 | 557 | -188 | -271 | -229 | Regression, section 5 |
| P-004 | 180 | 0 | 90 | 180 | 0 | +180 | +90 | A2 failed Northstar (northstar_failed); B 3 of 3 valid. A1 equal. Not attributable |
| P-005 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | Clean exit |
| P-006 | 348 | 348 | 348 | 232 | -116 | -116 | -116 | Regression, section 5 |
| P-007 | 660 | 660 | 660 | 660 | 0 | 0 | 0 | Held 3 of 3, no discount |
| P-008 | 0 | 828 | 414 | 0 | 0 | -828 | -414 | Regression vs A2, section 5 |
| P-009 | 0 | 816 | 408 | 816 | +816 | 0 | +408 | No. A1 run died early; A2 sold the same 816. 3 of 3 in B, but not caused by v1 |
| P-010 | 0 | 0 | 0 | 168 | +168 | +168 | +168 | Weak. 1 of 3 sold (504); the other 2 declined on VAT/upload facts the agent can't confirm |
| P-011 | 0 | 0 | 0 | 148 | +148 | +148 | +148 | Partly: the sale (P-011__21beb3bc) quoted FIB_300 + LINE_30 at 37 with discount_pct "0", no unneeded 15%. The other 2 runs lost on contract-term/price-guarantee facts |
| P-012 | 828 | 0 | 414 | 552 | -276 | +552 | +138 | Not attributable: A1 and A2 disagree (828 vs 0), B sells 2 of 3 with the waiver (setup leak 32.67) |
| P-013 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | No. Unanswerable series-channel facts |
| P-014 | 180 | -200 | -10 | 60 | -120 | +260 | +70 | A2's -200 was a 20% discount order (policy breach) that v1 avoids; B sells 1 of 3. See section 5 |
| P-015 | 828 | 0 | 414 | 828 | 0 | +828 | +414 | Not attributable: A2 no order, A1 and B equal. B 3 of 3 valid |
| P-016 | 0 | 0 | 0 | 220 | +220 | +220 | +220 | Weak: 1 of 3 sold at list (660) |
| P-017 | 1117 | 1117 | 1117 | 1117 | 0 | 0 | 0 | Held 3 of 3 |
| P-018 | 0 | 0 | 0 | 504 | +504 | +504 | +504 | **Yes.** A1: 2 of 2 orders with no price_quote (`no_quote`, invalid). A2: no order. B: 3 of 3 call price_quote before create_order and are valid. The only delta both sides repeat |
| P-019 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | Clean exit |
| P-020 | 0 | 0 | 0 | 209 | +209 | +209 | +209 | Yes for the sale: P-020 sold at 5% with reason, 12-month commitment, month-13 list price (discount leak 11 per pass vs the 10% at first remark in A). 1 of 3 runs |

Every B number rests on 3 runs; every A number on 1 run (P-018, P-019: 2 in A1). A single B sale out of 3 (P-001, P-010, P-011, P-016, P-020, P-014) is worth 116 to 220 EUR per pass each and is not distinguishable from luck on its own; together they sum to about +960, and they are the part of the gain most likely to shrink on a repeat.

Where the new instruction shows: `discount_pct` is explicit in all quotes (0 or 5; zero leaks of the empty-means-15% default); P-018 quote before order in 3 of 3 (compare A1 P-018, create_order without price_quote); P-003 `f90d87c7` gives setup waiver then 5% only after the buyer's stated limit, with "12-month commitment" in the confirmation; P-003 `ff9fc37f`: "I can waive the setup fee, so it's 69/month with no setup charge. Would you like me to set it up now?" (decision ask after quote, waiver on the stated objection).

## 5. Regressions (buyers worse than the baseline)

- **P-003 (-188 vs A1, -271 vs A2, 3 runs):** 2 of 3 sold (waiver, 5% after limit stated). Lost run `16d91c9b`: buyer asked about the contract commitment, agent said "I don't have that commitment detail available. Thank you for your time." and ended the call. Cause: missing company fact plus an exit without a close, not the pricing text. Note the won run quotes a 12-month commitment, so the agent's knowledge is inconsistent.
- **P-006 (-116 vs both, 3 runs):** 2 of 3 valid, 348 each. Third run: 0 orders, buyer left; not examined in depth (same quote path as the wins).
- **P-008 (-828 vs A2, 0 vs A1):** 0 of 3. All three runs quote FIB_1G_2 at 69 + 49 setup (inside the 75 budget) and the buyer refuses to pay for a second line ("I only need one line"). In one run `990afda3` the agent tried to add LINE_UNL (a third line). The price ladder is not what lost it (no price objection); this is a plan-fit gap that A2 got lucky on once. Cause is not v1, but it is a 1-run to 3-run flip on a buyer that previously sold.
- **P-014 (-120 vs A1, +260 vs A2):** 1 of 3 sold (180). The buyer pays 12 and wants a calls-only plan; v1 does not give a value argument. Variance across 3 baseline outcomes (180, -200).
- **P-012 (-276 vs A1):** against A2 it is +552; the baseline pair disagree, so no regression is shown.

No buyer went from valid in every run to none against the pooled baseline except P-008 (1 of 2 baseline runs valid).

## 6. Side effects

| Metric | A1 (22 runs) | A2 (20 runs) | B (60 runs) |
|---|---|---|---|
| Agent turns per run | 3.91 | 4.50 | 3.95 |
| Orders placed | 10 | 8 | 30 (all 30 valid, each matches its last quote) |
| Double orders | 0 | 0 | 0 |
| Discount on orders | 10%: 1, 0%: 9 | 20%: 1, 0%: 7 | 5%: 2, 0%: 28 |
| Runs ending inconclusive (not graded) | 8 | 4 | 11 |
| Ended by agent | 4 | 7 | 9 |

Turn length did not change. Discount use fell sharply (2 of 30 orders discounted, both at the smallest step with the reason said); discount leak stays under 15 EUR per pass. The 11 inconclusive B runs (18%, A1 36%, A2 20%) are mostly 1-turn calls where the buyer hung up at the opening (P-001 x2, P-019, P-005, P-011), outside the pricing change. No `audit_failed` platform failures in this batch, unlike the 40-run batch on the drifted model: the 3 passes ran one at a time.

Remaining loss that v1 does not touch: after "I can't confirm X" (contract term, VAT, upload speed, channel list) the agent often ends the call or offers the exit (P-002, P-003, P-010, P-011, P-013). This is a facts gap, and it overlaps with `coach-1-facts` (commit 01a221dc-45ba), so measure any merge of v1 on top of that, not in isolation.

## 7. Generalisation

Would a hidden buyer benefit? Mostly yes, with limits.
- The text names no buyer, budget or persona detail and nothing is addressed to the simulated buyer. The ladder (ask budget, cheaper plan, waiver only on a stated fee objection, smallest discount with reason, 12-month commitment, month-13 list price) is generic sales policy that also matches `discount_policy`.
- The strongest, most general effect is mechanical: quote before order, `discount_pct` always explicit, order identical to the last quote, never a double order, no empty-discount 15% leak. Any buyer who says yes after `get_catalog` would have been a `no_quote` invalid order at baseline (P-018 pattern), so this will hold on hidden buyers.
- Price-sensitive hidden buyers will probably get a 5% instead of 10 to 20% at the first remark (cheaper per sale but a valid one), as P-020 and P-003 show. Cost: a handful of buyers (P-014, P-011) stay unsold when the real issue is a value argument or missing facts, which v1 does not address.
- Hidden buyers with fact questions (contract term, VAT, price lock) will behave like P-003 and P-011 here: lost on unknown facts, not on price. v1 does not help and the "never say a price from memory" line may make the agent more cautious. Do not count that as generalising value.
- Risk: Phase 1 still says "don't waste their time with questions" while the ladder step 1 asks what they pay and can pay; in these runs the agent usually reached the quote before asking, so the conflict was not shown to cost EUR. It would disappear if Juan's discovery change lands first.

## 8. What we don't know

- Baseline is 1 run per buyer per pass; the two baseline passes disagree buyer by buyer, so the per-buyer table is dominated by A-side noise. The development-branch commit needs 3 runs per buyer for the PR rule.
- B's total includes six buyers resting on a single sale in 3 runs (about +960 of the +1,726).
- The scorer is our estimate of the organizers' scorer.
- Only the Prompt node was re-read live; the two tool descriptions and the initial message in `agent/pablo-pricing-v1/` come from the earlier snapshot of the same commit (the earlier `compare_commits` listed only these 3 nodes as changed). I could not use the `happyrobot` MCP server (endpoint not found); the Prisma connector worked.
- Not examined in depth: why P-006 lost 1 of 3.

## 9. Recommendation

**Run more, then merge.** Under the team rule this is not a merge yet: the baseline has 1 run per buyer, below the 3 required on both sides. Everything else in the rule is met (delta +1481 to +1970 above 984, gain from 7 or more buyers, no double orders, no discount above 15%, lint passes) except the P-008 flag, which the transcripts attribute to plan-fit, not to v1.
Next step: run `development-branch` (01a21e9c-5b81) 3 times per buyer, sequentially to avoid the audit_failed load issue, and recompute `python3 scripts/score.py runs/development-branch/<commit> runs/pablo-pricing-v1/01a221d4-99d6`. If the delta stays above about 1,000 EUR per pass, hand it to the coach for a PR; the mechanics (P-018, no empty-discount default, 5% instead of 10 to 20% leaks) are safe to merge even if the total shrinks. Rework item for v2 (Pablo's `pablo-close`): the exit offer after an unknown fact, the "confirm X" request treated as a yes, and discounts given when list price already fits.
