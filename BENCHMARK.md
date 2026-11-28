# Benchmark · every branch against the same reference

_Written by `scripts/benchmark.sh` at 13:41. Reference: `runs/development-branch/01a221fc-5621` (6814.0 EUR per pass). Same scorer, same 20 public buyers. Re-run it whenever a batch gets new runs._

Noise on the reference: Accept threshold with 2 runs per buyer per side (1 sd of the difference): 789 EUR per pass

| Batch | Runs | EUR per pass | Delta vs reference | Close rate (ref -> batch) | Beyond noise? |
|---|---|---|---|---|---|
| `runs/juan-discovery/01a221ff-65d4` | 58 | 7096.0 | +282.0 | 50% -> 57% | no |
| `runs/javier-strategy-test/01a22200-4450` | 6 | 330.0 | +0.0 | 17% -> 17% | no |
| `runs/pablo-pricing/01a221eb-2d4d` | 20 | 3961.0 | -78.0 | 46% -> 40% | no |
| `runs/javier/offer-selection-01a221ed-661a` | 40 | 6670.8 | -143.2 | 50% -> 52% | no |
| `runs/coach-3-facts-on-v1/01a221fd-5d9a` | 40 | 6418.3 | -395.7 | 50% -> 48% | no |
| `runs/javier-setup-waiver-test/01a22204-6144` | 6 | 2070.0 | -414.0 | 100% -> 83% | no |
| `runs/pablo-pricing-v1/01a221d4-99d6` | 60 | 6367.2 | -446.8 | 50% -> 50% | no |
| `runs/javier/integrated-01a221de-c6f0` | 40 | 5800.3 | -1013.7 | 50% -> 50% | yes, worse |
| `runs/development-branch/01a21ea0-6f9a` | 42 | 5796.4 | -1017.6 | 50% -> 45% | yes, worse |
| `runs/javier/integrated-01a221e3-51b5` | 40 | 5782.3 | -1031.7 | 50% -> 45% | yes, worse |
| `runs/coach-1-facts/01a221dc-74dc` | 53 | 5033.93 | -1780.07 | 50% -> 40% | yes, worse |
| `runs/pablo-pricing/01a221c1-5ec0` | 40 | 4910.0 | -1904.0 | 50% -> 42% | yes, worse |
| `runs/javier/01a221c1-2b0f` | 40 | 4458.3 | -2355.7 | 50% -> 38% | yes, worse |
| `runs/juan-discovery/01a221b1-1b40` | 20 | 4397.0 | -2417.0 | 50% -> 30% | yes, worse |
| `runs/javier/baseline-public-2` | 20 | 4397.0 | -2417.0 | 50% -> 30% | yes, worse |
| `runs/pablo-close/01a221d6-bd9b` | 56 | 3770.0 | -3044.0 | 50% -> 29% | yes, worse |
