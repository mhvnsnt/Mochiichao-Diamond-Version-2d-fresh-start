# Batch 1987 summary — western-heart animation wiring (no-op verification run)

- Scheduled occurrence: 2026-11-12 16:17 CST, attempt 1. Next sequential batch after 1986 (2026-11-12 15:57 + 16:07 CST, upstream all-SAME vs 1985, no-op verification runs; BATCH-1986-SUMMARY.md could not be written at run time due to the disk file-count quota and was reconstructed from the daily log and written into place this run, once file creation worked again).
- Question: is there a next unwired batch? Answer: NO — upstream unchanged, local state unchanged.

## 1. Upstream re-list (read-only, 6 dirs, via custom.github-api Contents API)

- Fresh record saved to ~/workspace/goals/mochiichao-fresh-start-repo/hidden_files/wh_batch1987_fresh_upstream.json (prepared script hidden_files/wh_batch1987_check_run.py, sha-inclusive; run wrote to /tmp first under the quota fault, then copied into hidden_files this run and verified identical). Diff vs 1986 record: IDENTICAL on name/sha/size/type for all 6 dirs.
  - mhvnsnt/western-heart/anims/show/cape-jones/ — 13 entries, unchanged. All stay RESTRICTED (T7-Alisa-derived rig); not pulled.
  - mhvnsnt/western-heart/assets/free-pull-1/cmu-mocap/fighting/ — 16 BVHs, unchanged, all already staged.
  - mhvnsnt/western-heart/game/assets/anim/oss/community/ — 11 entries, unchanged, all already staged.
  - mhvnsnt/cape-jones/3d-assets/animation/mocap-cmu — 15 entries, unchanged (14 BVHs + MANIFEST.md; all 14 BVHs already staged, incl. 15_04 wired in batch 1073).
  - mhvnsnt/cape-jones/3d-assets/animation/mocap-sit — 2 entries, unchanged.
  - mhvnsnt/AshLane-prototype/public/motion/ual/ — 5 entries, unchanged.
- No disk-quota error on the API re-list this run. File creation on /home/hatch worked again this run (BATCH-1986-SUMMARY.md reconstruction written, 1987 upstream JSON copied into hidden_files) — the creates-only quota fault that blocked batch 1986 appears cleared; next run should confirm with a fresh create.
- Next run's script prepared: hidden_files/wh_batch1988_check_run.py (diffs vs 1987).

## 2. Local consolidation re-checks (all PASS, re-verified this run)

- Manifest clips: 127 wired, unchanged; manifest md5 e8424d87c99527303a85ea0b535d4211 (same as batches 1073–1986). Loader (wiring-loader.ts) md5 dfa1f3b724539a6aea4b732042fe1313, unchanged.
- Staging totals: 58 files, 115,629,453 bytes, exact match (staging + staging-cape-jones + staging-ual2); manifest's own `counts` block agrees (files_pulled 58, total_bytes 115629453).
- Manifest counts re-read this run: clips 127, verified-direct-preview 111, verified-joint-render 10, partial-direct-preview 5, verified-fk-stick-render 1, not-visually-verified 0. All 127 clips still retarget_status pending, 0 non-pending.
- Pending actions: 4 in `pending_not_wired` (intro, attack-kick (from 143_24), Pistol_Shoot, A_TPose) + 2 entries in `batch4_not_wired` = the same 5 distinct pending actions as STAGE-2-SUMMARY; nothing newly unwired.
- Every clip's staged_path resolves: 0 missing (127 clips checked). Every preview ref resolves: 0 missing (127 refs checked).
- Previews: 205 PNG files in previews/, matching the manifest counts block (previews_rendered 205).
- Eye-check (existing verification frame viewed, rotated family): previews/walk.png intact (378,836 bytes, sha256 cd7e36f20420298f200f2aa77c217778917f50dbe532340787ae31d1ae75b986) — orange joint mannequin mid-stride, one leg forward with foot off the ground, arms swinging at sides, consistent with the wired walk clip from CMU 02_01. Rotated from batch 1986's idle.png / b5-run-0203-88-side.png frames. No new render placed in the game path.
- Work-clone state not modified by this run (no git commands run; nothing written outside the western-heart-anims staging dir, the batch summary, and hidden_files bookkeeping).

## 3. Limits honoured

- Local staging only: no GitHub push, no work-clone git changes this run, no src/assets/ changes, no clobbering other lanes. No new file pulled this run (nothing new upstream).
- No payments, no Kaggle notebook/dataset creation, no paid tools. Tekken-derived / unclear-origin material stayed local-only and was never staged for a public-repo push.
- No-op verification run per the task's stay-silent-on-no-op rule; no completion report issued. Inventory not declared fully complete here because the 4 pending items were closed as unwirable, not wired, and retarget to WH-Canonical-22 remains pending.
