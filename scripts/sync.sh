#!/usr/bin/env bash
# Commit everything and push, retrying on top of teammates' pushes.
# Usage: scripts/sync.sh "commit message"
# Pushes to the branch you are on: main -> origin/main (team default),
# any other branch (e.g. javier) -> origin/<that branch>, so work on a
# personal branch never lands on main by accident.
set -euo pipefail
cd "$(dirname "$0")/.."
BRANCH="$(git rev-parse --abbrev-ref HEAD)"
if [ "$BRANCH" = "HEAD" ]; then
  echo "sync refused: detached HEAD, check out a branch first" >&2
  exit 1
fi
git add -A
git diff --cached --quiet || git commit -q -m "${1:-chore: sync}"
for i in 1 2 3 4 5; do
  if git ls-remote --exit-code --heads origin "$BRANCH" >/dev/null 2>&1; then
    git pull -q --rebase origin "$BRANCH" || { sleep $((i * 2)); continue; }
  fi
  git push -q -u origin "HEAD:$BRANCH" && { echo "synced to origin/$BRANCH: $(git log -1 --format='%h %s')"; exit 0; }
  sleep $((i * 2))
done
echo "sync failed after 5 tries: resolve by hand (git status)" >&2
exit 1
