# BATCH 1974 — upstream all-SAME vs 1973; no new unwired batch; local state re-verified

- Scheduled occurrence: 2026-11-12 13:57 CST, attempt 1. Next sequential batch after 1973 (2026-11-12 12:57 CST, upstream all-SAME vs 1972, no-op verification run).
- Question: is there a next unwired batch? Answer: NO — upstream unchanged, local state unchanged.

## 1. Upstream re-list (read-only, 6 dirs, via custom.github-api Contents API)

- Script creation first hit a transient disk-quota error (Errno 122) twice; probe writes to the anims dir and hidden_files then succeeded, and the retry wrote the script cleanly (same transient pattern batch 1973 hit on its fresh-record write). No data lost. Fresh record saved to ~/workspace/goals/mochiichao-fresh-start-repo/hidden_files/wh_batch1974_fresh_upstream.json (script wh_batch1974_check_run.py, derived from the 1973 script via sed).
- Compared on name/sha/size/type, all 6 dirs are an exact match vs 1973 — no file added, removed, or changed:
  - mhvnsnt/western-heart/anims/show/cape-jones/ — 13 entries, unchanged. All stay RESTRICTED (T7-Alisa-derived rig); not pulled.
  - mhvnsnt/western-heart/assets/free-pull-1/cmu-mocap/fighting/ — 16 BVHs, unchanged, all already staged.
  - mhvnsnt/western-heart/game/assets/anim/oss/community/ — 11 entries, unchanged, all already staged.
  - mhvnsnt/cape-jones/3d-assets/animation/mocap-cmu — 15 entries, unchanged (14 BVHs + MANIFEST.md; all 14 BVHs already staged).
  - mhvnsnt/cape-jones/3d-assets/animation/mocap-sit — 2 entries, unchanged.
  - mhvnsnt/AshLane-prototype/public/motion/ual/ — 5 entries, unchanged.

## 2. Local consolidation re-checks (all PASS, re-verified this run)

- Manifest clips: 127 wired, unchanged; manifest md5 e8424d87c99527303a85ea0b535d4211 (same as batches 1073–1973). Loader (wiring-loader.ts) md5 dfa1f3b724539a6aea4b732042fe1313, unchanged.
- Staging totals: 58 files, 115,629,453 bytes, exact match (staging + staging-cape-jones + staging-ual2); manifest's own `counts` block agrees (files_pulled 58, total_bytes 115629453).
- Manifest counts re-read this run: clips 127, verified-direct-preview 111, verified-joint-render 10, partial-direct-preview 5, verified-fk-stick-render 1, not-visually-verified 0. All 127 clips still retarget_status pending, 0 non-pending.
- Pending actions: 4 in `pending_not_wired` (intro, attack-kick (from 143_24), Pistol_Shoot, A_TPose) + 2 entries in `batch4_not_wired` = the same 5 distinct pending actions as STAGE-2-SUMMARY; nothing newly unwired.
- Every clip's staged_path resolves: 0 missing (127 clips checked). Every preview ref resolves: 0 missing.
- Previews: 205 PNG files in previews/, matching the manifest counts block (previews_rendered 205).
- Eye-check (existing verification frame viewed, rotated family): previews/b2-punch-14323-407.png intact (342,473 bytes, sha256 7111f5b62f29942d9bce6c089011f0c0e2a7773853b3bc2525ecac5a0f7f9825) — FK stick render, frame 407 of the CMU 143_23 punching take: torso upright, one arm extended forward in a punch, other arm guarding, legs in a fighting stance, consistent with a mid-punch frame for the wired punch clip. Rotated from batch 1973's walk frame (b5-walk-0201-173-side.png, sha256 ff90477d…). No new render placed in the game path.
- Work-clone state not modified by this run (read-only `git status` only; pre-existing uncommitted changes in package-lock.json / package.json / src/App.tsx / src/components/* left untouched, same modified set batch 1973 noted).

## 3. Limits honoured

- Local staging only: no GitHub push, no work-clone git changes this run, no src/assets/ changes, no clobbering other lanes. No new file pulled this run (nothing new upstream).
- No payments, no Kaggle notebook/dataset creation, no paid tools. Tekken-derived / unclear-origin material stayed local-only and was never staged for a public-repo push.
- No-op verification run per the task's stay-silent-on-no-op rule; no completion report issued. Inventory not declared fully complete here because the 4 pending items were closed as unwirable, not wired, and retarget to WH-Canonical-22 remains pending.
