# Team 07 · Nimbus sales-agent coach

We coach the HappyRobot sales agent "Pablo" (workflow "Nimbus sales agent (baseline)") so it sells more to buyers it has never met. Hackathon day: 28 Nov 2026, last deploy 15:55, freeze 16:00.

**The event ended at 16:00 on 28 Nov 2026 and the HappyRobot org is frozen.** This repo is now the record: start at `README.md` and `RETRO.md`. The rules below are the ones we worked under during the day; a session opened here now should not change anything in HappyRobot.

Read before working: `WORKFLOW.md` (how the team works and who writes where), `docs/1-KNOWN.md` (facts and ids), `docs/2-PRINCIPLES.md` (what a euro is), `BOARD.md` (who is doing what now).

## At the start of every session
Do these before anything else, without waiting to be asked:
1. On `main`: `git pull --rebase origin main`. On any other branch: `git fetch origin` and read teammates' files with `git show origin/main:<path>` (rebasing a member branch onto `main` conflicts). Subagents skip this list: they do only their task and never run git.
2. Find out which member you are working for (Juan, Javier or Pablo) and which HappyRobot branch is theirs. If the journal in `team/<member>/journal.md` doesn't name a branch, ask once. Never guess from the git user name alone.
3. Read `BOARD.md` and `insights/LEARNINGS.md`, so you don't repeat work a teammate is doing or an idea that was already refuted.
4. Continue from the member's own branch and the last entry of their journal. Don't fork a new branch unless the member asks for a new topic.
5. The coach (one session, run by Juan) collects every branch's tests every 20 minutes. `/watch <member> <branch>` is optional, for results in the repo sooner.

## Team branches in HappyRobot
| Member | Branch | Topic |
|---|---|---|
| Juan | `juan-discovery` (d1, d2); `juan-d4-reassure` (14:14, stopped); `juan-d5-d1d2-cap10` (from 14:36); `juan-d6-d1-cap10` (from 14:52); `juan-d7-d1d2-facts` (from 15:02) | Ask needs and budget before offering (baseline pattern 2); d4 = answer from known facts, true safeguard, ask once (PLAN step 3, candidate B) |
| Javier | `javier` | Javier's working branch (`javier-facts` is unused: the coach skips it) |
| Pablo | `pablo-v2` | Pricing, discounts and closing (v1 is merged; v2 = keep negotiating). Retired: `pablo-pricing` (stray model change), `pablo-close` (refuted) |
| Coach | `coach-<n>-<idea>` | Integrates the best idea from the three, measures it, opens the PR into `development-branch` |

Each member's journal (`team/<member>/journal.md`) has the branch id and the latest state. To start a new topic, fork a new branch from `development-branch` and update this table and your journal.

## Where things are
| Need | Look in |
|---|---|
| How the team works, who writes where | `WORKFLOW.md` |
| Rules, scoring, ids, platform quirks (facts) | `docs/1-KNOWN.md` |
| What a euro is, how to judge a change | `docs/2-PRINCIPLES.md` |
| Hypotheses, ideas, open questions | `docs/3-WORKING.md` |
| The 20 public buyers and the catalog, as data | `data/buyers.json` |
| What the starting agent gets wrong | `diagnostics/development-branch/` |
| Transcripts and EUR per run | `runs/<branch>/<commit>/` |
| The agent's text on each branch | `agent/<branch>/` |
| Who is doing what, overlaps | `BOARD.md` |
| What the team has learned | `insights/LEARNINGS.md` |

The HappyRobot MCP tools are named `mcp__happyrobot__*` or `mcp__claude_ai_Happy_Robot__*` depending on how the member connected: use whichever exists. The MCP asks for Classic or Turbo authoring mode before any edit: the team uses Classic.

## Rules for any Claude session in this repo
- Check the org with `get_connection_info` before any change: it must be "Hackathon Nov 28 - Team 07".
- Runs use the branch's **uncommitted** edits and are tagged with the *next* commit id, so never edit a branch while its runs are in flight, and select runs by branch + time window, not by commit id alone (a run can even carry another member's commit id).
- The coach (`/coach`, see `coach/CLAUDE.md`) is the only one that brings changes into `development-branch`, always through a pull request a human approves. It runs in one session only; don't start a second one.
- Members work only on their own HappyRobot branch; the coach works only on `coach-*` branches. Never edit `development-branch` directly. Never touch `zz-scorer-public-…`.
- What may change in the agent (organizers' rule update, ~14:20, see `docs/1-KNOWN.md`): the prompt, the initial message, tool descriptions, and now also new tools, code nodes and logic added as tools of the agent or behind its tools. Four conditions, no exceptions: (1) the main path stays web call -> sales agent -> its prompt, nothing is placed between the web call and the agent; (2) `get_catalog`, `price_quote` and `create_order` keep their names and parameters, and there is only one `create_order`; (3) a sale only counts through `create_order` at the price from `price_quote`; (4) no calls to outside services (no webhooks, no external APIs). Test any workflow change on a branch first, check that scoring still works with the web call, and log it in `CHANGELOG.md`. Prefer prompt changes; a workflow change needs evidence that a prompt line can't do it (see "Workflow changes are a lever" in `coach/CLAUDE.md`). Never the 20 public tests.
- Market since 13:45: the maximum discount is 10% (steps 5 and 10) and FIB_600_2 costs 49. BlueWave (competitor, Fiber 600 + 2 lines at 45) appears in the leaderboard's buyers, not in our 20 public tests: add own BlueWave buyers (G) to practise it.
- Held-out buyers (`H-xxx`) are blind for every agent: only their EUR total, only as a veto, never their transcripts or specs. See "Held-out buyers" in `coach/CLAUDE.md`.
- Never write anything aimed at tricking the simulated buyer, and never put a public buyer's name, budget or details in the prompt.
- Before a change: write the hypothesis in `team/<member>/journal.md`. After runs, the coach collects them; `/watch` if you want them sooner.
- Judge a change by EUR from valid sales (`scripts/score.py`), over at least 3 runs per buyer and above the noise threshold (`scripts/score.py --noise`, ~1,000 EUR per pass), never by the test's "passed" or by opinion.
- Nothing reaches `development-branch` without an approved pull request and a `pr-reviewer` report in `prs/`. Merge and deploy in the same step and add the `CHANGELOG.md` entry.
- **Revert policy (proposed by Pablo 13:5x, confirmed by Juan 13:58):** a coach revert PR that restores the previous champion's exact text (`coach/CHAMPION.md`), opened because the post-deploy pass is below the previous benchmark beyond noise, is pre-approved: the coach may merge and deploy it without waiting, then writes a `rolled back` CHANGELOG entry and opens one issue saying so. Only reverts to the previous champion's exact text are pre-approved; every other PR still needs a human approval.
- Every change in HappyRobot gets pushed to this repo right away with `scripts/sync.sh`. Write only in the paths `WORKFLOW.md` gives you.
- Never mention other private projects or personal data in this repo.

## Commands
- `/coach`: one cycle of the coach (analyse, propose and implement, evaluate with `scripts/gate.py`; post-deploy check and automatic rollback). Loop it self-paced in one session: `/loop /coach` (wakes when a test pass finishes; budget caps in `coach/BUDGET.md`).
- `/watch <member> <branch>`: collect, score, diagnose and push what's new on a branch. Loop it: `/loop 5m /watch juan juan-discovery`.
- `/steward`: run the repo steward once, locally.
- `python3 scripts/score.py runs/<branch>/<commit> [runs/<other>/<commit>] [--write]`: scorecard, or paired comparison.
