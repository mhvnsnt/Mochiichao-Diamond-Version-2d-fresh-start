# Batch 2027 summary — western-heart animation wiring (no-op verification run)

- Scheduled occurrence: 2026-11-13 09:57 CST, attempt 1. Next sequential batch after 2026 (2026-11-13 09:47 CST, no-op verification run).
- Question: is there a next unwired batch? Answer: NO — upstream unchanged, local state unchanged.
- Quota state at run start: home 75% used (111G of 150G, 38G free); /tmp 1% used (1.2M) after the 09:25 clearance wipe. Home creates verified working this run (wh_batch2027_fresh_upstream.json written directly to hidden_files/, no /tmp holding copies needed). QUOTA #47 closed ~09:25–09:30 (per MEMORY.md parent-verified arc); no quota probe failures this run.

## 1. Upstream re-list (read-only, 6 dirs, via custom.github-api route)

- Fresh listing fetched live this run (hidden_files/wh_batch2027_check_run.py, OUT 2027, PREV 2026). Diff vs 2026 record, verified directly (name/sha/size/type): IDENTICAL on all 6 dirs (2027 == 2026 == 2025 == 2024 == 2023 == 2022 == 2021 == 2020).
  - mhvnsnt/western-heart/anims/show/cape-jones/ — 13 entries, unchanged. All stay RESTRICTED (T7-Alisa-derived rig); not pulled.
  - mhvnsnt/western-heart/assets/free-pull-1/cmu-mocap/fighting/ — 16 BVHs, unchanged, all already staged.
  - mhvnsnt/western-heart/game/assets/anim/oss/community/ — 11 entries, unchanged, all already staged.
  - mhvnsnt/cape-jones/3d-assets/animation/mocap-cmu — 15 entries, unchanged (14 BVHs + MANIFEST.md; all 14 BVHs already staged, incl. 15_04 wired in batch 1073).
  - mhvnsnt/cape-jones/3d-assets/animation/mocap-sit — 2 entries, unchanged.
  - mhvnsnt/AshLane-prototype/public/motion/ual/ — 5 entries, unchanged.
- Fresh upstream record: hidden_files/wh_batch2027_fresh_upstream.json (written on home directly).

## 2. Local consolidation re-checks (all PASS, re-verified this run)

- Manifest clips: 127 wired, unchanged; manifest md5 e8424d87c99527303a85ea0b535d4211 (same as batches 1073–2026). Loader (wiring-loader.ts) md5 dfa1f3b724539a6aea4b732042fe1313, unchanged.
- Staging totals: 58 files, 115,629,453 bytes, exact match (staging 41 files / 69,784,272 + staging-cape-jones 15 / 37,930,757 + staging-ual2 2 / 7,914,424); manifest's own `counts` block agrees (files_pulled 58, total_bytes 115629453).
- Manifest counts re-read this run: clips 127, verified-direct-preview 111, verified-joint-render 10, partial-direct-preview 5, verified-fk-stick-render 1, not-visually-verified 0. All 127 clips still retarget_status pending, 0 non-pending.
- Pending actions: 4 in `pending_not_wired` (intro, attack-kick (from 143_24), Pistol_Shoot, A_TPose) + 2 entries in `batch4_not_wired` = the same 5 distinct pending actions as STAGE-2-SUMMARY; nothing newly unwired.
- Every clip's staged_path resolves: 0 missing (127 clips checked). Previews: 205 PNG files in previews/, matching the manifest counts block (previews_rendered 205).
- Eye-check (existing verification frame viewed, rotated family — sit): previews/sit.png intact (391,031 bytes, sha256 28d6c79e90746d937960cec942cb1a54f62981a23065bffefdef7ef2cb3e8cfe) — orange joint mannequin seated, knees bent ~90° with thighs horizontal, feet flat on the ground, hands resting on knees, torso upright, head slightly bowed — consistent with the wired sit clip (CMU 13_05 sit_idle, verified-direct-preview) and distinct from guard (2026), run (2025), walk (2024), and idle (2023). No new render placed in the game path.
- Work-clone state not modified by this run (no work-clone writes; read-only checks only).

## 3. Limits honoured

- Local staging only: no GitHub push, no work-clone git changes this run, no src/assets/ changes, no clobbering other lanes. No new file pulled this run (nothing new upstream).
- No payments, no Kaggle notebook/dataset creation, no paid tools. Tekken-derived / unclear-origin material stayed local-only and was never staged for a public-repo push.
- No-op verification run per the task's stay-silent-on-no-op rule; no completion report issued. Inventory not declared fully complete here because the 4 pending items were closed as unwirable, not wired, and retarget to WH-Canonical-22 remains pending.
- Next run: hidden_files/wh_batch2028_check_run.py is ready (OUT 2028, PREV 2027; diff print labels corrected to 2027/2028; compiles OK).
