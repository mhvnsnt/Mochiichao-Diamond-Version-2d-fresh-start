# Western Heart Stage 2 — BATCH 95 SUMMARY (local check only, no new clips)

- **Date:** 2026-10-26 (CDT). **Scope:** local check only — no pull staged,
  no push, no work-clone git changes, no `src/assets/` changes,
  `sprites-bake/rigged/` never read, written, or relied on. This run wired
  NOTHING new and staged NOTHING new, because the check below found no new
  clip family to wire. Same conclusion as batches 9–94, re-verified from
  scratch this run rather than assumed.
- **3D note:** no new 3D wiring, retarget, or bake was attempted; this run
  is a re-verification of already-staged local state only. The eye-check
  below re-read existing verification previews; it does not place any 3D
  render into the game path.
- **Batch-number note:** batch 94 already exists from the 22:57 CDT run
  window's occurrence, so this distinct 23:07 CDT scheduled occurrence
  (attempt 1) is recorded here as the next sequential batch, 95, and the
  batch-94 file was NOT overwritten.
- **Fresh-record note:** this run's fresh record
  (`/tmp/wh_batch95_fresh_upstream.json`, md5 e4c617b85b3c49731e4c2d4104be02ca)
  is byte-identical to batch 94's (and batch 93's / 92's / 91's / 90's) fresh record (same md5),
  not merely count-identical — comparison was by md5 against the batch-94
  md5 recorded in BATCH-94-SUMMARY.md.

- **Manifest / loader:** `wiring-manifest.json` and `wiring-loader.ts`
  INTENTIONALLY UNCHANGED (no new clip, so no manifest churn). Manifest
  md5 28ad82dc74284f655b74bdfbb320e7b1, loader md5
  ff6cdd3d0b538f9cfff71f7ded52ca46 — same as the batch-17 through batch-94
  state. Batch string still ends "+ Batch 8".

## What batch 95 checked: is there a next unwired batch?

### 1. Upstream candidate dirs re-listed via public GitHub Contents API (read-only)

Script: `/tmp/wh_batch95_check.py` (batch-94 script with only the output
filename changed: surrogate credential, api.github.com only, redirects
refused), run fresh this run (output
`/tmp/wh_batch95_fresh_upstream.json`, not staged). Compared by md5
against batch 94: **IDENTICAL — md5 e4c617b85b3c49731e4c2d4104be02ca.**
Counts, unchanged:

- `mhvnsnt/western-heart/anims/show/cape-jones/` — 13 entries (12 GLBs +
  SOURCES.md). All stay RESTRICTED (T7-Alisa-derived rig); motion already
  covered via CMU takes. Not pulled.
- `mhvnsnt/western-heart/assets/free-pull-1/cmu-mocap/fighting/` — 16 BVHs.
  All already staged.
- `mhvnsnt/western-heart/game/assets/anim/oss/community/` — 11 entries
  (9 FBXs + wired-clips.json + README.md). All already staged.
- `mhvnsnt/cape-jones/3d-assets/animation/mocap-cmu/` — 14 entries (13 BVHs +
  MANIFEST.md). All already staged.
- `mhvnsnt/cape-jones/3d-assets/animation/mocap-sit/` — 113_15.fbx +
  README.md. Already staged (batch 6, sit-couch).
- `mhvnsnt/AshLane-prototype/public/motion/ual/` — 5 entries (Godot glTF +
  .bin, LICENSE.txt, UAL1_Standard.glb, UAL2_Standard.glb). UAL1 GLB already
  examined in /tmp in batch 9 and found to be a duplicate container of the
  enumerated UAL1 set; not staged again here.

GitHub auth verified this run via the custom.github-api connector
route (helper `me` returned login mhvnsnt, before the comparison; Contents
API reads succeeded for all 6 dirs).

### 2. Local consolidation re-checks (all PASS, re-verified this run)

| Check | Result |
|---|---|
| Every clip's staged file exists on disk (126 clips) | PASS — manifest clips count 126, unchanged; 0 missing staged refs, 0 missing preview refs (staged_path/preview fields only; 42 distinct staged paths, 126 distinct previews) |
| Every clip's preview exists on disk (126 clips) | PASS — 0 missing previews; 126 distinct previews |
| Staging totals match manifest counts (57 files, 98,561,364 bytes: staging/ + staging-cape-jones/ + staging-ual2/) | PASS — file count and byte total recomputed, exact match |
| Action vocabulary | 83 entries (manifest field, unchanged) |
| Verification split | 111 verified-direct-preview, 10 verified-joint-render, 5 partial-direct-preview, 0 family-verified, 0 not-visually-verified (manifest unchanged) |
| Every clip retarget_status pending | PASS — 126/126 (manifest unchanged) |
| Previews on disk | 204 PNGs, matches counts.previews_rendered |
| Pending actions | 4, unchanged: intro, attack-kick (from 143_24), Pistol_Shoot, A_TPose |
| Eye-check re-read (one frame per clip family, 2 viewed this run) | `previews/b5-drink-1309-851.png`: stick figure with one arm raised bent toward the face, other arm at side — drink read holds; `previews/b3-quat-Sword_Attack.png`: figure in a forward lunge, sword arm extended — sword-attack read holds |
| Work-clone git status | NOT touched by this run; no work-clone changes made and no other lane's files touched |

Note: this run made no work-clone changes and touched no other lane's files.
The only file this run wrote in the workspace is this summary, alongside
the prior batch summaries, plus the dated memory log entry.

## Totals after batch 95 (unchanged)

| Measure | Total |
|---|---|
| Clips wired | 126 (+0) |
| Clips retargeted | 0/126 = 0% (all 126 retarget_status pending; retarget is separate work, paused) |
| Pending actions | 4 (unchanged, closed — see batch 61 / manifest reasons) |
| Files pulled / staged in batch 95 | 0 |
| New previews | 0 |

## Wiring completion statement

The western-heart animation inventory is fully wired as far as this
inventory goes: every CANDIDATE clip family in INVENTORY.md and in the six
re-listed upstream dirs has a manifest entry with a verification preview,
and the only 4 unwired actions are closed, not open: intro and the 143_24
kick are closed at full-frame level (batch 8 proof, no segment exists to
wire), Pistol_Shoot has no recoil beat (batch 7 sampler proof), and
A_TPose is a bind pose that never wires. No further pull/wire batch exists
in this inventory as of this run. Completion was already recorded at
batch 10; this run is a re-verification, not a second completion report.

## What remains after batch 95

1. The retarget pass (0/126 = 0% done), still blocked on the
   coordinator items in STAGE-2-SUMMARY.md / RETARGET-NOTES.md — unchanged.
   Retarget is separate work from wiring; it is not claimed done here.
2. The 4 pending actions, unchanged for the reasons already recorded.
3. No further pull/wire batch exists in this inventory or in the
   re-listed upstream dirs as of this run. The next genuine work is the
   retarget pass or a NEW source repo/file — not another re-scan of this
   inventory. A future run should re-list the six upstream dirs above
   before concluding again, rather than assuming they are unchanged.
