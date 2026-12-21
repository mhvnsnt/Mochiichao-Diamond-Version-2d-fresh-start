# Batch 1236 — animation-wiring continuation (no-op verification run)

- Scheduled occurrence: 2026-11-04 14:27 CST, attempt 1. Next sequential batch after 1235 (2026-11-04 14:17 CST, no-op verification run).
- Question: is there a next unwired batch? Answer: NO new unwired batch this run. Upstream re-list (see §1) is identical to batch 1235; local state (§2) is byte-identical to batch 1235.

## 1. Upstream re-list (read-only, 6 dirs, all succeeded, via custom.github-api Contents API)

- mhvnsnt/western-heart/anims/show/cape-jones/ — 13 entries, unchanged. All stay RESTRICTED (T7-Alisa-derived rig); not pulled.
- mhvnsnt/western-heart/assets/free-pull-1/cmu-mocap/fighting/ — 16 BVHs, unchanged, all already staged.
- mhvnsnt/western-heart/game/assets/anim/oss/community/ — 11 entries, unchanged, all already staged.
- mhvnsnt/cape-jones/3d-assets/animation/mocap-cmu/ — 15 entries, unchanged (includes 15_04.bvh wired in batch 1073; no new take since).
- mhvnsnt/cape-jones/3d-assets/animation/mocap-sit/ — 2 entries, unchanged.
- mhvnsnt/AshLane-prototype/public/motion/ual/ — 5 entries, unchanged.
- Fresh record: ~/workspace/goals/mochiichao-fresh-start-repo/hidden_files/wh_batch1236_fresh_upstream.json (diffed entry-by-entry, name/type/size/sha, against wh_batch1235_fresh_upstream.json: all 6 dirs SAME). Check script: wh_batch1236_check.py in the same hidden_files dir (copy of the batch 1235 script, numbers advanced, diff target corrected to batch 1235 — the batch 1235 script's code had loaded the 1233 record while its print label said 1234; verified this run that the 1234 and 1235 records are byte-identical, so no discrepancy arises from that label slip).
- GitHub account re-verified for this run via the connector helper: login mhvnsnt.

## 2. Local consolidation re-checks (all PASS, re-verified this run)

- Manifest clips: 127, unchanged; manifest md5 e8424d87c99527303a85ea0b535d4211 (same as batches 1073–1235). Loader md5 dfa1f3b724539a6aea4b732042fe1313, unchanged.
- Staging totals: 58 files, 115,629,453 bytes, exact match to manifest counts: staging/ (41 files, 69,784,272) + staging-cape-jones/ (15 files, 37,930,757) + staging-ual2/ (2 files, 7,914,424) on disk.
- Every clip's staged_path resolves: 0 missing; every clip's preview resolves: 0 missing; previews/ holds 205 PNGs.
- Distinct clip actions: 87, unchanged. Retarget status: all 127 clips still pending, 0 non-pending, target WH-Canonical-22.
- Verification split (from manifest counts, unchanged): 111 verified-direct-preview, 10 verified-joint-render, 5 partial-direct-preview, 1 verified-fk-stick-render, 0 not-visually-verified.
- Eye-check (existing verification frame viewed, rotated family): previews/run.png intact (375,270 bytes) — mannequin mid-stride, leaning forward, one leg extended forward and the other trailing, matching the wired run clip family; rotated from batch 1235's guard frame; no new render placed in the game path.
- Work-clone state not modified by this run (no work-clone paths touched; this run's only writes are this summary, the hidden_files check script + fresh upstream JSON, and today's memory log).

Manifest pending_not_wired items (intro, attack-kick from 143_24, Pistol_Shoot, A_TPose) remain previously closed as documented in the manifest itself — not new batches. No completion report issued; this is a no-op verification run per the task's stay-silent-on-no-op rule. Inventory not declared fully complete here because the 4 pending items were closed as unwirable, not wired, and retarget to WH-Canonical-22 remains pending.

## 3. Limits honoured

- Local staging only: no GitHub push, no work-clone git changes this run, no src/assets/ changes, no clobbering other lanes. No new file pulled this run (upstream unchanged).
- Tekken-derived / unclear-origin material stayed local-only and was not staged for any public-repo push.
- No payments, no Kaggle notebook/dataset creation, no paid tools.
