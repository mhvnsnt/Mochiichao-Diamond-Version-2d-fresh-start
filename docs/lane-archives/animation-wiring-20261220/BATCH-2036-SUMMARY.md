# Batch 2036 summary — western-heart animation wiring (no-op verification run)

- Scheduled occurrence: 2026-11-13 19:37 CST, attempt 1. Next sequential batch after 2035 (2026-11-13 19:27 CST, no-op verification run).
- Question: is there a next unwired batch? Answer: NO — upstream unchanged, local state unchanged.
- Quota: home-disk writes OK this run (create + append probes both landed before the check; the live fetch wrote wh_batch2036_fresh_upstream.json to hidden_files cleanly). No QUOTA #48 full-block phase observed this run. Durability still unproven — closures collapsed within ~3–5 min earlier today at 11:00 and 17:31 — so the next run should re-probe before trusting writes.

## 1. Upstream re-list (read-only, 6 dirs, via custom.github-api route)

- Fresh listing fetched live this run via hidden_files/wh_batch2036_check_run.py (OUT 2036, PREV 2035). Diff vs 2035 record, verified directly (name/sha/size/type): IDENTICAL on all 6 dirs (2036 == 2035 == 2034 == 2033 == 2032 == 2031 == 2030 == 2029 == 2028). Fresh upstream record md5 81dbbd3cfd32687a2368223b52f7932b — identical to the 2035, 2034, 2033, 2032, 2031, 2030, 2029, and 2028 records (9th consecutive identical record).
  - mhvnsnt/western-heart/anims/show/cape-jones/ — 13 entries, unchanged. All stay RESTRICTED (T7-Alisa-derived rig); not pulled.
  - mhvnsnt/western-heart/assets/free-pull-1/cmu-mocap/fighting/ — 16 BVHs, unchanged, all already staged.
  - mhvnsnt/western-heart/game/assets/anim/oss/community/ — 11 entries, unchanged, all already staged.
  - mhvnsnt/cape-jones/3d-assets/animation/mocap-cmu — 15 entries, unchanged (14 BVHs + MANIFEST.md; all 14 BVHs already staged).
  - mhvnsnt/cape-jones/3d-assets/animation/mocap-sit — 2 entries, unchanged.
  - mhvnsnt/AshLane-prototype/public/motion/ual/ — 5 entries, unchanged.
- Fresh upstream record: hidden_files/wh_batch2036_fresh_upstream.json (goal workspace hidden_files/). 62 total entries across the 6 dirs.

## 2. Local consolidation re-checks (all PASS, re-verified this run)

- Manifest clips: 127 wired, unchanged; manifest md5 e8424d87c99527303a85ea0b535d4211 (same as batches 1073–2035). Loader (wiring-loader.ts) md5 dfa1f3b724539a6aea4b732042fe1313, unchanged.
- Staging totals: 58 files, 115,629,453 bytes, exact match (staging 41 files / 69,784,272 + staging-cape-jones 15 / 37,930,757 + staging-ual2 2 / 7,914,424); manifest's own `counts` block agrees (files_pulled 58, total_bytes 115629453).
- Manifest counts re-read this run: clips 127, verified-direct-preview 111, verified-joint-render 10, partial-direct-preview 5, verified-fk-stick-render 1, not-visually-verified 0. All 127 clips still retarget_status pending, 0 non-pending.
- Pending actions: 4 in `pending_not_wired` (intro, attack-kick (from 143_24), Pistol_Shoot, A_TPose) + 2 entries in `batch4_not_wired` = the same 5 distinct pending actions as STAGE-2-SUMMARY; nothing newly unwired.
- Every clip's staged_path resolves: 0 missing (127 clips checked). Previews: 205 PNG files in previews/, matching the manifest counts block (previews_rendered 205).
- Eye-check (existing verification frame viewed, rotated family — punch): previews/attack-punch.png intact (640x640 RGBA PNG, 350,582 bytes, sha256 0e4b1678127d56440e2278f8359964c2817c9c02e9d091fa3459477e98b79655) — FK stick render, one arm extended forward in a punch with the other arm bent at the side in guard, legs in a fighting stance — consistent with the wired punch clip and distinct from front-kick (2035), dance (2034), prefight_intro (2033), anger (2032), laugh (2031), drink (2030), wave (2029), talk (2028), sit (2027), guard (2026), run (2025), walk (2024), and idle (2023). No new render placed in the game path.
- Work-clone state not modified by this run (no work-clone writes; read-only checks only).

## 3. Bookkeeping anomaly (non-blocking, carried from 2030)

- `wh_batch2029_fresh_upstream.json` remains absent from the goal hidden_files/ directory even though the 2029 summary states it was written there; only the 2028, 2030, 2031, 2032, 2033, 2034, 2035, and now 2036 records are present. No conclusion depends on that file: the 2029 summary records its md5 as 81dbbd3c… (identical to 2028's), and this run's fresh live fetch reproduces the same md5, so the 2029 content is fully recoverable from the 2028/2030/2031/2032/2033/2034/2035/2036 records. The prepared wh_batch2037_check_run.py points PREV at the verified 2036 record and compiles OK (execution is the next run's job).

## 4. Limits honoured

- Local staging only: no GitHub push, no work-clone git changes this run, no src/assets/ changes, no clobbering other lanes. No new file pulled this run (nothing new upstream).
- No payments, no Kaggle notebook/dataset creation, no paid tools. Tekken-derived / unclear-origin material stayed local-only and was never staged for a public-repo push.
- No-op verification run per the task's stay-silent-on-no-op rule; no completion report issued. Inventory not declared fully complete here because the 4 pending items were closed as unwirable, not wired, and retarget to WH-Canonical-22 remains pending.
- Next run: hidden_files/wh_batch2037_check_run.py is ready (OUT 2037, PREV 2036; compiles OK).
