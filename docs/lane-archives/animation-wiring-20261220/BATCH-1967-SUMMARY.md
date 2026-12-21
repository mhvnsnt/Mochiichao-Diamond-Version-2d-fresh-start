# BATCH 1967 — upstream all-SAME vs 1966; no new unwired batch; local state re-verified

- Scheduled occurrence: 2026-11-12 11:57 CST, attempt 1. Next sequential batch after 1966 (2026-11-12 10:57 CST, upstream all-SAME vs 1965, no-op verification run).
- Question: is there a next unwired batch? Answer: NO — upstream unchanged, local state unchanged.

## 1. Upstream re-list (read-only, 6 dirs, via custom.github-api Contents API)

- Single attempt per dir, no transient errors this run. Fresh record saved to ~/workspace/goals/mochiichao-fresh-start-repo/hidden_files/wh_batch1967_fresh_upstream.json (script wh_batch1967_check_run.py, derived from the 1966 script via the wh_batch1822_check_run.py lineage).
- Compared on name/sha/size/type, all 6 dirs are an exact match vs 1966 — no file added, removed, or changed:
  - mhvnsnt/western-heart/anims/show/cape-jones/ — 13 entries, unchanged. All stay RESTRICTED (T7-Alisa-derived rig); not pulled.
  - mhvnsnt/western-heart/assets/free-pull-1/cmu-mocap/fighting/ — 16 BVHs, unchanged, all already staged.
  - mhvnsnt/western-heart/game/assets/anim/oss/community/ — 11 entries, unchanged, all already staged.
  - mhvnsnt/cape-jones/3d-assets/animation/mocap-cmu — 15 entries, unchanged (14 BVHs + MANIFEST.md; all 14 BVHs already staged).
  - mhvnsnt/cape-jones/3d-assets/animation/mocap-sit — 2 entries, unchanged.
  - mhvnsnt/AshLane-prototype/public/motion/ual/ — 5 entries, unchanged.
- Note: the first attempt to write wh_batch1967_check_run.py failed with "Disk quota exceeded", but an immediate retry succeeded and all subsequent writes (script, fresh upstream JSON, this summary) succeeded. Disk has 38G free (75% used); the error was transient, not a binding quota. No file was lost or partially written.

## 2. Local consolidation re-checks (all PASS, re-verified this run)

- Manifest clips: 127 wired, unchanged; manifest md5 e8424d87c99527303a85ea0b535d4211 (same as batches 1073–1966). Loader (wiring-loader.ts) md5 dfa1f3b724539a6aea4b732042fe1313, unchanged.
- Staging totals: 58 files, 115,629,453 bytes, exact match (staging 69,784,272 + staging-cape-jones 37,930,757 + staging-ual2 7,914,424); manifest's own `counts` block agrees (files_pulled 58, total_bytes 115629453).
- Manifest counts re-read this run: clips 127, verified-direct-preview 111, verified-joint-render 10, partial-direct-preview 5, verified-fk-stick-render 1, not-visually-verified 0. All 127 clips still retarget_status pending, 0 non-pending.
- Pending actions: 4 in `pending_not_wired` (intro, attack-kick (from 143_24), Pistol_Shoot, A_TPose) + 2 entries in `batch4_not_wired` = the same 5 distinct pending actions as STAGE-2-SUMMARY; nothing newly unwired.
- Every clip's staged_path resolves: 0 missing (127 clips checked). Every preview ref resolves: 0 missing.
- Previews: 205 PNG files in previews/, matching the manifest counts block (previews_rendered 205).
- Eye-check (existing verification frame viewed, rotated family): previews/b5-talk-1808-1251.png intact (337,716 bytes, sha256 6072490da888449d418c7b87735ede52cf189a63dc21377c3e0d8540f5c31f34) — FK stick render, front view: standing figure, both arms raised out in a talking gesture, consistent with the CMU 18_08 talk_gesture wired clip at frame 1251. Rotated from batch 1966's kick frame (b2-kick-13507-443-side.png, sha256 9972d975…). No new render placed in the game path.
- Work-clone state not modified by this run (read-only `git status` only; pre-existing uncommitted changes in package-lock.json / package.json / src/App.tsx / src/components/* left untouched, same modified set batch 1966 noted).

## 3. Limits honoured

- Local staging only: no GitHub push, no work-clone git changes this run, no src/assets/ changes, no clobbering other lanes. No new file pulled this run (nothing new upstream).
- No payments, no Kaggle notebook/dataset creation, no paid tools. Tekken-derived / unclear-origin material stayed local-only and was never staged for a public-repo push.
- No-op verification run per the task's stay-silent-on-no-op rule; no completion report issued. Inventory not declared fully complete here because the 4 pending items were closed as unwirable, not wired, and retarget to WH-Canonical-22 remains pending.
