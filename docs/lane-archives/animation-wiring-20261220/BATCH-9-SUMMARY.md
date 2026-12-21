# Western Heart Stage 2 — BATCH 9 SUMMARY (local check only, no new clips)

- **Date:** 2026-10-26 (EDT). **Scope:** local check only — no pull staged,
  no push, no work-clone git changes, no `src/assets/` changes,
  `sprites-bake/rigged/` never read, written, or relied on. This run wired
  NOTHING new and staged NOTHING new, because the check below found no new
  clip family to wire.
- **Manifest / loader:** `wiring-manifest.json` and `wiring-loader.ts`
  INTENTIONALLY UNCHANGED (no new clip, so no manifest churn). Batch string
  still ends "+ Batch 8".

## What batch 9 checked: is there a next unwired batch?

### 1. Upstream candidate dirs re-listed via public GitHub Contents API (read-only)

Every file name + byte size matches the staged set exactly; no new file
appeared since batches 1–8:

- `mhvnsnt/western-heart/anims/show/cape-jones/` — 12 GLBs, same sizes
  (e.g. idle.glb 211,380, guard_stance.glb 211,388). All stay RESTRICTED
  (T7-Alisa-derived rig); motion already covered via CMU takes. Not pulled.
- `mhvnsnt/western-heart/assets/free-pull-1/cmu-mocap/fighting/` — 16 BVHs,
  same sizes (13_17 3,675,245 through 86_06 7,537,985). All already staged.
- `mhvnsnt/western-heart/game/assets/anim/oss/community/` — 9 FBXs +
  wired-clips.json, same sizes. All already staged.
- `mhvnsnt/cape-jones/3d-assets/animation/mocap-cmu/` — 13 BVHs + MANIFEST.md,
  same sizes. All already staged.
- `mhvnsnt/cape-jones/3d-assets/animation/mocap-sit/` — 113_15.fbx 190,492 +
  README.md. Already staged (batch 6, sit-couch).
- `mhvnsnt/AshLane-prototype/public/motion/ual/` — Godot glTF + .bin,
  LICENSE.txt, UAL1_Standard.glb 7,441,024, UAL2_Standard.glb 7,914,300.

### 2. The one unexamined file: UAL1_Standard.glb (AshLane-prototype)

This file was never mentioned in batches 1–8, so batch 9 enumerated it
(downloaded to /tmp only, deleted after the check — NOT staged, because it
adds no clip):

- GLB v2, 7,441,024 bytes, 43 animations, 1 skin, 1 mesh.
- 41/43 animation names already have a wired clip with a verification
  preview (e.g. Walk_Loop, Sprint_Loop, Dance_Loop, Sword_Attack, all
  verified-direct-preview via the glTF mirror / FBX twins).
- The other 2/43 are exactly the 2 standing pendings, not new families:
  A_TPose (bind pose, never wires) and Pistol_Shoot (no recoil beat,
  indistinguishable from Pistol_Aim_Neutral on sampler proof).
- Conclusion: UAL1_Standard.glb is a duplicate container of the already
  enumerated UAL1 set (glTF mirror holds 46 = these 43 + Punch_Enter +
  Roll_RM + Sword_Attack_RM, all already wired). Staging it would inflate
  files_pulled with zero new clips, so it was NOT staged and NOT wired.

### 3. Consolidation re-checks (all PASS, re-verified this run)

| Check | Result |
|---|---|
| Every clip's staged file + verification preview exists on disk (126 clips) | PASS — 0 missing |
| Human-player actions / distinct clip actions | 87 / 87 |
| Verification split | 111 verified-direct-preview, 10 verified-joint-render, 5 partial-direct-preview, 0 family-verified, 0 not-visually-verified |
| Every clip retarget_status pending | PASS — 0 non-pending |
| Previews on disk | 204 PNGs, matches counts.previews_rendered |
| Pending actions | 4, unchanged: intro, attack-kick (from 143_24), Pistol_Shoot, A_TPose |
| Work-clone git state | NOT touched by this run. (Note: `git status` on the fresh-start work clone shows pre-existing modifications from other lanes, e.g. package-lock.json and src files — none made here, none touched here.) |

## Totals after batch 9 (unchanged)

| Measure | Total |
|---|---|
| Clips wired | 126 (+0) |
| Distinct clip actions | 87 (+0) |
| Clips retargeted | 0 (all 126 retarget_status pending) |
| Pending actions | 4 (unchanged) |
| Files pulled / staged in batch 9 | 0 (UAL1 GLB examined in /tmp only, then deleted) |
| New previews | 0 |

## What remains after batch 9

1. The retarget pass (all 126 clips, pending), still blocked on the
   coordinator items in STAGE-2-SUMMARY.md / RETARGET-NOTES.md — unchanged.
2. The 4 pending actions, unchanged for the reasons already recorded
   (intro and the 143_24 kick closed at full-frame level in batch 8;
   Pistol_Shoot on sampler proof; A_TPose is a bind pose).
3. No further pull/wire batch exists in this inventory or in the
   re-listed upstream dirs as of this run. The next genuine work is the
   retarget pass or a NEW source repo/file — not another re-scan of this
   inventory. A future run should re-list the six upstream dirs above
   before concluding again, rather than assuming they are unchanged.
