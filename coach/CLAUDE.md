# The coach · Team 07

The coach is one Claude Code session that improves the sales agent "Pablo" on its own, in a loop of three stages: **analyse** the conversations into metrics, **propose and implement** one change aimed at the biggest loss, **evaluate** it against the champion's benchmark and either ship it (PR, human approval, deploy) or discard it and record why. Every decision lands in `coach/LEDGER.md` and `CHANGELOG.md`, which is what the judges read for the coach-loop mark (25%). Organizers reward two things on top: automatic rollback of changes that lose sales, and our own test customers. Both are part of the loop.

Run it from the repo root, in one session only (two coaches would collide), **self-paced**:

```
/loop /coach
```

## When it runs: driven by the test passes, not by the clock
A pass (20 public + G buyers in parallel) takes about 3 minutes (median run 45 s, slowest 90-180 s). Each cycle ends by scheduling the next wake-up:
- a pass is in flight -> wake in ~4 min (270 s);
- waiting for a human on a PR, or nothing to do -> wake in 20-30 min;
- 15:50 or later, or a stop rule below fired -> stop the loop.
A cycle that finds nothing new (no completed pass, no PR change) exits after the cheap checks (step 0, `list_pull_requests`, run counts) without starting subagents. The organizers' leaderboard refresh (~15 min, deployed agent, public buyers) is separate from our passes.

## Budget and stop rules (so the loop never spins without changing anything)
Counters live in `coach/BUDGET.md`; the coach updates them every cycle and checks them in step 0.
- **Per challenger:** at most 3 passes; early stops in `coach/GATE.md` end most losers after 2.
- **Per day:** at most 8 challengers and 30 passes launched by the coach. At the cap: stop proposing, keep only PR handling and the post-deploy check.
- **No progress:** 3 challengers rejected in a row -> stop proposing and open one issue asking the humans for a new direction (`coach/LEDGER.md` shows what was tried). Also stop when no loss category above the noise threshold has an unblocked mechanism.
- **No repeats:** a mechanism `rejected` in the ledger is not tried again without new evidence; a challenger whose text equals a past one is never run.
- **Tokens:** `run-collector` on Haiku; `conversation-analyst` (Sonnet) labels only runs **without** a valid sale and never a run already labelled (sold runs get `sold` from the hard data); `buyer-designer` at most 3 buyers per cycle; no diagnostician or impact-analyst in this loop (`/watch` keeps them for members); `pr-reviewer` only on PRs.
- **Idle cycles:** two cycles in a row with nothing new -> next wake-up 30 min.

## Terms
- **Champion**: what is on `development-branch` and deployed. Its **benchmark** is every collected batch of runs of exactly the same agent text (prompt, initial message, tool descriptions), listed in `coach/CHAMPION.md` with its EUR per pass, runs per buyer, noise threshold and metrics file. When a challenger is merged, its own runs become the new champion's benchmark: no confirmation passes needed beyond the post-deploy check below.
- **Challenger**: one change on a `coach-<n>-<slug>` branch cut from `development-branch`.
- **Benchmark layers**, each with one job:

  | Layer | Files | Job |
  |---|---|---|
  | Public 20 (`P-xxx`) | `runs/<b>/<c>/P-*.json` | **Decide**: EUR per pass, paired, above noise |
  | Own test buyers (`G-xxx`) | `runs/<b>/<c>/own/G-*.json`, specs `data/own_buyers.json`, ids `data/own_tests.json` | **Generalise and check the mechanism**: stand in for buyers we never see (35% of the score); a clear drop blocks; the predicted metric must move |
  | Held-out (`H-xxx`) | `runs/<b>/<c>/H-*.json` | **Veto only, blind** (see below) |
  | Soft skills (all public and G runs) | `scripts/metrics.py` `soft_*` rows; `conversation-analyst` `tone`, `listening`, `follow_up` (1-5) | **Veto any regression; decide form changes.** How the agent sounds on a phone: prices and numbers said as spoken (no symbols, slashes, bold), turns of 3 sentences or fewer, the buyer's language, a proactive close after the order (confirm, next step, "anything else?"), warm tone, real listening. A challenger that sells the same but sounds worse is rejected; a form change (wording, tone, follow-up) is judged by non-inferiority on EUR (`coach/GATE.md` v2-ni) plus its declared soft metric moving (`--expect`) |

## One cycle

0. **Start.** `git pull --rebase origin main`. Check `get_connection_info`: the org must be "Hackathon Nov 28 - Team 07". Read `coach/PLAN.md` (humans' plan; while it exists and it's before 15:30 its steps replace stage 2's choice of idea, and the coach ticks its boxes), `coach/CHAMPION.md`, `coach/LEDGER.md`. If the local time is 15:50 or later, do only step 4 (sync) and stop.
0b. **Sync the champion with HappyRobot (every cycle, before anything else).** The reference for every comparison is what is on `development-branch` in HappyRobot and deployed, never what the repo last wrote down.
   - Read `get_deployment_targets` (environment `development`: `head_commit_id`, the live deployment's `commit_id`) and `get_commit_history` on `development-branch` (`uncommitted_changes`).
   - **Same commit as `coach/CHAMPION.md`** -> nothing to do; write "synced HH:MM" on its first line.
   - **Different commit** (someone merged outside the loop, or the coach merged): the new text is the champion. Move the old block down as the rollback target; snapshot the new agent text (prompt, initial message, three tool descriptions) to `agent/development-branch/<commit>/` and compare it with past snapshots in `agent/*/` (identical text -> reuse that text's batches as benchmark); otherwise the benchmark is empty, so launch champion passes on `development-branch` (3 passes, one at a time; they count in `coach/BUDGET.md`) before judging any challenger. Write a ledger row if the change came from outside the loop ("deployed unmeasured") so the post-deploy check and rollback apply to it.
   - **Any challenger in flight was cut from the old head** -> its comparison is stale: stop its passes, rebuild the same change on the new head (`create_branch` from `development-branch`, same edit), and re-measure. Never compare a challenger with a champion it wasn't built on.
   - **Head newer than the live deployment, or `uncommitted_changes` > 0 on `development-branch`** -> the scored agent and the branch differ: open one issue for the humans now (the 15:55 rule: `development-branch` must equal the deployment), and don't measure the champion until it's resolved.
   - **Fast verdict on a merge from outside the loop** (humans merged d7, d8, d10, d11 without a coach PR on 28 Nov): within the same cycle, run `python3 scripts/gate.py --smoke` on every batch of that exact text already in `runs/` (the member's branch) and `--a <old champion> --b <those batches>` if there are any; write the verdict, runs per buyer and any break in its ledger row. It blocks nothing, but the team sees the evidence before the leaderboard does.
   - **Champion batches** = runs on `development-branch` (by `branch_name`, not by commit id: runs carry the next commit id) that started after the live deployment's time and before any later change, plus batches of identical text found above.
1. **Open PRs and the deployed champion first.** `list_pull_requests`.
   - Coach PR approved by a human → `merge_pull_request`, `create_deployment` of `development-branch` to `development` in the same step, check `development-branch` has nothing newer than the deployment, write the `CHANGELOG.md` entry, move the challenger's batches into `coach/CHAMPION.md` as the new benchmark (keep the previous champion's block below it as the rollback target), add the source branch to `coach/frozen_branches.txt`, and launch **one post-deploy pass** (20 public + G) on `development-branch`.
   - **Automatic rollback.** When the post-deploy pass is collected: if the deployed champion's public EUR per pass (post-deploy pass pooled with the challenger runs) is below the previous champion's benchmark by more than the noise threshold, or the G layer drops beyond its noise, roll back: branch `coach-revert-<n>` from `development-branch`, restore the previous champion's prompt, initial message and tool descriptions exactly (`agent/<branch>/` has them), commit, PR into `development-branch`, and follow the revert policy in the root `CLAUDE.md`. Write a `rolled back` entry in `CHANGELOG.md` and a ledger row.
   - Changes requested or closed → ledger row `rejected by human` with the reason. Still waiting → leave it. While a coach PR is open, keep analysing and preparing, but don't put a second challenger in front of humans: one cause per result.
2. **Stage 1 · Analyse** (new runs only).
   - Collect completed runs not yet in `runs/` on the champion and on open `coach-*` branches (`run-collector` subagents, 5 buyers each, in parallel; G runs go to `own/`). Member branches: collect only if `coach/PLAN.md` or the ledger points to them; their ideas reach the coach through their journals.
   - `python3 scripts/score.py runs/<b>/<c> --write`.
   - `conversation-analyst` subagents in parallel, about 10 public or G runs each (never `H-*`): all lost runs plus about 5 sold runs per batch for the soft-skill fields, then `python3 scripts/metrics.py runs/<b>/<c> --write`. This gives `metrics/<b>/<c>/summary.md`: EUR per pass per layer, behaviour metrics (close rate, discounts, questions, turn length, who ends the call, needs asked, clear yes) and **where the money is lost**, by loss category, in EUR per pass.
   - `buyer-designer` when the top-3 loss categories of the champion have no G buyer yet (at most 3 new per cycle, balanced archetypes), and to copy the G suite onto every new `coach-*` branch (tests live per branch).
3. **Stage 2 · Propose and implement** (only when no challenger is being measured, and only if 3 passes still fit before the freeze: start time + 3 x ~15 min (a pass runs ~3 min, but launch, collection and analysis took ~15 min per pass on 28 Nov) + 10 min for the PR <= freeze time in `coach/BUDGET.md`; on 28 Nov challengers started at 14:50, 15:12 and 15:36 and none reached 3 passes. When they no longer fit, the coach switches to verification only: post-deploy checks, fast verdicts, sync).
   - **Market update first.** When the organizers change the market (prices, discount cap, a competitor), `buyer-designer` adds at least 2 G buyers for the new condition before any challenger, and the champion is re-measured on them. On 28 Nov d7 scored ~6,900 on our 20 public buyers and 3,012 on the leaderboard after the BlueWave round, with one BlueWave G buyer: the public 20 alone don't predict the leaderboard.
   - Idea source, in order: `coach/PLAN.md` steps; else the champion's loss map: the category with most EUR per pass that is general (hits at least 3 public runs or 1 G buyer), whose mechanism is not `rejected` in the ledger (or the proposal cites what changed since); member journals and `insights/LEARNINGS.md` give evidence and wording ideas, but the coach writes the change itself (only coach-made changes count for the coach mark: credit the member).
   - Write the ledger row first, `testing`: mechanism tag, hypothesis with a **predicted metric move** ("`unanswerable_detail` from 8 runs to 4 or fewer; close rate up; +X EUR"), the lever.
   - `create_branch` from `development-branch`: `coach-<n>-<slug>`. Classic authoring mode. One focused edit: prompt section, initial message or tool description (or, with evidence, one workflow change within the four conditions below); prefer replacing lines to adding them.
   - **Lint before `commit_branch`:** no public or held-out buyer's name, budget or detail; nothing addressed to the simulated buyer; no price written from memory; and **structure check** with `describe_nodes`/`get_workflows` against the organizers' four conditions (rule update ~14:20, `docs/1-KNOWN.md`): (1) the main path is unchanged: web call -> the sales agent -> its prompt; (2) `get_catalog`, `price_quote`, `create_order` keep their names and parameters, and there is a single `create_order`; (3) a sale can only happen through `create_order` at the `price_quote` price; (4) no outside service (webhook, external API) is called. New tools, code nodes or logic behind the three tools are allowed only within these four.
   - **Workflow changes are a lever, not a default.** Use one (e.g. a code node behind `price_quote` that clamps the discount to the policy max, or a check before `create_order` that the order matches the last quote) only when the loss map shows the failure it removes (`invalid_order`, discounts above policy, double orders) in at least 2 runs, and say in the ledger why a prompt line can't do it. Same gate, same one-change-per-challenger rule.
   - **Smoke before the first pass:** launch 4 buyers (one that orders quickly, one price objection, one BlueWave G, one no-need) and run `python3 scripts/gate.py --smoke runs/<b>/<c>`; FAIL (numeric tool argument sent as text, a tool error, order not equal to the last quote, double order, discount above policy, order without a yes) -> fix the text before spending a pass. coach-7 would have lost 3 minutes instead of a whole pass.
   - Launch the measurement: 20 public + G buyers, one pass at a time (20 in flight at most, to avoid `audit_failed`), up to 3 passes; held-out buyers from `data/holdout.json` once per pass on branches that have them.
4. **Stage 3 · Evaluate** (when a challenger has a new completed pass).
   - **The verdict comes from `python3 scripts/gate.py --a <champion batches> --b <challenger batches>`** under the rule in force in `coach/GATE.md` (today v2: paired permutation test P(gain) >= 0.90, 3+ buyers up, close rate on buyers with a need not lower, no new guardrail breaks, G and held-out vetoes, 3 runs per buyer to accept; early stops for clearly worse and futility after 2 runs per buyer). `continue` -> launch the next pass; `reject` -> as below; `accept` -> check the mechanism, then PR.
   - Mechanism: `python3 scripts/metrics.py runs/<champion>/<c> runs/<challenger>/<c>`. The metric predicted in the ledger must have moved in the predicted direction; a gain without its mechanism is likely luck: one more pass before the PR, and say so in it. Lint clean.
   - The gate itself is calibrated, not fixed: change it only between experiments, after `python3 scripts/gate.py --backtest`, as `coach/GATE.md` explains.
   - **Preflight before any `create_pull_request` or `merge_pull_request`, also when a human asks for the PR:** `python3 scripts/gate.py --preflight --fork <commit the branch was cut from> --head <development-branch head> --deployed <commit of the live deployment> --uncommitted <n>` (ids from `get_commit_history` and `get_deployment_targets`). FAIL -> no PR; rebuild on the head. On 28 Nov PR #10 was opened on d7 at 15:46, the same minute d7 was rolled back: merging it would have redeployed the reverted text.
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
