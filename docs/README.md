# Team 07 · start here

Read in this order:

1. [../README.md](../README.md): the organizers' official challenge README (rules, scoring, timeline). It's marked DRAFT by them.
2. [FIRST_PRINCIPLES.md](FIRST_PRINCIPLES.md): what we're really optimising, which limits are real and which are only our defaults.
3. [CONTEXT.md](CONTEXT.md): everything read from our HappyRobot org: IDs, prompt, tools, catalog, policy, the 20 buyers.
4. [BRIEFING.md](BRIEFING.md): event framing and sales-technique ideas for the coach's strategy library.
5. [plans/](plans/): the latest handoff with status and next steps.

Anything marked **NOT CONFIRMED** is our inference or hasn't been verified in a real run yet.

## Status (2026-11-28, about 11:00)
- HappyRobot MCP works for our org ("Hackathon Nov 28 - Team 07").
- 20 baseline runs started at about 09:25 on `development-branch`. **Results NOT CONFIRMED** (not read yet).
- No coach code yet, and no changes made to the agent yet.

## Set up your machine
```bash
claude mcp add --transport http happyrobot https://mcp.platform.eu.happyrobot.ai/prisma/mcp
```
Then in Claude Code: `/mcp` → `happyrobot` → Authenticate (use your invite email). Check with: "Which HappyRobot org am I connected to?"

Work on your own branch in HappyRobot, never directly on `development-branch`, and never on `zz-scorer-public-…` (organizers').
