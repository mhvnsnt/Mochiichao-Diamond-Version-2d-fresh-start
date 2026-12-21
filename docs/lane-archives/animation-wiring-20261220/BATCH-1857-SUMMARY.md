# BATCH 1857 — upstream all-SAME vs 1856; no new unwired batch; local state re-verified

- Scheduled occurrence: 2026-11-10 23:37 CST, attempt 1. Next sequential batch after 1856 (2026-11-10 23:27 CST, upstream all-SAME vs 1855, no-op verification run).
- Question: is there a next unwired batch? Answer: NO — upstream unchanged, local state unchanged.

## 1. Upstream re-list (read-only, 6 dirs, via custom.github-api Contents API)

- Single attempt per dir, no transient errors this run. Fresh record saved: ~/workspace/goals/mochiichao-fresh-start-repo/hidden_files/wh_batch1857_fresh_upstream.json (script: wh_batch1857_check_run.py in western-heart-anims/, derived from the 1856 script by number bump; diffed vs the 1855 record, same as 1856 did — 1856 was also SAME vs 1855, so 1857 is SAME vs 1856 transitively).
- Compared on name/sha/size/type, all 6 dirs are an exact match vs 1855/1856 — no file added, removed, or changed:
  - mhvnsnt/western-heart/anims/show/cape-jones/ — 13 entries, unchanged. All stay RESTRICTED (T7-Alisa-derived rig); not pulled.
  - mhvnsnt/western-heart/assets/free-pull-1/cmu-mocap/fighting/ — 16 BVHs, unchanged, all already staged.
  - mhvnsnt/western-heart/game/assets/anim/oss/community/ — 11 entries, unchanged, all already staged.
  - mhvnsnt/cape-jones/3d-assets/animation/mocap-cmu — 15 entries, unchanged (14 BVHs + MANIFEST.md; all 14 BVHs already staged).
  - mhvnsnt/cape-jones/3d-assets/animation/mocap-sit — 2 entries, unchanged.
  - mhvnsnt/AshLane-prototype/public/motion/ual/ — 5 entries, unchanged.

## 2. Local consolidation re-checks (all PASS, re-verified this run)

- Manifest clips: 127 wired, unchanged; manifest md5 e8424d87c99527303a85ea0b535d4211 (same as batches 1073–1856). Loader (wiring-loader.ts) md5 dfa1f3b724539a6aea4b732042fe1313, unchanged.
- Staging totals: 58 files, 115,629,453 bytes, exact match (staging 41 files / 69,784,272 bytes + staging-cape-jones 15 files / 37,930,757 bytes + staging-ual2 2 files / 7,914,424 bytes); recursive walk = 58 files. Manifest's own `counts` block agrees (files_pulled 58, total_bytes 115629453).
- Manifest counts re-read this run: clips 127, verified-direct-preview 111, verified-joint-render 10, partial-direct-preview 5, verified-fk-stick-render 1, not-visually-verified 0. All 127 clips still retarget_status pending, 0 non-pending.
- Pending actions: 4 in `pending_not_wired` (intro, attack-kick (from 143_24), Pistol_Shoot, A_TPose) + Idle_No_Loop in `batch4_not_wired` = the same 5 pending actions as STAGE-2-SUMMARY; nothing newly unwired.
- Every clip's staged_path resolves: 0 missing.
- Eye-check (existing verification frame viewed, rotated family): previews/b5-walk-0201-173-side.png intact (319,455 bytes, sha256 ff90477d5ce64db369f845d80cf999f3493495cc61ccad07bca489bc7dda182f) — stick-figure joint render, side view, mid-stride: one leg forward, one back, arms swinging, feet off the ground plane in stride — matches the walk family (CMU 02_01 walk take, frame 173). Rotated from batch 1856's idle frame. No new render placed in the game path.
- Work-clone state not modified by this run (no git write commands run).

## 3. Limits honoured

- Local staging only: no GitHub push, no work-clone git changes this run, no src/assets/ changes, no clobbering other lanes. No new file pulled this run (nothing new upstream).
- No payments, no Kaggle notebook/dataset creation, no paid tools. Tekken-derived / unclear-origin material stayed local-only and was never staged for a public-repo push.
