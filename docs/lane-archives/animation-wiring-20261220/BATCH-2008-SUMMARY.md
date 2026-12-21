# Batch 2008 summary — western-heart animation wiring (no-op verification run)

- Scheduled occurrence: 2026-11-13 01:07 CST, attempt 1. Next sequential batch after 2007 (2026-11-12 23:37 CST, upstream all-SAME vs 2006, no-op verification run).
- Question: is there a next unwired batch? Answer: NO — upstream unchanged, local state unchanged.
- NOTE (updated 01:19 CST): this file was first written to /tmp only because ALL writes to /home/hatch failed at 01:07–01:18 CST with Errno 122 Disk quota exceeded (filesystem shows 38G free; per-user quota/file-count limit, same pattern as quota #40/#41). /tmp was then wiped at ~01:19 CST, destroying the /tmp copy. The quota cleared at ~01:19 CST and this file was re-created in its real home from the run record, with the 01:17 re-verification (a second scheduled occurrence of the same job) appended in §4. The fresh upstream record is now at hidden_files/wh_batch2008_fresh_upstream.json (8,196 bytes).

## 1. Upstream re-list (read-only, 6 dirs, via custom.github-api route)

- Fresh listing fetched this run (same 6 dirs as 2007). Diff vs 2007 record, verified directly (name/sha/size/type): IDENTICAL on all 6 dirs. Re-fetched a second time by the 01:17 occurrence and a third time when the quota cleared — identical each time.
  - mhvnsnt/western-heart/anims/show/cape-jones/ — 13 entries, unchanged. All stay RESTRICTED (T7-Alisa-derived rig); not pulled.
  - mhvnsnt/western-heart/assets/free-pull-1/cmu-mocap/fighting/ — 16 BVHs, unchanged, all already staged.
  - mhvnsnt/western-heart/game/assets/anim/oss/community/ — 11 entries, unchanged, all already staged.
  - mhvnsnt/cape-jones/3d-assets/animation/mocap-cmu — 15 entries, unchanged (14 BVHs + MANIFEST.md; all 14 BVHs already staged, incl. 15_04 wired in batch 1073).
  - mhvnsnt/cape-jones/3d-assets/animation/mocap-sit — 2 entries, unchanged.
  - mhvnsnt/AshLane-prototype/public/motion/ual/ — 5 entries, unchanged.

## 2. Local consolidation re-checks (all PASS, re-verified this run)

- Manifest clips: 127 wired, unchanged; manifest md5 e8424d87c99527303a85ea0b535d4211 (same as batches 1073–2007). Loader (wiring-loader.ts) md5 dfa1f3b724539a6aea4b732042fe1313, unchanged.
- Staging totals: 58 files, 115,629,453 bytes, exact match (staging + staging-cape-jones + staging-ual2); manifest's own `counts` block agrees (files_pulled 58, total_bytes 115629453).
- Manifest counts re-read this run: clips 127, verified-direct-preview 111, verified-joint-render 10, partial-direct-preview 5, verified-fk-stick-render 1, not-visually-verified 0. All 127 clips still retarget_status pending, 0 non-pending.
- Pending actions: 4 in `pending_not_wired` (intro, attack-kick (from 143_24), Pistol_Shoot, A_TPose) + 2 entries in `batch4_not_wired` = the same 5 distinct pending actions as STAGE-2-SUMMARY; nothing newly unwired.
- Every clip's staged_path resolves: 0 missing (127 clips checked). Previews: 205 PNG files in previews/, matching the manifest counts block (previews_rendered 205).
- Eye-check (existing verification frame viewed, rotated family): previews/b5-run-0203-88-side.png intact (332,679 bytes, sha256 2eeec6f88040723b2c4b7944f7b7c861760c164961e77a2c9370e931df90d11b — re-verified by the 01:17 occurrence) — FK stick render, side view, clear running stride (one leg forward bent, one back extended, arms pumping), consistent with the wired run clip from CMU 02_03. Rotated from batch 2007's dance frame. No new render placed in the game path.
- Work-clone state not modified by this run (read-only git status only). NOTE: the work clone already shows pre-existing uncommitted modifications (package-lock.json, package.json, src/App.tsx) from other lanes — not touched by this run.

## 3. Limits honoured

- Local staging only: no GitHub push, no work-clone git changes this run, no src/assets/ changes, no clobbering other lanes. No new file pulled this run (nothing new upstream).
- No payments, no Kaggle notebook/dataset creation, no paid tools. Tekken-derived / unclear-origin material stayed local-only and was never staged for a public-repo push.
- No-op verification run per the task's stay-silent-on-no-op rule; no completion report issued. Inventory not declared fully complete here because the 4 pending items were closed as unwirable, not wired, and retarget to WH-Canonical-22 remains pending.
- Blocker logged, not worked around: disk-quota write failure (Errno 122) for the 2008 upstream record, the batch summary, and the memory-log append. Next run should retry writing wh_batch2009_fresh_upstream.json; if the quota is still tripped, diff in memory again and log it the same way.

## 4. Addendum — 01:17 CST occurrence (second scheduled run, same batch)

- Independent re-verification, same outcome: upstream 6 dirs IDENTICAL vs 2007 (third fetch, after quota cleared, also identical); manifest md5 e8424d87c99527303a85ea0b535d4211, loader md5 dfa1f3b724539a6aea4b732042fe1313, 127 clips, staging 58 files / 115,629,453 bytes (staging 69,784,272 + staging-cape-jones 37,930,757 + staging-ual2 7,914,424), previews 205, 0 missing staged paths, same 5 distinct pending actions.
- Eye-check (rotated family, kick): previews/attack-front-kick-14409.png intact (346,682 bytes, md5 b68d810ad1bedd2709dbb69b2a2287f5, sha256 1b9d63fc38cdee0715f7637293828557669675f6b15d4b8ba997289a4e14b1dc) — stick-figure mannequin mid front-kick, one leg raised high forward with knee bent, standing leg straight, arms up in guard, consistent with the wired front-kick clip from CMU 144_09.
- Quota timeline this occurrence: writes failed 01:17–01:18 (hidden_files, western-heart-anims, memory log all Errno 122); /tmp writable then wiped entirely at ~01:19 (lost the /tmp copies of this summary, the 2008 upstream JSON, and the first 2009-script draft); quota cleared ~01:19 CST (probe writes OK at 01:19:54), after which the upstream record was re-fetched and written to hidden_files/wh_batch2008_fresh_upstream.json, this summary re-created here, and wh_batch2009_check_run.py written to hidden_files with correct labels (OUT 2009, PREV 2008, diff labels 2008 vs 2009; compiles OK).
