# Batch 1073 — animation-wiring continuation (NEW BATCH WIRED, not a no-op)

- Scheduled occurrence: 2026-11-03 03:37 CST, attempt 1. Next sequential batch after 1072 (2026-11-03 03:27 CST, no-op verification run).
- Question: is there a next unwired batch? Answer: YES — the first since batch 8. Batches 9–1072 reported no new unwired family from local state, and batch 1050 was the last fresh upstream re-list. This run re-listed all 6 candidate dirs via the GitHub Contents API (custom.github-api route) and found exactly one change.

## 1. Upstream re-list (read-only, 6 dirs, all succeeded)

- mhvnsnt/western-heart/anims/show/cape-jones/ — 13 entries (12 GLBs + SOURCES.md), unchanged. All stay RESTRICTED (T7-Alisa-derived rig); not pulled.
- mhvnsnt/western-heart/assets/free-pull-1/cmu-mocap/fighting/ — 16 BVHs, unchanged, all already staged.
- mhvnsnt/western-heart/game/assets/anim/oss/community/ — 11 entries, unchanged, all already staged.
- mhvnsnt/cape-jones/3d-assets/animation/mocap-cmu/ — 15 entries, CHANGED (was 14 in batch 1050): new file `15_04.bvh`, 17,068,089 bytes. Fresh record: ~/workspace/goals/mochiichao-fresh-start-repo/hidden_files/wh_batch1073_fresh_upstream.json.
- mhvnsnt/cape-jones/3d-assets/animation/mocap-sit/ — 2 entries, unchanged.
- mhvnsnt/AshLane-prototype/public/motion/ual/ — 5 entries, unchanged.

## 2. What 15_04 is (provenance read via API this run)

- CMU Graphics Lab Motion Capture Database, free for research AND commercial use (NSF EIA-0196217 credit), BVH via the cgspeed conversion — same license as the other cape-jones starter-pack takes already wired. Source: cape-jones `3d-assets/animation/mocap-cmu/MANIFEST.md` (added 2026-10-31, v4 dance lane) and `docs/production/AUTO-RIG-MOCAP-RESEARCH.md`.
- Content: "dance / everyday moves (multi-activity trial)", 22,550 frames @120fps, 38 joints in this conversion. NOT Tekken-derived, NOT unclear-origin — in scope for local staging.
- Dance LOOP window is documented upstream, not invented: source frames 12625–13100 (476 source frames @120fps → 96 frames @24fps), facing-scan front-facing fraction 1.00 (median yaw −7°), root spread 7.0 units (in one spot), seam distance 0.57 (near-seamless loop). The rest of the 22,550-frame trial is everyday moves, NOT dance — only 12625–13100 is wired as dance.

## 3. Pulled + wired (local staging only)

- Pulled (same Contents-API method as batch 5, under the 30 MB limit): `staging-cape-jones/3d-assets/animation/mocap-cmu/15_04.bvh`, exactly 17,068,089 bytes, sha256 3f51a5b19f9b54fdb0d046dac46ab85e4fb13a9e89365500c97c360468c2c55d. No baked cape-jones GLB, no cape-jones rig file, no other file pulled.
- Wired as manifest clip `cj-dance-15-04` (human-player + human-npc, action `dance`, frames `12625-13100`, retarget_status pending → WH-Canonical-22). Update script: `update_manifest_batch1073.py` (asserts all 126 pre-existing clips canonical-identical before/after).
- Eye-check: NO Blender binary exists on this VM (checked /usr/bin, /opt, /usr/local), so no Blender mannequin render was possible. The verification frame is a pure-Python FK stick render from the project's own `analyze_bvh.py`: `previews/b1073-dance-1504-12800.png` (front + side), source frame 12800 inside the documented window — crouched wide-stance dance dip, hips ~12.3 vs ~18.0 standing, right hand ~22.3 above head ~19.6, feet near the ground plane. Labelled `verified-fk-stick-render`, a NEW draft-loader union member ranked lowest in `playClip`, so it never displaces a directly-previewed dance clip. A Blender mannequin re-render is a nice-to-have parity step, not a blocker: the loop window is documented upstream and the FK code is the same code prior batches used for all BVH metrics.
- Draft loader updated: new verification union member + rank case + batch-1073 header note. The loader resolves clips from the manifest dynamically, so the new entry is served without any game-tree change.

## 4. Totals after batch 1073 (all re-verified this run)

- Manifest clips: 126 → 127 (126 pre-existing byte-identical, 1 new).
- Staged files: 57 → 58; staged bytes: 98,561,364 → 115,629,453 (exact match to staging/ + staging-cape-jones/ + staging-ual2/ on disk).
- Previews: 204 → 205 PNGs. Every clip's staged_path resolves: 0 missing; every clip's preview resolves: 0 missing.
- Verification split: 111 verified-direct-preview, 10 verified-joint-render, 5 partial-direct-preview, 1 verified-fk-stick-render, 0 not-visually-verified.
- Distinct clip actions: 87, unchanged (dance already existed via quat-dance and cmu-dance-lambada; this is a third dance variant).
- Retarget status: all 127 clips still pending, 0 non-pending.
- Manifest md5 (new): e8424d87c99527303a85ea0b535d4211 (was 28ad82dc74284f655b74bdfbb320e7b1 through batches 1030–1072).
- Pending_not_wired unchanged (4 entries: intro, attack-kick from 143_24, Pistol_Shoot, A_TPose — previously closed, not re-opened by this batch).

## 5. Limits honoured

- Local staging only: no GitHub push, no work-clone git changes, no src/assets/ changes, no clobbering other lanes.
- Tekken-derived / unclear-origin material stayed local-only and was not staged for any public-repo push (this clip is CMU/open, not Tekken-derived).
- No payments, no Kaggle notebook/dataset creation, no paid tools.
