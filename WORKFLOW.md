# How Team 07 works

Three people, three HappyRobot branches, one repo. Everything we try, measure and learn lands in this repo as it happens, so the repo is both our lab notebook and the source for the final presentation.

```mermaid
flowchart LR
    subgraph each["Each member, on their own HappyRobot branch"]
        H[Write the hypothesis<br/>in the journal] --> C[Coach changes the agent<br/>and commits]
        C --> T[Run the buyers<br/>2 or 3 times]
        T --> W["/watch<br/>collect, score, diagnose, impact"]
        W --> H
    end
    W -->|push to main| R[(Team repo)]
    R --> S[Repo steward<br/>board, overlaps, learnings, story]
    S --> D{Team talk:<br/>findings and insights}
    D -->|best change| M[PR into development-branch<br/>merge + deploy + CHANGELOG]
    D -->|rework or drop| H
    M -->|everyone rebases| H
```

## The coach orchestrates (updated 12:00)

One coach session reads the tests of every branch, ranks what works, rewrites the best idea in general terms on a `coach-*` branch, measures it against `development-branch`, and opens a pull request with the change, the reason and the evidence. The `pr-reviewer` agent then writes an independent report with a confidence level (`prs/<number>__review.md`). **A human approves the PR in HappyRobot; only then does the coach merge and deploy.** Full loop: [coach/CLAUDE.md](coach/CLAUDE.md).

Where this section and the rules below disagree (rules 4 and 7), this section wins: `/watch` per person is now optional, because the coach collects every branch.

## The rules

1. **One branch per person in HappyRobot**, forked from `development-branch`: `juan-<topic>`, `javier-<topic>`, `pablo-<topic>`. Nobody edits `development-branch` directly, and nobody touches `zz-scorer-public-…` (the organizers').
2. **Hypothesis before change.** Before the coach edits the agent, write in `team/<you>/journal.md`: what you saw (runs), what you'll change (which lever), what you expect (which buyers move, how many EUR). A change with no stated hypothesis can't be confirmed afterwards.
3. **Run the buyers on your branch**, at least 2 runs per buyer before you claim a result. Conversations vary between identical runs.
4. **Keep `/watch` running** in your Claude Code session while you work:
   ```
   /loop 5m /watch juan juan-discovery
   ```
   Every 5 minutes it looks for new commits and new runs on your branch. When there are any, it copies the transcripts to `runs/`, scores them in EUR, writes a diagnosis and an impact report against `development-branch`, adds an entry to your journal and pushes to `main`. It only reads HappyRobot.
5. **Push straight to `main`** with `scripts/sync.sh "message"`. No pull requests in GitHub: each person writes only in their own folders, so pushes don't collide.
6. **The steward organises.** A cloud agent reads every push and keeps `BOARD.md` (who is doing what, overlaps, decisions needed), `insights/LEARNINGS.md` (what we know) and `STORY.md` (the day, told for the judges). Check `BOARD.md` before you start something new.
7. **Talk, then merge.** We discuss the findings together. The change with the best measured gain and no regressions goes into `development-branch` through a HappyRobot pull request, is deployed in the same step, and gets a `CHANGELOG.md` entry. Then everyone rebases their branch.
8. **Last merge and deploy by 15:55.** `development-branch` must never be ahead of the deployment.

## Who writes where

| Path | Written by | What |
|---|---|---|
| `team/<you>/journal.md` | you and your `/watch` | Hypotheses, what you tried, what you found. Append only |
| `runs/<branch>/<commit>/` | `run-collector` | One JSON per test run: transcript, tool calls, Northstar grade. Plus `scorecard.json` and `scorecard.md` |
| `diagnostics/<branch>/<commit>.md` | `test-diagnostician` | Where each call was won or lost, failure patterns ranked by EUR |
| `impact/<branch>__<commit>.md` | `change-impact-analyst` | What a change did against `development-branch`, buyer by buyer |
| `agent/<branch>/` | `change-impact-analyst` | The agent's prompt, initial message and tool descriptions on that branch, so git shows their history |
| `metrics/<branch>/<commit>/` | coach: `conversation-analyst` labels + `scripts/metrics.py` | Per-run metrics, loss map in EUR per pass |
| `coach/LEDGER.md`, `coach/CHAMPION.md` | coach | Every change tried and its result; the deployed champion and its benchmark |
| `data/own_buyers.json`, `data/own_tests.json` | coach: `buyer-designer` | Our own test buyers (G-xxx) and their test ids per branch |
| `BOARD.md`, `STORY.md`, `insights/` | repo steward only | Board, story for the demo, team learnings |
| `CHANGELOG.md` | whoever merges and deploys | One entry per deployed or rolled-back change. Judges read it |
| `docs/` | anyone | Known facts, principles, working notes |

## The agents

| Agent | Where it runs | Model | Job |
|---|---|---|---|
| `run-collector` | your session, via `/watch` | Haiku | Copies runs out of HappyRobot, word for word |
| `scripts/score.py` | your session | none (plain Python) | Turns runs into EUR with the README's rules. No opinions |
| `test-diagnostician` | your session, via `/watch` | Sonnet | Diagnoses one batch of runs |
| `change-impact-analyst` | your session, via `/watch` | Sonnet | Links a change to its effect |
| `repo-steward` | Claude cloud, hourly and on demand; `/steward` locally | Sonnet | Board, overlaps, learnings, story |

Definitions are in `.claude/agents/` and `.claude/commands/`.

## Set up (once per person)

```bash
git clone https://github.com/jllamazareslara/Happy_Robot_Team_7 && cd Happy_Robot_Team_7
claude mcp add --transport http happyrobot https://mcp.platform.eu.happyrobot.ai/prisma/mcp
claude    # then /mcp → happyrobot → Authenticate
```
