# Western Heart Stage 2 — BATCH 384 SUMMARY (upstream check SUCCEEDED; upstream identical to batch 383, no new clips)

- **Date:** 2026-10-29 (CDT). **Scope:** local check only — no pull staged,
  no push, no work-clone git changes, no `src/assets/` changes,
  `sprites-bake/rigged/` never read, written, or relied on. This run wired
  NOTHING new and staged NOTHING new, because the check below found no new
  clip family to wire. Same conclusion as batches 9–383, re-verified from
  scratch this run rather than assumed.
- **3D note:** no new 3D wiring, retarget, or bake was attempted; this run
  is a re-verification of already-staged local state only. The eye-check
  below re-read an existing verification preview; it does not place any 3D
  render into the game path.
- **Batch-number note:** batch 383 already exists from the prior
  occurrence (scheduled 2026-10-29 01:57 CDT), so this distinct scheduled
  occurrence (attempt 1, scheduled 2026-10-29 02:07 CDT) is recorded here
  as the next sequential batch, 384, and the batch-383 file was NOT
  overwritten.

- **Fresh-record note:** this run's fresh record
  (`~/workspace/goals/mochiichao-fresh-start-repo/hidden_files/wh_batch384_fresh_upstream.json`,
  md5 e4c617b85b3c49731e4c2d4104be02ca) is byte-identical to batch 383's
  (and batches 100–383's) fresh record (same md5), not merely
  count-identical — comparison was by md5 and by diff (empty diff). The
  check script completed cleanly (all 6 dirs, exit 0).

- **Manifest / loader:** `wiring-manifest.json` and `wiring-loader.ts`
  INTENTIONALLY UNCHANGED (no new clip, so no manifest churn). Manifest md5
  28ad82dc74284f655b74bdfbb320e7b1, loader md5
  ff6cdd3d0b538f9cfff71f7ded52ca46 — same as the batch-17 through batch-383
  state. Batch string still ends "+ Batch 8".

- **Repo-swap note:** the 2026-10-28 canonical-repo swap (fresh-start now
  the private standalone repo; old repo archived as
  Mochiichao-Diamond-Version-2d-public-fork) does not change this check:
  this lane's upstream sources are the separate western-heart, cape-jones,
  and AshLane-prototype repos, and this run made no push to any repo.

## What batch 384 checked: is there a next unwired batch?

### 1. Upstream candidate dirs re-listed via public GitHub Contents API (read-only)

Script: `~/workspace/goals/mochiichao-fresh-start-repo/hidden_files/wh_batch384_check.py`
(batch-383 script with only the output path changed: surrogate credential,
api.github.com only, redirects refused), run
fresh this run. Compared by md5 and diff against batch 383:
**IDENTICAL — md5 e4c617b85b3c49731e4c2d4104be02ca.** Counts, unchanged:

- `mhvnsnt/western-heart/anims/show/cape-jones/` — 13 entries (12 GLBs +
  SOURCES.md). All stay RESTRICTED (T7-Alisa-derived rig); motion already
  covered via CMU takes. Not pulled.
- `mhvnsnt/western-heart/assets/free-pull-1/cmu-mocap/fighting/` — 16 BVHs.
  All already staged.
- `mhvnsnt/western-heart/game/assets/anim/oss/community/` — 11 entries
  (9 FBXs + wired-clips.json + README.md). All already staged.
- `mhvnsnt/cape-jones/3d-assets/animation/mocap-cmu/` — 14 entries (13 BVHs +
  MANIFEST.md). All already staged.
- `mhvnsnt/cape-jones/3d-assets/animation/mocap-sit/` — 2 entries
  (113_15.fbx + README.md). Already staged (batch 6, sit-couch).
- `mhvnsnt/AshLane-prototype/public/motion/ual/` — 5 entries (Godot glTF +
  .bin, LICENSE.txt, UAL1_Standard.glb, UAL2_Standard.glb). UAL1 GLB already
  examined in /tmp in batch 9 and found to be a duplicate container of the
  enumerated UAL1 set; not staged again here.

GitHub Contents API reads succeeded for all 6 dirs via the
custom.github-api connector route (surrogate credential, api.github.com
only). Connection also proved with a harmless `github_api.py me` read
(login mhvnsnt) before the check.

### 2. Local consolidation re-checks (all PASS, re-verified this run)

| Check | Result |
|---|---|
| Manifest clips count | PASS — 126 clips, unchanged (manifest counts block agrees: files_pulled 57, total_bytes 98,561,364, previews_rendered 204) |
| Staging totals match manifest counts | PASS — staging/ 41 files + staging-ual2/ 2 files + staging-cape-jones/ 14 files = 57 distinct files; bytes 69,784,272 + 7,914,424 + 20,862,668 = 98,561,364, exactly the manifest total |
| Previews count | PASS — 204 PNGs under previews/, matching previews_rendered |
| Pending, not wired | UNCHANGED — 4 items, all deliberately unwired (intro, attack-kick from 143_24, Pistol_Shoot, A_TPose bind pose); reasons in wiring-manifest.json pending_not_wired, no segment invented for any of them |
| Guardrails | PASS — no baked cape-jones GLBs, no roster/game-model GLBs, no T3/T7/teardown banks, no WWF/WMXIX/Urban Reign banks, no arena/stage assets, no textures, no music; no push, no work-clone changes by this run, no src/assets/ changes. (The work-clone `git status` shows pre-existing modifications from other lanes — package-lock.json, package.json, src/App.tsx, IntroSequence, MochiiMindUI, etc. — untouched by this run.) |
| Staging GLB note | The single GLB found under staging-ual2/ is the previously staged UAL2_Standard.glb container (Quaternius CC0), not a baked cape-jones or game-model GLB. No new GLB staged. |

### 3. Eye-check (one frame, existing preview re-read)

Re-read `previews/b7-ual2-Idle_No_Loop-14-front.png` (ual2-reaction-no,
640x640 PNG, 384,635 bytes, sha256 67239fed7d0e35721a61874f188879f035bdc104a19769d923b84297c48e6df5):
intact humanoid rig in the head-down "no" shake pose, no distortion, no
missing limbs. PASS. No new render placed in the game path.

## Conclusion

No next unwired batch exists this run: upstream identical, local state
fully consistent, inventory NOT fully wired only in the deliberate sense
(4 pending items stay unwired for stated reasons; no new family to wire).
Next occurrence should repeat this same fresh upstream check before
claiming any new batch.
