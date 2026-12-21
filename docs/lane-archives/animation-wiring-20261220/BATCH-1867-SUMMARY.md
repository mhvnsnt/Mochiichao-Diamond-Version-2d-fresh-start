# BATCH 1867 — upstream all-SAME vs 1866; no new unwired batch; local state re-verified

- Scheduled occurrence: 2026-11-11 01:57 CST, attempt 1. Next sequential batch after 1866 (2026-11-11 01:07 CST, upstream all-SAME vs 1865, no-op verification run).
- Question: is there a next unwired batch? Answer: NO — upstream unchanged, local state unchanged.

## 1. Upstream re-list (read-only, 6 dirs, via custom.github-api Contents API)

- Single attempt per dir, no transient errors this run. Fresh record saved: ~/workspace/goals/mochiichao-fresh-start-repo/hidden_files/wh_batch1867_fresh_upstream.json (script: wh_batch1867_check_run.py in western-heart-anims/, derived from the 1866 script by number bump; diffed vs the 1866 record).
- Compared on name/sha/size/type, all 6 dirs are an exact match vs 1866 — no file added, removed, or changed:
  - mhvnsnt/western-heart/anims/show/cape-jones/ — 13 entries, unchanged. All stay RESTRICTED (T7-Alisa-derived rig); not pulled.
  - mhvnsnt/western-heart/assets/free-pull-1/cmu-mocap/fighting/ — 16 BVHs, unchanged, all already staged.
  - mhvnsnt/western-heart/game/assets/anim/oss/community/ — 11 entries, unchanged, all already staged.
  - mhvnsnt/cape-jones/3d-assets/animation/mocap-cmu — 15 entries, unchanged (14 BVHs + MANIFEST.md; all 14 BVHs already staged).
  - mhvnsnt/cape-jones/3d-assets/animation/mocap-sit — 2 entries, unchanged.
  - mhvnsnt/AshLane-prototype/public/motion/ual/ — 5 entries, unchanged.

## 2. Local consolidation re-checks (all PASS, re-verified this run)

- Manifest clips: 127 wired, unchanged; manifest md5 e8424d87c99527303a85ea0b535d4211 (same as batches 1073–1866). Loader (wiring-loader.ts) md5 dfa1f3b724539a6aea4b732042fe1313, unchanged.
- Staging totals: 58 files, 115,629,453 bytes, exact match (staging 41 files / 69,784,272 bytes + staging-cape-jones 15 files / 37,930,757 bytes + staging-ual2 2 files / 7,914,424 bytes); recursive walk = 58 files. Manifest's own `counts` block agrees (files_pulled 58, total_bytes 115629453).
- Manifest counts re-read this run: clips 127, verified-direct-preview 111, verified-joint-render 10, partial-direct-preview 5, verified-fk-stick-render 1, not-visually-verified 0. All 127 clips still retarget_status pending, 0 non-pending.
- Pending actions: 4 in `pending_not_wired` (intro, attack-kick (from 143_24), Pistol_Shoot, A_TPose) + Idle_No_Loop in `batch4_not_wired` (UAL2 A_TPose is the same bind pose already counted) = the same 5 distinct pending actions as STAGE-2-SUMMARY; nothing newly unwired.
- Every clip's staged_path resolves: 0 missing.
- Eye-check (existing verification frame viewed, rotated family): previews/b5-run-0203-88-side.png intact (332,679 bytes, sha256 2eeec6f88040723b2c4b7944f7b7c861760c164961e77a2c9370e931df90d11b) — FK stick render mid-stride, one leg forward bent, one leg extended back, arms in running opposition, upright torso — matches the run family (CMU 02_03 run). Rotated from batch 1866's walk frame. No new render placed in the game path.
- Work-clone state not modified by this run (no git write commands run; the `git status` read showed the same pre-existing modifications to package-lock.json, package.json, src/App.tsx, src/components/IntroSequence.tsx, src/components/MochiiMindUI.tsx and several view files from other lanes — untouched here).

## 3. Limits honoured

- Local staging only: no GitHub push, no work-clone git changes this run, no src/assets/ changes, no clobbering other lanes. No new file pulled this run (nothing new upstream).
- No payments, no Kaggle notebook/dataset creation, no paid tools. Tekken-derived / unclear-origin material stayed local-only and was never staged for a public-repo push.
