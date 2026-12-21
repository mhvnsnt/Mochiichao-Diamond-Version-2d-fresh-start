# Western Heart Stage 2 — BATCH 324 SUMMARY (upstream check SUCCEEDED; upstream identical to batch 323, no new clips)

- **Date:** 2026-10-28 (CDT). **Scope:** local check only — no pull staged,
  no push, no work-clone git changes, no `src/assets/` changes,
  `sprites-bake/rigged/` never read, written, or relied on. This run wired
  NOTHING new and staged NOTHING new, because the check below found no new
  clip family to wire. Same conclusion as batches 9–323, re-verified from
  scratch this run rather than assumed.
- **3D note:** no new 3D wiring, retarget, or bake was attempted; this run
  is a re-verification of already-staged local state only. The eye-check
  below re-read existing verification previews; it does not place any 3D
  render into the game path.
- **Batch-number note:** batch 323 already exists from the prior
  occurrence (scheduled 2026-10-28 15:57 CDT), so this distinct scheduled
  occurrence (attempt 1, scheduled 2026-10-28 16:07 CDT) is recorded here
  as the next sequential batch, 324, and the batch-323 file was NOT
  overwritten.

- **Fresh-record note:** this run's fresh record
  (`~/workspace/goals/mochiichao-fresh-start-repo/hidden_files/wh_batch324_fresh_upstream.json`,
  md5 e4c617b85b3c49731e4c2d4104be02ca) is byte-identical to batch 323's
  (and batches 100–323's) fresh record (same md5), not merely
  count-identical — comparison was by md5 and by diff (empty diff). The
  check script completed cleanly (all 6 dirs, exit 0).

- **Manifest / loader:** `wiring-manifest.json` and `wiring-loader.ts`
  INTENTIONALLY UNCHANGED (no new clip, so no manifest churn). Manifest md5
  28ad82dc74284f655b74bdfbb320e7b1, loader md5
  ff6cdd3d0b538f9cfff71f7ded52ca46 — same as the batch-17 through batch-323
  state. Batch string still ends "+ Batch 8".

- **Repo-swap note:** the 2026-10-28 canonical-repo swap (fresh-start now
  the private standalone repo; old repo archived as
  Mochiichao-Diamond-Version-2d-public-fork) does not change this check:
  this lane's upstream sources are the separate western-heart, cape-jones,
  and AshLane-prototype repos, and this run made no push to any repo.

## What batch 324 checked: is there a next unwired batch?

### 1. Upstream candidate dirs re-listed via public GitHub Contents API (read-only)

Script: `~/workspace/goals/mochiichao-fresh-start-repo/hidden_files/wh_batch324_check.py`
(batch-323 script with only the output path changed: surrogate credential,
api.github.com only, redirects refused), run
fresh this run. Compared by md5 and diff against batch 323:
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
only).

### 2. Local consolidation re-checks (all PASS, re-verified this run)

| Check | Result |
|---|---|
| Manifest clips count | PASS — 126 clips, unchanged (manifest counts block agrees: files_pulled 57, total_bytes 98,561,364, previews_rendered 204) |
| Staging totals match manifest counts (57 distinct files, 98,561,364 bytes, recomputed across staging/ + staging-ual2/ + staging-cape-jones/ by file count and byte sum, exact match) | PASS — staging totals recomputed this run: 57 files / 98,561,364 bytes, exact match |
| Every clip's staged file exists on disk | PASS — all 126 clip staged_path refs resolve; 0 missing |
| Previews count matches manifest | PASS — 204 PNGs under previews/, matching counts.previews_rendered |
| Eye-check (re-read existing verification previews, no new render) | PASS — previews/idle.png (upright standing humanoid, arms relaxed) and previews/b2-kick-13507-773-side.png (extended-leg kick joint render, one leg straight forward/up, standing leg planted) visually inspected this run, consistent with prior verification |

### 3. Guardrails honoured this run

Local staging only. No GitHub push, no work-clone git changes, no
`src/assets/` changes, no clobbering other lanes. No Tekken-derived or
unclear-origin file was staged or staged for a public-repo push; the 12
cape-jones baked GLBs remain RESTRICTED and unpulled. No payments, no Kaggle
notebook/dataset creation, no paid tools. Note: a read-only
`git status` on the work clone showed pre-existing uncommitted
modifications from other lanes (package.json, package-lock.json, App.tsx,
IntroSequence.tsx, MochiiMindUI.tsx, etc.); this run made no change there
and did not touch them.

### 4. Still pending (unchanged, not re-opened this run)

4 pending actions in the manifest (intro, attack-kick from 143_24,
Pistol_Shoot, A_TPose bind pose) — all previously closed at full-frame /
sampler level as unwirable without inventing a segment; no new source this
run changes any of them. Inventory is NOT fully wired while these 4 remain
pending, so no completion report is due.
