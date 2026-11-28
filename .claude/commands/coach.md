---
description: Run one cycle of the coach (analyse -> propose and implement -> evaluate against the champion benchmark). Loop it in ONE session only.
---
Run one full cycle of the coach exactly as `coach/CLAUDE.md` describes. Read that file first, then `coach/PLAN.md` (if it exists), `coach/CHAMPION.md`, `coach/LEDGER.md`, `BOARD.md` and `insights/LEARNINGS.md`.

The HappyRobot tools may be named `mcp__happyrobot__*` or `mcp__claude_ai_Happy_Robot__*`. Workflow id `01a21e9c-59fa-73bc-9070-dd865b291fc8`; other ids are in `docs/1-KNOWN.md`.

Subagents: `run-collector` (Haiku, copies runs), `conversation-analyst` (labels runs, stage 1), `buyer-designer` (own G test buyers), `pr-reviewer` (every PR). Run independent subagents in parallel.

You may create `coach-*` branches, edit the agent on them, create own test buyers on `coach-*` branches, run tests and open pull requests without asking. You may merge and deploy only a pull request a human has approved, or a revert PR under the revert policy in the root `CLAUDE.md`. Anything else that changes `development-branch` needs the human.
