# BATCH 1776 — cape-jones mocap dirs RESTORED upstream; all 15 staged takes byte-match; home disk quota flapped mid-run, cleared at end

- Scheduled occurrence: 2026-11-10 00:57 CST, attempt 1. Next sequential batch after 1775 (2026-11-09 23:37 CST, no-op verification run).
- Question: is there a next unwired batch? Answer: NO new unwired batch this run — but upstream CHANGED: the two cape-jones mocap dirs are back.

## 1. Upstream re-list (read-only, 6 dirs, via custom.github-api Contents API, wh_batch1776_check_run.py)

- 4 live dirs SAME vs batch 1775 (entry-by-entry name/type/size/sha diff):
  - mhvnsnt/western-heart/anims/show/cape-jones/ — 13 entries, unchanged. All stay RESTRICTED (T7-Alisa-derived rig); not pulled.
  - mhvnsnt/western-heart/assets/free-pull-1/cmu-mocap/fighting/ — 16 BVHs, unchanged, all already staged.
  - mhvnsnt/western-heart/game/assets/anim/oss/community/ — 11 entries, unchanged, all already staged.
  - mhvnsnt/AshLane-prototype/public/motion/ual/ — 5 entries, unchanged.
- 2 cape-jones dirs RESTORED (were 404/gone since batch 1768, PR #396 tree wipe):
  - mhvnsnt/cape-jones/3d-assets/animation/mocap-cmu — 15 entries: 02_01, 02_03, 07_01, 13_01, 13_05, 13_09, 13_14, 13_26, 13_29, 140_06, 140_07, 15_04, 18_08, 18_10 .bvh + MANIFEST.md (3,551 bytes).
  - mhvnsnt/cape-jones/3d-assets/animation/mocap-sit — 2 entries: 113_15.fbx (190,492 bytes) + README.md (2,208 bytes).
  - RESTORED-vs-STAGED check (git blob SHA-1 of every local file vs Contents API sha): 15/15 match, 0 missing, 0 mismatch. The local staged copies are byte-identical to the restored upstream files — no re-pull needed, no divergence. The two upstream docs (MANIFEST.md, README.md) were not staged locally (docs, not clips); pulling them is optional and was NOT done this run — not a clip batch, and Mars's call.
  - No new unwired batch arises from the restore: every restored clip was already staged and wired (or, for 15_04, staged as a take). The restore removes the "only copy locally" risk for these 15 takes.
- Fresh record: ~/workspace/goals/mochiichao-fresh-start-repo/hidden_files/wh_batch1776_fresh_upstream.json (saved OK on re-run after the quota flap cleared — see §4). Check script wh_batch1777_check_run.py prepared for the next run (updated: cape-jones dirs expected live again, 404 is fatal; diff source falls back to the 1776 record, then 1775).

## 2. Local consolidation re-checks (all PASS, re-verified this run)

- Manifest clips: 127 wired, unchanged; manifest md5 e8424d87c99527303a85ea0b535d4211 (same as batches 1073–1775). Loader (wiring-loader.ts) md5 dfa1f3b724539a6aea4b732042fe1313, unchanged.
- Staging totals: 58 files, 115,629,453 bytes, exact match to manifest counts: staging/ + staging-cape-jones/ (15 files) + staging-ual2/; recursive walk = 58 files.
- Every clip's staged_path resolves: 0 missing; previews/ holds 205 PNGs, 0 preview files missing for the 127 wired clips.
- Distinct clip actions: 87 wired, unchanged. Retarget status: all 127 clips still pending, 0 non-pending, target WH-Canonical-22.
- Verification split (from manifest counts, unchanged): 111 verified-direct-preview, 10 verified-joint-render, 5 partial-direct-preview, 1 verified-fk-stick-render, 0 not-visually-verified.
- Eye-check (existing verification frame viewed, rotated family): previews/b2-kick-13507-443-side.png intact (328,212 bytes, sha256 9972d975add1580f26ce09e6bbd52f3176cc66c4703c21a8dab7b5fc5f993556) — grey FK stick-figure mannequin, one leg planted, other leg raised in a kick, arms in guard pose, matches the wired karate kick (CMU 135_07 mawashi-geri). Rotated from batch 1775's walk frame, 1774's sit frame, 1773's kick frame, 1772's guard frame, 1771's attack-punch frame, 1770's run frame, 1769's idle frame. No new render placed in the game path.
- Work-clone state not modified by this run (no git commands run that write).

## 3. Limits honoured

- Local staging only: no GitHub push, no work-clone git changes this run, no src/assets/ changes, no clobbering other lanes. No new file pulled this run (restored files already staged byte-identical; docs not pulled).
- No payments, no Kaggle notebook/dataset creation, no paid tools. Tekken-derived / unclear-origin material stayed local-only and was never staged for a public-repo push.

## 4. Blockers / environment notes

- (a) HOME DISK QUOTA (Errno 122, Disk quota exceeded) blocked EVERY home write for most of this run (3 attempts on the upstream JSON + retry after 20s + write tests in both hidden_files and western-heart-anims). `df` shows 38G free on /dev/mapper/rv (75% used) — this is a quota, not full disk. The flap CLEARED near the end of the run: the memory-log append, the upstream-JSON re-run save, and this summary all wrote normally afterward. /tmp fallback copies made mid-run were wiped between exec calls (do not rely on /tmp across calls). The per-item cleanup-list yes remains the standing unblocker for lasting quota relief. Nothing was deleted.
- (b) Cape-jones dirs restored upstream (see §1). No action taken beyond verification; doc pull is Mars's call. No completion report issued — inventory is not fully wired (4 pending items closed as unwirable, retarget pending) and this run's headline is a restore + quota flap, not a completed batch.
- (c) Run logged to ~/memory/2026-11-10.md.
