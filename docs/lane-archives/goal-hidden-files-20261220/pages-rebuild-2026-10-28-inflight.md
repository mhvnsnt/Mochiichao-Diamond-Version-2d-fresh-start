# Pages rebuild — IN FLIGHT (segment 1: clean clone + build only, 2026-10-28)
Started: 2026-10-28 ~04:56 CDT by autonomous-continue run 04:55.
Main head at start (API-verified, unchanged from 04:50 check): df36fed93b5e78c740a04e9422ada6cb7ebf3c24 (Merge PR #326, 2026-10-28T09:49:45Z).
Merge burst 04:47-04:49 CDT settled: no new main commits between 04:50 and 04:55 checks.
gh-pages head at start: 1d4e5b78f9a82a5a8f2b18e43e6977e082a0cd2a (#285 build), live JS index-hSqu3Sll.js.
Scope segment 1 ONLY: clean clone to ~/workspace/mochiichao-work/pages-build/main-clone, npm install/ci, rm -rf dist, vite build --base /Mochiichao-Diamond-Version-2d-fresh-start/. NO publish, NO gh-pages commit, NO main push, NO Netlify touch.
Next run: read pages-rebuild-2026-10-28-status.md; if BUILD PASS and main head still equals built-from HEAD, proceed to segment 2 (publish dist-only orphan gh-pages commit, PRESERVE boot-sounds/ A/B/C + index, then phone/desktop playtest). If main moved, rebuild from new main instead of publishing a stale build.
Script: pages-rebuild-2026-10-28-build.sh. Log: pages-rebuild-2026-10-28-build.log.

## Restart 2026-10-28 06:56 CDT (autonomous-continue run 0656)
Prior segment-1 attempt (06:17 CDT, build.log) died on the same clone disconnect ("fetch-pack: unexpected disconnect while reading sideband packet"), no main-clone dir, no status file. Main has since moved 4b54e032 -> 4473ad0d (#476, 06:31 CDT) -> 8b6301f8 (#477/#478, 06:43 CDT), so a rebuild from the old head would be stale anyway. Segment 1 RESTARTED from new head 8b6301f8 (script pages-rebuild-2026-10-28-build-0656.sh, log pages-rebuild-2026-10-28-build.log, clone retry up to 3x). Segment 1 ONLY: no publish, no gh-pages commit, no main push, no Netlify touch. Publish held until build passes AND main head still equals built-from HEAD.
