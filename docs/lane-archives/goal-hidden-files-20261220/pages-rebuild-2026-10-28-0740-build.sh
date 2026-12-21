#!/bin/bash
# Pages rebuild segment 1 (2026-10-28 07:40 CDT restart): clean clone + build ONLY. No publish.
# No credentials, no token, public clone only. Never touches main or gh-pages remotes.
# Started because main has been still since 1eb548a9 (2026-10-28T12:26:50Z, ~15 min at start),
# no subagent/worker in flight, no lane files changed since 07:35, and the 07:16 segment-1
# clone died on a fetch-pack disconnect. Uses --depth 1 to shrink the fetch.
set -u
HF="$HOME/workspace/goals/mochiichao-fresh-start-repo/hidden_files"
TARGET="$HOME/workspace/mochiichao-work/pages-build/main-clone"
LOG="$HF/pages-rebuild-2026-10-28-0740-build.log"
STATUS="$HF/pages-rebuild-2026-10-28-0740-status.md"
exec > "$LOG" 2>&1
echo "=== Pages rebuild segment 1 (0740 restart) started $(date -u +%FT%TZ) ==="
echo "TARGET=$TARGET"
echo "EXPECTED_MAIN_HEAD_AT_START=1eb548a90194ba770f9dd28464f0cf1cd5202a7e"
case "$TARGET" in */pages-build/main-clone) ;; *) echo "REFUSAL: unexpected TARGET"; exit 1;; esac
CLONE_OK=0
for i in 1 2 3; do
  rm -rf "$TARGET"
  if git clone --depth 1 --single-branch --branch main https://github.com/mhvnsnt/Mochiichao-Diamond-Version-2d-fresh-start.git "$TARGET"; then CLONE_OK=1; break; fi
  echo "CLONE ATTEMPT $i FAILED, retrying"
  sleep 15
done
[ "$CLONE_OK" = "1" ] || { echo "CLONE FAILED after 3 attempts"; exit 1; }
cd "$TARGET" || exit 1
HEAD_SHA=$(git rev-parse HEAD)
echo "BUILT_FROM_HEAD=$HEAD_SHA"
git log -1 --format='%H %ci %s'
if [ -f package-lock.json ]; then
  npm ci || { echo "NPM CI FAILED, falling back to npm install"; npm install || { echo "NPM INSTALL FAILED"; exit 1; }; }
else
  npm install || { echo "NPM INSTALL FAILED"; exit 1; }
fi
rm -rf dist
npx vite build --base /Mochiichao-Diamond-Version-2d-fresh-start/ || { echo "VITE BUILD FAILED"; exit 1; }
echo "=== dist listing ==="
ls -la dist dist/assets 2>/dev/null | head -60
du -sh dist
{
  echo "# Pages rebuild segment 1 (0740 restart) — BUILD RESULT"
  echo ""
  echo "- Built: $(date -u +%FT%TZ)"
  echo "- Built-from main HEAD: $HEAD_SHA"
  echo "- Expected main HEAD at segment start: 1eb548a90194ba770f9dd28464f0cf1cd5202a7e (Merge PR #483)"
  echo "- Build: PASS (vite build exit 0, dist present)"
  echo "- dist JS assets:"
  for f in dist/assets/*.js; do [ -f "$f" ] && echo "  - $f ($(stat -c%s "$f" 2>/dev/null || stat -f%z "$f") bytes)"; done
  echo "- Publish: NOT DONE (held for next run; verify main head still equals built-from HEAD first, preserve boot-sounds/)"
} > "$STATUS"
echo "=== Segment 1 DONE, status written to $STATUS ==="
