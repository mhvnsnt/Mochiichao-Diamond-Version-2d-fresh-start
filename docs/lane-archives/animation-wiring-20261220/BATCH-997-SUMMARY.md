# Batch 997 — animation-wiring continuation (no-op verification run)

- **Scheduled occurrence:** 2026-11-02 08:57 CST, attempt 1. Next sequential batch after 996 (2026-11-02 08:47 CST).
- **Question:** is there a next unwired batch? Answer, re-verified from scratch this run rather than assumed: **no new unwired clip family.** Same conclusion as batches 9–996.
- **Disk quota note:** the first attempt to copy the batch-996 check script into the goal hidden_files dir failed with a transient "Disk quota exceeded" error, although `df` showed 39 GB available — the same transient error class noted in batches 925, 993 and 995. The check was re-run from /tmp instead and succeeded; no staged or manifest file was affected.

## 1. Upstream candidate dirs re-listed via public GitHub Contents API (read-only)

Script: `/tmp/wh_batch997_check.py` (batch-996 script with only the output path changed to /tmp, because of the transient quota error above: surrogate credential, api.github.com only, redirects refused), run fresh this run. Compared by md5 and diff against batch 996:
**IDENTICAL — md5 e4c617b85b3c49731e4c2d4104be02ca.** Counts, unchanged:

- `mhvnsnt/western-heart/anims/show/cape-jones/` — 13 entries (12 GLBs + SOURCES.md). All stay RESTRICTED (T7-Alisa-derived rig); motion already covered via CMU takes. Not pulled.
- `mhvnsnt/western-heart/assets/free-pull-1/cmu-mocap/fighting/` — 16 BVHs. All already staged.
- `mhvnsnt/western-heart/game/assets/anim/oss/community/` — 11 entries (9 FBXs + wired-clips.json + README.md). All already staged.
- `mhvnsnt/cape-jones/3d-assets/animation/mocap-cmu/` — 14 entries (13 BVHs + MANIFEST.md). All already staged.
- `mhvnsnt/cape-jones/3d-assets/animation/mocap-sit/` — 2 entries (113_15.fbx + README.md). Already staged (batch 6, sit-couch).
- `mhvnsnt/AshLane-prototype/public/motion/ual/` — 5 entries (Godot glTF + .bin, LICENSE.txt, UAL1_Standard.glb, UAL2_Standard.glb). UAL1 GLB already examined in /tmp in batch 9 and found to be a duplicate container of the enumerated UAL1 set; not staged again here.

GitHub Contents API reads succeeded for all 6 dirs via the custom.github-api connector route (surrogate credential, api.github.com only). No rate-limit blocker this run.

## 2. Local consolidation re-checks (all PASS, re-verified this run)

| Check | Result |
|---|---|
| Manifest clips count | PASS — 126 clips, unchanged (manifest counts block agrees: files_pulled 57, total_bytes 98,561,364, previews_rendered 204) |
| Staging totals match manifest counts | PASS — staging/ + staging-cape-jones/ + staging-ual2/ = 57 staged files, 98,561,364 bytes, exact match (verified by Python walk this run) |
| Every clip's staged file exists on disk | PASS — all 126 clip staged_path refs resolve, 0 missing |
| Preview refs resolve | PASS — all 126 clip preview refs resolve on disk, 0 missing |
| Previews count matches manifest | PASS — previews/ holds 204 PNG files, matching previews_rendered 204 |
| Verification split | PASS — 111 verified-direct-preview, 10 verified-joint-render, 5 partial-direct-preview, 0 not-visually-verified |
| Distinct clip actions | PASS — 87, unchanged |
| Manifest / loader md5 unchanged | PASS — manifest 28ad82dc74284f655b74bdfbb320e7b1, loader ff6cdd3d0b538f9cfff71f7ded52ca46 (same as batch 996) |
| Retarget status | PASS — all 126 clips still retarget_status pending, 0 non-pending |
| Eye-check (existing preview re-read, rotated family) | PASS — previews/run.png viewed intact this run (run family, rotated from batch 996's walk.png): 640x640 PNG, orange joint mannequin leaning forward mid-stride, one leg extended forward, arms pumping — matches a run frame; no new render placed in the game path |

The manifest's `pending_not_wired` items (intro, attack-kick from 143_24, Pistol_Shoot, A_TPose) remain previously closed as documented in the manifest itself (no intro/bow/taunt segment exists in 13_17, no clean kick apex in 143_24, Pistol_Shoot is a near-identical aim drift with no recoil, A_TPose is a bind pose) — not new batches. No completion report is issued; this is a no-op verification run per the task's stay-silent-on-no-op rule (recorded locally only). The inventory is not declared fully complete here because the 4 pending items were closed as unwirable, not wired, and retarget to WH-Canonical-22 remains pending.

## 3. Limits honoured

Local staging only. No GitHub push, no work-clone git changes by this run, no src/assets/ changes, no clobbering other lanes. Nothing Tekken-derived or of unclear commercial origin was pulled or staged for a public-repo push. No payments, no Kaggle notebook/dataset creation, no paid tools.
