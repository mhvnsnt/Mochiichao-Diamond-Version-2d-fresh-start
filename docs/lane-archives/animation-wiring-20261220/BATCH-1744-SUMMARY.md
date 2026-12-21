# BATCH 1744 — no-op verification run

- Scheduled occurrence: 2026-11-09 08:27 CST, attempt 1. Next sequential batch after 1743 (2026-11-09 07:57 CST, no-op verification run).
- Note on the 08:07 occurrence: it created wh_batch1744_check_run.py (08:07:56 CST) and wrote wh_batch1744_fresh_upstream.json (08:08:03 CST) but left no summary — that run was interrupted after the upstream check. This run re-ran the live re-list at 08:27 and completed the batch. No trace of an 08:17 occurrence exists (no 1745 files); nothing is assumed about it.
- Question: is there a next unwired batch? Answer: NO new unwired batch this run. Upstream state (§1) is identical to batch 1743; local state (§2) is byte-identical to batch 1743.

## 1. Upstream re-list (read-only, 6 dirs, via custom.github-api Contents API)

- All 6 dirs listed on first attempt, no transient errors this run.
- mhvnsnt/western-heart/anims/show/cape-jones/ — 13 entries, unchanged. All stay RESTRICTED (T7-Alisa-derived rig); not pulled.
- mhvnsnt/western-heart/assets/free-pull-1/cmu-mocap/fighting/ — 16 BVHs, unchanged, all already staged.
- mhvnsnt/western-heart/game/assets/anim/oss/community/ — 11 entries, unchanged, all already staged.
- mhvnsnt/cape-jones/3d-assets/animation/mocap-cmu/ — 15 entries, unchanged (includes 15_04.bvh wired in batch 1073; no new take since).
- mhvnsnt/cape-jones/3d-assets/animation/mocap-sit/ — 2 entries, unchanged.
- mhvnsnt/AshLane-prototype/public/motion/ual/ — 5 entries, unchanged.
- Fresh record: ~/workspace/goals/mochiichao-fresh-start-repo/hidden_files/wh_batch1744_fresh_upstream.json (re-written by this run's live re-list at 08:27; diffed entry-by-entry, name/type/size/sha, against wh_batch1743_fresh_upstream.json: all 6 dirs SAME). Check script: wh_batch1744_check_run.py in western-heart-anims/ (batch 1743 script with numbers advanced); wh_batch1745_check_run.py prepared for the next run.
- Home disk: 38G free (75% used), unchanged from batch 1743. No files were deleted.

## 2. Local consolidation re-checks (all PASS, re-verified this run)

- Manifest clips: 127 wired, unchanged; manifest md5 e8424d87c99527303a85ea0b535d4211 (same as batches 1073–1743). Loader (wiring-loader.ts) md5 dfa1f3b724539a6aea4b732042fe1313, unchanged.
- Staging totals: 58 files, 115,629,453 bytes, exact match to manifest counts: staging/ 69,784,272 + staging-cape-jones/ 37,930,757 + staging-ual2/ 7,914,424, recursive walk.
- Every clip's staged_path resolves: 0 missing; previews/ holds 205 PNGs, 0 preview files missing for the 127 wired clips.
- Distinct clip actions: 87 wired, unchanged. Retarget status: all 127 clips still pending, 0 non-pending, target WH-Canonical-22.
- Verification split (from manifest counts, unchanged): 111 verified-direct-preview, 10 verified-joint-render, 5 partial-direct-preview, 1 verified-fk-stick-render, 0 not-visually-verified.
- Eye-check (existing verification frame viewed, rotated family): previews/b5-walk-0201-173-side.png intact (319,455 bytes, 640x640) — FK stick figure in mid-walk stride, one leg forward, one back, arms swinging; matches the wired CMU 02_01 walk clip. Rotated from batch 1743's attack-block frame. No new render placed in the game path.
- Work-clone state not modified by this run (no git commands run). This run's only writes are the re-run fresh upstream JSON, the 1745 check script, this summary, and today's memory log.

Manifest pending_not_wired items (intro, attack-kick from 143_24, Pistol_Shoot, A_TPose) remain previously closed as documented in the manifest itself — not new batches. No completion report issued; this is a no-op verification run per the task's stay-silent-on-no-op rule. Inventory not declared fully complete here because the 4 pending items were closed as unwirable, not wired, and retarget to WH-Canonical-22 remains pending.

## 3. Limits honoured

- Local staging only: no GitHub push, no work-clone git changes this run, no src/assets/ changes, no clobbering other lanes. No new file pulled this run (upstream unchanged).
- No payments, no Kaggle notebook/dataset creation, no paid tools. Tekken-derived / unclear-origin material stayed local-only and was never staged for a public-repo push.
