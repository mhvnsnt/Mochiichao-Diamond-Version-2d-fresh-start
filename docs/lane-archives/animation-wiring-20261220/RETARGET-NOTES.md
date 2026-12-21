# Retarget prep notes — Stage 2 Batch 3 (PREP ONLY, NOT a retarget)

- **Status: NO clip in `wiring-manifest.json` has been retargeted.** Every wired
  clip (73 after batch 3) keeps `retarget_status: "pending"`. A clip may only be
  called retargeted after the retarget is performed AND a render on the target
  rig proves it. This file is the mapping homework for that later pass.
- **Target:** WH-Canonical-22 (`staging/lab/skeleton/canonical_skeleton.json`):
  Root, Hips, Spine, Chest, Neck, Head, L/R Shoulder, L/R Arm, L/R ForeArm,
  L/R Hand, L/R UpLeg, L/R Leg, L/R Foot, L/R ToeBase. Mixamo-compatible names,
  Y-up, meters, faces +Z, left = +X, bind pose = Tekken 3 fighting stance,
  identity rest rotations — clips are authored in world axes and retarget by
  name with no rest-pose correction (per the canonical file's own notes).
- **Scope guardrail:** this batch did NOT read, write, or verify anything under
  `~/workspace/mochiichao-work/sprites-bake/rigged/` (owned by the Dorowani/Gabu
  rigging coordinator). Anything below about Dorowani/Gabu target rigs is a
  question for that coordinator, not a finding about files in that dir.

## Source skeletons in the wired set (4 families)

### A. Quaternius glTF — 65-joint Rig (DEF-* names in the staged glTF)

Staged file: `staging/assets/free-pull-1/quaternius/gltf-animations/glTF/AnimationLibrary_Godot_Standard.gltf`.
Blender import names the armature `Rig` (53 pose bones shown; the library's
own rig description is 65 joints incl. fingers — see UAL-CC0.json: the owner's
`retargetUal()` maps the 65-joint rig onto the 58-joint Mixamo skeleton,
dropping root + 12 leaf/end-effectors).

| Quaternius source bone | WH-Canonical-22 | Note |
|---|---|---|
| `root` | `Root` | Root-motion variants (Roll_RM, Sword_Attack_RM) carry root translation; in-place clips do not travel. Policy needed (see below). |
| `DEF-hips` | `Hips` | |
| `DEF-spine.001` | `Spine` | PROPOSED — needs coordinator confirmation (see spine problem). |
| `DEF-spine.002` | `Chest` | PROPOSED — see spine problem. |
| `DEF-spine.003` | — (dropped / folded into Chest) | PROPOSED — see spine problem. |
| `DEF-neck` | `Neck` | |
| `DEF-head` | `Head` | |
| `DEF-shoulder.L/R` | `Left/RightShoulder` | |
| `DEF-upper_arm.L/R` | `Left/RightArm` | |
| `DEF-forearm.L/R` | `Left/RightForeArm` | |
| `DEF-hand.L/R` | `Left/RightHand` | |
| `DEF-f_index/middle/ring/pinky/thumb.01-03.L/R` | — (dropped) | WH-22 has no finger bones. |
| `DEF-thigh.L/R` | `Left/RightUpLeg` | |
| `DEF-shin.L/R` | `Left/RightLeg` | |
| `DEF-foot.L/R` | `Left/RightFoot` | |
| `DEF-toe.L/R` | `Left/RightToeBase` | |

Frame rate: glTF clips are 24 fps (frame counts in the manifest are seconds × 24).
Units: glTF meters (no scale conversion expected, but coordinator confirms).

### B. CMU BVH — Mixamo-named skeleton (via `cmu_to_wh.json`)

Staged files: `staging/assets/free-pull-1/cmu-mocap/fighting/*.bvh`,
`staging/tools/anim-retarget/mocap/cmu_55_02_lambada_loop.bvh`,
`staging-cape-jones/3d-assets/animation/mocap-cmu/*.bvh` (cape-jones motion BVHs
are the same CMU family). Map source: `staging/tools/anim-retarget/bone_maps/cmu_to_wh.json`
(the exact map used for the cape-jones bakes, via `tools/anim-retarget/retarget_rot.py`,
at 30 fps from CMU 120 fps, step 4 — per `staging/anims/show/cape-jones/SOURCES.md`).

| CMU BVH source bone | `cmu_to_wh.json` target | WH-Canonical-22 | Note |
|---|---|---|---|
| `Hips` | `Hips` | `Hips` | |
| `LowerBack` | `Spine` | `Spine` | |
| `Spine` | `Spine1` | `Chest` (?) | SPINE PROBLEM — see below. |
| `Spine1` | `Spine2` | — (dropped / folded) (?) | SPINE PROBLEM — see below. |
| `Neck` | `Neck` | `Neck` | |
| `Head` | `Head` | `Head` | |
| `Left/RightShoulder/Arm/ForeArm/Hand` | same | same | Direct. |
| `Left/RightUpLeg/Leg/Foot/ToeBase` | same | same | Direct. |
| `Neck1`, `LHipJoint`, `RHipJoint` | `null` (dropped) | — | Per the staged map. |
| `Left/RightFingerBase`, `Left/RightHandIndex1`, `L/RThumb` | `null` (dropped) | — | Per the staged map. |

**The spine problem (the #1 retarget question):** `cmu_to_wh.json` was written
for the 52-bone WH template, which HAS Spine1/Spine2. WH-Canonical-22 does NOT:
it has only Spine + Chest. The same is true of `mixamo_to_wh.json`
(Spine/Spine1/Spine2) and of the Quaternius 3-spine rig above. So every
spine-carrying clip needs one explicit coordinator ruling before retarget:
either (a) CMU Spine→Spine, Spine1→Chest, Spine2 dropped/folded into Chest;
or (b) a different collapse. Do NOT guess this in the retarget pass — a wrong
collapse bends the whole torso. The same ruling covers Quaternius
spine.001/002/003.

### C. Community FBX — CMU-derived skeleton (43 bones, `use_connect=False` rest gaps)

Staged files: `staging/game/assets/anim/oss/community/*.fbx`. Blender import
bone names (verified on 144_13 in batch 3): hip, abdomen, chest, neck, head,
leftEye/rightEye, r/lCollar, r/lShldr, r/lForeArm, r/lHand, finger chains
(r/lThumb1-2, Index1-2, Mid1-2, Ring1-2, Pinky1-2), r/lButtock, r/lThigh,
r/lShin, r/lFoot.

| FBX source bone | WH-Canonical-22 | Note |
|---|---|---|
| `hip` | `Hips` | |
| `abdomen` | `Spine` | |
| `chest` | `Chest` | |
| `neck` | `Neck` | |
| `head` | `Head` | |
| `l/rCollar` | `Left/RightShoulder` | |
| `l/rShldr` | `Left/RightArm` | |
| `l/rForeArm` | `Left/RightForeArm` | |
| `l/rHand` | `Left/RightHand` | |
| finger chains, `leftEye`, `rightEye` | — (dropped) | WH-22 has no fingers/eyes. |
| `l/rButtock` | — (dropped; hip helper) | The leg chain is Buttock→Thigh→Shin→Foot; Thigh carries the leg. |
| `l/rThigh` | `Left/RightUpLeg` | |
| `l/rShin` | `Left/RightLeg` | |
| `l/rFoot` | `Left/RightFoot` | |
| — (no toe bone) | `Left/RightToeBase` UNMAPPED | Coordinator: leave ToeBase at rest, or copy Foot rotation. |
| rest-gap warning | | hip/abdomen/neck/buttock store `use_connect=False` with rest offsets that do not meet (batch-2 diagnosis: hip tail z=98.26 vs abdomen head z=105.49). Retarget from joint POSITIONS/ROTATIONS, never from head→tail segments — the joint renders in batch 2/3 are the proof this works. |

Frame rate: FBX takes run at ~30 fps (frame counts vs seconds, e.g.
Idle-equivalent timing; community FBX frame ranges are in the manifest as
`frames: 1-N`). Units: FBX centimetres are the usual export unit — coordinator
confirms the scale factor into WH meters.

### D. What is NOT mapped here

- Tekken maps (`tools/retarget/tekken-bonemap.json`, `tekken_skeleton_base.json`)
  point INTO Tekken skeletons and are RESTRICTED tooling for Mochiichao —
  not used.
- `cmu_to_scarlett_def.json` (CMU → Scarlett deform rig) is a different target
  rig and is not the Canonical-22 path.
- `retarget_maps.json` also lists `mixamo49` (49-joint Mixamo, prefix
  `mixamorig:` stripped; finger-drop rule; rest note: "Mixamo rests in T-pose
  with non-identity joint orientations; retarget must convert world-space
  deltas") and `rigify13` (13-bone rig, flagged incomplete: NO forearm/hand
  bones — arm clips collapse to the shoulder; do NOT retarget onto rigify13
  without a forearm/hand solution).

## Top 10 wired clips — per-clip retarget notes

Order is reuse order (locomotion + core combat first), not quality rank.
All 10: characters human-player/human-npc only; retarget_status pending.

| # | Clip (manifest id) | Source family | Source → WH-22 notes specific to this clip |
|---|---|---|---|
| 1 | `quat-idle` (Idle_Loop, glTF 0-60) | A Quaternius | Spine collapse ruling applies (spine.001/002/003 → Spine/Chest). Fingers dropped. Baseline idle — retarget this first as the bind-pose sanity check. |
| 2 | `quat-walk` (Walk_Loop, glTF 0-32) | A Quaternius | Same as idle + ToeBase mapping (toe.L/R → ToeBase) matters for the foot roll. |
| 3 | `quat-run` (Sprint_Loop, glTF 0-16) | A Quaternius | Same as walk; short 16-frame loop — confirm loop closure after retarget (first/last frame match). |
| 4 | `quat-attack-punch` (Punch_Jab, glTF 0-20) | A Quaternius | Arm chain shoulder→hand direct; fingers dropped (fist shape is a hand pose, not finger bones). |
| 5 | `quat-hit` (Hit_Chest, glTF 0-8) | A Quaternius | Partial verification (subtle flinch) — retarget still valid, but the hit READ depends on the flinch surviving; check the 4-of-8 frame on the target rig. |
| 6 | `quat-faint` (Death01, glTF 0-57) | A Quaternius | Full-body floor pose (flat on back, arms out at frame 45). Ground-plane contact must be re-checked on the target rig (different leg lengths change floor contact). |
| 7 | `cmu-attack-punch-14-01` (14_01 BVH, 1-5595) | B CMU BVH | Long boxing sequence, NOT a single punch — needs a trim (which punch beat?) before retarget, or it retargets as a sequence. Spine problem applies (Spine→Spine1→Spine2). 120→30 fps step-4 precedent from SOURCES.md. |
| 8 | `cmu-guard-13-17` (13_17 BVH, TRIM 3176-3296) | B CMU BVH | TRIM ONLY — the whole 13_17 file is boxing and must never be retargeted as guard. Export frames 3176-3296 first, then retarget the trim. Preview frame 3236. |
| 9 | `cmu-attack-front-kick-144-05` (144_05 BVH, 1-2787, preview 802) | B CMU BVH | Kick apex at 802 (side-verified). Leg chain direct; ToeBase present in BVH. Needs a trim around the kick beat (the file holds multiple kicks). |
| 10 | `fbx-attack-front-kick-144-05` (144_05 FBX, 1-697, preview 146) | C Community FBX | FBX twin of #9 with its OWN joint render (not claimed on the BVH). Rest-gap rule applies: retarget from joint rotations, not head→tail segments. ToeBase unmapped (no toe bone). Frame 146 apex + second apex 202. |

Family coverage for the other 63 wired clips: every Quaternius clip uses table A;
every CMU BVH clip (including cape-jones motion BVHs and the lambada loop)
uses table B; every community FBX clip uses table C. No other skeleton
families are in the wired set.

## What the Dorowani/Gabu rigging coordinator still needs to provide

Nothing in this list is satisfied by this batch. The retarget pass cannot
start until items 1–3 are answered; items 4–9 are needed before any clip can
be called retargeted.

1. **Target rig files** for Dorowani and Gabu: exact paths under
   `sprites-bake/rigged/` as confirmed by the coordinator, plus each rig's
   bone-name list. (This batch did not read that dir, so it does not assert
   what is or is not there.)
2. **Naming confirmation:** do Dorowani/Gabu rigs use WH-Canonical-22 bone
   names exactly, or another naming (e.g. GameRig)? If another naming, the
   full source-name → target-name map for every bone in §Top-10.
3. **Spine collapse ruling** (see "The spine problem" above): one written rule
   covering Quaternius spine.001/002/003 AND CMU Spine/Spine1/Spine2 → the
   two Canonical-22 slots (Spine, Chest).
4. **Bind pose + rest rotations** of each target rig: Canonical-22 assumes
   identity rests in a Tekken stance. If a target rig rests in T-pose with
   non-identity joint orientations (the mixamo49 warning), the retarget must
   convert world-space deltas — state which convention each rig uses.
5. **Root-motion policy** for Roll_RM / Sword_Attack_RM: keep the travelling
   root, or bake the clip in place? (Non-RM twins exist for both, so either
   choice has a fallback.)
6. **Finger/toe policy:** drop fingers (WH-22 has none) vs preserve on
   creature rigs that have finger/toe bones; ToeBase for FBX clips (no toe
   bone in the source).
7. **Trim exports:** guard trim (13_17 3176-3296) as a standalone clip file;
   trim decisions for mixed sequences (86_01, 86_06) and punch sequences
   (144_13, 144_20, 14_01) — `wired-clips.json` still lists clip_trim as
   UNMAPPED for all of them.
8. **Output format + frame rate + units:** what file the retargeted clips
   land as (FBX/GLB/other), at what fps (sources are 24 / ~30 / 120→30), and
   the confirmed unit scale into WH meters.
9. **Proof rule:** one render on the target rig per clip, viewed by eye,
   before that clip's `retarget_status` may change from `pending` — the same
   rule batch 2/3 applied to source renders (own render per clip, never a
   twin's render).
10. **Slot assignment (decision, not rigging):** human-player/human-npc are
    generic slots in this manifest. If/when a clip is retargeted onto
    Dorowani or Gabu specifically, that assignment is a separate decision to
    record — this batch assigns NO wired clip to any named creature.

## Also still pending (not retarget questions)

- `intro`: no genuine intro-distinct segment identified in any staged file
  (batch 2: 13_17 samples; batch 3: Punch_Enter is a guard entry, Sitting_Enter
  and Spell_Simple_Enter are transitions). Stays unwired; do not invent one.
- `attack-kick (from 143_24)`: that take is a knee raise (wired as
  attack-knee), not a clean kick apex. Stays unwired.
- `Pistol_Shoot` (Quaternius): reads identically to Pistol_Aim_Neutral at
  every sampled frame; stays unwired pending a prop/effect that distinguishes it.
- `A_TPose`: bind pose, not a clip.

## Batch 4 appendix (PREP ONLY — still no retarget)

- **New wired clips:** 41 UAL2 clips (batch 4), taking the wired total from 73
  to 114. All keep `retarget_status: "pending"`. Nothing in this appendix
  changes the coordinator needs list above (items 1–10 still open).
- **New source family (E, GLB packaging of family A):** UAL2_Standard.glb
  (`staging-ual2/public/motion/ual/UAL2_Standard.glb`, CC0). Blender import
  names the armature `root` (52 pose bones); GLB node names carry the
  `mixamorig:` prefix (e.g. `mixamorig:Head`, finger chains
  `mixamorig:LeftHandIndex1-3`). That is the Mixamo-named family: strip the
  prefix per `mixamo_to_wh.json`, drop fingers (WH-22 has none), and apply
  the SAME spine problem as family A — Mixamo spine/spine1/spine2 must
  collapse to Canonical-22 Spine + Chest under the coordinator's ruling
  before any UAL2 clip retargets. The UAL1 glTF family-A table in §A covers
  UAL2 clip-for-clip except for the packaging (GLB vs glTF) and the
  `mixamorig:` prefix; no new bone-name mapping is needed beyond that.
- **Frame-rate note for UAL2:** Blender action frame ranges in the manifest
  (e.g. Sword_Heavy_Combo 0-104, Melee_Hook 0-11) are Blender frame numbers
  from the GLB import; the coordinator confirms the output fps for these
  clips under item 8 above (UAL1 glTF precedent was 24 fps).
- **Not wired in batch 4 (so no retarget question arises for them):**
  UAL2 `A_TPose` (bind pose) and UAL2 `Idle_No_Loop` (stills show only a
  static bowed head; a head-shake claim would need motion proof).

## Batch 5 appendix (PREP ONLY — still no retarget)

- **New wired clips:** 10 cape-jones motion BVHs (batch 5), taking the wired
  total from 114 to 124. All keep `retarget_status: "pending"`. Nothing in
  this appendix changes the coordinator needs list above (items 1–10 still
  open).
- **No new source family:** cape-jones motion BVHs are family B (CMU BVH via
  `cmu_to_wh.json`) — the same table as the batch-2 cape-jones takes
  (13_26/18_10/13_14) and the western-heart fighting BVHs. The spine problem
  applies unchanged (CMU Spine/Spine1/Spine2 → Canonical-22 Spine + Chest
  under the coordinator's ruling). Frame rate is CMU 120 fps in the files
  (frame time 0.0083333); the SOURCES.md precedent retargets at 30 fps,
  step 4.
- **Trim notes for the retarget pass (from the batch-5 manifest entries):**
  13_05 (sit) is sit/stand cycles — trim to a seated hold (~600-1100 or
  ~2200+); 13_01 (sit-exit) is sit/stand cycles — trim to a rise segment
  (~900-1000, verification frame 951); 13_29 (sit) is sit/stand cycles with
  the sits near the end — trim to a seated hold (~3900-4000, verification
  frame 3951, or ~4300-4400). The walk/run/idle/talk/drink takes need no
  trim decision (steady-state takes).
## Batch 6 appendix (PREP ONLY — still no retarget)

- **New wired clip:** 1 cape-jones mocap-sit FBX (batch 6), taking the wired
  total from 124 to 125. It keeps `retarget_status: "pending"`. Nothing in
  this appendix changes the coordinator needs list above (items 1–10 still
  open).
- **Source family:** 113_15.fbx is family C (community FBX: 43 bones,
  hip/abdomen/chest/neck/head + finger chains + buttock/thigh/shin/foot —
  the same bone names as the oss/community FBXs). Its retarget table is
  table C above: abdomen→Spine, chest→Chest, so it carries NO 3-spine
  collapse question (unlike families A/B/E). ToeBase is unmapped (no toe
  bone), same as the other FBX clips. Trim note: seated hold ~71-150 only;
  the rise (151-176) and walk-away (after 176) must not be retargeted as
  sit-couch.
- **Pending list now explicit (5 entries, all in the manifest):** intro,
  attack-kick (from 143_24), Pistol_Shoot, Idle_No_Loop, A_TPose. No
  retarget question arises for any of them because none is wired.
- **Not wired in batch 5 (so no retarget question arises for them):**
  cape-jones `sit_couch` — its only source is `mocap-sit/113_15.fbx`,
  which is NOT a BVH and was not pulled under the batch-5 BVH-only rule;
  `intro` and the 143_24 kick stay unwired for the reasons in the manifest's
  `pending_not_wired` (no genuine segment/apex found in any newly staged
  file; no segment invented).
