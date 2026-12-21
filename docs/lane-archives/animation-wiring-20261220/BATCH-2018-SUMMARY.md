# Batch 2018 summary — western-heart animation wiring (no-op verification run)

- Scheduled occurrence: 2026-11-13 05:27 CST, attempt 1. Next sequential batch after 2017 (2026-11-13 04:17 CST, no-op verification run).
- Question: is there a next unwired batch? Answer: NO — upstream unchanged, local state unchanged.
- Quota: no quota event this run. Home creates work (fresh upstream record written OK); /tmp 68% used (344M of 512M, up from 3% at batch 2017 — other lanes' staging, not cleaned by this run), home 75% used. No wipe at this run's boundary. A1 cleanup yes remains the durable unblocker against re-trip.

## 1. Upstream re-list (read-only, 6 dirs, via custom.github-api route)

- Fresh listing fetched live this run (wh_batch2018_check_run.py). Diff vs 2017 record, verified directly (name/sha/size/type): IDENTICAL on all 6 dirs.
  - mhvnsnt/western-heart/anims/show/cape-jones/ — 13 entries, unchanged. All stay RESTRICTED (T7-Alisa-derived rig); not pulled.
  - mhvnsnt/western-heart/assets/free-pull-1/cmu-mocap/fighting/ — 16 BVHs, unchanged, all already staged.
  - mhvnsnt/western-heart/game/assets/anim/oss/community/ — 11 entries, unchanged, all already staged.
  - mhvnsnt/cape-jones/3d-assets/animation/mocap-cmu — 15 entries, unchanged (14 BVHs + MANIFEST.md; all 14 BVHs already staged, incl. 15_04 wired in batch 1073).
  - mhvnsnt/cape-jones/3d-assets/animation/mocap-sit — 2 entries, unchanged.
  - mhvnsnt/AshLane-prototype/public/motion/ual/ — 5 entries, unchanged.
- Fresh upstream record: hidden_files/wh_batch2018_fresh_upstream.json.

## 2. Local consolidation re-checks (all PASS, re-verified this run)

- Manifest clips: 127 wired, unchanged; manifest md5 e8424d87c99527303a85ea0b535d4211 (same as batches 1073–2017). Loader (wiring-loader.ts) md5 dfa1f3b724539a6aea4b732042fe1313, unchanged.
- Staging totals: 58 files, 115,629,453 bytes, exact match (staging 69,784,272 + staging-cape-jones 37,930,757 + staging-ual2 7,914,424); manifest's own `counts` block agrees (files_pulled 58, total_bytes 115629453).
- Manifest counts re-read this run: clips 127, verified-direct-preview 111, verified-joint-render 10, partial-direct-preview 5, verified-fk-stick-render 1, not-visually-verified 0. All 127 clips still retarget_status pending, 0 non-pending.
- Pending actions: 4 in `pending_not_wired` (intro, attack-kick (from 143_24), Pistol_Shoot, A_TPose) + 2 entries in `batch4_not_wired` = the same 5 distinct pending actions as STAGE-2-SUMMARY; nothing newly unwired.
- Every clip's staged_path resolves: 0 missing (127 clips checked). Previews: 205 PNG files in previews/, matching the manifest counts block (previews_rendered 205).
- Eye-check (existing verification frame viewed, rotated family — run): previews/run.png intact (375,270 bytes, sha256 0a45247c325e9adea99487f93b14c3c006b221ae6f758022453905649c5cd8ac) — orange joint mannequin leaning forward mid-stride, one leg extended forward and one back, arms pumping — consistent with the wired run clip (quat-run, verified-direct-preview). No new render placed in the game path.
- Work-clone state not modified by this run (no work-clone writes; read-only checks only).

## 3. Limits honoured

- Local staging only: no GitHub push, no work-clone git changes this run, no src/assets/ changes, no clobbering other lanes. No new file pulled this run (nothing new upstream).
- No payments, no Kaggle notebook/dataset creation, no paid tools. Tekken-derived / unclear-origin material stayed local-only and was never staged for a public-repo push.
- No-op verification run per the task's stay-silent-on-no-op rule; no completion report issued. Inventory not declared fully complete here because the 4 pending items were closed as unwirable, not wired, and retarget to WH-Canonical-22 remains pending.
- Next run: hidden_files/wh_batch2019_check_run.py is ready (OUT 2019, PREV 2018, diff labels 2018 vs 2019; compiles OK).
