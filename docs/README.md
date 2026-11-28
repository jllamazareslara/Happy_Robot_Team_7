# Team 07 · start here

The docs are split by how sure we are:

| File | What's in it |
|---|---|
| [1-KNOWN.md](1-KNOWN.md) | **Facts only.** From the organizers' README or read directly from our HappyRobot org. Every section names its source. |
| [2-PRINCIPLES.md](2-PRINCIPLES.md) | **Overall truths.** Conclusions that follow directly from the facts (what we optimise, what a euro is, how to know a change worked). |
| [3-WORKING.md](3-WORKING.md) | **What we think and what we're doing.** Status, next steps, open questions, estimates, hypotheses, our breakable defaults, coach design, strategy ideas. |
| [plans/](plans/) | Session handoffs (status snapshots). |
| [BUYERS.md](BUYERS.md) | The 20 public buyers in full: archetypes, conditions, how they end calls, the test template, our expected sale per buyer. |
| [research/](research/) | Full research reports with sources, kept as-is. Their takeaways are filed into the three files above. |

The official rulebook is the organizers' brief, kept as [ORGANIZERS-README.md](ORGANIZERS-README.md) (marked DRAFT by them).

When something in 3-WORKING.md gets verified, move it to 1-KNOWN.md with its source.

These notes were written during the event (28 Nov 2026) and are kept as they were. For the result and the retro, start at [../README.md](../README.md).

## Set up your machine
```bash
claude mcp add --transport http happyrobot https://mcp.platform.eu.happyrobot.ai/prisma/mcp
```
Then in Claude Code: `/mcp` → `happyrobot` → Authenticate (use your invite email). Check with: "Which HappyRobot org am I connected to?"

Work on your own branch in HappyRobot, never directly on `development-branch`, and never on `zz-scorer-public-…` (organizers').
