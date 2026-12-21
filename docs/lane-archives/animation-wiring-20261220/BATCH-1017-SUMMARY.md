# Batch 1017 — animation-wiring continuation (no-op verification run)

- Scheduled occurrence: 2026-11-02 16:57 CST, attempt 1. Next sequential batch after 1016 (2026-11-02 16:47 CST; that run's summary is stranded in /tmp/wh_batch1016_summary.md because a disk-quota error blocked writing into this directory — see §3).
- Question: is there a next unwired batch? Answer, re-verified from scratch this run: no new unwired clip family. Same conclusion as batches 9-1016.

## 1. Upstream candidate dirs re-listed via public GitHub Contents API (read-only)

Script /tmp/wh_batch1017_check_run.py (batch-1016 pattern, output path updated), run fresh this run (output /tmp/wh_batch1017_fresh_upstream.json). Compared by diff and md5 against batch 1016: IDENTICAL — md5 73ea72e2e50980946a79c87c8d6fbbf9. Counts and names identical to batch 1016:
- mhvnsnt/western-heart/anims/show/cape-jones/ — 13 entries (12 GLBs + SOURCES.md). All stay RESTRICTED (T7-Alisa-derived rig); motion already covered via CMU takes. Not pulled.
- mhvnsnt/western-heart/assets/free-pull-1/cmu-mocap/fighting/ — 16 BVHs. All already staged.
- mhvnsnt/western-heart/game/assets/anim/oss/community/ — 11 entries (9 FBXs + wired-clips.json + README.md). All already staged.
- mhvnsnt/cape-jones/3d-assets/animation/mocap-cmu/ — 14 entries (13 BVHs + MANIFEST.md). All already staged.
- mhvnsnt/cape-jones/3d-assets/animation/mocap-sit/ — 2 entries (113_15.fbx + README.md). Already staged (batch 6, sit-couch).
- mhvnsnt/AshLane-prototype/public/motion/ual/ — 5 entries (Godot glTF + .bin, LICENSE.txt, UAL1_Standard.glb, UAL2_Standard.glb). UAL1 GLB already examined in batch 9 as a duplicate container of the enumerated UAL1 set; not staged again.
GitHub Contents API reads succeeded for all 6 dirs via the custom.github-api connector route. No rate-limit blocker.

## 2. Local consolidation re-checks (all PASS, re-verified this run)

- Manifest clips: 126, unchanged (counts: files_pulled 57, total_bytes 98,561,364, previews_rendered 204)
- Staging totals: staging/ (41 files, 69,784,272 bytes) + staging-cape-jones/ (14 files, 20,862,668 bytes) + staging-ual2/ (2 files, 7,914,424 bytes) = 57 staged files, 98,561,364 bytes, exact match
- Every clip's staged_path resolves: 0 missing; every preview ref resolves: 0 missing; previews/ holds 204 PNGs
- Verification split: 111 verified-direct-preview, 10 verified-joint-render, 5 partial-direct-preview, 0 not-visually-verified
- Distinct clip actions: 87, unchanged (action_vocabulary list holds 83 entries including placeholders)
- Manifest / loader md5 unchanged: manifest 28ad82dc74284f655b74bdfbb320e7b1, loader ff6cdd3d0b538f9cfff71f7ded52ca46 (same as batch 1016)
- Eye-check (existing verification frame viewed, rotated family): previews/guard.png viewed intact this run (guard family, following batch 1016's karate-kick frame): 640x640 RGBA PNG, 352,000 bytes, grey joint mannequin in a fighting guard stance with fists up and legs staggered — matches a guard frame; no new render placed in the game path
- Retarget status: all 126 clips still pending, 0 non-pending

Manifest pending_not_wired items (intro, attack-kick from 143_24, Pistol_Shoot, A_TPose) remain previously closed as documented in the manifest itself — not new batches. No completion report issued; this is a no-op verification run per the task's stay-silent-on-no-op rule. Inventory not declared fully complete here because the 4 pending items were closed as unwirable, not wired, and retarget to WH-Canonical-22 remains pending.

## 3. Limits honoured + write-status note

Local staging only. No GitHub push, no work-clone git changes, no src/assets/ changes, no clobbering other lanes. Nothing Tekken-derived or of unclear commercial origin pulled or staged for a public-repo push. No payments, no Kaggle notebook/dataset creation, no paid tools.
- This summary was written to ~/workspace/mochiichao-work/western-heart-anims/BATCH-1017-SUMMARY.md. Batch 1016's summary (/tmp/wh_batch1016_summary.md) was also copied into this directory this run if the quota allowed; if that copy is absent, it remains stranded in /tmp by the same quota error and should be copied once quota is lifted. No files were deleted to work around the quota.
