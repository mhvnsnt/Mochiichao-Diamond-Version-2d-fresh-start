# BATCH 1874 — upstream all-SAME vs 1873; no new unwired batch; local state re-verified

- Scheduled occurrence: 2026-11-11 04:07 CST, attempt 1. Next sequential batch after 1873 (2026-11-11 03:57 CST, upstream all-SAME vs 1872, no-op verification run).
- Question: is there a next unwired batch? Answer: NO — upstream unchanged, local state unchanged.

## 1. Upstream re-list (read-only, 6 dirs, via custom.github-api Contents API)

- Single attempt per dir, no transient errors this run. Fresh record saved: ~/workspace/goals/mochiichao-fresh-start-repo/hidden_files/wh_batch1874_fresh_upstream.json (script: wh_batch1874_check_run.py in western-heart-anims/, derived from the 1873 script by number bump; diffed vs the 1873 record).
- Compared on name/sha/size/type, all 6 dirs are an exact match vs 1873 — no file added, removed, or changed:
  - mhvnsnt/western-heart/anims/show/cape-jones/ — 13 entries, unchanged. All stay RESTRICTED (T7-Alisa-derived rig); not pulled.
  - mhvnsnt/western-heart/assets/free-pull-1/cmu-mocap/fighting/ — 16 BVHs, unchanged, all already staged.
  - mhvnsnt/western-heart/game/assets/anim/oss/community/ — 11 entries, unchanged, all already staged.
  - mhvnsnt/cape-jones/3d-assets/animation/mocap-cmu — 15 entries, unchanged (14 BVHs + MANIFEST.md; all 14 BVHs already staged).
  - mhvnsnt/cape-jones/3d-assets/animation/mocap-sit — 2 entries, unchanged.
  - mhvnsnt/AshLane-prototype/public/motion/ual/ — 5 entries, unchanged.

## 2. Local consolidation re-checks (all PASS, re-verified this run)

- Manifest clips: 127 wired, unchanged; manifest md5 e8424d87c99527303a85ea0b535d4211 (same as batches 1073–1873). Loader (wiring-loader.ts) md5 dfa1f3b724539a6aea4b732042fe1313, unchanged.
- Staging totals: 58 files, 115,629,453 bytes, exact match (staging 41 files / 69,784,272 bytes + staging-cape-jones 15 files / 37,930,757 bytes + staging-ual2 2 files / 7,914,424 bytes); manifest's own `counts` block agrees (files_pulled 58, total_bytes 115629453).
- Manifest counts re-read this run: clips 127, verified-direct-preview 111, verified-joint-render 10, partial-direct-preview 5, verified-fk-stick-render 1, not-visually-verified 0. All 127 clips still retarget_status pending, 0 non-pending.
- Pending actions: 4 in `pending_not_wired` (intro, attack-kick (from 143_24), Pistol_Shoot, A_TPose) + 2 entries in `batch4_not_wired` (Idle_No_Loop in there; UAL2 A_TPose is the same bind pose already counted) = the same 5 distinct pending actions as STAGE-2-SUMMARY; nothing newly unwired.
- Every clip's staged_path resolves: 0 missing (127 clips checked).
- Eye-check (existing verification frame viewed, rotated family): previews/attack-front-kick-14409.png intact (346,682 bytes, sha256 1b9d63fc38cdee0715f7637293828557669675f6b15d4b8ba997289a4e14b1dc) — FK stick render, front-kick family (CMU 144_09), one leg raised forward and bent, standing leg extended — matches the front-kick family. Rotated from batch 1873's walk frame. No new render placed in the game path.
- Work-clone state not modified by this run (read-only `git status` only, no git commands that change state). Pre-existing uncommitted modifications in the work clone (package-lock.json, package.json, src/App.tsx, and other src/ files) belong to other lanes and were left untouched.

## 3. Limits honoured

- Local staging only: no GitHub push, no work-clone git changes this run, no src/assets/ changes, no clobbering other lanes. No new file pulled this run (nothing new upstream).
- No payments, no Kaggle notebook/dataset creation, no paid tools. Tekken-derived / unclear-origin material stayed local-only and was never staged for a public-repo push.
