---
description: One cycle of a member's improvement loop on their own HappyRobot branch: measure, decide, diagnose, change, relaunch. Loop it: /loop /iterate juan juan-discovery
argument-hint: <member> <HappyRobot branch name>
---
Improvement loop for member `$1` on HappyRobot branch `$2`, built on top of what `development-branch` already sells (the deployed version is the bar to beat). Read `CLAUDE.md` rules first; they all apply. Classic authoring mode. Workflow `01a21e9c-59fa-73bc-9070-dd865b291fc8`, prompt node `01a21e9c-5a29-7c7f-bf82-a0da31f74cde`, agent node `01a21e9c-5a29-7c7f-bf82-a0dea6519754`. Buyer test ids: `data/buyers.json` (public) and `data/holdout.json` (held-out, ids per branch).

Each cycle does exactly one of the steps below, the first that applies, then syncs and stops. The state lives in `team/$1/journal.md` (last entry) and in HappyRobot.

0. **Start.** `git pull --rebase origin main`. `get_connection_info` must say "Hackathon Nov 28 - Team 07". If local time is 15:40 or later: stop the loop, write a final journal entry, and do nothing else.
1. **Runs in flight on `$2`?** If any public or held-out run on the branch is queued or running, collect only the completed ones (run-collector subagents, 5 buyers each) and stop. Never edit the branch while runs are in flight.
2. **Measure.** If the branch head (latest commit) has fewer than 3 runs per public buyer, launch the next pass: the 20 public buyers once, plus the discriminating held-out buyers once (see `data/holdout.json` validation; skip the guards after their first run). One pass at a time, in parallel within the pass. Stop.
3. **Decide.** With 3 runs per public buyer on the head:
   - `python3 scripts/score.py runs/<A> runs/$2/<head commit dir>` where A is the latest version of `development-branch` with 3 runs per buyer (today: `runs/pablo-pricing-v1/01a221d4-99d6` is the same agent text as v2; add `runs/development-branch/<v2 dir>` when it has runs).
   - Noise threshold: `python3 scripts/score.py --noise` on batches of the A text (public section), at 3 runs per side.
   - **Keep** if the public delta beats the threshold, comes from at least 3 buyers, adds no double orders, discounts above 15% or orders without a clear yes, and the held-out delta isn't negative beyond its own noise (held-out section). Then write the PR text to `prs/` and tell the human: never open, approve or merge a PR into `development-branch` yourself in this loop.
   - **Reject** otherwise: restore the branch's prompt to the A text (`update_prompt` full_replace with `development-branch`'s prompt), commit "revert dN", and log what was learned.
   - Either way: journal entry with before -> after, runs per side, buyers up/down, and the verdict.
4. **Diagnose.** Start the `test-diagnostician` subagent on the head's public runs (it never reads held-out transcripts). Rank the remaining losses by EUR per pass.
5. **Change.** Pick the biggest loss that (a) shows in at least 2 public runs, (b) is general (would hit buyers we have never met), (c) isn't being worked on by a teammate (read `BOARD.md` and the other journals). Write the hypothesis in the journal first (saw / change / expect, with run files). Then make one focused edit: prompt section, initial message or a tool description, in general words, preferring to replace lines over adding them. Lint: no public or held-out buyer's name, budget or detail; nothing aimed at the simulated buyer; tool names and parameters untouched; no price from memory. `commit_branch` with "dN: <idea>". Then go to step 2 next cycle.

Held-out buyers are blind: never open `H-*.json` transcripts or `data/holdout_buyers.json` specs; use only their totals, only as a veto.

End each cycle with `scripts/sync.sh "iterate($1): <what happened>"` and a reply of three lines or fewer: state, number, next step.
