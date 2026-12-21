# Western Heart Stage 2 — BATCH 10 SUMMARY (local check only, no new clips)

- **Date:** 2026-10-26 (CDT). **Scope:** local check only — no pull staged,
  no push, no work-clone git changes, no `src/assets/` changes,
  `sprites-bake/rigged/` never read, written, or relied on. This run wired
  NOTHING new and staged NOTHING new, because the check below found no new
  clip family to wire. Same conclusion as batch 9, re-verified from scratch
  this run rather than assumed.
- **Manifest / loader:** `wiring-manifest.json` and `wiring-loader.ts`
  INTENTIONALLY UNCHANGED (no new clip, so no manifest churn). Batch string
  still ends "+ Batch 8".

## What batch 10 checked: is there a next unwired batch?

### 1. Upstream candidate dirs re-listed via public GitHub Contents API (read-only)

Script: `/tmp/wh_batch10_check.py` (surrogate-auth Contents API, same pattern
as `walk_wh.py`; output `/tmp/wh_batch10_upstream.json`, not staged).
Every file name + byte size matches the staged set and the batch-9 listing
exactly; no new file appeared since batches 1–9:

- `mhvnsnt/western-heart/anims/show/cape-jones/` — 12 GLBs + SOURCES.md,
  same sizes (e.g. idle.glb 211,380, guard_stance.glb 211,388). All stay
  RESTRICTED (T7-Alisa-derived rig); motion already covered via CMU takes.
  Not pulled.
- `mhvnsnt/western-heart/assets/free-pull-1/cmu-mocap/fighting/` — 16 BVHs,
  same sizes (13_17 3,675,245 through 86_06 7,537,985). All already staged.
- `mhvnsnt/western-heart/game/assets/anim/oss/community/` — 9 FBXs +
  wired-clips.json + README.md, same sizes. All already staged.
- `mhvnsnt/cape-jones/3d-assets/animation/mocap-cmu/` — 13 BVHs +
  MANIFEST.md, same sizes. All already staged.
- `mhvnsnt/cape-jones/3d-assets/animation/mocap-sit/` — 113_15.fbx 190,492 +
  README.md. Already staged (batch 6, sit-couch).
- `mhvnsnt/AshLane-prototype/public/motion/ual/` — Godot glTF + .bin,
  LICENSE.txt, UAL1_Standard.glb 7,441,024, UAL2_Standard.glb 7,914,300.
  UAL1 GLB already examined in /tmp in batch 9 and found to be a duplicate
  container of the enumerated UAL1 set; not staged again here.

### 2. Local consolidation re-checks (all PASS, re-verified this run)

| Check | Result |
|---|---|
| Every clip's staged file exists on disk, byte size matches manifest (126 clips, 42 distinct staged files) | PASS — 0 missing, 0 size mismatches |
| Every clip's verification preview exists on disk | PASS — 0 missing |
| Human-player actions / distinct clip actions | 87 / 87 |
| Verification split | 111 verified-direct-preview, 10 verified-joint-render, 5 partial-direct-preview, 0 family-verified, 0 not-visually-verified |
| Every clip retarget_status pending | PASS — 0 non-pending (126/126) |
| Previews on disk | 204 PNGs, matches counts.previews_rendered |
| Pending actions | 4, unchanged: intro, attack-kick (from 143_24), Pistol_Shoot, A_TPose |
| Eye-check re-read | `previews/b2-guard-1317-3236.png` re-viewed: feet planted, fists up in front of face/chest — guard trim read holds |
| Work-clone git state | Read-only `git status` only, NOT touched by this run. (Note: it shows pre-existing modifications from other lanes, e.g. package-lock.json and src files — none made here, none touched here.) |

## Totals after batch 10 (unchanged)

| Measure | Total |
|---|---|
| Clips wired | 126 (+0) |
| Distinct clip actions | 87 (+0) |
| Clips retargeted | 0 (all 126 retarget_status pending) |
| Pending actions | 4 (unchanged) |
| Files pulled / staged in batch 10 | 0 |
| New previews | 0 |

## Wiring completion statement

The western-heart animation inventory is fully wired as far as this
inventory goes: every CANDIDATE clip family in INVENTORY.md and in the six
re-listed upstream dirs has a manifest entry with a verification preview,
and the only 4 unwired actions are closed, not open: intro and the 143_24
kick are closed at full-frame level (batch 8 proof, no segment exists to
wire), Pistol_Shoot has no recoil beat (batch 7 sampler proof), and
A_TPose is a bind pose that never wires. No further pull/wire batch exists
in this inventory as of this run.

## What remains after batch 10

1. The retarget pass (all 126 clips, pending), still blocked on the
   coordinator items in STAGE-2-SUMMARY.md / RETARGET-NOTES.md — unchanged.
   Retarget is separate work from wiring; it is not claimed done here.
2. The 4 pending actions, unchanged for the reasons already recorded.
3. No further pull/wire batch exists in this inventory or in the
   re-listed upstream dirs as of this run. The next genuine work is the
   retarget pass or a NEW source repo/file — not another re-scan of this
   inventory. A future run should re-list the six upstream dirs above
   before concluding again, rather than assuming they are unchanged.
