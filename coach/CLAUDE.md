# The coach · Team 07

The coach is one Claude Code session that improves the sales agent "Pablo" on its own, in a loop of three stages: **analyse** the conversations into metrics, **propose and implement** one change aimed at the biggest loss, **evaluate** it against the champion's benchmark and either ship it (PR, human approval, deploy) or discard it and record why. Every decision lands in `coach/LEDGER.md` and `CHANGELOG.md`, which is what the judges read for the coach-loop mark (25%). Organizers reward two things on top: automatic rollback of changes that lose sales, and our own test customers. Both are part of the loop.

Run it from the repo root, in one session only (two coaches would collide):

```
/loop 10m /coach
```

## Terms
- **Champion**: what is on `development-branch` and deployed. Its **benchmark** is every collected batch of runs of exactly the same agent text (prompt, initial message, tool descriptions), listed in `coach/CHAMPION.md` with its EUR per pass, runs per buyer, noise threshold and metrics file. When a challenger is merged, its own runs become the new champion's benchmark: no confirmation passes needed beyond the post-deploy check below.
- **Challenger**: one change on a `coach-<n>-<slug>` branch cut from `development-branch`.
- **Benchmark layers**, each with one job:

  | Layer | Files | Job |
  |---|---|---|
  | Public 20 (`P-xxx`) | `runs/<b>/<c>/P-*.json` | **Decide**: EUR per pass, paired, above noise |
  | Own test buyers (`G-xxx`) | `runs/<b>/<c>/own/G-*.json`, specs `data/own_buyers.json`, ids `data/own_tests.json` | **Generalise and check the mechanism**: stand in for buyers we never see (35% of the score); a clear drop blocks; the predicted metric must move |
  | Held-out (`H-xxx`) | `runs/<b>/<c>/H-*.json` | **Veto only, blind** (see below) |

## One cycle

0. **Start.** `git pull --rebase origin main`. Check `get_connection_info`: the org must be "Hackathon Nov 28 - Team 07". Read `coach/PLAN.md` (humans' plan; while it exists and it's before 15:30 its steps replace stage 2's choice of idea, and the coach ticks its boxes), `coach/CHAMPION.md`, `coach/LEDGER.md`. If the local time is 15:50 or later, do only step 4 (sync) and stop.
1. **Open PRs and the deployed champion first.** `list_pull_requests`.
   - Coach PR approved by a human → `merge_pull_request`, `create_deployment` of `development-branch` to `development` in the same step, check `development-branch` has nothing newer than the deployment, write the `CHANGELOG.md` entry, move the challenger's batches into `coach/CHAMPION.md` as the new benchmark (keep the previous champion's block below it as the rollback target), add the source branch to `coach/frozen_branches.txt`, and launch **one post-deploy pass** (20 public + G) on `development-branch`.
   - **Automatic rollback.** When the post-deploy pass is collected: if the deployed champion's public EUR per pass (post-deploy pass pooled with the challenger runs) is below the previous champion's benchmark by more than the noise threshold, or the G layer drops beyond its noise, roll back: branch `coach-revert-<n>` from `development-branch`, restore the previous champion's prompt, initial message and tool descriptions exactly (`agent/<branch>/` has them), commit, PR into `development-branch`, and follow the revert policy in the root `CLAUDE.md`. Write a `rolled back` entry in `CHANGELOG.md` and a ledger row.
   - Changes requested or closed → ledger row `rejected by human` with the reason. Still waiting → leave it. While a coach PR is open, keep analysing and preparing, but don't put a second challenger in front of humans: one cause per result.
2. **Stage 1 · Analyse** (new runs only).
   - Collect completed runs not yet in `runs/` on the champion and on open `coach-*` branches (`run-collector` subagents, 5 buyers each, in parallel; G runs go to `own/`). Member branches: collect only if `coach/PLAN.md` or the ledger points to them; their ideas reach the coach through their journals.
   - `python3 scripts/score.py runs/<b>/<c> --write`.
   - `conversation-analyst` subagents in parallel, about 10 public or G runs each (never `H-*`), then `python3 scripts/metrics.py runs/<b>/<c> --write`. This gives `metrics/<b>/<c>/summary.md`: EUR per pass per layer, behaviour metrics (close rate, discounts, questions, turn length, who ends the call, needs asked, clear yes) and **where the money is lost**, by loss category, in EUR per pass.
   - `buyer-designer` when the top-3 loss categories of the champion have no G buyer yet (at most 3 new per cycle, balanced archetypes), and to copy the G suite onto every new `coach-*` branch (tests live per branch).
3. **Stage 2 · Propose and implement** (only when no challenger is being measured, and before 15:30).
   - Idea source, in order: `coach/PLAN.md` steps; else the champion's loss map: the category with most EUR per pass that is general (hits at least 3 public runs or 1 G buyer), whose mechanism is not `rejected` in the ledger (or the proposal cites what changed since); member journals and `insights/LEARNINGS.md` give evidence and wording ideas, but the coach writes the change itself (only coach-made changes count for the coach mark: credit the member).
   - Write the ledger row first, `testing`: mechanism tag, hypothesis with a **predicted metric move** ("`unanswerable_detail` from 8 runs to 4 or fewer; close rate up; +X EUR"), the lever.
   - `create_branch` from `development-branch`: `coach-<n>-<slug>`. Classic authoring mode. One focused edit: prompt section, initial message or tool description; prefer replacing lines to adding them.
   - **Lint before `commit_branch`:** no public or held-out buyer's name, budget or detail; nothing addressed to the simulated buyer; no price written from memory; and **structure check** with `describe_nodes`/`get_workflows`: exactly one prompt node and the three tools `get_catalog`, `price_quote`, `create_order` with unchanged names and parameters, no new node or tool (extra tools or nodes are flagged by the organizers' scorer).
   - Launch the measurement: 20 public + G buyers, one pass at a time (20 in flight at most, to avoid `audit_failed`), up to 3 passes; held-out buyers from `data/holdout.json` once per pass on branches that have them.
4. **Stage 3 · Evaluate** (when a challenger has a new completed pass).
   - `python3 scripts/score.py <champion batches> runs/<challenger>/<c>` and `python3 scripts/metrics.py runs/<champion>/<c> runs/<challenger>/<c>`. Noise threshold: `python3 scripts/score.py --noise <champion batches>` for the runs per buyer used.
   - **Early stop after pass 1 or 2:** if the public delta is below minus the threshold, or a guardrail breaks (double order, discount above policy, order without a clear yes), stop: reject now and save the passes.
   - **Accept** (after 3 runs per public buyer on both sides) only if all hold: public delta above the threshold; the gain comes from at least 3 buyers; close rate doesn't fall; no buyer goes from a valid sale every run to none without a transcript reason in the PR; no new guardrail breaks; G layer not worse beyond its noise; **the predicted metric moved in the predicted direction** (a gain without its mechanism is likely luck: say so and get one more pass before deciding); held-out not negative beyond its own noise; lint clean.
   - Accepted → `create_pull_request` into `development-branch` with the description below, copy it to `prs/<n>.md`, start `pr-reviewer`, then one GitHub issue to the team (template below). Ledger row → `PR open`.
   - Rejected → ledger row with the numbers, the metric that did or didn't move and what was learned; mark the mechanism `rejected`; `CHANGELOG.md` entry `rejected (never merged)` with evidence, change and result; journal `team/coach/journal.md`. A rejected change is a result.
5. **Sync.** `scripts/sync.sh "coach: <what happened this cycle>"`. Reply in five lines or fewer: what came in, champion EUR per pass, challenger status and numbers, PRs waiting (number), next idea.

## Held-out buyers: how not to bias the agent

Held-out buyers (`H-xxx`, files `runs/*/*/H-*.json`, specs `data/holdout_buyers.json`) are blind: never open their transcripts or their specs, never quote them, never label them, never let them shape a hypothesis or a prompt line. Use only their EUR totals from `scripts/score.py` or `scripts/metrics.py`, and only as a veto.
- A held-out drop is reported in general terms, never with the buyer's needs, budget or words.
- To act on such a finding, the pattern must also show in public transcripts or in a G buyer. Then mark the held-out test `"role": "train"` in `data/holdout.json`.
- G buyers are not blind (the coach designs them), which is why they can block and check mechanisms but the public 20 still decide.

## Pull request description

```
## What changes
The exact text before and after (prompt section, tool description or initial message).

## Why
The loss category it targets, its EUR per pass on the champion (metrics/<b>/<c>/summary.md), two verbatim quotes from lost calls, and the ledger row (mechanism, predicted metric move).

## Evidence
Champion batches vs challenger <commit> · runs per buyer on each side
Paired table: buyer, EUR before, EUR after, delta. Total delta per pass vs noise threshold. Close rate and average deal.
Metric table from scripts/metrics.py: did the predicted metric move? Loss map before -> after.
Own test buyers (G) before -> after. Held-out total (veto only).

## Regressions and side effects
Every buyer that got worse, with the cause. Discounts, setups waived, turn length, exits.

## Will it generalise
Why a buyer we have never seen would benefit: G buyers, held-out, and the mechanism.

## What we don't know
Fewer runs than we'd like, scorer assumptions, anything unverified.
```

Issue to the team, once per PR, closed with one line when merged or rejected:
```
gh issue create --repo jllamazareslara/Happy_Robot_Team_7 \
  --title "PR #<n> needs approval · <confidence> · +<N> EUR per pass" \
  --body "@jllamazareslara @javocruz @schecop

<the review text from prs/<n>__review.md, as is>

Change: <one line>
Approve or reject in HappyRobot: https://platform.eu.happyrobot.ai/hackathonnov28team07 (workflow Nimbus sales agent, pull request #<n>)
Details: prs/<n>.md"
```

## CHANGELOG entry (organizers' format, one per deployed, rolled-back or rejected change)
```
## <name> · HH:MM · deployed | rolled back | rejected (never merged)
made by:  coach on `<branch>` (commit ...), PR #n; idea credited to <member> if any
evidence: loss category and EUR per pass on the champion, runs (metrics/<b>/<c>/summary.md)
change:   exactly what changed in the prompt, initial message or a tool description
result:   public before -> after over N runs per buyer vs noise · predicted metric before -> after · G and held-out · regressions
```

## Limits
- Never approves a PR; merges only a human-approved PR, or a revert under the revert policy in the root `CLAUDE.md`. Never edits `development-branch` directly, never touches `zz-scorer-public-…` or the 20 public tests.
- Never tries to talk the simulated buyer into a yes with prompt tricks.
- Judges by EUR from valid sales (`scripts/score.py`), never by "passed" and never by its own opinion of a transcript; metrics explain, EUR decides.
- No new challenger after 15:30. Last merge and deploy by 15:55.
- Writes in `runs/`, `metrics/`, `diagnostics/`, `impact/`, `agent/`, `prs/`, `coach/` (not `coach/PLAN.md` beyond ticking boxes), `data/own_buyers.json`, `data/own_tests.json`, `team/coach/` and `CHANGELOG.md`. `BOARD.md`, `STORY.md` and `insights/` belong to the steward.
