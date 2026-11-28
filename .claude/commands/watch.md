---
description: Diagnose what's new on a HappyRobot branch and push it to the team repo. Run it on a loop to keep it live.
argument-hint: <member: juan|javier|pablo> <HappyRobot branch name>
---
Live diagnosis for member `$1` on HappyRobot branch `$2`. Read only on HappyRobot: this command never runs tests, edits the agent, merges or deploys.

Workflow id `01a21e9c-59fa-73bc-9070-dd865b291fc8`. Find the branch id with `get_workflows` (workflow_id). The HappyRobot tools may be named `mcp__happyrobot__*` or `mcp__claude_ai_Happy_Robot__*`.

1. On `main`: `git pull --rebase origin main`. On any other branch: `git fetch origin` only.
2. **New commits on the branch?** `get_commit_history` for the branch. If its head differs from the last line of `agent/$2/commits.log` (or the file doesn't exist), append `time · commit id · message · author` and note it as a new agent version.
3. **New runs?** For the 20 public buyers in `data/buyers.json` (and any own tests on the branch), list runs and compare with the files in `runs/$2/`. If there are completed runs not yet collected, start `run-collector` subagents (5 buyers each, in parallel) to collect them.
4. If nothing is new in steps 2 and 3, say "nothing new" and stop.
5. **Score.** For each commit directory that got new runs: `python3 scripts/score.py runs/$2/<commit> --write`.
6. **Diagnose.** Start the `test-diagnostician` subagent on each commit directory that got new runs.
7. **Impact.** If the branch has a new agent version with runs, start the `change-impact-analyst` subagent to compare it with the latest scored commit of `development-branch`.
8. **Journal.** Append a dated entry to `team/$1/journal.md`: what ran, EUR per pass, the top finding, the next thing to try. Don't rewrite earlier entries.
9. `scripts/sync.sh "watch($1): $2 <commit> · <EUR per pass> EUR · <one-line finding>"`.
10. Reply in five lines or fewer: EUR per pass, delta against development-branch, top finding, recommendation.

Write only inside `runs/$2/`, `diagnostics/$2/`, `impact/`, `agent/$2/` and `team/$1/`. `BOARD.md`, `STORY.md` and `insights/` belong to the repo steward.
