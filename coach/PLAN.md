# Plan for the rest of the day · team decision 13:45

The coach reads this first every cycle. It overrides `coach/QUEUE.md` until 15:30. Humans edit it; the coach only ticks the boxes.

## Where we are (13:45, `BENCHMARK.md`)
- Starting agent: 5,796 EUR per pass. Pablo's v1 (deployed 12:48): 6,814, **+1,018**.
- **Deployed now: Javier's offer-selection** (merge 01a22220-ccd0, 13:28). Measured 6,671 over 2 runs per buyer: inside the noise of v1, not proven better or worse. It replaced v1's tool descriptions.
- **Best version tested so far: Juan's d1** (`juan-discovery` 01a221ff-65d4, on top of v1): 7,096 over ~3 runs per buyer, +282 vs v1, close rate 50% -> 57%, the highest of every batch. Not on dev.
- Noise: identical text differs by up to ~450 between batches (v1 copy 6,367 vs v1 on dev 6,814). Nothing under ~800 is proven with 2 runs per buyer.
- Untouched money: **P-002 and P-013 sell 0 in every version** (~2,000 EUR per pass). Both ask for the exact TV channel list, which exists nowhere; the agent says "I can't confirm" and the buyer leaves. Hidden buyers will ask unverifiable details too.

## Steps, in order
- [ ] **1. Measure what's deployed.** (pass 1 of 3 launched 13:52 on dev head after the 10% cap hotfix) 3 runs per buyer of `development-branch` (offer-selection) now, one pass at a time. This is the reference for everything below.
- [ ] **2. Candidate A** (branch `coach-4-d1-on-offer` committed 13:55, runs start after step 1 pass 1) = Juan's d1 Phase 1 on top of current dev.** Branch `coach-4-d1-on-offer` from `development-branch`; port only d1's Phase 1 text (opening, one or two need questions, short turns, language lock, nearest plan as cover). 3 runs per buyer.
- [ ] **3. Candidate B = A + risk reversal for unverifiable details.** When a buyer asks for something we can't verify (a channel list, a competition, a speed detail), don't say "I can't confirm" and stop. State what we do know (what the pack or plan includes, from the catalog), then a true concrete reassurance from the company facts (no commitment on base plans, free portability, install in 48 h), and ask for the decision once. Never invent a channel or a right. Lesson from Pablo's v2: no scripted "I can't confirm X" sentence, and keep looking things up first. 3 runs per buyer.
- [ ] **4. Decide at ~15:10.** Open a PR for the best of dev / A / B only if it beats dev by more than the noise threshold for the runs used and the close rate doesn't fall. Otherwise keep dev. If offer-selection measures clearly below v1 (6,814) in step 1, open a revert PR to v1 (01a221fc-5618).
- [ ] **5. 15:30 freeze.** No new branch or test after 15:30. Last merge + deploy by 15:55, `development-branch` = deployment.

## Rules for the rest of the day
- Members stop starting new ideas. Juan, Javier and Pablo: help by reading transcripts of A and B, and prepare the demo.
- Nothing more reaches `development-branch` outside a coach PR approved by a human (the 13:28 merge skipped the PR and the review).
- Run passes one at a time (20 runs in flight at most) to avoid `audit_failed`.
