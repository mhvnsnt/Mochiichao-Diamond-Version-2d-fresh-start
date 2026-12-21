# Batch 925 — animation-wiring continuation (no-op verification run)

- **Scheduled occurrence:** 2026-11-01 20:47 CST, attempt 1. Next sequential batch after 924 (2026-11-01 19:57 CST).
- **Question:** is there a next unwired batch? Answer, re-verified from scratch this run rather than assumed: **no new unwired clip family.** Same conclusion as batches 9–924.
- **Transient blocker, resolved in-run:** the first attempt to create the batch-925 check script failed with "Disk quota exceeded" on writes under ~/workspace (touch tests in ~/workspace, western-heart-anims, and the goal hidden_files dir all failed at that moment, while ~/memory and /tmp still accepted writes). Minutes later the same writes succeeded with no cleanup by this run, so the failure was transient, not a persistent quota state. No user files were deleted to work around it. If it recurs, that — not upstream — is the blocker to surface.

## 1. Upstream candidate dirs re-listed via public GitHub Contents API (read-only)

Script: `~/workspace/goals/mochiichao-fresh-start-repo/hidden_files/wh_batch925_check.py`
(batch-924 script with only the output path changed: surrogate credential,
api.github.com only, redirects refused), run fresh this run. Compared by md5 and diff against batch 924:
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
| Every clip's staged file exists on disk | PASS — all 126 staged_path refs resolve, 0 missing |
| Previews count matches manifest | PASS — previews/ holds 204 PNG files, matching previews_rendered 204 |
| Verification split | PASS — 111 verified-direct-preview, 10 verified-joint-render, 5 partial-direct-preview, 0 not-visually-verified |
| Distinct clip actions | PASS — 87, unchanged |
| Manifest / loader md5 unchanged | PASS — manifest 28ad82dc74284f655b74bdfbb320e7b1, loader ff6cdd3d0b538f9cfff71f7ded52ca46 (same as batch 924) |
| Retarget status | PASS — all 126 clips still retarget_status pending, 0 non-pending |
| Eye-check (existing preview re-read, rotated family) | PASS — previews/walk.png viewed intact this run (walk family, rotated from batch 924's sit.png): rigged figure mid-stride, one leg forward, arms relaxed — matches the walk frame; no new render placed in the game path |

The manifest's `pending_not_wired` items (intro, attack-kick from 143_24, Pistol_Shoot, A_TPose) remain previously closed as documented in the manifest itself (no intro/bow/taunt segment exists in 13_17, no clean kick apex in 143_24, Pistol_Shoot is a near-identical aim drift with no recoil, A_TPose is a bind pose) — not new batches. No completion report is issued; this is a no-op verification run per the task's stay-silent-on-no-op rule (recorded locally only). The inventory is not declared fully complete here because the 4 pending items were closed as unwirable, not wired, and retarget to WH-Canonical-22 remains pending for all 126 clips — that retarget step is separate work, not a new pull batch.

## 3. Hard limits kept

Local staging only; no GitHub push, no work-clone git changes made by this run, no src/assets/ changes, no clobbering other lanes. No Tekken-derived or unclear-origin file was staged for a public-repo push; no payments, no Kaggle notebook/dataset creation, no paid tools. Only new files this run: this summary, `wh_batch925_check.py`, and `wh_batch925_fresh_upstream.json` (both under the goal hidden_files dir). Manifest and loader intentionally unchanged.
