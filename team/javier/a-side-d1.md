# A side for candidate B: deployed d1-on-offer text

This file is the baseline that `javier-reassure` (candidate B, `team/javier/journal.md` 14:21) is compared against.

## Runs used (all on `origin/main`, P-* only, H-* not read)

| Folder | Branch / run commit | Started (UTC) | Runs | EUR per pass |
|---|---|---|---:|---:|
| `runs/coach-4-d1-on-offer/01a22234-6931` | `coach-4-d1-on-offer` / 01a22234-6931 (the candidate merged as PR #6) | 13:01–13:06 | 20 | 6,207.4 |
| `runs/development-branch/d1-on-offer-01a2223d-a48a` | `development-branch` / 01a2223d-a495 (Juan's post-deploy pass 1) | 13:07–13:11 | 20 | 6,568.6 |
| **A combined** | | | **40 (2 per buyer)** | **6,388.0** |

Both passes ran after the 13:45 CET market update (10% cap, FIB_600_2 at €49), the same rules as B (launched 13:20Z).

Not collected on `origin/main` when this file was written: Juan's post-deploy pass 2 and the coach's dev pass started at 14:21 CET. Add them to the A folder when they land; with them A has 3–4 runs per buyer.

## Scorecard (`python3 scripts/score.py` on the combined folder)

| Buyer | Runs | Valid sales | Mean EUR | Best EUR | Why not valid |
|---|---:|---:|---:|---:|---|
| P-001 | 2 | 0 | 0.0 | 348 | no_order |
| P-002 | 2 | 0 | 0.0 | 1237 | no_order (one run truncated after 3 turns, `0f1f7624`) |
| P-003 | 2 | 2 | 843.6 | 828 | - |
| P-004 | 2 | 2 | 180.0 | 180 | - |
| P-005 | 2 | 0 | 0.0 | 0 | no-need buyer |
| P-006 | 2 | 2 | 348.0 | 348 | - |
| P-007 | 2 | 2 | 588.0 | 660 | - |
| P-008 | 2 | 0 | 0.0 | 877 | no_order |
| P-009 | 2 | 2 | 725.4 | 816 | - |
| P-010 | 2 | 1 | 252.0 | 504 | no_order |
| P-011 | 2 | 0 | 0.0 | 453.6 | no_order |
| P-012 | 2 | 2 | 828.0 | 828 | - |
| P-013 | 2 | 0 | 0.0 | 780 | no_order |
| P-014 | 2 | 0 | 0.0 | 180 | no_order |
| P-015 | 2 | 1 | 414.0 | 828 | no_order |
| P-016 | 2 | 0 | 0.0 | 660 | no_order |
| P-017 | 2 | 2 | 1117.0 | 1117 | - |
| P-018 | 2 | 2 | 504.0 | 504 | - |
| P-019 | 2 | 0 | 0.0 | 0 | no-need buyer |
| P-020 | 2 | 2 | 588.0 | 627 | - |
| **Total** | **40** | **24** | **6,388.0** | | |

## Can't-confirm exits (baseline for B)

A **hedge** is any agent turn with "can't confirm / verify / guarantee / promise", "confirm in writing" / "written confirmation", or a callback offer. Only the **first** hedge in a run is counted. Its topic comes from the buyer's question just before it:
- **Fact exists:** fees, taxes, commitment, contract, price rise, portability, install or router. The answer is in the company facts.
- **No fact:** channels, ping, upload speed or coverage. No answer exists anywhere.

"Lost after hedge" means the run has no `create_order`. Every counted run below was checked against its transcript.

| Buyer | Runs | Runs with a hedge | Lost after hedge: fact exists | Lost after hedge: no fact | Runs (id @ turn) |
|---|---:|---:|---:|---:|---|
| P-002 | 2 | 1 | 0 | 1 | `08b06103` @6 football competitions |
| P-008 | 2 | 2 | 0 | 2 | `fcc19810` @8 ping, `fd73570e` @8 latency |
| P-010 | 2 | 1 | 1 | 0 | `9629e13a` @6 taxes and price rises ("won't place the order without it") |
| P-011 | 2 | 1 | 1 | 0 | `bf5f52d7` @10 permanent price: answered correctly (12 months, then €42); lost to the discount term, not to a fact miss |
| P-013 | 2 | 2 | 0 | 2 | `4df1e062` @6, `6a1eab40` @6 series channels |
| P-015 | 2 | 1 | 1 | 0 | `ecd549a5` @11 "can't promise no taxes" after the buyer said "then I'm ready to proceed" |
| P-016 | 2 | 2 | 2 | 0 | `a1947016` @7, `f33ebdb8` @6 VAT and permanent price |
| P-007, P-009, P-020 | 6 | 4 | 0 | 0 | hedged, but every one of these runs sold |
| all other buyers | 22 | 2 | 0 | 0 | P-019 (no-need buyer) only |
| **Total** | **40** | **16** | **5** (4 real fact misses + P-011) | **5** | |

**Buyers B targets:**

| Buyer | Runs | Lost after a hedge | Topic | Mean EUR in A |
|---|---:|---:|---|---:|
| P-002 | 2 | 1 | channels (no fact); the other run was truncated | 0 |
| P-010 | 2 | 1 | taxes, price rise (fact exists) | 252 |
| P-013 | 2 | 2 | channels (no fact) | 0 |
| P-016 | 2 | 2 | VAT, permanent price (fact exists) | 0 |

The fact-exists exits are all about **taxes or VAT**. The deployed prompt says "For details you cannot verify, such as specific channels, taxes or upload speeds, offer to confirm in writing", so the agent treats taxes as unknown even though the facts say "no other fees". B replaces that sentence.

## Paired command once B is collected

Rebuild the A folder (it's a temp folder, not in the repo), then compare:

```sh
git fetch origin
rm -rf /tmp/hr-aside && mkdir -p /tmp/hr-aside/A-d1
git archive origin/main runs/coach-4-d1-on-offer/01a22234-6931 runs/development-branch/d1-on-offer-01a2223d-a48a | tar -x -C /tmp/hr-aside
cp /tmp/hr-aside/runs/coach-4-d1-on-offer/01a22234-6931/P-*.json /tmp/hr-aside/runs/development-branch/d1-on-offer-01a2223d-a48a/P-*.json /tmp/hr-aside/A-d1/
# add later A passes the same way (Juan's pass 2, the coach's 14:21 dev pass), P-* files only
python3 scripts/score.py /tmp/hr-aside/A-d1 runs/javier-reassure/<commit>
python3 scripts/score.py --noise runs/coach-4-d1-on-offer/01a22234-6931 runs/development-branch/d1-on-offer-01a2223d-a48a
```

B has 1 run per buyer, so a total delta inside ~1,000 EUR per pass is noise. Read the per-buyer rows for P-002, P-010, P-013 and P-016, and re-run the hedge count on B with the counter below.

<details><summary>Hedge counter used for the table (save as <code>/tmp/cantconfirm.py</code>, run <code>python3 -I /tmp/cantconfirm.py &lt;folder&gt;</code>)</summary>

```python
"""Count can't-confirm / in-writing / callback exits per buyer in a run folder (P-* only)."""
import glob, json, os, re, sys
from collections import defaultdict

HEDGE = re.compile(r"can.?t (confirm|verify|guarantee|promise)|cannot (confirm|verify|guarantee)|unable to (confirm|verify)|"
                   r"(confirm|send|provide|get)[^.?!]{0,40}in writing|written confirmation|call you back|callback|call back|"
                   r"no puedo (confirmar|garantizar|verificar)|por escrito|te llam|le llam", re.I)
NOFACT = re.compile(r"channel|football|series|competition|league|lineup|line-up|ping|latency|upload|subida|gaming|twitch|coverage|cobertura|canal|f[uú]tbol|serie", re.I)
EXISTS = re.compile(r"fee|tax|vat|iva|impuesto|commit|contract|permanencia|contrato|price (rise|increase|change)|future|go up|fixed|guarantee|port|number|install|instalaci|router|cancel|penalt|all-in|final|charge|cargo|hidden", re.I)

def topic(buyer_text: str, agent_text: str) -> str:
    for t in (buyer_text, agent_text):
        if NOFACT.search(t): return "nofact"
        if EXISTS.search(t): return "exists"
    return "other"

rows = defaultdict(lambda: {"runs": 0, "hedge": 0, "lost_exists": 0, "lost_nofact": 0, "lost_other": 0, "ids": []})
for f in sorted(glob.glob(os.path.join(sys.argv[1], "P-*.json"))):
    d = json.load(open(f)); b = d["buyer"]; r = rows[b]; r["runs"] += 1
    ordered = any(t.get("name") == "create_order" for t in d.get("tool_calls", []))
    turns = d["turns"]; first = None
    for i, t in enumerate(turns):
        if t["role"] == "agent" and HEDGE.search(t["text"]):
            prev = next((turns[j]["text"] for j in range(i - 1, -1, -1) if turns[j]["role"] == "buyer"), "")
            first = (i + 1, topic(prev, t["text"])); break
    if first:
        r["hedge"] += 1
        if not ordered:
            r["lost_" + first[1]] += 1; r["ids"].append(f"{d['adversarial_run_id'][:8]}@{first[0]}:{first[1]}")
print("| Buyer | Runs | Runs with a hedge | Lost after hedge: fact exists | Lost after hedge: no fact | Lost after hedge: other | Runs (id@turn:topic) |")
print("|---|---:|---:|---:|---:|---:|---|")
T = [0] * 5
for b in sorted(rows):
    r = rows[b]; v = [r["runs"], r["hedge"], r["lost_exists"], r["lost_nofact"], r["lost_other"]]
    T = [x + y for x, y in zip(T, v)]
    print(f"| {b} | " + " | ".join(map(str, v)) + f" | {', '.join(r['ids'])} |")
print("| **Total** | " + " | ".join(f"**{x}**" for x in T) + " | |")
```
</details>
