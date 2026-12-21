# BATCH 1836 — upstream all-SAME vs 1835; no new unwired batch; local state re-verified

- Scheduled occurrence: 2026-11-10 20:07 CST, attempt 1. Next sequential batch after 1835 (2026-11-10 19:57 CST, upstream all-SAME vs 1834, no-op verification run).
- Question: is there a next unwired batch? Answer: NO — upstream unchanged, local state unchanged.

## 1. Upstream re-list (read-only, 6 dirs, via custom.github-api Contents API)

- Single attempt per dir, no transient errors this run. Fresh record saved: ~/workspace/goals/mochiichao-fresh-start-repo/hidden_files/wh_batch1836_fresh_upstream.json (script: /tmp/wh_batch1836_check.py, calling the github_api.py `read` subcommand directly).
- Compared on name/sha/size/type, all 6 dirs are an exact match vs 1835 — no file added, removed, or changed:
  - mhvnsnt/western-heart/anims/show/cape-jones/ — 13 entries, unchanged. All stay RESTRICTED (T7-Alisa-derived rig); not pulled.
  - mhvnsnt/western-heart/assets/free-pull-1/cmu-mocap/fighting/ — 16 BVHs, unchanged, all already staged.
  - mhvnsnt/western-heart/game/assets/anim/oss/community/ — 11 entries, unchanged, all already staged.
  - mhvnsnt/cape-jones/3d-assets/animation/mocap-cmu — 15 entries, unchanged (14 BVHs + MANIFEST.md; all 14 BVHs already staged).
  - mhvnsnt/cape-jones/3d-assets/animation/mocap-sit — 2 entries, unchanged.
  - mhvnsnt/AshLane-prototype/public/motion/ual/ — 5 entries, unchanged.

## 2. Local consolidation re-checks (all PASS, re-verified this run)

- Manifest clips: 127 wired, unchanged; manifest md5 e8424d87c99527303a85ea0b535d4211 (same as batches 1073–1835). Loader (wiring-loader.ts) md5 dfa1f3b724539a6aea4b732042fe1313, unchanged.
- Staging totals: 58 files, 115,629,453 bytes, exact match (staging 69,784,272 + staging-cape-jones 37,930,757 + staging-ual2 7,914,424); recursive walk = 58 files.
- Manifest counts re-read this run: clips_wired 127, verified-direct-preview 111, verified-joint-render 10, partial-direct-preview 5, verified-fk-stick-render 1, not-visually-verified 0, pending_actions 4, previews_rendered 205.
- Every clip's staged_path resolves: 0 missing; every preview ref resolves: 0 missing. All 127 clips still retarget_status pending, 0 non-pending.
- Eye-check (existing verification frame viewed, rotated family): previews/b5-walk-0201-173-side.png intact (319,455 bytes, sha256 ff90477d5ce64db369f845d80cf999f3493495cc61ccad07bca489bc7dda182f) — side-view stick figure mid-walk stride, one leg forward, one trailing, arm swinging; matches the walk family (CMU 02_01, frame 173). Rotated from batch 1835's guard frame. No new render placed in the game path.
- Work-clone state not modified by this run (no git write commands run). Note: a read-only `git status` showed pre-existing uncommitted modifications in the work clone (package.json, src/App.tsx, etc.) from other lanes; untouched by this run.

## 3. Limits honoured

- Local staging only: no GitHub push, no work-clone git changes this run, no src/assets/ changes, no clobbering other lanes. No new file pulled this run (nothing new upstream).
- No payments, no Kaggle notebook/dataset creation, no paid tools. Tekken-derived / unclear-origin material stayed local-only and was never staged for a public-repo push.
