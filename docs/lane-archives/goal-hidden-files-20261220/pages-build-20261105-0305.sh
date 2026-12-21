#!/usr/bin/env bash
# Pages rebuild attempt — build ONLY (no publish in this script).
# Trigger: 2026-11-05 03:05 autonomous-continue run found the disk-quota fault
# cleared (dd 100M/300M/450M all OK, was 100M FAIL at 02:55/03:00) and diagnosed
# the live Pages 404 cause: no gh-pages branch and no Pages site configured
# on mhvnsnt/Mochiichao-Diamond-Version-2d-fresh-start (API: has_pages=false,
# GET /pages 404, GET /git/ref/heads/gh-pages 404).
# This script: clean clone of main (no submodules), npm ci, vite build --base.
# Publish (orphan gh-pages commit + Pages site creation) is a separate step
# after the build output is verified. Main NEVER force-pushed; nothing deleted.
set -u
LOG="$HOME/workspace/goals/mochiichao-fresh-start-repo/hidden_files/pages-build-20261105-0305.log"
PB="$HOME/workspace/mochiichao-work/pages-build"
exec > >(tee -a "$LOG") 2>&1
echo "=== pages build start $(date -u +%FT%TZ) ==="
echo "expected main: 064498c69a8172e2553d9bc3d6e7a215fa5a0a87 (PR #311 merge)"
rm -rf "$PB/main-clone"
git clone --depth 1 --single-branch --branch main https://github.com/mhvnsnt/Mochiichao-Diamond-Version-2d-fresh-start.git "$PB/main-clone" || { echo "CLONE FAILED"; exit 1; }
cd "$PB/main-clone" || exit 1
echo "cloned head: $(git rev-parse HEAD)"
git rev-parse HEAD | grep -q 064498c69a8172e2553d9bc3d6e7a215fa5a0a87 && echo "HEAD MATCHES expected main" || echo "HEAD DIFFERS from expected main — check before publish"
rm -rf dist
if npm ci --no-audit --no-fund; then echo "NPM CI OK"; else echo "npm ci failed, trying npm install"; npm install --no-audit --no-fund || { echo "NPM INSTALL FAILED"; exit 1; }; fi
du -sh node_modules
npx vite build --base /Mochiichao-Diamond-Version-2d-fresh-start/ || { echo "VITE BUILD FAILED"; exit 1; }
echo "VITE BUILD OK"
ls -la dist/ | head -20
echo "dist JS files:"
find dist -name "*.js" -exec ls -la {} \;
echo "dist total: $(du -sh dist | cut -f1)"
echo "=== pages build end $(date -u +%FT%TZ) ==="
