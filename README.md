# Team 07 · a coach for the Nimbus sales agent

**Claude Community × HappyRobot hackathon · Madrid · 28 Nov 2026** · Juan, Javier, Pablo

We built a coach on Claude Code that improves the HappyRobot sales agent "Pablo": it collects test conversations, scores them in EUR, finds where sales are lost, changes the agent on a branch, measures the change against the deployed text and ships it or discards it. This repo is the coach, every conversation it read, and the record of every change we tried.

The short version of the day: one change clearly beat the starting agent, nothing after it was ever proven, and in the last 30 minutes we deployed five times on evidence our own rules did not accept. The agent frozen at 16:00 was never measured as a whole. [RETRO.md](RETRO.md) explains why, with the evidence.

## Read in this order

| If you want | Read |
|---|---|
| Every deployed, rolled-back or rejected change, newest first | [CHANGELOG.md](CHANGELOG.md) |
| Why we finished where we did, and what we would change | [RETRO.md](RETRO.md) |
| How the coach works and how to run it | [coach/CLAUDE.md](coach/CLAUDE.md), section "Run the coach" below |
| Every experiment with its hypothesis, predicted metric and verdict | [coach/LEDGER.md](coach/LEDGER.md) |
| What we learned about selling to these buyers (38 rules with evidence) | [insights/LEARNINGS.md](insights/LEARNINGS.md) |
| The day hour by hour | [STORY.md](STORY.md) |
| All measured versions against one reference | [BENCHMARK.md](BENCHMARK.md) |

## Result

EUR per pass on the 20 public buyers, by our scorer (`scripts/score.py`, our estimate of the organizers' rules). One pass of the same text moves by about 900 EUR, so a difference under ~720 with 3 runs per buyer on each side is not a result.

| Time | Deployed on `development-branch` | EUR per pass (runs per buyer) | Proven? |
|---|---|---|---|
| 10:25 | Starting agent | 5,796 (2) | reference |
| 12:51 | v1: quote before every order, smallest discount step, ask for the decision (Pablo) | 6,814 (2) | **+1,018, the one gain above noise** |
| 13:28 | offer-selection: rule out plans that miss a need, count included lines (Javier) | 6,671 (2) | inside noise |
| 13:45 | *Organizers change the market: discount cap 15% to 10%, one price cut, competitor BlueWave* | | |
| 13:47 | 10% cap hotfix | 5,329 (1) | compliance fix, no EUR claim |
| 14:00 | d1-on-offer: language lock, skip questions for decided buyers, nearest plan as cover (coach, Juan's idea) | 6,519 (3) | inside noise |
| 15:30 | d7: Juan's discovery rewrite on v1's pricing, plus company facts | 6,918 (3) | +398, below threshold |
| 15:40 | d8: d7 plus four lines | 6,553 (1, 19 buyers) | one pass |
| 15:46 | **Rolled back** to d1-on-offer after the organizers' leaderboard scored d7 at 3,012 | 6,519 (3) | |
| 15:50 | d10: d7 + d8 + BlueWave line | not measured | |
| 15:54 | coach-10: spoken prices and a proactive close | not measured on this text | |
| 15:56 | **d11 (frozen at 16:00)**: two sentences on missing details and "yes plus a question" | not measured | |

- **Frozen agent:** `development-branch` merge commit `01a222a7-d599`, deployment `01a222a7-f41b`. It is d7 + d8 + d10 + coach-10 + d11 stacked, with no run of the whole.
- **Leaderboard:** the last reading we recorded is 3,012 EUR for d7 at 15:32, against ~6,900 on our own tests of the same text. The organizers' final table is not in this repo.
- **Volume:** 1,208 public conversations, 296 held-out and 15 own-buyer conversations collected from 27 branches; 20 CHANGELOG entries (the starting agent, 9 deployed, 3 rolled back, 6 rejected, 1 measured and not deployed).

## How the team worked

```mermaid
flowchart LR
    subgraph members["Three members, one HappyRobot branch each"]
        H[Hypothesis in the journal] --> E[Edit the agent on a branch]
        E --> T[Run the 20 buyers, 3 passes]
    end
    T --> C[Collect transcripts into runs/]
    C --> S[score.py: EUR per pass]
    S --> M[metrics.py: where the money is lost]
    M --> G{gate.py vs the deployed text}
    G -->|accept| P[PR, human approval, merge + deploy, CHANGELOG]
    G -->|reject| L[Ledger row: what was learned]
    P --> X[Post-deploy pass, rollback if below]
    L --> H
    X --> H
```

- **Members** (Juan: discovery, Javier: offer selection, Pablo: pricing and closing) each owned one failure pattern and a branch `<name>-<topic>`. Every change starts with a written hypothesis in `team/<name>/journal.md`.
- **The coach** (`/coach`, one session) reads all branches, proposes one change on a `coach-<n>-<idea>` branch, and judges it with `scripts/gate.py`: a paired permutation test over the 20 buyers, at least 3 runs per buyer to accept, vetoes from guardrails (invalid orders, discounts above policy, orders without a yes), from our own test buyers and from blind held-out buyers.
- **Three layers of buyers:** the 20 public ones decide; 4 own buyers (`G-xxx`, written by the coach, one citing BlueWave) check that a change generalises; 13 held-out buyers (`H-xxx`) are blind, totals only, veto only.
- **The steward** (cloud agent, on every push) kept `BOARD.md`, `STORY.md` and `insights/LEARNINGS.md`.
- **Rules we wrote and where we broke them** are listed in [RETRO.md](RETRO.md): the main one, "nothing reaches `development-branch` without a measured PR", was broken in 9 of 9 deploys in some way.

Full working rules: [WORKFLOW.md](WORKFLOW.md) and [CLAUDE.md](CLAUDE.md).

## Run the coach

```bash
git clone https://github.com/jllamazareslara/Happy_Robot_Team_7 && cd Happy_Robot_Team_7
claude mcp add --transport http happyrobot https://mcp.platform.eu.happyrobot.ai/prisma/mcp
claude            # then /mcp -> happyrobot -> Authenticate
```

Inside Claude Code, from the repo root:

| Command | What it does |
|---|---|
| `/loop /coach` | The coach loop, self-paced: one cycle each time a test pass finishes (analyse, propose and implement, evaluate, post-deploy check and rollback) |
| `/watch <member> <branch>` | Collect, score and diagnose what is new on one branch |
| `/steward` | Rebuild the board, story and learnings from the journals |

Without HappyRobot access, everything after collection runs offline on the transcripts in `runs/`:

```bash
python3 scripts/test_score.py                                   # scorer unit tests
python3 scripts/score.py runs/development-branch/d1-on-offer-01a2223d-a48a          # scorecard of one version
python3 scripts/score.py runs/<a>/<commit> runs/<b>/<commit>    # paired comparison, buyer by buyer
python3 scripts/score.py --noise runs/<a>/<commit> runs/<b>/<commit>   # noise between batches of the same text
python3 scripts/metrics.py runs/<a>/<commit> runs/<b>/<commit>  # behaviour metrics and loss map, A vs B
python3 scripts/gate.py --a <deployed batches> --b <challenger batches>   # the verdict
python3 scripts/gate.py --backtest                              # the gate against 24 known pairs
bash scripts/benchmark.sh runs/development-branch/d1-on-offer-01a2223d-a48a       # rebuild BENCHMARK.md
```

## What is where

| Path | What |
|---|---|
| `CHANGELOG.md` | One entry per deployed, rolled-back or rejected change |
| `RETRO.md` | Post-mortem |
| `coach/` | The coach's instructions (`CLAUDE.md`), decision rule (`GATE.md`, `gate_backtest.json`), ledger of experiments, champion and its benchmark, budget and stop rules. `PLAN.md` and `QUEUE.md` are the plans as written during the day |
| `.claude/agents/`, `.claude/commands/` | The subagents (run-collector, conversation-analyst, test-diagnostician, change-impact-analyst, buyer-designer, pr-reviewer, repo-steward) and the commands |
| `scripts/` | `score.py` (EUR from transcripts), `metrics.py` (loss map, soft skills), `gate.py` (verdict, smoke, preflight), `benchmark.sh`, `sync.sh` |
| `runs/<branch>/<commit>/` | One JSON per conversation: transcript, tool calls, Northstar grade. `own/` holds own-buyer runs, `H-*` are held-out |
| `metrics/`, `diagnostics/`, `impact/` | Loss maps, diagnoses and change-impact reports per batch |
| `agent/<branch>/` | The agent's text on a branch, where it was snapshotted |
| `prs/` | Pull request descriptions and the reviewer's reports |
| `team/<name>/journal.md` | Each member's hypotheses and results, append-only; `team/coach/journal.md` is the coach's |
| `data/` | The 20 public buyers, own buyers and held-out buyers as data |
| `docs/` | Facts about the platform and rules (`1-KNOWN.md`), how we judge a change (`2-PRINCIPLES.md`), working notes, the organizers' brief (`ORGANIZERS-README.md`) |
| `BOARD.md`, `STORY.md`, `insights/LEARNINGS.md` | Final state, timeline, and what we learned |
