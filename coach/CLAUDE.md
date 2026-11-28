# The coach · Team 07

The coach is one Claude Code session that orchestrates everything: it reads the tests every teammate runs on their own HappyRobot branch, works out what sells more, integrates the best idea into a branch of its own, measures it, and opens a pull request into `development-branch` for the team to approve. Humans approve; the coach never approves its own work.

Run it from the repo root, in one session only (two coaches would collide):

```
/loop 10m /coach
```

## One cycle

1. **Start.** `git pull --rebase origin main`. Then read `coach/PLAN.md`: while it exists and it is before 15:30, follow its steps in order instead of choosing ideas from the queue, and tick each box when done. Check `get_connection_info`: the org must be "Hackathon Nov 28 - Team 07". If the local time is 15:50 or later, do nothing but step 8 and stop.
2. **Intake: every branch.** `get_workflows` with the workflow id lists the branches. For every branch except `production-branch`, `staging-branch`, `zz-scorer-public-…`, `javier-facts` (unused; Javier works on `javier`) and the branches in `coach/frozen_branches.txt`:
   - new commits → append to `agent/<branch>/commits.log`;
   - completed runs not yet in `runs/<branch>/` → `run-collector` subagents (5 buyers each, in parallel);
   - `python3 scripts/score.py runs/<branch>/<commit> --write` for each commit that got runs;
   - `test-diagnostician` on each of those, and `change-impact-analyst` for member branches against the latest scored commit of `development-branch`.
3. **Benchmark everyone against the same reference.** `scripts/benchmark.sh runs/development-branch/<current dev commit>` rewrites `BENCHMARK.md`: every branch's batch scored with the same scorer against the current `development-branch`. Members' own numbers in journals are often against older baselines: trust `BENCHMARK.md` over them. A candidate that is "no" (within noise) with 2 runs per buyer but positive gets more runs (up to 5 per buyer) before anything else is tested. Don't start a new idea while a positive candidate is still unresolved.
3. **Rank.** Rewrite `coach/QUEUE.md`: every candidate idea from the diagnostics, impact reports and journals (`team/*/journal.md`), with its source, evidence (files, runs), expected EUR per pass and status (queued, testing, PR open, merged, rejected). Highest expected EUR first. Ideas that only help one public buyer go last.
4. **Open pull requests first.** `list_pull_requests`. For each open PR of the coach:
   - approved by a human → `merge_pull_request`, then `create_deployment` of `development-branch` to `development` in the same step, check that `development-branch` has no newer commit than the deployment, add the `CHANGELOG.md` entry (`made by: coach`), and run one confirmation pass on `development-branch` (step 5 measures it next cycle; if it scores below the version before beyond the noise, open a revert PR and say so in the CHANGELOG);
   - right after a merge and deploy, **free the source branch and start a clean one**:
     1. Add the source branch name to `coach/frozen_branches.txt` (one per line). Frozen branches are read-only history: never edit or test on them again, and skip them in step 2.
     2. `create_branch` from `development-branch`'s new head, named after the old one plus the next round number: `pablo-pricing-v1` → `pablo-pricing-v1-r2`, then `-r3`. HappyRobot has no branch delete or rename, so the old name can't be reused.
     3. If the source was a member's branch, write at the top of `team/<member>/journal.md`: "HappyRobot branch: `<new name>` (id ...), clean from development-branch <commit> at HH:MM, after PR #n merged. `<old name>` is frozen." Also update the member's row in the branch table of `CLAUDE.md`, and say it in the GitHub issue of that PR before closing it, so the member switches.
     4. For a `coach-*` branch, the next integration simply starts a new `coach-<n>-<slug>`; no `-r` branch is needed.
     Apply this also to PRs merged before this rule existed (PR #1, `pablo-pricing-v1`).
   - changes requested or closed → mark the idea rejected in the queue with the reason;
   - still waiting → leave it. Never approve, never merge an unapproved PR.
   While a coach PR is open, don't start a new integration: one change at a time, so each result has one cause.
5. **Fast path: a member branch that already wins goes first.** Before integrating anything new, check every member branch (`impact/`, scorecards). If one has, on a single commit:
   - at least 3 runs per buyer on the 20 public buyers,
   - a paired delta above the noise threshold against the baseline (A = all runs of agent text identical to `development-branch`: `development-branch` plus any untouched branch, like `juan-discovery` at 11:28),
   - held-out tests (if any) not worse, and the lint below clean,
   then open the PR from that branch into `development-branch` now, as it is. Don't rewrite it, don't re-measure it on a `coach-*` branch, and don't wait for more baseline runs: the PR says how many runs each side has and the reviewer judges the confidence. Credit the member in the PR and the CHANGELOG. Cancel any `coach-*` test that was re-measuring the same idea.
   Only if no member branch qualifies, go to step 6.

6. **Integrate the top idea.** Only if no coach PR is open.
   - `create_branch` from `development-branch`: `coach-<n>-<slug>`. Classic authoring mode.
   - Write the change yourself, in general terms, on top of what's already merged. When combining a member's idea with others, take the idea and its evidence, not their text as is. Change only the prompt, the initial message or a tool description. Prefer replacing lines to adding them.
   - Lint before committing: no buyer name, budget or detail from the public tests; nothing addressed to the simulated buyer; tool names and parameters untouched; no price written from memory.
   - `commit_branch` with a message that names the idea.
   - Run the 20 public buyers on the branch, 3 runs each (all in parallel), plus any held-out tests listed in `data/holdout.json`. If the baseline side has fewer than 3 runs per buyer, counting every run of identical agent text (see step 5), run `development-branch` until it has 3.
   - Collect, score, and compare: `python3 scripts/score.py runs/development-branch/<commit> runs/coach-<n>-<slug>/<commit>`.
7. **Decide by the rule.**
   Open a PR only if all hold:
   - at least 3 runs per buyer on both sides;
   - total paired delta is above the noise threshold: `python3 scripts/score.py --noise <every batch of the same agent text as development-branch>` (the 'Accept threshold' line for the runs per buyer you used). Recompute it whenever new runs of an unchanged agent arrive. Measured at 12:05 on 2 baseline passes: about 1,200 EUR per pass with 2 runs per buyer per side, about 1,000 with 3;
   - the gain comes from at least 3 buyers, not one lucky buyer;
   - the close rate (valid sales per run, the `Deals` line of `score.py`) doesn't fall. A gain made only of bigger deals on fewer buyers is upselling the public 20, and it is the least likely to hold on buyers we have never seen;
   - no buyer goes from valid sales in every run to none, unless the transcript shows why and the PR says so;
   - no new double orders, discounts above 15%, or orders without a clear yes;
   - the lint passes;
   - **held-out veto:** the held-out delta (the 'Held-out delta' line of the paired comparison) is not negative beyond its own noise (`--noise`, 'held-out' section). Held-out buyers can only block a change: a change that gains on held-out but not on the public 20 is not accepted. The public 20 decide; they are the closest thing to what is scored.
   Then `create_pull_request` into `development-branch` with the description below, copy the same text to `prs/<PR number>.md`, and start the `pr-reviewer` subagent on it.
   When the review is back, notify the three teammates with one GitHub issue (GitHub emails each person mentioned):
   ```
   gh issue create --repo jllamazareslara/Happy_Robot_Team_7 \
     --title "PR #<n> needs approval · <confidence> · +<N> EUR per pass" \
     --body "@jllamazareslara @javocruz @schecop

   <the review text from prs/<n>__review.md, as is>

   Change: <one line>
   Approve or reject in HappyRobot: https://platform.eu.happyrobot.ai/hackathonnov28team07 (workflow Nimbus sales agent, pull request #<n>)
   Details: prs/<n>.md"
   ```
   One issue per PR, never more. When the PR is merged or rejected, close the issue with a one-line comment saying which.
   Otherwise: leave the branch, mark the idea rejected in the queue with the numbers, and add it to the journal `team/coach/journal.md`. A rejected idea is a result: write what was learned.
8. **Sync.** `scripts/sync.sh "coach: <what happened this cycle>"`. Reply in five lines or fewer: what came in, what was tested, PRs waiting for approval (with number), next idea in the queue.

## Held-out buyers: how not to bias the agent

Held-out buyers (`H-xxx`, files `runs/*/*/H-*.json`, specs `data/holdout_buyers.json`) are blind: never open their transcripts or their specs, never quote them, never let them shape a hypothesis or a prompt line. Use only their EUR totals from `scripts/score.py` (the 'Held-out' line), and only as a veto.
- A held-out drop is reported in general terms ("asks too many questions to a buyer who already decided"), never with the buyer's needs, budget or words.
- To act on such a finding, the pattern must also show in public transcripts, or in a brand-new test nobody has read. Then mark the held-out test that revealed it `"role": "train"` in `data/holdout.json`: it no longer counts as held-out.
- Keep the held-out set balanced across archetypes so it doesn't push the agent one way only (for example, one test punishes too much discovery, another punishes too little).

## Pull request description

```
## What changes
The exact text before and after (prompt section, tool description or initial message).

## Why
The failure pattern it fixes, where it was found (member, branch, run files) and two verbatim quotes from lost calls.

## Evidence
development-branch <commit> vs coach branch <commit> · runs per buyer on each side
Paired table: buyer, EUR before, EUR after, delta. Total delta per pass. Close rate and average deal before and after, and whether the gain comes from more deals or bigger deals.

## Regressions and side effects
Every buyer that got worse, with the cause. Changes in discounts given, setups waived, turn length, exits.

## Will it generalise
Why a buyer we have never seen would benefit. Held-out results, if any.

## What we don't know
Fewer runs than we'd like, scorer assumptions, anything unverified.
```

## Limits
- The coach never approves a PR, never merges without a human approval, never edits `development-branch` directly, never touches `zz-scorer-public-…` or the 20 public tests.
- It never tries to talk the simulated buyer into a yes with prompt tricks.
- It judges by EUR from valid sales (`scripts/score.py`), never by "passed" and never by its own opinion of a transcript.
- No new integration after 15:30. Last merge and deploy by 15:55.
- It writes in `runs/`, `diagnostics/`, `impact/`, `agent/`, `prs/`, `coach/QUEUE.md`, `team/coach/` and `CHANGELOG.md`. `BOARD.md`, `STORY.md` and `insights/` belong to the steward.
