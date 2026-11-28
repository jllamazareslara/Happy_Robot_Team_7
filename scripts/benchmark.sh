#!/usr/bin/env bash
# Benchmark every run batch against ONE reference (the current development-branch batch) with the same scorer.
# Usage: scripts/benchmark.sh runs/development-branch/<commit>   -> writes BENCHMARK.md
set -euo pipefail
cd "$(dirname "$0")/.."
export PYTHONUTF8=1
A=${1:?reference batch, e.g. runs/development-branch/01a221fc-5621}
{
echo "# Benchmark · every branch against the same reference"
echo
echo "_Written by \`scripts/benchmark.sh\` at $(date +%H:%M). Reference: \`$A\` ($(python3 scripts/score.py "$A" | grep -o '[0-9.]*\*\* of' | grep -o '^[0-9.]*') EUR per pass). Same scorer, same 20 public buyers. Re-run it whenever a batch gets new runs._"
echo
python3 scripts/score.py --noise "$A" | grep 'Accept threshold with 2' | sed 's/^/Noise on the reference: /'
echo
echo "| Batch | Runs | EUR per pass | Delta vs reference | Close rate (ref -> batch) | Beyond noise? |"
echo "|---|---|---|---|---|---|"
thr=$(python3 scripts/score.py --noise "$A" | grep 'Accept threshold with 2' | grep -o '[0-9]* EUR' | grep -o '[0-9]*')
for d in runs/*/*/; do
  d=${d%/}; [ "$d" = "$A" ] && continue
  n=$(ls "$d" | grep -c '^P-' || true); [ "$n" -eq 0 ] && continue
  out=$(python3 scripts/score.py "$A" "$d" 2>/dev/null) || continue
  tot=$(echo "$out" | grep -o 'Total delta[^·]*' | grep -o '[-+][0-9.]*' | head -1)
  own=$(python3 scripts/score.py "$d" | grep -o '[0-9.]*\*\* of' | grep -o '^[0-9.]*')
  cr=$(echo "$out" | grep -o 'close rate [0-9]*% -> [0-9]*%' | sed 's/close rate //')
  verdict=$(python3 -c "t=float('$tot'); print('yes, better' if t>$thr else ('yes, worse' if t<-$thr else 'no'))")
  echo "| \`$d\` | $n | $own | $tot | $cr | $verdict |"
done | sort -t'|' -k5 -g -r
} > BENCHMARK.md
cat BENCHMARK.md
