# BATCH 1773 — no-op verification run; upstream unchanged, cape-jones dirs still gone

- Scheduled occurrence: 2026-11-09 23:17 CST, attempt 1. Next sequential batch after 1772 (2026-11-09 23:07 CST, no-op verification run).
- Question: is there a next unwired batch? Answer: NO new unwired batch this run. Local state byte-identical to batch 1772.

## 1. Upstream re-list (read-only, 6 dirs, via custom.github-api Contents API, wh_batch1773_check_run.py)

- 4 live dirs SAME vs batch 1772 (entry-by-entry name/type/size/sha diff):
  - mhvnsnt/western-heart/anims/show/cape-jones/ — 13 entries, unchanged. All stay RESTRICTED (T7-Alisa-derived rig); not pulled.
  - mhvnsnt/western-heart/assets/free-pull-1/cmu-mocap/fighting/ — 16 BVHs, unchanged, all already staged.
  - mhvnsnt/western-heart/game/assets/anim/oss/community/ — 11 entries, unchanged, all already staged.
  - mhvnsnt/AshLane-prototype/public/motion/ual/ — 5 entries, unchanged.
- 2 cape-jones dirs still GONE (Contents API 404, as since batch 1768, PR #396 tree wipe): 3d-assets/animation/mocap-cmu and mocap-sit. The script's "DIFF" lines for these two are wording-only (verified field now reads "batch 1773 run"); both are still status=gone, http=404. No restore detected. Restore decision remains Mars's; the 15 already-staged takes remain the only copies locally and are verified intact in §2.
- Fresh record: ~/workspace/goals/mochiichao-fresh-start-repo/hidden_files/wh_batch1773_fresh_upstream.json (saved OK — no quota flap this run). Check script wh_batch1774_check_run.py prepared for the next run.

## 2. Local consolidation re-checks (all PASS, re-verified this run)

- Manifest clips: 127 wired, unchanged; manifest md5 e8424d87c99527303a85ea0b535d4211 (same as batches 1073–1772). Loader (wiring-loader.ts) md5 dfa1f3b724539a6aea4b732042fe1313, unchanged.
- Staging totals: 58 files, 115,629,453 bytes, exact match to manifest counts: staging/ (41 files) + staging-cape-jones/ (14 files) + staging-ual2/ (2 files) + 1 index/library file counted in manifest total; recursive walk = 58 files.
- Every clip's staged_path resolves: 0 missing; previews/ holds 205 PNGs, 0 preview files missing for the 127 wired clips.
- Distinct clip actions: 87 wired, unchanged. Retarget status: all 127 clips still pending, 0 non-pending, target WH-Canonical-22.
- Verification split (from manifest counts, unchanged): 111 verified-direct-preview, 10 verified-joint-render, 5 partial-direct-preview, 1 verified-fk-stick-render, 0 not-visually-verified.
- Cape-jones staged copies intact (now the only copies of those takes): all 15 files present under staging-cape-jones/ — 02_01, 02_03, 07_01, 13_01, 13_05, 13_09, 13_14, 13_26, 13_29, 140_06, 140_07, 15_04, 18_08, 18_10 BVHs + mocap-sit/113_15.fbx.
- Eye-check (existing verification frame viewed, rotated family): previews/b2-kick-13507-443-side.png intact (328,212 bytes, sha256 9972d975add1580f26ce09e6bbd52f3176cc66c4703c21a8dab7b5fc5f993556) — grey FK stick-figure mannequin mid-kick, one leg extended high forward, standing on the other leg, arms out for balance, matches the wired 135_07 karate kick (mawashi-geri). Rotated from batch 1772's guard frame, 1771's attack-punch frame, 1770's run frame, 1769's idle frame, 1768's walk frame. No new render placed in the game path.
- Work-clone state not modified by this run (no git commands run that write).

## 3. Limits honoured

- Local staging only: no GitHub push, no work-clone git changes this run, no src/assets/ changes, no clobbering other lanes. No new file pulled this run (4 dirs unchanged, 2 dirs gone upstream).
- No payments, no Kaggle notebook/dataset creation, no paid tools. Tekken-derived / unclear-origin material stayed local-only and was never staged for a public-repo push.

## 4. Blockers / environment notes

- (a) Cape-jones main tree still docs-only (PR #396, 2026-11-10T04:07:20Z). Restore decision is Mars's; local staged copies are intact meanwhile. No completion report issued — inventory is not fully wired (4 pending items closed as unwirable, retarget pending) and this is a no-op verification run per the task's stay-silent-on-no-op rule.
- (b) Disk quota: no flap this run — the hidden_files upstream JSON and this summary wrote normally. The per-item cleanup-list yes remains the standing unblocker for lasting quota relief. Nothing was deleted.
