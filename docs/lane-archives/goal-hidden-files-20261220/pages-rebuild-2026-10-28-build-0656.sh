#!/bin/bash
# Segment 1 of the pending Pages rebuild: clean clone + build ONLY. No publish.
# No credentials, no token, public clone only. Never touches main or gh-pages remotes.
set -u
HF="$HOME/workspace/goals/mochiichao-fresh-start-repo/hidden_files"
TARGET="$HOME/workspace/mochiichao-work/pages-build/main-clone"
LOG="$HF/pages-rebuild-2026-10-28-build.log"
STATUS="$HF/pages-rebuild-2026-10-28-status.md"
exec > "$LOG" 2>&1
echo "=== Pages rebuild segment 1 started $(date -u +%FT%TZ) ==="
echo "TARGET=$TARGET"
case "$TARGET" in */pages-build/main-clone) ;; *) echo "REFUSAL: unexpected TARGET"; exit 1;; esac
rm -rf "$TARGET"
# 2026-10-28 06:56 CDT rerun: prior attempt (04:56) died on a clone disconnect and
# main moved df36fed9 -> 4b54e032 (#335 merged), so rebuild from the new head.
# Retry the clone up to 3 times; a disconnect is transient, not a verdict.
CLONE_OK=0
for i in 1 2 3; do
  rm -rf "$TARGET"
  if git clone https://github.com/mhvnsnt/Mochiichao-Diamond-Version-2d-fresh-start.git "$TARGET"; then CLONE_OK=1; break; fi
  echo "CLONE ATTEMPT $i FAILED, retrying"
  sleep 15
done
[ "$CLONE_OK" = "1" ] || { echo "CLONE FAILED after 3 attempts"; exit 1; }
cd "$TARGET" || exit 1
git checkout main || { echo "CHECKOUT MAIN FAILED"; exit 1; }
HEAD_SHA=$(git rev-parse HEAD)
echo "BUILT_FROM_HEAD=$HEAD_SHA"
git log -1 --format='%H %ci %s'
if [ -f package-lock.json ]; then npm ci || { echo "NPM CI FAILED"; exit 1; }; else npm install || { echo "NPM INSTALL FAILED"; exit 1; }; fi
rm -rf dist
npx vite build --base /Mochiichao-Diamond-Version-2d-fresh-start/ || { echo "VITE BUILD FAILED"; exit 1; }
echo "=== dist listing ==="
ls -la dist dist/assets 2>/dev/null | head -60
du -sh dist
{
  echo "# Pages rebuild segment 1 — BUILD RESULT"
  echo ""
  echo "- Built: $(date -u +%FT%TZ)"
  echo "- Built-from main HEAD: $HEAD_SHA"
  echo "- Expected main HEAD at segment start (2026-10-28 06:56 CDT rerun): 8b6301f8ebf1b227d20c32be611bf46f8844980d (merges 477 and 478)"
  echo "- Build: PASS (vite build exit 0, dist present)"
  echo "- dist JS assets:"
  for f in dist/assets/*.js; do [ -f "$f" ] && echo "  - $f ($(stat -c%s "$f" 2>/dev/null || stat -f%z "$f") bytes)"; done
  echo "- Publish: NOT DONE (held for next run; verify main head still equals built-from HEAD first, preserve boot-sounds/)"
} > "$STATUS"
echo "=== Segment 1 DONE, status written to $STATUS ==="
