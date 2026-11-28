# Benchmark · every branch against the same reference

_Written by `scripts/benchmark.sh` at 16:10. Reference: `runs/development-branch/d1-on-offer-01a2223d-a48a` (6519.4 EUR per pass). Same scorer, same 20 public buyers. Re-run it whenever a batch gets new runs._

Read with care: batches started before 13:45 ran under the old market rules (15% cap, FIB_600_2 at 55) and are scored under them, so they are not like for like with the reference; batches with fewer than 20 runs are partial passes and their delta is over the buyers they share. The verdict on any pair comes from `scripts/gate.py`, not from this table.

Noise on the reference: Accept threshold with 2 runs per buyer per side (1 sd of the difference): 882 EUR per pass

| Batch | Runs | EUR per pass | Delta vs reference | Close rate (ref -> batch) | Beyond noise? |
|---|---|---|---|---|---|
| `runs/development-branch/d7-01a2228f-d78e` | 20 | 7141.0 | +621.6 | 52% -> 55% | no |
| `runs/juan-discovery/01a221ff-65d4` | 60 | 7096.0 | +576.6 | 52% -> 57% | no |
| `runs/juan-d7-d1d2-facts/d7-01a22275-695a` | 60 | 6917.6 | +398.2 | 52% -> 58% | no |
| `runs/juan-d8-pass3-fixes/d8-01a22291-97e1` | 19 | 6553.0 | +381.6 | 49% -> 53% | no |
| `runs/development-branch/01a221fc-5621` | 40 | 6814.0 | +294.6 | 52% -> 50% | no |
| `runs/juan-discovery/d2-01a22200-ae0d` | 20 | 6793.0 | +273.6 | 52% -> 50% | no |
| `runs/coach-7-voice-close/01a22278-7218` | 19 | 5908.6 | +217.2 | 49% -> 47% | no |
| `runs/javier/offer-selection-01a221ed-661a` | 40 | 6670.8 | +151.4 | 52% -> 52% | no |
| `runs/pablo-v3-answer/A-dev-batch1` | 7 | 2607.6 | +149.2 | 52% -> 57% | no |
| `runs/development-branch/01a2223d-a495` | 7 | 2607.6 | +149.2 | 52% -> 57% | no |
| `runs/juan-d6-d1-cap10/d6-01a2226d-6b12` | 60 | 6622.2 | +102.8 | 52% -> 53% | no |
| `runs/juan-d5-d1d2-cap10/d5-01a2225e-a9e1` | 60 | 6466.2 | -53.2 | 52% -> 50% | no |
| `runs/coach-3-facts-on-v1/01a221fd-5d9a` | 40 | 6418.3 | -101.1 | 52% -> 48% | no |
| `runs/javier-setup-waiver-test/01a22204-6144` | 6 | 2070.0 | -148.4 | 89% -> 83% | no |
| `runs/pablo-pricing-v1/01a221d4-99d6` | 60 | 6367.2 | -152.2 | 52% -> 50% | no |
| `runs/javier-strategy-test/01a22200-4450` | 6 | 330.0 | -258.0 | 33% -> 17% | no |
| `runs/juan-d4-reassure/d4-01a2224a-f12c` | 40 | 6253.0 | -266.4 | 52% -> 48% | no |
| `runs/coach-4-d1-on-offer/01a22234-6931` | 20 | 6207.4 | -312.0 | 52% -> 50% | no |
| `runs/pablo-pricing/01a221eb-2d4d` | 20 | 3961.0 | -338.4 | 54% -> 40% | no |
| `runs/coach-8-voice-followup/01a22292-a08b` | 20 | 6073.0 | -446.4 | 52% -> 50% | no |
| `runs/juan-d1-rules/01a22263-e896` | 60 | 6049.4 | -470.0 | 52% -> 48% | no |
| `runs/javier/integrated-01a221de-c6f0` | 40 | 5800.3 | -719.1 | 52% -> 50% | no |
| `runs/development-branch/01a21ea0-6f9a` | 42 | 5796.4 | -723.0 | 52% -> 45% | no |
| `runs/javier/integrated-01a221e3-51b5` | 40 | 5782.3 | -737.1 | 52% -> 45% | no |
| `runs/juan-d9-deployed-v3answer/d9-01a2227b-a5fd` | 40 | 5497.0 | -1022.4 | 52% -> 48% | yes, worse |
| `runs/pablo-v3-answer/01a22271-3814` | 7 | 1416.0 | -1042.4 | 52% -> 29% | yes, worse |
| `runs/development-branch/01a2222e-fe3d` | 20 | 5329.0 | -1190.4 | 52% -> 45% | yes, worse |
| `runs/coach-6-cold-open/01a2225f-4d08` | 40 | 5108.8 | -1410.6 | 52% -> 40% | yes, worse |
| `runs/coach-1-facts/01a221dc-74dc` | 53 | 5033.93 | -1485.47 | 52% -> 40% | yes, worse |
| `runs/pablo-pricing/01a221c1-5ec0` | 40 | 4910.0 | -1609.4 | 52% -> 42% | yes, worse |
| `runs/javier/01a221c1-2b0f` | 40 | 4458.3 | -2061.1 | 52% -> 38% | yes, worse |
| `runs/juan-discovery/01a221b1-1b40` | 20 | 4397.0 | -2122.4 | 52% -> 30% | yes, worse |
| `runs/javier/baseline-public-2` | 20 | 4397.0 | -2122.4 | 52% -> 30% | yes, worse |
| `runs/pablo-close/01a221d6-bd9b` | 56 | 3770.0 | -2749.4 | 52% -> 29% | yes, worse |
