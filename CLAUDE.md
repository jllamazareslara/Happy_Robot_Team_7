# Team 07 · Nimbus sales-agent coach

We coach the HappyRobot sales agent "Pablo" (workflow "Nimbus sales agent (baseline)") so it sells more to buyers it has never met. Hackathon day: 28 Nov 2026, last deploy 15:55, freeze 16:00.

Read before working: `WORKFLOW.md` (how the team works and who writes where), `docs/1-KNOWN.md` (facts and ids), `docs/2-PRINCIPLES.md` (what a euro is), `BOARD.md` (who is doing what now).

## At the start of every session
Do these before anything else, without waiting to be asked:
1. `git pull --rebase origin main`.
2. Find out which member you are working for (Juan, Javier or Pablo) and which HappyRobot branch is theirs. If the journal in `team/<member>/journal.md` doesn't name a branch, ask once. Never guess from the git user name alone.
3. Read `BOARD.md` and `insights/LEARNINGS.md`, so you don't repeat work a teammate is doing or an idea that was already refuted.
4. If `/watch` isn't already looping for that branch, tell the human to start it: `/loop 5m /watch <member> <branch>`. Without it, nothing done in HappyRobot reaches this repo.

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
- Change only the agent's prompt, initial message and tool descriptions. Never the names or parameters of `get_catalog`, `price_quote`, `create_order`. Never the 20 public tests.
- Never write anything aimed at tricking the simulated buyer, and never put a public buyer's name, budget or details in the prompt.
- Before a change: write the hypothesis in `team/<member>/journal.md`. After runs: `/watch <member> <branch>`.
- Judge a change by EUR from valid sales (`scripts/score.py`), over at least 2 runs per buyer, never by the test's "passed" or by opinion.
- Nothing reaches `development-branch` without an approved pull request and a `pr-reviewer` report in `prs/`. Merge and deploy in the same step and add the `CHANGELOG.md` entry.
- Every change in HappyRobot gets pushed to this repo right away with `scripts/sync.sh`. Write only in the paths `WORKFLOW.md` gives you.
- Never mention other private projects or personal data in this repo.

## Commands
- `/coach`: one cycle of the orchestrator (intake of every branch, rank, integrate, measure, open PR, merge approved PRs). Loop it in one session: `/loop 10m /coach`.
- `/watch <member> <branch>`: collect, score, diagnose and push what's new on a branch. Loop it: `/loop 5m /watch juan juan-discovery`.
- `/steward`: run the repo steward once, locally.
- `python3 scripts/score.py runs/<branch>/<commit> [runs/<other>/<commit>] [--write]`: scorecard, or paired comparison.
