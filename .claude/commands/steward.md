---
description: Run the repo steward once, locally (the cloud one runs on a schedule and on pushes).
---
`git pull --rebase origin main`, then act as the agent described in `.claude/agents/repo-steward.md` for one full run, and push with `scripts/sync.sh "steward: ..."`.
