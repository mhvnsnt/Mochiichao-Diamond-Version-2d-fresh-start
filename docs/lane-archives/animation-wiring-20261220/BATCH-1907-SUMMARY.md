# BATCH 1907 — upstream all-SAME vs 1906; no new unwired batch; local state re-verified

- Scheduled occurrence: 2026-11-11 16:17 CST, attempt 1. Next sequential batch after 1906 (2026-11-11 16:07 CST, upstream all-SAME vs 1905, no-op verification run, disk-quota displaced records).
- Question: is there a next unwired batch? Answer: NO — upstream unchanged, local state unchanged.

## 1. Upstream re-list (read-only, 6 dirs, via custom.github-api Contents API)

- Single attempt per dir, no transient errors this run. Fresh record saved to ~/workspace/goals/mochiichao-fresh-start-repo/hidden_files/wh_batch1907_fresh_upstream.json (writes to the usual path worked this run — quota cleared).
- Compared on name/sha/size/type, all 6 dirs are an exact match vs 1906 — no file added, removed, or changed:
  - mhvnsnt/western-heart/anims/show/cape-jones/ — 13 entries, unchanged. All stay RESTRICTED (T7-Alisa-derived rig); not pulled.
  - mhvnsnt/western-heart/assets/free-pull-1/cmu-mocap/fighting/ — 16 BVHs, unchanged, all already staged.
  - mhvnsnt/western-heart/game/assets/anim/oss/community/ — 11 entries, unchanged, all already staged.
  - mhvnsnt/cape-jones/3d-assets/animation/mocap-cmu — 15 entries, unchanged (14 BVHs + MANIFEST.md; all 14 BVHs already staged).
  - mhvnsnt/cape-jones/3d-assets/animation/mocap-sit — 2 entries, unchanged.
  - mhvnsnt/AshLane-prototype/public/motion/ual/ — 5 entries, unchanged.

## 2. Local consolidation re-checks (all PASS, re-verified this run)

- Manifest clips: 127 wired, unchanged; manifest md5 e8424d87c99527303a85ea0b535d4211 (same as batches 1073–1906). Loader (wiring-loader.ts) md5 dfa1f3b724539a6aea4b732042fe1313, unchanged.
- Staging totals: 58 files, 115,629,453 bytes, exact match (staging + staging-cape-jones + staging-ual2); manifest's own `counts` block agrees (files_pulled 58, total_bytes 115629453).
- Manifest counts re-read this run: clips 127, verified-direct-preview 111, verified-joint-render 10, partial-direct-preview 5, verified-fk-stick-render 1, not-visually-verified 0. All 127 clips still retarget_status pending, 0 non-pending.
- Pending actions: 4 in `pending_not_wired` (intro, attack-kick (from 143_24), Pistol_Shoot, A_TPose) + 2 entries in `batch4_not_wired` = the same 5 distinct pending actions as STAGE-2-SUMMARY; nothing newly unwired.
- Every clip's staged_path resolves: 0 missing (127 clips checked).
- Previews: 205 files in previews/, matching the manifest counts block (previews_rendered 205).
- Eye-check (existing verification frame viewed, rotated family): previews/b5-sit-1305-801-side.png intact (338,226 bytes, sha256 c2c499551132ab6a87dd943e249d8aa381146623735b0b517643e9835fafca4f) — seated stick figure, hips low, legs folded forward, torso upright, arms down — matches the sit_idle family (CMU 13_05). Rotated from batch 1906's drink-family frame (b5-drink-1309-851.png). No new render placed in the game path.
- Work-clone state not modified by this run (no git-modifying commands run; read-only `git status` showed pre-existing modifications to package-lock.json, package.json, src/App.tsx, src/components/IntroSequence.tsx, src/components/MochiiMindUI.tsx from other lanes — untouched by this run).

## 3. Batch 1906 displaced-record debt cleared

- The 1906 upstream record that quota had stranded in /dev/shm (wh_batch1906_fresh_upstream.json, md5 81dbbd3cfd32687a2368223b52f7932b — identical to the 1905 record, confirming the all-SAME finding) was copied to its usual path ~/workspace/goals/mochiichao-fresh-start-repo/hidden_files/wh_batch1906_fresh_upstream.json this run. Quota is clear: a test write in the anims dir succeeded and the 1907 record + this summary wrote to their usual paths normally. Nothing was deleted to work around the quota.

## 4. Limits honoured

- Local staging only: no GitHub push, no work-clone git changes this run, no src/assets/ changes, no clobbering other lanes. No new file pulled this run (nothing new upstream).
- No payments, no Kaggle notebook/dataset creation, no paid tools. Tekken-derived / unclear-origin material stayed local-only and was never staged for a public-repo push.
