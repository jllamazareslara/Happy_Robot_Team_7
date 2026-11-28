#!/usr/bin/env bash
# Commit everything and push to main, retrying on top of teammates' pushes.
# Usage: scripts/sync.sh "commit message"
set -euo pipefail
cd "$(dirname "$0")/.."
git add -A
git diff --cached --quiet || git commit -q -m "${1:-chore: sync}"
for i in 1 2 3 4 5; do
  git pull -q --rebase origin main && git push -q origin HEAD:main && { echo "synced: $(git log -1 --format='%h %s')"; exit 0; }
  sleep $((i * 2))
done
echo "sync failed after 5 tries: resolve by hand (git status)" >&2
exit 1
