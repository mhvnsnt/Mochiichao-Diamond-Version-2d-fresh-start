#!/bin/bash
# Segment 1 of the pending Pages rebuild: clean clone + build ONLY. No publish.
# No credentials, no token, public clone only. Never touches main or gh-pages remotes.
set -u
HF="$HOME/workspace/goals/mochiichao-fresh-start-repo/hidden_files"
TARGET="$HOME/workspace/mochiichao-work/pages-build/main-clone"
LOG="$HF/pages-rebuild-2026-10-27-build.log"
STATUS="$HF/pages-rebuild-2026-10-27-status.md"
exec > "$LOG" 2>&1
echo "=== Pages rebuild segment 1 started $(date -u +%FT%TZ) ==="
echo "TARGET=$TARGET"
case "$TARGET" in */pages-build/main-clone) ;; *) echo "REFUSAL: unexpected TARGET"; exit 1;; esac
rm -rf "$TARGET"
git clone https://github.com/mhvnsnt/Mochiichao-Diamond-Version-2d-fresh-start.git "$TARGET" || { echo "CLONE FAILED"; exit 1; }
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
  echo "- Expected main HEAD at segment start (retry 19:45): aaa0ffcebdc285903313eedab9374417373d6581"
  echo "- Build: PASS (vite build exit 0, dist present)"
  echo "- dist JS assets:"
  for f in dist/assets/*.js; do [ -f "$f" ] && echo "  - $f ($(stat -c%s "$f" 2>/dev/null || stat -f%z "$f") bytes)"; done
  echo "- Publish: NOT DONE (held for next run; verify main head still equals built-from HEAD first, preserve boot-sounds/)"
} > "$STATUS"
echo "=== Segment 1 DONE, status written to $STATUS ==="
