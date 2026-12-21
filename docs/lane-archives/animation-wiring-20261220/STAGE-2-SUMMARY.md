# Western Heart Stage 2 — SUMMARY (batches 1–6, local staging only)

- **Date:** 2026-10-25 (CDT). **Scope:** local staging only — no push, no
  work-clone git changes, no `src/assets/` changes, `sprites-bake/rigged/`
  never read, written, or relied on.
- **Manifest:** `wiring-manifest.json` (format
  `mochiichao-wiring-manifest/1`), loader `wiring-loader.ts`,
  retarget prep `RETARGET-NOTES.md`, provenance authority `INVENTORY.md`.
- **Character slots:** `human-player` and `human-npc` ONLY — generic slots,
  never named roster creatures. Every wired clip carries
  `retarget_status: "pending"`. **No clip has been retargeted.**
- **Guardrails held in every batch:** no baked cape-jones GLBs (motion only),
  no roster/game-model GLBs, no T3/T7/teardown banks, no WWF/WMXIX/Urban
  Reign banks, no arena/stage assets, no textures, no music. No file over
  30 MB pulled (largest: UAL1_Standard.fbx, 24,908,124 bytes). No repo
  clone. Unknown origin defaults to RESTRICTED.

## Final totals (after batch 6)

| Measure | Total |
|---|---|
| Files pulled (staging + staging-cape-jones + staging-ual2) | 57 files, 98,561,364 bytes |
| Clips wired | 125 |
| Actions (distinct vocabulary words) | 86 |
| Preview PNGs | 202 |
| Verification: verified-direct-preview | 111 |
| Verification: verified-joint-render | 10 |
| Verification: partial-direct-preview | 4 |
| Verification: family-verified | 0 |
| Verification: not-visually-verified | 0 |
| Clips retargeted | 0 (all 125 `retarget_status: "pending"`) |
| Pending (unwired) actions, explicit in manifest | 5 |

Distinct staged clip files: 42 (71,987,518 bytes) — several clips share one
library file (Quaternius glTF, UAL2 GLB, one BVH/FBX per take). The 57-file
total counts every staged file, including index/library/skeleton/bone-map
files that are not themselves clips.

## Per-batch counts

| Batch | Files (cumulative) | Bytes (cumulative) | Clips (cumulative) | Previews (cumulative) | What it did |
|---|---|---|---|---|---|
| 1 — selective pull + wiring | 34 | 62,493,442 | 19 | 20 | Quaternius glTF/FBX, 10 CMU BVHs, 9 community FBXs, indexes + skeleton + bone maps. 12 direct-preview, 1 partial, 4 family-verified, 2 not-visually-verified. |
| 2 — wiring | 44 (+10) | 75,270,025 | 37 (+18) | 55 (+35) | Remaining WH fighting BVHs (17_10, 143_23, 143_24, 135_04, 135_07, 135_09, lambada) + cape-jones motion BVHs 13_26/18_10/13_14. Side-camera lesson (diag foreshortens kicks); FBX joint renders. Batch-1's 19 entries verified byte-identical. |
| 3 — verification tail + Quaternius enumeration | 44 (+0) | 75,270,025 | 73 (+36) | 124 (+69) | 4 FBX clips upgraded to verified-joint-render on their OWN joint renders; 36 more UAL1 clips wired (glTF mirror fully enumerated: 46 animations). RETARGET-NOTES.md written. |
| 4 — humanoid sets + gap closed | 46 (+2) | 83,184,449 | 114 (+41) | 182 (+58) | UAL2_Standard.glb (CC0, AshLane-prototype) + LICENSE; both CMU BVH punch takes upgraded to verified-direct-preview on their OWN renders — family-verified now 0. |
| 5 — cape-jones long tail | 56 (+10) | 98,370,872 | 124 (+10) | 200 (+18) | Remaining cape-jones motion BVHs (walk 02_01/07_01, run 02_03, idle 140_06/140_07, sit 13_05, sit-exit 13_01, sit 13_29, talk 18_08, drink 13_09). sit_couch NOT pulled (FBX-only, BVH-only rule). |
| 6 — final long-tail item + consolidation | 57 (+1) | 98,561,364 | 125 (+1) | 202 (+2) | sit_couch decided + wired (see below); pending list made explicit (5 entries); full consolidation check; this summary. |

Actions cumulative: batch 4 ended at 84, batch 5 added `drink` (85),
batch 6 added `sit-couch` (86).

## Batch 6: sit_couch decision — WIRED

- **Decision: IN SCOPE, pulled and wired as `cj-sit-couch-113-15`
  (action `sit-couch`).**
- **Evidence (read via GitHub API, custom.github-api surrogate,
  api.github.com only):** `mhvnsnt/cape-jones`
  `3d-assets/animation/mocap-sit/` contains exactly two entries:
  `113_15.fbx` (190,492 bytes) and `README.md` (2,208 bytes). The README
  (2026-10-19 pipeline doc) tables `113_15.fbx` as "Sit in chair and get
  up", source **"CMU via HuggingFace `gbionics/cmu-fbx`"** — CMU/open
  motion like the other cape-jones takes. No Tekken-derived, commercial,
  or unknown-origin claim appears. Provenance is therefore CMU/open, not
  RESTRICTED.
- **Pull:** `staging-cape-jones/3d-assets/animation/mocap-sit/113_15.fbx`,
  190,492 bytes, API size matched exactly, under the 30 MB cap. No baked
  cape-jones GLB was listed for download, downloaded, or opened, under any
  reading of this item. No cape-jones rig file was pulled.
- **Verification (own joint render, side camera for the seat read, per the
  batch-2 FBX lesson):** Blender 4.2.3 headless joint render at frame 106,
  `previews/b6-sitcouch-11315-106-side.png` (diag render
  `previews/b6-sitcouch-11315-106.png` also kept). The side render reads
  as a seated hold: hips low, thighs horizontal forward, shins vertical,
  feet on the ground plane, torso upright, arms forward resting. Numeric
  proof: hip Z ~44.9 at frame 106 vs ~81 standing; feet ~8–9 units (floor)
  through the hold. Seated hold ~71–150 (matching the README's seated
  frames 70–150), rise 151–176, walk-away after 176 — **trim to the hold
  before single-pose use**. No couch/chair mesh exists in the staging
  render, so the read is pose only; the slot name `sit-couch` comes from
  western-heart `anims/show/INDEX.json`. Verification class:
  `verified-joint-render` (family C FBX skeleton, 43 bones — same bone
  names as the oss/community FBXs). `retarget_status: "pending"`.

## Full pending list (5 entries, all in `pending_not_wired`)

1. **`intro`** — No intro-distinct segment found in any staged file.
   Batch 2 sampled 13_17 (frames 100/500/3236/4780: stance/guard/punch, no
   entry/bow/taunt) and WH INDEX names no trim; batch 3 checked Quaternius
   (Punch_Enter is a guard entry, Sitting_Enter/Spell_Simple_Enter are
   transitions); batch 4 checked UAL2 (Idle_Rail_Call is a call gesture,
   LayToIdle a rise transition); batch 5 checked the 10 cape-jones takes
   (locomotion/idle/seated/gesture/drink only); batch 6 adds no new intro
   source (113_15 is a sit take). No segment invented.
2. **`attack-kick (from 143_24)`** — 143_24 is wired as `attack-knee`
   (frame 295), not a kick: its left-leg peak is a knee raise (foot
   15.8 units, knee ~85 deg) and its right-leg event at 621 reads as a
   low extended leg in a leaning pose, not a clean kick apex. Batch 4
   adds no new kick source (UAL2 has no kick by name + mid-frame read).
   Batch 6 adds no new kick evidence. No kick claimed from this take.
3. **`Pistol_Shoot`** (Quaternius) — Reads identically to
   Pistol_Aim_Neutral at every sampled frame (batch 3: 0.2/0.5/0.8); no
   recoil distinguishes it without a prop/effect. Batch 6: unchanged.
4. **`Idle_No_Loop`** (UAL2) — All three batch-4 stills show only a static
   bowed head; no head-shake beat is visible in stills, so no "no" claim
   is made on stills alone and no clip is wired. Batch 6: unchanged.
5. **`A_TPose`** — A bind pose, not a clip (present in both the UAL1 glTF
   mirror and the UAL2 GLB). Never wired as an action.

## Full restricted-skipped summary (never pulled)

- All 12 baked cape-jones show GLBs (`anims/show/cape-jones/*.glb`) —
  motion CMU but baked onto a T7-Alisa-derived cyborg-x rig
  (RESTRICTED (motion: candidate); only the CMU motion was ever pulled).
- All Tekken 3 decoded JSON banks (779 files) and Tekken 7 MOTA/index data
  — commercial-game-derived.
- All teardown banks: WWF No Mercy (1,000 .npy), WWE WrestleMania XIX
  (170 JSON), Urban Reign motion packs, Tekken 3 divmot .bin banks,
  Tekken 6 skeleton GLBs, SoulCalibur 2 / Dead or Alive 4 / Virtua
  Fighter 5 / Street Fighter 3D teardown files.
- All roster attire/rigged meshes (250 GLB/blend) and game runtime models
  (64 GLBs) — Tekken-derived or unstated origin.
- `game/assets/anim/made/` MADE clips (Pantera/Megami) — ADAPTs of decoded
  Tekken clips / authored-from-description, not decoded motion.
- Owner motion bank (75 files) — Mixamo account-holder royalty-free is
  not open redistribution; re-license check needed before any public use.
- `game/assets/anim/oss/cyborgx/stance.glb` — no per-file provenance,
  same size class as the cape-jones cyborg-x bakes.
- WWF/WMXIX/Urban Reign indexes, ANIMATION-INDEX (targets overwhelmingly
  commercial), Tekken bone maps/skeleton defs (point INTO Tekken
  skeletons), Quaternius part GLBs (meshes, not clips), textures, music,
  stages, customization meshes.
- Other free-pull sets checked and not pulled in batch 4: ambientcg
  (textures), kenney (audio/particles), tk-fighting-game (submodule
  pointer, unestablished provenance).

## Retarget blockers — still owed by the Dorowani/Gabu rigging coordinator

From `RETARGET-NOTES.md` (prep only; this batch did NOT attempt the
retarget and did NOT read, rely on, or touch `sprites-bake/rigged/`):

1. Target rig files for Dorowani and Gabu: exact paths under
   `sprites-bake/rigged/` as confirmed by the coordinator, plus each rig's
   bone-name list.
2. Naming confirmation: do Dorowani/Gabu rigs use WH-Canonical-22 bone
   names exactly, or another naming (e.g. GameRig)? If another naming,
   the full source-name → target-name map for every bone.
3. **Spine collapse ruling** (the #1 question): one written rule covering
   Quaternius spine.001/002/003 AND CMU Spine/Spine1/Spine2 → the two
   Canonical-22 slots (Spine, Chest). Do NOT guess this in the retarget
   pass — a wrong collapse bends the whole torso. (FBX family C clips,
   including sit-couch, do NOT carry this question: abdomen→Spine,
   chest→Chest.)
4. Bind pose + rest rotations of each target rig (identity rests in a
   Tekken stance vs T-pose with non-identity joint orientations).
5. Root-motion policy for Roll_RM / Sword_Attack_RM (keep travelling root
   or bake in place; non-RM twins exist).
6. Finger/toe policy (drop fingers vs preserve on creature rigs that have
   them; ToeBase for FBX clips, which have no toe bone).
7. Trim exports: guard trim (13_17 3176-3296) as a standalone clip file;
   trim decisions for mixed sequences (86_01, 86_06) and punch sequences
   (144_13, 144_20, 14_01); sit-couch trim (113_15 hold ~71-150); sit
   trims (13_05, 13_01, 13_29 holds/rises, per batch-5 notes).
8. Output format + frame rate + units (sources are 24 / ~30 / 120→30 fps;
   FBX centimetres vs WH meters scale to confirm).
9. Proof rule: one render on the target rig per clip, viewed by eye,
   before that clip's `retarget_status` may change from `pending`.
10. Slot assignment decision: human-player/human-npc are generic slots;
    assigning any retargeted clip to Dorowani or Gabu specifically is a
    separate decision to record — this stage assigns NO clip to any named
    creature.

## Consolidation checks (batch 6, all PASS)

| Check | Result |
|---|---|
| Every clip's staged file exists on disk (125 clips) | PASS — 0 missing |
| Every referenced preview PNG exists (all current paths) | PASS — 0 missing (202 PNGs on disk; 125 clips reference their verification frames, the rest are second frames / hunt renders) |
| Loader resolves every wired action (86 actions, human-player) | PASS — every action returns a clip |
| Loader returns null with reason for every pending action (5) | PASS — intro, attack-kick (from 143_24), Pistol_Shoot, Idle_No_Loop, A_TPose all return null with a manifest reason (Node 24, type-stripping, no tsc needed) |
| Every clip `retarget_status` is `pending` | PASS — 0 non-pending |
| Manifest extension assertion (batch 6) | PASS — all 124 pre-existing clips byte-identical; 1 clip appended, 3 pending entries appended, `sit-couch` added to the action vocabulary, batch string updated |
| No work-clone git changes, no push, no src/assets changes | PASS — staging only; `sprites-bake/rigged/` untouched |

## What remains after this batch

**Stage 2 is closed except for the retarget pass.** Nothing else remains
in the Stage 2 pull/wire scope: the long tail is complete (sit_couch was
the last item), the pending list is explicit and final at 5 entries, and
every wired clip is verified on its own render. The exact leftover items
are:

1. The retarget pass itself (all 125 clips, `retarget_status: pending`),
   blocked on the 10 coordinator items above — spine ruling + canonical
   target rig files + bone names first.
2. The 5 pending actions above, which stay unwired until a GENUINE
   segment/apex/beat is found in a staged file with rendered proof — no
   segment is to be invented for them.
3. A later PR decision (not staging work): whether/when this staged set
   is proposed to the public Mochiichao repo — that is a separate step
   with its own gate, not part of Stage 2.
