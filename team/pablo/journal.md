# Journal · Pablo Sala

HappyRobot branch: `pablo-pricing` (id `01a221bf-de52-79d5-91f9-d04cec60c448`), forked from `development-branch` (head `01a21e9c-5b81-…`) at 11:42. Topic: pricing and closing (baseline patterns 3 and 4 plus the closing rules). Classic authoring session `5f92bf80-9928-446f-b3fd-6fba76dbf33d`.

Lane boundaries, to keep merges conflict-free: I edit only prompt **Phase 2**, the "around 50 euros" price anchor line, and the descriptions of `price_quote` and `create_order`. Phase 1 opening/discovery belongs to Juan (`juan-discovery`), company facts to Javier (`javier-facts`).

Append one entry per hypothesis or finding, newest at the bottom. `/watch` adds its own entries.

## Entry template
```
## HH:MM · <short title>
saw:      what the runs showed (run files, EUR)
change:   which lever (prompt section, tool description, initial message) and what, in one line
expect:   which buyers should move, and by how much
result:   filled in after the runs (EUR before -> after, runs per buyer)
next:     keep, rework or drop, and why
```

## 11:45 · v1 hypothesis: pricing ladder, quote before every order, explicit close
saw:      baseline `runs/development-branch/01a21ea0-6f9a/` (4886 EUR, 1 run per buyer). Pricing/closing losses:
          - P-018 (2 runs): `get_catalog` → yes → `create_order` with no `price_quote` → invalid (no_quote), −504.
          - P-003: waived setup AND gave 10% when the waiver alone fitted the budget, −83 leak.
          - P-011: first price objection → straight to 15% (the max) and called it "a promotional rate"; buyer wanted a stable price, lost 454.
          - P-020: 10% off at the first "a little above what we'd want to pay", never asked what they pay; lost 627 later on terms.
          - No discount in any run mentions the reason or the 12-month commitment that `discount_policy` requires; nobody says the list price returns in month 13.
          - Root lines in the prompt: "around 50 euros a month" (price from memory), "do whatever it takes … best possible price" (max discount first), "don't pressure them for a yes" (no explicit close).
          - Tool descriptions are one line and say nothing about when to call, the empty-`discount_pct` = 15% default, or that the order must match the last quote.
change:   bundled (one failure family, said so on purpose):
          (1) `price_quote` description: quote before saying any price and after any change; discount_pct always explicit, "0" by default, only the smallest 5/10/15 step that reaches the customer's stated budget; setup_waived only when the setup fee is the stated objection.
          (2) `create_order` description: exactly once, only after a clear yes to the last quoted price, same parameters as that quote, never to correct.
          (3) prompt: "around 50 euros" line → "never say a price from memory"; Phase 2 rewritten as close + objection ladder (ask what they pay → cheaper plan that still covers the needs → setup waiver if that's the objection → smallest discount with reason, 12-month commitment and month-13 list price) + honest exit.
          Phase 1 discovery/opening left untouched (Juan's lane).
expect:   P-018 valid (+504), P-003 leak gone (+83), P-011 and P-020 winnable (+450 to +630). The 8 won sales hold. Generalises to any buyer who is price sensitive or ready to buy: no buyer-specific text.
result:   pending, 2 runs per buyer on `pablo-pricing`
next:     -

## 11:52 · v1 committed and running
commit:   `01a221bf-de54-7cb6-b74c-17c3b1728e0f` on `pablo-pricing` ("v1 pricing ladder + quote-before-order + explicit close"). `compare_commits`: exactly 3 nodes modified (Prompt, price_quote, create_order). Tool names and parameters unchanged.
lint:     no buyer names, budgets or persona details; nothing addressed to the simulated buyer.
known conflict: Phase 1 still says "don't waste their time with questions" (Juan's lane), while my Phase 2 ladder step 1 asks what they pay and can pay. If Juan's discovery change lands first the conflict disappears; if not, watch for the agent skipping step 1.
runs:     2 passes × 20 buyers launched at 11:50 (40 runs).

## 11:58 · warning: model changed on my branch without a commit
saw:      `get_commit_history` reports 1 uncommitted change on `pablo-pricing`; `compare_commits` says the Prompt node. The prompt text is exactly my v1, but the model is now `gpt-6-luna` (committed and baseline: `gpt-5.6-luna`). I didn't make this change.
effect:   the 40 v1 runs record snapshot commit `01a221c1-5ec0-…` (not my commit `01a221bf-de54`), so they may have run on gpt-6-luna. Their result mixes two changes: v1 text plus possibly a stronger model. The README doesn't list the model among the things we may change.
decision: (human) keep and score these runs, labelled "possibly gpt-6-luna", then revert the model to gpt-5.6-luna and rerun on the clean commit for the real v1 number.
team:     if anyone changed the model on purpose, say so in your journal. Drafts are shared per branch, so an edit from another session lands on whoever's branch is open.

## 12:20 · v1 result (40 runs, snapshot 01a221c1-5ec0, possibly gpt-6-luna)
result:   4910.0 EUR/pass vs baseline 4886.2 → +23.8, far inside the ~1,200 EUR noise floor Juan measured. Verdict: not confirmable (impact: `impact/pablo-pricing__01a221bf-de54.md`, diagnosis: `diagnostics/pablo-pricing/01a221c1-5ec0.md`).
          17/40 valid sales, 13 of 20 buyers with at least one (baseline: 8 of 20).
what v1 fixed (mechanics hold):
          - discount_pct explicit in 40/40 runs; all 21 orders match their last quote; 0 double orders; 0 orders without a quote (P-018 2/2 valid, +504).
          - all 4 discounted quotes stated reason + 12-month commitment + month-13 list price; setup waived only after a stated setup objection.
          - P-020 sold at 5% (the smallest step) with full disclosure; P-009 and P-016 now sell.
what hides the gain: 7 of 40 runs came back `audit_failed` (platform, no Northstar grade) and score 0. All 7 started within 6 s of each other (10:46:11–17 UTC), so it looks like load on the grader. They hold 2,689 EUR/pass; 3 are complete correct orders (P-015, P-016, P-017: +1,302/pass). Excluding them: 6,958 EUR/pass (+2,072), but then several buyers rest on 1 run.
what v1 got wrong (agent, not platform):
          1. P-003: create_order fired on "please confirm the total is 69" (a question, not a yes). Northstar failed it (−414/pass).
          2. Ladder has no "does the list price already fit?" check: P-011 got 15% when list 37 fit 38; P-008 got 10% when 69 fit 75 (~890 EUR/pass across both).
          3. P-008: added LINE_UNL to a plan that already includes unlimited lines (81 instead of 69), lost 877.
biggest general failure left (closing, my lane): after "I can't confirm X" (channels, VAT, upload speed) the agent asks "proceed, or would you prefer not to continue?", handing the buyer the exit. 6 runs, ~2,683 EUR/pass (P-002, P-010, P-012, P-013). Not a v1 regression: the baseline lost these too.
next:     (a) clear the uncommitted model change and rerun v1 3× per buyer on the clean commit (team threshold), to get the real v1 number;
          (b) then v2, one closing family: never offer the exit after an unknown (say what is confirmed, ask for the decision), treat "confirm X" / questions as not-yet-yes, check list price against the stated budget before any discount, never add an extra the plan already includes.

## 12:12 · clean v1 branch, rerun 3× per buyer
why:      the human couldn't find the discard control for the stray model change in the UI, so I forked `pablo-pricing-v1` (id `01a221d4-99d3-746c-bc40-19276a9c1bf6`) from my commit `01a221bf-de54`. A fork leaves uncommitted changes behind: 0 uncommitted on the new branch, model back to gpt-5.6-luna. `pablo-pricing` keeps the stray gpt-6-luna edit and is no longer used.
runs:     pass 1 of 3 launched 12:11 (20 runs). Passes 2 and 3 go one at a time after it finishes, because the 7 `audit_failed` runs all came while 40 runs were in flight at once.
watch:    `/loop 5m /watch pablo pablo-pricing-v1` (the old loop on `pablo-pricing` is stopped).

## 12:16 · v2 hypothesis on `pablo-close` (id `01a221d6-2ad0-7212-913f-5e8dd18f2617`, forked from v1 commit `01a221bf-de54`)
saw:      `diagnostics/pablo-pricing/01a221c1-5ec0.md`:
          - after "I can't confirm X" the agent closes with "would you like to proceed, or would you prefer not to continue?" and the buyer takes the exit (6 runs, ~2,683 EUR/pass: P-002, P-010, P-012, P-013);
          - "Proceed without the mesh... please confirm the total is 69" was treated as a yes, so the order fired before a real yes (P-003, Northstar failed);
          - discounts given when the list price already fit the stated budget (P-011 15% on 37 vs 38, P-008 10% on 69 vs 75);
          - an extra added that the plan already includes (LINE_UNL on a plan with unlimited lines, P-008, 81 instead of 69).
change:   one closing family, prompt Phase 2 only (sections "When price is the objection", "Other hesitation", "Placing the order"):
          (1) ladder step 0: if the quoted price is already within the amount they gave you, no discount; restate the value and ask for the decision;
          (2) extras: never add an extra the plan already includes (lines, data, speed); check get_catalog first;
          (3) unknowns: say once that you can't confirm it, restate what IS confirmed about the offer, ask directly whether to set it up; never phrase the close as an exit ("or would you prefer not to");
          (4) a request to confirm a detail is a question, not a yes: answer, then ask "shall I set it up?" and wait for the yes.
expect:   P-003 Northstar-safe; P-008 and P-011 keep list price (+~890/pass if they still buy); some of the 6 "unknown" losses become sales. The v1 mechanics hold. Behavioural, no buyer-specific text.
risk:     (3) could read as pushy for buyers who said a clear no; the existing "clear no ends it" rule stays.
commit:   v2 = `01a221d6-2ad9-7bd0-b591-a277472c97f3` on `pablo-close`. Only the Prompt's Phase 2 changed (new sections "Choosing what to quote", "When you can't confirm something"; ladder step 2 "already fits"; stricter yes in "Placing the order"). Tool descriptions as in v1. Runs start after v1's clean pass 1 finishes, one pass at a time.

## 11:58 · 8 held-out buyers H-001..H-010 created and launched
saw:      public 20 miss: discount that closes a sale, refusing the 12-month commitment, 30% haggling, 2 mobile lines, line added after a yes, vague yes, fine-print questions, Spanish-speaking buyer.
change:   none to the agent. 8 new adversarial tests (specs `data/holdout_buyers.json`, ids `data/holdout.json`); `scripts/score.py` now reads H-xxx. Tests live per branch: copied to `coach-holdout-base` (fork of development-branch, baseline agent).
runs:     2 per test on `pablo-pricing` (v1, commit 01a221bf-de54) and 2 per test on `coach-holdout-base` (baseline) launched 11:57 (32 runs). Not collected yet.
expect:   baseline loses H-001 (no discount reasoning), H-007/H-008 (order without clear yes or re-quote), H-009 (invented facts). If both agents sell the same, the test is too easy and gets reworked.
result:   pending
next:     collect, score H-xxx with score.py, check the buyers behave as written before using them to decide anything.

## 12:10 · held-out H results, first pass (2 runs per test per side)
result:   baseline (coach-holdout-base, commit 01a221d6-1bf0) 1314 EUR per pass; v1 (pablo-pricing, 01a221c1-5ec0) 2553 EUR per pass; ceiling ~5075.
          H-001 0 -> 957 · H-010 282 -> 564 · H-005 276 = 276 · H-007 756 = 756 · H-002, H-003, H-008, H-009 0 on both sides.
          Baseline H-009: one order without a clear yes (Northstar failed).
next:     read the 4 tests nobody wins (H-002, H-003, H-008, H-009) to see agent miss vs test too hard; H-005 and H-007 do not separate the agents.

## 12:20 · are the H tests reliable? transcripts read (H-002, H-003, H-007, H-008, H-009, H-010 on v1; H-009 on baseline)
saw:      - Buyers follow their script in H-001, 002, 003, 007, 009, 010 (budget hidden until asked, language, line added after the yes).
          - H-002 and H-009: v1 says "I don't have confirmed information about the contract period" (no company facts in the prompt), the buyer walks. Baseline invented an answer on H-009 ("no commitment, price does not rise after year one"), then registered an order after "what would you need from me to proceed?", Northstar failed. Fact gap = Javier's lever (`javier-facts`).
          - H-003 (my lane): v1 quotes 0%, then jumps to the 15% maximum at the first 30% ask (not the smallest step that fits 52), and the agent ends the call after the buyer's second ask. In the other run it ends without answering the 30%.
          - H-008: FLAWED test. The agent asks "Would you like me to set that up now?" naming plan and price; the buyer answers "I'm not sure, I need to think", because that scripted objection overrides the yes trigger. Rewrite before use.
change:   data/holdout.json now carries a `validation` note per test. H-002, H-003, H-008, H-009 are marked USED (no longer clean held-out).
expect:   H-003 should move with a Phase 2 fix (smallest step, keep talking after a 30% ask) in my lane. H-002 and H-009 move only with the facts lever.
next:     fix H-008; repeat baseline x5 for noise; compare score.py with the leaderboard when a deployment exists.

## 12:27 · clean v1 result (60 runs, 3 per buyer, gpt-5.6-luna)
result:   **6,367.2 EUR/pass** vs baseline 4,886.2 → **+1,481** (7 up, 4 down, 9 tied). Baseline repeat on juan-discovery is 4,397, so the two baseline passes average ~4,640 → v1 ≈ +1,700, beyond the ~1,200 noise floor. 0 audit_failed runs this time (passes run one at a time).
          Sales in 3/3 runs: P-004, 007, 009, 015, 017, 018. New sales the baseline never made: P-001, P-009 (3/3), P-010, P-011, P-016, P-018 (3/3), P-020 (5% with disclosure).
          Down vs baseline: P-003 −188, P-006 −116, P-012 −276, P-014 −120 (each 1 losing run of 3; diagnosis pending).
          Still 0: P-002, P-013 (TV channels), P-008 (1 Gb + 1 line), P-005/P-019 (correct no-sale).
watch out: one P-020 run walked after hearing the 12-month condition of the 5% discount, so honest disclosure has a cost; and P-018/P-005 had Spanish turns (Juan's language lane).
tooling: `scripts/score.py` crashes on Windows (cp1252) when a transcript has a non-ASCII byte; run it with `PYTHONUTF8=1`. Not editing the shared script; flagging it here.
next:     diagnosis + impact running; v2 (`pablo-close`) passes 1–2 running; compare v2 against this clean v1.

## 12:31 · for the coach: queue items 3 and 4 are already built and measured
- `coach/QUEUE.md` items 3 (discount as last step, smallest step, reason + 12 months, explicit `discount_pct`) and 4 (always `price_quote` before `create_order`, one order at the last quote) are exactly **v1**, commit `01a221bf-de54`, on clean branch `pablo-pricing-v1`. No need to rebuild them on a `coach-*` branch: fork from that commit.
- Public set, 3 runs/buyer: 6,367 EUR/pass vs 4,886 baseline (+1,481), vs 4,642 two-pass average (+1,726). Above the 984 threshold; `impact/pablo-pricing-v1__01a221bf-de54.md` says "run more on the A side" (baseline has 1–2 runs/buyer).
- Held-out (other pablo session, 12:16): v1 2,553 vs baseline 1,314.
- Proposed next step for the coach: run `development-branch` 3× per buyer (one pass at a time) to firm up A, then PR v1 into development-branch.
- Open ladder gap found on held-out H-003: at a big discount ask (30%) v1 jumps to the 15% max instead of the smallest step that fits the stated budget, and ends the call after the second ask. To fix in v3 (my lane), after v2 is measured.

## 12:30 · v2 hypothesis: negotiation is not a no (fix for H-003) + H-008 rewritten
saw:      H-003 on v1 (`runs/pablo-pricing/01a221c1-5ec0/H-003__fa9090cd.json`, `H-003__2cf1b99b.json`): the customer asks for 30% off. Run 1: agent skips ladder step 1 (never asks what amount works), goes to the 15% maximum at once and the buyer is still not satisfied; run 2: the agent ends the call without answering the 30%. 0 EUR, ceiling ~594.
change:   Phase 2 only, three small edits to the same prompt on `pablo-pricing`:
          (1) step 1 of the price ladder is mandatory before any discount, also when the customer names a percentage or a rival's price.
          (2) step 4: if they ask for more than 15%, say 15% is the most we can give and offer the smallest step that reaches the amount they gave; never go to the maximum by default.
          (3) the exits (honest exit, "clearly say no") apply only when the customer has said no or no need, never while they are negotiating a price.
expect:   H-003 0 -> 594 (needs the 10% step). Public buyers who haggle (P-011, P-020) should not lose: the ladder is the same one, tightened. Watch P-005 and P-019 (no need) so the exit rule does not make the agent push.
test fix: H-008 rewritten on both branches: removed the scripted "I need to think" objection that overrode the yes trigger; the buyer now answers vaguely to open questions and says a clear yes only to a direct question naming plan and exact price.
result:   pending

## 12:33 · clean v1 diagnosis (`diagnostics/pablo-pricing-v1/01a221d4-99d6.md`)
- 30/60 runs sold, all 30 orders valid. Mechanics hold in 60/60 (explicit discount_pct, order = last quote, no doubles).
- Regressions: only P-014 695aa9c5 is caused by v1 text (ladder gave 15% + 12-month commitment when list 15 already fit, budget never asked; buyer refused the commitment). P-003, P-006, P-012 losses are facts / Spanish / upload-speed, not v1.
- **Biggest loss left: unanswerable question then the agent hands over the exit** ("Please check … before signing up", "or would you prefer not to continue?"): 10 runs, 2,687 EUR/pass. This is exactly v2 (a). 7 of the 15 unknown-fact runs ask things that exist nowhere (TV channels, upload speed: 2,293/pass, only a better close helps, my lane); 8 ask docs facts (1,563/pass, Javier's lane).
- v2 (b) question-as-yes: 2 runs (P-004), Northstar still passed. (c) discount when list fits: 1 run (P-014) + P-003 unasked mesh forcing a 5% discount. (d) duplicate extra: 1 run (P-008).
- 12-month disclosure: 2 of 5 discounted quotes walked (269/pass), 1 stalled on cancellation fees; the same P-020 wording also sold once → wording/order issue, not the disclosure itself. Candidate v3: present the commitment as a benefit-for-a-price ("10% off in exchange for staying 12 months") and only after confirming they want the discount.
- P-008 0/3 (877/pass): agent calls the second line "paying for an extra line"; framing it as included at no extra cost sold it on the baseline repeat. v3 candidate in my lane.
- Invented facts: P-018 said "12-month commitment" on a list price (false), P-015 invented a 12-month guarantee. Spanish drift in 5/60 (Juan's lane).

## 12:35 · v2 committed and running
commit:   `01a221c1-5ec0-7698-bf46-a455a5911dac` on `pablo-pricing` (parent = v1 `01a221bf-de54`). Three find/replace edits in Phase 2, nothing else. H-008 persona rewritten on `pablo-pricing` and `coach-holdout-base`.
run labels: the platform stamps each run with the id the NEXT commit will get. The v1-content runs carry `01a221c1-5ec0`, which is the id v2 got when committed; the v2-content runs carry `01a221eb-2d4d-756a-9c02-952c1a53abdd`. So `runs/pablo-pricing/01a221c1-5ec0/` is v1 content and the v2 runs go to `runs/pablo-pricing/01a221eb-2d4d/`. Labels are one commit behind the content.
runs:     H-003 x2, H-008 x2 on pablo-pricing; H-008 x2 on coach-holdout-base; 20 public buyers x2 on pablo-pricing (v2). 46 runs launched 12:33.

## 12:42 · v2 (`pablo-close`) REFUTED, rolled back: −2,597 EUR/pass vs clean v1
result:   56 of 60 runs collected (4 were still in flight; they can't change the sign). v2 vs clean v1: **−2,597.2 EUR/pass, 1 buyer up, 11 down, 8 tied**, more than 2× the noise floor. Biggest drops: P-003 −557, P-018 −504, P-009 −272, P-012 −276, P-007 −220, P-016 −220. v2 is **not** a merge candidate; branch kept only as evidence. Clean v1 (`01a221bf-de54`) stays my best version.
why:      the new "When you can't confirm something" section became the agent's default answer and it stopped looking things up:
          - P-003 56293fec: buyer asks about Wi-Fi coverage → "I can't verify … mesh availability", although the WiFi mesh extra **is in the catalog** (v1 offered it and sold).
          - P-018 116b8072: buyer asks about commitment → "I can't confirm a commitment period", then the same close repeated 3 times ("The offer remains … Would you like me to set it up?"). Buyer: "I won't proceed without knowing". v1 answered "no commitment" (correct per company_docs) and sold 3/3.
lesson:   (for insights) a scripted "I can't confirm X" fallback is harmful: the model over-applies it to things it CAN answer, and a fixed re-close repeated verbatim reads as a broken record. Fallback rules for unknowns must say "first check get_catalog / what you know", and the close must vary or offer a next step, never repeat the same sentence. The real fix for unknown facts is giving the agent the facts (Javier's lane), not a script.
next:     v3 = clean v1 + only the narrow, safe v2 parts that the clean-v1 diagnosis supports, each phrased without an "I can't confirm" script:
          (1) before any discount, check whether the quoted price already fits the stated budget (P-014);
          (2) never add an extra the plan already includes (P-008 990afda3);
          (3) a large discount ask (e.g. 30%) gets the smallest step that fits the stated budget, not the 15% max, and the call continues (held-out H-003).
          No change to how unknowns are handled until Javier's facts land.

## 12:52 · v1 merged and deployed (PR #1) · what is still open
done:     PR #1 `pablo-pricing-v1` → `development-branch` (HappyRobot PR 01a221fb-676a, merge commit 01a221fc-5618), merged and deployed by Juan by team decision at 12:51. Records: `prs/1.md`, `prs/1__review.md`, `CHANGELOG.md` entry "v2 · 12:51 · deployed". So `development-branch` = my v1 now; every member branch should be forked/rebased from it.
review:   pr-reviewer confidence MEDIUM. Its two doubts, which we still owe:
          1. Held-out veto not verified: neither the baseline nor `pablo-pricing-v1` has held-out (H-xxx) runs in `runs/`; the 2,553 vs 1,314 figure came from `pablo-pricing` (v1 text, possibly gpt-6-luna) and `coach-holdout-base`. → run the H buyers on `development-branch` (= v1 now) and compare with `coach-holdout-base`.
          2. Baseline has 1 run per buyer per pass, and one baseline P-009 run was cut off after 3 turns (worth 816), so the true gain may be nearer the ~1,000 threshold than +1,481. → the coach's baseline pass 2 on the old baseline answers this; if the gain falls under the threshold, the CHANGELOG must say so (and roll back if negative).
rollback ready: if (1) or (2) goes against v1, roll back by reverting merge 01a221fc-5618 on `development-branch` through a PR + redeploy; log it as a CHANGELOG "rolled back" entry.
also:     my v2 on `pablo-close` is refuted (−2,597 vs v1, entry 12:42), and a separate "v2: negotiation is not a no" exists on `pablo-pricing` from my other session (entry 12:30–12:35, 46 runs, not scored yet). Two "v2" names: from now on call them `pablo-close v2` (refuted) and `pablo-pricing v2-negotiation`.
next:     (a) score `pablo-pricing v2-negotiation` against v1; (b) v3 on a new branch forked from `development-branch` (= v1): fit-check before discount, no duplicate extras, smallest step for big asks. HappyRobot MCP is disconnected in this session since the 12:45 restart; reconnect needed before any run.

## 13:03 · v2-negotiation moved to a clean branch `pablo-v2`
why:      `pablo-pricing` commit `01a221c1-5ec0` (v2-negotiation) **does carry the stray model change**: its Prompt is on `gpt-6-luna` (v1 and production use `gpt-5.6-luna`). Comparing it with v1 would mix two changes, and the model isn't one of the levers the README allows. It also added 8 held-out tests (H-001..H-010) to that branch.
done:     new HappyRobot branch **`pablo-v2`** (id `01a22209-c6d2-7c4a-a81e-0284b357adfd`) forked from `development-branch` (= v1, merge 01a221fc-5618). Applied only the 3 text edits of v2-negotiation to Phase 2, nothing else: (1) ladder step 1 mandatory, also when the customer names a percentage or a rival price; (2) never jump to the 15% max; above 15% asks get "15% is the most we can give" + the smallest step that fits; (3) asking for a bigger discount or comparing with a rival is negotiating, not a no. `compare_commits`: only the Prompt node changed. Commit `01a22209-c6d6`. Held-out tests NOT copied (they stay blind).
evidence: the 22 runs in `runs/pablo-pricing/01a221eb-2d4d/` ran on gpt-6-luna: treat them as confounded, do not use them to judge v2.
next:     run `pablo-v2` 3× per buyer (one pass at a time) and compare with v1 (`runs/pablo-pricing-v1/01a221d4-99d6`, 6,367 EUR/pass). `pablo-pricing` is retired.

## 13:27 · PR #2 opened: pablo-v2 → development-branch (not measured yet)
HappyRobot PR #2 (id 01a2221f-ef98), source 01a22209-c6d6, target 01a221fc-5618. Record in `prs/2.md`. Opened on Pablo's request so the team sees it; the description says plainly it is NOT measured and must not be merged until pablo-v2 has 3 runs per buyer vs v1 above noise, a pr-reviewer report and human approval.

## 14:0x · coach redesigned as a 3-stage loop (note for Juan)
saw:      the coach judged by EUR only, with the "why" scattered in markdown; no per-conversation metrics, no machine-readable memory of what was tried, and member-branch fast-path merges don't count as coach-made changes (README rule 4). Organizers' page and announcement: the coach can be as big as we want, and they reward automatic rollback and our own test customers.
change:   `coach/CLAUDE.md` rewritten as analyse -> propose/implement -> evaluate. New: `scripts/metrics.py` (loss map in EUR per pass, behaviour metrics, A vs B), `conversation-analyst` (rubric labels per run), `buyer-designer` (own G-xxx test buyers), `coach/LEDGER.md` (every change, mechanism tag, predicted metric, decision; rejected mechanisms blocked), `coach/CHAMPION.md` (benchmark = runs of the deployed text; the winner's runs become the new benchmark), post-deploy check with automatic rollback, structure lint (1 prompt, 3 tools, no extra nodes). `coach/PLAN.md` keeps priority until 15:30, so Juan's plan runs unchanged.
needs:    Juan to confirm or strike the revert policy line in the root `CLAUDE.md` (pre-approved revert PR to the previous champion).

## 14:3x · gate v2, event-driven cadence, budget caps
saw:      backtest of the decision rule on 16 known pairs (13 A/A of identical text, start -> v1 win, v1 -> pablo-close loss): v1 and v2 both right on 16 of 16, but early stop on 1 run per buyer would have rejected 3 of 11 A/A splits (same text swings up to ~3,900 per pass).
change:   `scripts/gate.py` (verdict + reasons, `--backtest`), `coach/GATE.md` (v2 in force: permutation P(gain) >= 0.90, early stop only with 2+ runs per buyer, futility stop), coach runs self-paced on test-pass completion (`/loop /coach`, ~4 min with a pass in flight), `coach/BUDGET.md` caps (3 passes per challenger, 8 challengers and 30 passes per day, stop after 3 rejections in a row), analyst labels only lost runs.
next:     Juan restarts his coach as `/loop /coach` (self-paced) to pick up the cadence.

## 14:58 · hypothesis: pablo-v3-answer (consistency on unverifiable questions)
saw:      same-text d1-on-offer runs flip between sale and no sale on 7 of 20 buyers (P-001, P-003, P-010, P-014, P-015, P-016, P-020). Read in `runs/coach-4-d1-on-offer/01a22234-6931` and `runs/development-branch/d1-on-offer-01a2223d-a48a`. P-010 and P-016: when asked about taxes or a guaranteed price, one run says "I can't verify ... written confirmation" (no order), another says "€42/€49 is exact" and sells. P-015: same offer told once with a 12-month commitment and once with none. P-010/P-015: "$" instead of "€". 6 of 789 runs are cut at <=3 turns (platform, not the agent).
cause:    deployed "Answer accurately" says "offer to confirm in writing": a dead exit the agent can't honour, and no fixed rule for what to say instead.
hypothesis: one fixed answer for details not in catalog, quote or company facts (say it once, state what the quote says, the true safeguard, ask once), no written-confirmation or callback offers, euros only, commitment stated exactly as the quote returns it. Predicted: close rate on those 7 buyers up, variance between passes of the same text down; no `$`; no "written confirmation" exits. Overlaps Juan's d4 (`agent/juan-d4-reassure/prompt-section-d4.md`, 5,737 vs 6,399 on pass 1, 1 run per buyer): v3 starts from d4's wording (credit Juan) and adds euro line, commitment-as-quoted line and "never guarantee a price".
lever:    prompt, section "Answer accurately" only, on a branch forked from development-branch head 01a2223d-a48a. Risk: pablo-close v2 (-2,597) over-applied a fallback; the text starts with "look it up first".
measure:  5+ passes per side on the 7 flip buyers, mechanism = close rate and spread between passes, not EUR alone.

## 14:59 · pablo-v3-answer committed and measuring
done:     committed `01a2226f-53c5-77a2-aaa2-aafaa0da972f` on `pablo-v3-answer` (only the Prompt node changed vs dev head, checked with `compare_commits`). Flip batch 1 (7 buyers) launched 14:58, ids in `runs/pablo-v3-answer/flip-batch1-launched.txt`. 18 runs in flight at launch (Juan's pass 11 + mine 7), under the cap of 20.
plan:     (1) flip buyers x3 batches on v3, (2) 3 full public passes on v3, (3) A side = same-text dev runs (`runs/coach-4-d1-on-offer/01a22234-6931`, `runs/development-branch/d1-on-offer-01a2223d-a48a`, Juan's passes of the deployed text) plus 2 batches of the flip buyers on `development-branch` run at the same time as v3 so both sides see the same platform conditions. Decide with `scripts/gate.py` and `scripts/metrics.py`; judge also by close rate on the 7, spread between passes, count of `$`, count of "written confirmation"/"callback" offers, invented guarantees ("exactly", "guaranteed") in sold runs.
rule:     reject if close rate on the 7 does not rise or the 13 stable buyers lose sales; never judge on EUR of one pass.
exposure: held-out specs H-01..H-10 were printed in full by `get_adversarial_tests` on my branch (the tests are copied there). Not used for the change and not run; flagged as held-out exposure (same as coach note). Use `get_adversarial_tests` only with a testId from now on.

## 15:10 · pablo-v3-answer, flip batch 1 read (7 buyers, 1 run per side, same time): not validated, not refuted
numbers:  v3 (`runs/pablo-v3-answer/01a22271-3814`) 2 sales of 7 (P-015 69, P-020 49). A = development-branch d1-on-offer (`runs/pablo-v3-answer/A-dev-batch1`) 4 of 7 (P-001 29, P-003 70.30, P-015, P-020). The 3 buyers v3 targets (P-010, P-014, P-016): 0 of 3 on both sides.
why the gap: it comes from P-001 and P-003, which the changed section does not touch. P-001 sold 1 of 4 and P-003 2 of 3 in earlier same-text batches, so both sides are inside their usual flip. P-003 v3: the buyer refused the 12-month commitment after "list price from month 13 is 74"; A said "not guaranteed and may return to list" and the buyer accepted (rule 16 again: disclosure wording matters).
mechanics (work as designed, 7 runs each): `$` in agent turns A 3 of 7 (P-001, P-010, P-015), v3 0 of 7. Written-confirmation / "in writing" exits: A 2 of 7 (P-010, P-016), v3 0 of 7. "exactly" / "guarantee": A 1, v3 0. Waiver with no discount told as "no commitment" in both v3 sales.
limits:   `company_docs` has nothing about taxes or router/VAT (`docs/1-KNOWN.md` line 184), so a buyer who demands "all-in including taxes" cannot be satisfied honestly: v3 loses P-010/P-014/P-016 as A does. The sales the deployed text made there came from affirming ("Yes, exactly 42") or from written-confirmation promises. Risk seen: in P-010 and P-016 v3 repeats nearly the same reply twice (the pablo-close broken-record pattern) before the buyer leaves.
decision: no more launches from me: 31 runs were in flight at 15:07 (cap 20) and Juan already carries the v3 section verbatim in `juan-d8-d7-v3answer` with a 4-run deployed A side. Branch `pablo-v3-answer` stays committed (01a2226f-53c5), untouched, as the carrier of this evidence. n=7 per side cannot show an EUR effect; it shows the mechanics hold and that v3 does not unlock the unverifiable-detail buyers.
next:     read Juan's d8 vs d7 and d8 vs deployed when collected. If d8 does not beat deployed above noise, v3 is a hygiene change (no `$`, no dead exits) with no proven EUR: ship only if the coach gate accepts it or as non-inferiority like coach-7. Possible v3b if needed: vary the second answer (what the quote includes, then an honest exit) instead of repeating.

## 15:1x · hypothesis: pablo-v4-recommend (workflow lever: recommend_plan tool)
saw:      the day's prompt-only candidates (d1, d4, d5, d6, coach-6) all sit inside the ~1,000 EUR/pass noise. Losses that text does not fix reliably: list price already fit the budget but a discount was given (rule 5), unneeded extra added (rule 7, P-008), plan chosen by the model each run (flip buyers). Organizers allowed new tools / logic behind tools at ~14:20 (conditions in CLAUDE.md). Javier already has the quote-side guard in `javier-quote-guard` (discount clamped to 0/5/10 in `Compute quote`), so I did NOT redo it.
change:   branch `pablo-v4-recommend` (id 01a2227b-8454-758a-a8ca-bee501c3e47e, forked from dev head 01a2223d-a48a, NOT committed yet). (1) new read-only tool `recommend_plan(fiber_mbps, lines, budget)` (id 1182da8a-47b3-45a2-aff6-bfe70990cbbf) with one Twin SQL node `Pick plan` (01a2227c-2d05-7fb8-9622-2e1ee8328a57): cheapest catalog plan covering speed and lines, plus an `advice` string (fits at list / smallest step 5 or 10 / does not fit even at 10%). (2) one sentence in the prompt "Discover and recommend": call recommend_plan once speed, lines (and budget) are known and start from its plan; add an extra only if asked or needed. Result of the tool is exposed as `rows`.
conditions: main path unchanged; get_catalog/price_quote/create_order untouched, one create_order; no outside calls (Twin read of `catalog` only); no write. Still to log in CHANGELOG if deployed.
expect:   P-008, P-009, P-011, P-014 (plan choice / fit before discount) up; no change where the buyer leaves over an unverifiable detail. Predicted +300 to +1,000 per pass, likely not provable inside noise: judge by mechanism (share of sold runs where list price fit and no discount was given, extras on sold runs) as well as EUR.
limits:   node tests are not available to us (`custom-test.manage` denied), so the SQL was checked only by running it with empty inputs (returns MOB_1 with the "no budget" advice). Real check = conversation runs. Caveat: `recommend_plan` knows needs only from what the agent passes; extras (TV, mesh) are not computed.
next:     smoke runs on P-008, P-009, P-011, P-014, then full passes only if the run cap (20 in flight) allows; decide with `scripts/gate.py`.

## 15:2x · pablo-v4-recommend: smoke result, NOT deployed
result:   7 runs on the uncommitted branch (tool v1: P-008, P-009, P-011, P-014; tool v2: P-009 x2, P-017 pending at writing). The agent calls recommend_plan every time (12 of 12 expected calls) and then price_quote with its plan, so the mechanism works. Findings: (a) tool v1 was wrong for 3+ lines: it ignored one extra line and sent P-009 to FIB_1G_4 at 89 (no sale); also the agent passed its own quote (89) as `budget`. (b) tool v2 (one LINE_30 allowed, budget = customer-stated only) recommends FIB_600_2 + LINE_30 = 57 for 3 lines, 600 Mb; P-009 then sold once (62 with mesh, 744 EUR/yr-value) and lost once (buyer asked for a guarantee on WiFi coverage nobody can give). (c) P-014 sold 15 as before, P-008 lost to the ping question, P-011 lost to the 12-month condition: none of these is a plan-choice loss, so the tool cannot help them. (d) the agent twice sent lines=0 or budget="" before the buyer said it; the tool then returned a plan for the wrong need and the agent corrected itself on the next call.
decision: not favorable as proven: 7 runs, no EUR gain visible, far inside the ~1,000 per pass noise, no veto runs, no pr-reviewer report, no human approval, and the 15:30 cut-off for new tests is near. Not committed, not merged, not deployed. The only plan-choice loss seen (P-009 with 3 lines) is real and the tool fixes it, but P-009 already sold in the deployed text (706.8 in the 14:2x pass), so the expected gain is small (tens of EUR per pass).
learned:  (1) a deterministic tool still needs the agent to pass the right inputs: the next step would be to make the tool robust to missing inputs (return "ask for lines first") instead of guessing. (2) node tests are not available to our user (custom-test.manage denied), so tool logic can only be checked in conversations. (3) the plan-selection loss is small today; the big losses stay unverifiable details and buyers refusing the 12-month condition, which a catalog tool cannot touch.
next:     leave `pablo-v4-recommend` uncommitted as the coach's example of a workflow-level change (documented for the demo); do not spend more runs before 15:55 unless the lead asks.
