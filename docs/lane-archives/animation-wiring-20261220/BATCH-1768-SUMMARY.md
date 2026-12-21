# BATCH 1768 — upstream change found: cape-jones main wiped to docs-only; no new unwired batch

- Scheduled occurrence: 2026-11-09 22:27 CST, attempt 1. Next sequential batch after 1767 (2026-11-09 21:37 CST, no-op verification run).
- Question: is there a next unwired batch? Answer: NO new unwired batch this run — but upstream changed in a way that needs Mars's call (see §1). Local state (§2) is byte-identical to batch 1767.

## 1. Upstream re-list (read-only, 6 dirs, via custom.github-api Contents API)

- 4 dirs unchanged vs batch 1767 (entry-by-entry name/type/size/sha diff, all SAME):
  - mhvnsnt/western-heart/anims/show/cape-jones/ — 13 entries, unchanged. All stay RESTRICTED (T7-Alisa-derived rig); not pulled.
  - mhvnsnt/western-heart/assets/free-pull-1/cmu-mocap/fighting/ — 16 BVHs, unchanged, all already staged.
  - mhvnsnt/western-heart/game/assets/anim/oss/community/ — 11 entries, unchanged, all already staged.
  - mhvnsnt/AshLane-prototype/public/motion/ual/ — 5 entries, unchanged.
- 2 dirs GONE — mhvnsnt/cape-jones 3d-assets/animation/mocap-cmu (15 entries in 1767) and mocap-sit (2 entries in 1767) both return HTTP 404, verified twice each (2 attempts per dir, no transient). Rate limit NOT the cause (X-RateLimit-Remaining 4255 on the working AshLane call).
- Root cause verified via git/trees API: cape-jones main tip 9ae4369fa490 (2026-11-10T04:07:20Z, "docs(canon): Cape Jones owner decisions 2026-11-09", PR #396 docs/canon-20261109-cj) has root entries ['docs'] ONLY. Its parent 1f2ed6a3da72 (2026-11-10T02:21:57Z) had the full tree including 3d-assets. So between 02:21 and 04:07 UTC 2026-11-10 the main tree was reduced to docs-only — same wipe pattern as the 2026-10-23 PR #219 incident that was emergency-recovered (commit 14344162985b). Repo itself still exists, public, 6,595,392 KB, pushed_at 2026-11-10T04:09:22Z.
- Impact on this job: the cape-jones mocap source for future takes is gone from main. Nothing new to pull from it. The 15 already-staged takes (14 mocap-cmu BVHs + mocap-sit 113_15.fbx) are SAFE locally — verified intact in §2 — and all 15 are already wired in the manifest. No new unwired batch exists from any of the 6 dirs. Whether the cape-jones tree gets restored (as after the 2026-10-23 wipe) or the local copies become the only copies is a Mars decision — flagged in the final message, not decided here.
- Fresh record: ~/workspace/goals/mochiichao-fresh-start-repo/hidden_files/wh_batch1768_fresh_upstream.json (4 live dirs as entry lists, identical to 1767; 2 cape-jones dirs as gone-dicts with evidence). Check scripts: wh_batch1768_check_run.py (prepared by batch 1767; this run used an adapted copy because the prepared script exits on HTTP error — the adapted copy lived in /tmp and was wiped with /tmp, see §4) and wh_batch1769_check_run.py prepared for the next run (handles gone-dict form, falls back to /tmp if the hidden_files write fails).

## 2. Local consolidation re-checks (all PASS, re-verified this run)

- Manifest clips: 127 wired, unchanged; manifest md5 e8424d87c99527303a85ea0b535d4211 (same as batches 1073–1767). Loader (wiring-loader.ts) md5 dfa1f3b724539a6aea4b732042fe1313, unchanged.
- Staging totals: 58 files, 115,629,453 bytes, exact match to manifest counts: staging/ + staging-cape-jones/ + staging-ual2/ recursive walk.
- Every clip's staged_path resolves: 0 missing; previews/ holds 205 PNGs, 0 preview files missing for the 127 wired clips.
- Distinct clip actions: 87 wired, unchanged. Retarget status: all 127 clips still pending, 0 non-pending, target WH-Canonical-22.
- Verification split (from manifest counts, unchanged): 111 verified-direct-preview, 10 verified-joint-render, 5 partial-direct-preview, 1 verified-fk-stick-render, 0 not-visually-verified.
- Cape-jones staged copies intact (now the only copies of those takes): all 15 files present under staging-cape-jones/ — 02_01, 02_03, 07_01, 13_01, 13_05, 13_09, 13_14, 13_26, 13_29, 140_06, 140_07, 15_04, 18_08, 18_10 BVHs + mocap-sit/113_15.fbx.
- Eye-check (existing verification frame viewed, rotated family): previews/b3-quat-Walk_Formal_Loop.png intact (381,257 bytes, sha256 ee9ab1ea6d30b9d51a421d98e11612f33420708efd5389aac5f1e7bb6fbc7594) — rigged humanoid mid-stride in a formal walk, upright torso, arms at sides, one leg forward, matches the wired quat-walk-formal clip (Quaternius CC0, Walk_Formal_Loop, verified-direct-preview). Rotated from batch 1767's punch frame and 1766's kick frame. No new render placed in the game path.
- Work-clone state not modified by this run (no git commands run that write).

## 3. Limits honoured

- Local staging only: no GitHub push, no work-clone git changes this run, no src/assets/ changes, no clobbering other lanes. No new file pulled this run (4 dirs unchanged, 2 dirs gone upstream).
- No payments, no Kaggle notebook/dataset creation, no paid tools. Tekken-derived / unclear-origin material stayed local-only and was never staged for a public-repo push.

## 4. Blockers / environment notes

- (a) Cape-jones main tree wiped to docs-only (PR #396, 2026-11-10T04:07:20Z). Restore decision is Mars's; local staged copies are intact meanwhile. No completion report issued — inventory is not fully wired (4 pending items closed as unwirable, retarget pending) and this is a change report, not a batch completion.
- (b) Home-filesystem disk quota FLAPS: during this run, new-file creation AND appends to existing files under /home/hatch both failed with "Disk quota exceeded" (df: 39 GB free, so it is a file-count quota, not space; the 22:15 autonomous-continue run got an append through). Retried after 20 s, still failing; then cleared by ~04:35 UTC and this summary + the 1768 fresh upstream JSON + the 1769 script were written to their proper homes. NOTE: /tmp is also unreliable — files written there during this run (check scripts, partial upstream JSON) vanished between 04:33 and 04:35 UTC while /tmp showed 0% used; do not stash batch records in /tmp. The per-item cleanup-list yes remains the standing unblocker for lasting quota relief. Nothing was deleted.
