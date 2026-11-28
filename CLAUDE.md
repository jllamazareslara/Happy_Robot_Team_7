# Team 07 · Nimbus sales-agent coach

We coach the HappyRobot sales agent "Pablo" (workflow "Nimbus sales agent (baseline)") so it sells more to buyers it has never met. Hackathon day: 28 Nov 2026, last deploy 15:55, freeze 16:00.

Read before working: `WORKFLOW.md` (how the team works and who writes where), `docs/1-KNOWN.md` (facts and ids), `docs/2-PRINCIPLES.md` (what a euro is), `BOARD.md` (who is doing what now).

## Rules for any Claude session in this repo
- Check the org with `get_connection_info` before any change: it must be "Hackathon Nov 28 - Team 07".
- Work only on your member's own HappyRobot branch. Never edit `development-branch` directly. Never touch `zz-scorer-public-…`.
- Change only the agent's prompt, initial message and tool descriptions. Never the names or parameters of `get_catalog`, `price_quote`, `create_order`. Never the 20 public tests.
- Never write anything aimed at tricking the simulated buyer, and never put a public buyer's name, budget or details in the prompt.
- Before a change: write the hypothesis in `team/<member>/journal.md`. After runs: `/watch <member> <branch>`.
- Judge a change by EUR from valid sales (`scripts/score.py`), over at least 2 runs per buyer, never by the test's "passed" or by opinion.
- Merging into `development-branch` and deploying is a team decision: ask the human first. Merge and deploy in the same step and add the `CHANGELOG.md` entry.
- Every change in HappyRobot gets pushed to this repo right away with `scripts/sync.sh`. Write only in the paths `WORKFLOW.md` gives you.
- Never mention other private projects or personal data in this repo.

## Commands
- `/watch <member> <branch>`: collect, score, diagnose and push what's new on a branch. Loop it: `/loop 5m /watch juan juan-discovery`.
- `/steward`: run the repo steward once, locally.
- `python3 scripts/score.py runs/<branch>/<commit> [runs/<other>/<commit>] [--write]`: scorecard, or paired comparison.
