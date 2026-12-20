#!/usr/bin/env python3
"""Stage 2 Batch 3 manifest extension — EXTENDS wiring-manifest.json, never rewrites it.
- Upgrades exactly 4 batch-1 FBX entries (144_13, 144_20, 86_01, 86_06) from
  family/not-visually-verified to verified-joint-render, on their OWN joint renders.
- Appends 36 newly wired Quaternius glTF clips (all eye-verified in batch 3).
- Asserts: every other pre-existing clip entry is byte-identical after the edit,
  and each upgraded entry differs ONLY in verification/preview/notes.
- No file pulls in batch 3 (glTF + FBX were already staged); no push, no git,
  no src/assets changes, sprites-bake/rigged untouched.
Usage: python3 update_manifest_batch3.py  (run from western-heart-anims/)"""
import json, copy, os

P = "wiring-manifest.json"
m = json.load(open(P))
orig_clips = copy.deepcopy(m["clips"])
assert len(orig_clips) == 37, f"expected 37 pre-batch3 clips, got {len(orig_clips)}"
by_id = {c["id"]: c for c in m["clips"]}

GLTF = "assets/free-pull-1/quaternius/gltf-animations/glTF/AnimationLibrary_Godot_Standard.gltf"
GLTF_STAGED = "staging/" + GLTF
LIC = "CC0 1.0 (Quaternius Universal Animation Library, free standard set)"
CHARS = ["human-player", "human-npc"]

def quat(cid, action, clip_name, preview, frames, fbx_frames, notes, verification="verified-direct-preview"):
    return {"id": cid, "characters": CHARS, "action": action,
            "source_repo": "mhvnsnt/western-heart", "source_path": GLTF,
            "staged_path": GLTF_STAGED, "bytes": 2459987, "format": "glTF",
            "license": LIC, "clip_name": clip_name, "verification": verification,
            "preview": preview, "retarget_status": "pending",
            "retarget_target": "WH-Canonical-22", "notes": notes,
            "frames": frames, "fbx_frames": fbx_frames}

# --- 1. FBX upgrades (own joint renders only) ---
upgrades = {
    "fbx-attack-punch-144-13": ("previews/b3-fbxjoint-144_13-311.png",
        "BATCH 3 UPGRADE: verified-joint-render on its OWN joint render (frame 311, diag): one arm fully extended forward horizontally in a punch, other arm bent, wide fighting stance (forward-hand 51.1 units, arm ext 47.2). Side render b3-fbxjoint-14413-311-side.png also kept. Diag frame 466 reads as a fighting stance, 437 as a step; 311 is the verification frame. NOT claimed on any BVH twin."),
    "fbx-attack-punch-144-20": ("previews/b3-fbxjoint-14420-308-side.png",
        "BATCH 3 UPGRADE: verified-joint-render on its OWN joint render (frame 308, SIDE camera): arm fully extended forward horizontally, other hand tucked at chest, fighting stance (forward-hand 52.0 units, arm ext 49.5). The diag render of the same frame foreshortens the punch (same camera lesson as batch 1/2 kicks), so the side render is the verification frame. NOT claimed on any BVH twin."),
    "fbx-attack-mixed-86-01": ("previews/b3-fbxjoint-86_01-587.png",
        "BATCH 3 UPGRADE: verified-joint-render on its OWN joint render (frame 587, diag): one arm fully extended forward horizontally, other arm tucked, fighting stance (forward-hand 48.5, arm ext 49.8). Mixed sequence still needs a trim before single-move use (wired-clips.json: jumps kicks and punches, trim required). The 838 foot-height frame was rendered but is NOT claimed as a clean kick read. NOT claimed on any BVH twin."),
    "fbx-attack-mixed-86-06": ("previews/b3-fbxjoint-86_06-878.png",
        "BATCH 3 UPGRADE: verified-joint-render on its OWN joint renders: frame 878 (diag) shows a leg fully straight, extended horizontally forward, standing leg planted (right foot 82.7 units high, leg ext 1.00); frame 1505 shows a double-arm forward strike (both hands forward 53.9/60.6 units). Mixed sequence still needs a trim before single-move use. NOT claimed on the BVH twin (which is separately wired as attack-mixed)."),
}
for cid, (preview, note) in upgrades.items():
    c = by_id[cid]
    c["verification"] = "verified-joint-render"
    c["preview"] = preview
    c["notes"] = c["notes"] + " " + note

# --- 2. New Quaternius clips (glTF mirror; FBX takes cross-checked, see batch3 notes) ---
new = [
    quat("quat-crouch-walk", "crouch-walk", "Crouch_Fwd_Loop", "previews/b3-quat-Crouch_Fwd_Loop.png", "0-48", "1-61",
         "Crouched forward-moving pose: knees bent, torso leaning forward, mid-stride. Distinct from crouch idle (static deep crouch)."),
    quat("quat-crouch", "crouch", "Crouch_Idle_Loop", "previews/b3-quat-Crouch_Idle_Loop.png", "0-70", "1-89",
         "Deep static crouch, one knee forward, hands low. Distinct from kneel (one knee on ground, Fixing_Kneeling)."),
    quat("quat-dance", "dance", "Dance_Loop", "previews/b3-quat-Dance_Loop.png", "0-24", "1-31",
         "Dance loop: mid-frame alone reads as a standing step, so verified on three frames — mid (step, arms slightly out), 0.25 (stepping, arms swinging out, previews/b3-quat2-Dance_Loop-0_25.png) and 0.75 (opposite step, previews/b3-quat2-Dance_Loop-0_75.png). Different clip from the CMU lambada dance (cmu-dance-lambada); same action word."),
    quat("quat-drive", "drive", "Driving_Loop", "previews/b3-quat-Driving_Loop.png", "0-40", "1-51",
         "Seated driving pose: seated, both hands forward at wheel height. No vehicle mesh in the staging render; pose only."),
    quat("quat-kneel", "kneel", "Fixing_Kneeling", "previews/b3-quat-Fixing_Kneeling.png", "0-124", "1-157",
         "Kneeling work pose: one knee down, torso bent over, hands down working. Distinct from crouch (both feet planted)."),
    quat("quat-hit-head", "hit", "Hit_Head", "previews/b3-quat2-Hit_Head-0_75.png", "0-10", "1-14",
         "Head reaction, subtle: mid-frame and 0.25 read as neutral standing; 0.75 (frame 7 of 10, this preview) shows the head dipped forward in recoil. Partial, like Hit_Chest. Second action-word hit clip; clip_name distinguishes it from Hit_Chest.",
         verification="partial-direct-preview"),
    quat("quat-idle-hold", "idle-hold", "Idle_Torch_Loop", "previews/b3-quat-Idle_Torch_Loop.png", "0-30", "1-39",
         "Standing idle holding an object in front: one hand raised cupped at chest height, other at side. Torch prop itself is not in the staging render; hand pose only."),
    quat("quat-interact", "interact", "Interact", "previews/b3-quat-Interact.png", "0-48", "1-61",
         "Standing reach/press: leaning forward, both hands reaching forward-down as if using something at waist height."),
    quat("quat-jog", "jog", "Jog_Fwd_Loop", "previews/b3-quat-Jog_Fwd_Loop.png", "0-22", "1-29",
         "Jogging stride: forward lean, one leg back, arms pumping. Distinct from walk (Walk_Loop) and sprint (Sprint_Loop)."),
    quat("quat-jump-land", "jump-land", "Jump_Land", "previews/b3-quat-Jump_Land.png", "0-30", "1-39",
         "Landing crouch: knees bent deep, torso forward, arms down — the landing beat of a jump, not the launch."),
    quat("quat-jump", "jump", "Jump_Loop", "previews/b3-quat-Jump_Loop.png", "0-60", "1-76",
         "Jump loop mid-frame: tucked airborne pose, knees bent, arms spread. Launch (Jump_Start) and landing (Jump_Land) are wired separately."),
    quat("quat-jump-start", "jump-start", "Jump_Start", "previews/b3-quat-Jump_Start.png", "0-32", "1-41",
         "Jump launch: airborne, legs tucked under, arms swinging — the takeoff beat."),
    quat("quat-pickup", "pickup", "PickUp_Table", "previews/b3-quat-PickUp_Table.png", "0-20", "1-26",
         "Picking up from a table: standing, leaning, hands reaching forward-down to table height. Table prop not in the staging render."),
    quat("quat-attack-pistol-aim-down", "attack-pistol-aim", "Pistol_Aim_Down", "previews/b3-quat-Pistol_Aim_Down.png", "0-4", "1-6",
         "Static 4-frame pose (not a moving clip): head down, both hands held down-forward in a two-handed aim. Pistol prop not in the staging render; aim direction rests on hand/head pose plus the clip name."),
    quat("quat-attack-pistol-aim-neutral", "attack-pistol-aim", "Pistol_Aim_Neutral", "previews/b3-quat-Pistol_Aim_Neutral.png", "0-4", "1-6",
         "Static 4-frame pose: two-handed forward aim at chest height, head up. Pistol prop not in the staging render."),
    quat("quat-attack-pistol-aim-up", "attack-pistol-aim", "Pistol_Aim_Up", "previews/b3-quat-Pistol_Aim_Up.png", "0-4", "1-6",
         "Static 4-frame pose: both arms raised overhead in a two-handed upward aim. Pistol prop not in the staging render."),
    quat("quat-attack-pistol-idle", "attack-pistol-idle", "Pistol_Idle_Loop", "previews/b3-quat-Pistol_Idle_Loop.png", "0-40", "1-51",
         "Pistol ready idle: two-handed hold low at waist/chest, head down. Distinct from the aim poses (hands lower, no forward extension). Prop not in the staging render."),
    quat("quat-attack-pistol-reload", "attack-pistol-reload", "Pistol_Reload", "previews/b3-quat2-Pistol_Reload-0_25.png", "0-40", "1-51",
         "Reload: mid-frame and 0.75 read as hands together (indistinct), but 0.25 (this preview) shows the distinct reload beat — hands separated, one raised, one low, as if swapping a magazine. Verified on the 0.25 frame, not the mid-frame. Prop not in the staging render."),
    quat("quat-attack-punch-cross", "attack-punch", "Punch_Cross", "previews/b3-quat-Punch_Cross.png", "0-24", "1-31",
         "Cross punch: one arm fully extended forward, other fist at chin, fighting stance. Distinct from Punch_Jab (batch 1)."),
    quat("quat-guard-enter", "guard", "Punch_Enter", "previews/b3-quat-Punch_Enter.png", "0-20", "NO FBX TAKE",
         "Entry into a fighting guard: fists raised at face, stepping forward. This is a guard ENTRY, not a held guard (held guard is cmu-guard-13-17, the 13_17 trim) and NOT a prefight intro (no bow, entry, or taunt). glTF-mirror-only clip: UAL1_Standard.fbx has NO Punch_Enter take (45 FBX actions vs 46 glTF animations)."),
    quat("quat-push", "push", "Push_Loop", "previews/b3-quat-Push_Loop.png", "0-64", "1-81",
         "Pushing: leaning forward, both arms extended forward, legs braced — a two-handed push loop."),
    quat("quat-roll", "roll", "Roll", "previews/b3-quat-Roll.png", "0-35", "1-45",
         "Roll mid-frame: on the back, tucked, mid-tumble. In-place variant; Roll_RM is the root-motion twin."),
    quat("quat-roll-rm", "roll", "Roll_RM", "previews/b3-quat-Roll_RM.png", "0-35", "1-45",
         "Roll, root-motion variant: same tucked mid-roll pose as Roll at mid-frame; differs in root translation, not pose. Wired separately so the retarget pass can choose in-place vs travelling."),
    quat("quat-sit-enter", "sit-enter", "Sitting_Enter", "previews/b3-quat-Sitting_Enter.png", "0-31", "1-40",
         "Sitting down: bending to sit, knees bent, hands forward — the transition into Sitting_Idle_Loop, not the idle itself."),
    quat("quat-sit-exit", "sit-exit", "Sitting_Exit", "previews/b3-quat-Sitting_Exit.png", "0-24", "1-32",
         "Standing up from seated: rising, knees bent, hands on thighs — the transition out of Sitting_Idle_Loop."),
    quat("quat-talk-seated", "talk", "Sitting_Talking_Loop", "previews/b3-quat-Sitting_Talking_Loop.png", "0-70", "1-89",
         "Seated talking: seated, hands gesturing forward. Seated variant of talk (standing talk is Idle_Talking_Loop, batch 1)."),
    quat("quat-attack-spell-enter", "attack-spell-enter", "Spell_Simple_Enter", "previews/b3-quat2-Spell_Simple_Enter-0_75.png", "0-12", "1-17",
         "Entering a spell stance: 0.25 reads as neutral standing (hands at sides); 0.75 (this preview) arrives at the channelling pose, hands raised forward. Verified on the 0.75 arrival frame. No effect/projectile in the staging render."),
    quat("quat-attack-spell-exit", "attack-spell-exit", "Spell_Simple_Exit", "previews/b3-quat2-Spell_Simple_Exit-0_25.png", "0-10", "1-14",
         "Exiting a spell stance: 0.25 (this preview) is still in the channelling pose; 0.75 lowers the hands to neutral sides. Verified on the full arc (cast pose -> neutral), preview is the departure pose. No effect in the staging render."),
    quat("quat-attack-spell-idle", "attack-spell-idle", "Spell_Simple_Idle_Loop", "previews/b3-quat-Spell_Simple_Idle_Loop.png", "0-50", "1-64",
         "Spell idle: standing, both hands held forward cupped as if channelling/holding a spell. No effect in the staging render."),
    quat("quat-attack-spell-shoot", "attack-spell-shoot", "Spell_Simple_Shoot", "previews/b3-quat-Spell_Simple_Shoot.png", "0-12", "1-16",
         "Spell cast/shoot: both hands thrust forward, fingers together, in a casting release. No projectile/effect in the staging render."),
    quat("quat-swim", "swim", "Swim_Fwd_Loop", "previews/b3-quat-Swim_Fwd_Loop.png", "0-32", "1-41",
         "Swimming forward: prone horizontal, arms in stroke, legs kicking. No water in the staging render."),
    quat("quat-swim-idle", "swim-idle", "Swim_Idle_Loop", "previews/b3-quat-Swim_Idle_Loop.png", "0-80", "1-101",
         "Treading water: upright, arms out to the sides, legs below — the idle counterpart to Swim_Fwd_Loop. No water in the staging render."),
    quat("quat-attack-sword", "attack-sword", "Sword_Attack", "previews/b3-quat-Sword_Attack.png", "0-36", "1-47",
         "Sword slash: lunging, arm raised overhead swinging down in a downward slash. Blade prop not in the staging render; motion is the slash arc. In-place variant; Sword_Attack_RM is the root-motion twin."),
    quat("quat-attack-sword-rm", "attack-sword", "Sword_Attack_RM", "previews/b3-quat-Sword_Attack_RM.png", "0-36", "1-47",
         "Sword slash, root-motion variant: same overhead-slash lunge as Sword_Attack at mid-frame; differs in root translation, not pose."),
    quat("quat-attack-sword-idle", "attack-sword-idle", "Sword_Idle", "previews/b3-quat-Sword_Idle.png", "0-40", "1-51",
         "Sword idle: standing, one hand down at the side in a grip pose, head down. Blade prop not in the staging render."),
    quat("quat-walk-formal", "walk-formal", "Walk_Formal_Loop", "previews/b3-quat-Walk_Formal_Loop.png", "0-32", "1-41",
         "Formal walk: upright, stiff, arms at sides, one leg forward — a formal/stiff gait, distinct from the relaxed Walk_Loop."),
]
m["clips"].extend(new)

# --- 3. Vocabulary, pending, counts, batch3 block ---
new_actions = ["crouch", "crouch-walk", "jog", "jump", "jump-start", "jump-land", "roll",
               "swim", "swim-idle", "drive", "kneel", "push", "interact", "pickup",
               "sit-enter", "sit-exit", "idle-hold",
               "attack-pistol-aim", "attack-pistol-idle", "attack-pistol-reload",
               "attack-sword", "attack-sword-idle",
               "attack-spell-enter", "attack-spell-exit", "attack-spell-idle", "attack-spell-shoot",
               "walk-formal"]
for a in new_actions:
    if a not in m["action_vocabulary"]:
        m["action_vocabulary"].append(a)

for p in m["pending_not_wired"]:
    if p["action"] == "intro":
        p["reason"] = ("No intro-distinct segment found in batch 3 either. Batch 2 sampled 13_17 at frames 100/500/3236/4780 (stance/guard/punch, no entry/bow/taunt) and WH INDEX names no trim. Batch 3 checked the newly enumerated Quaternius entries for an intro read: Punch_Enter is a guard entry (fists up, stepping — wired as guard, not intro), Sitting_Enter/Spell_Simple_Enter are sit/cast transitions, and no clip shows a bow, walk-in, or taunt. Wiring an intro would still require inventing a segment, so intro stays unwired; the guard trim (3176-3296) remains the stance an intro would settle into.")

m["batch"] = "Stage 2 Batch 1 + Batch 2 + Batch 3"
n_png = len([f for f in os.listdir("previews") if f.endswith(".png")])
ver = {}
for c in m["clips"]:
    ver[c["verification"]] = ver.get(c["verification"], 0) + 1
m["counts"] = {"files_pulled": 44, "total_bytes": 75270025,
               "clips_wired": len(m["clips"]),
               "clips_verified_direct_preview": ver.get("verified-direct-preview", 0),
               "clips_verified_joint_render": ver.get("verified-joint-render", 0),
               "clips_partial_direct_preview": ver.get("partial-direct-preview", 0),
               "clips_family_verified": ver.get("family-verified", 0),
               "clips_not_visually_verified": ver.get("not-visually-verified", 0),
               "pending_actions": 2, "previews_rendered": n_png}
m["batch3"] = {
    "date": "2026-10-25",
    "files_pulled_new": 0,
    "files_pulled_new_list": [],
    "guardrails_applied_batch3": "Local staging only; no push, no work-clone git changes, no src/assets changes, sprites-bake/rigged untouched (not read or written). No new files pulled (glTF + UAL1 FBX already staged in batches 1-2); no file over 30 MB involved. No baked cape-jones GLBs, no roster/game-model GLBs, no T3/T7/teardown banks, no textures/music/arenas. Blender 4.2.3 verified present at ~/workspace/tools/blender-4.2.3-linux-x64 (persistent install from batch 2); no reinstall needed, nothing extracted into /tmp.",
    "item1_fbx_upgrades": ["fbx-attack-punch-144-13 -> verified-joint-render (frame 311 diag; side render also kept)",
                           "fbx-attack-punch-144-20 -> verified-joint-render (frame 308 SIDE; diag foreshortens, same camera lesson as batch 1/2)",
                           "fbx-attack-mixed-86-01 -> verified-joint-render (frame 587 punch in mixed sequence; 838 kick frame NOT claimed)",
                           "fbx-attack-mixed-86-06 -> verified-joint-render (frame 878 kick + frame 1505 double-arm strike)",
                           "Frame hunt: Blender per-frame forward-hand metric (hand position along the per-frame shoulder-line forward axis, not shoulder-hand distance — T-pose also maximises that distance) + foot height + leg extension."],
    "item2_quaternius_enumeration": {
        "fbx_actions": 45,
        "fbx_note": "UAL1_Standard.fbx imported in Blender 4.2.3 lists 45 actions (65-joint Armature) — NOT the 43 in UAL-CC0.json. Frame ranges are Blender 1-based at the FBX native rate (~30 fps; e.g. Idle_Loop 1-76 = 2.5 s). Full list in batch3 fbx_enumeration below.",
        "gltf_animations": 46,
        "gltf_note": "glTF mirror holds 46 animations; names match the FBX exactly PLUS Punch_Enter (glTF-only, no FBX take). 46 = 45 FBX + Punch_Enter. UAL-CC0.json's '43' is therefore stale/undercounted against both staged files, not a third set.",
        "wired_new": 36, "wired_before": 8,
        "not_wired": ["A_TPose — bind pose, not a clip (T-pose preview b3-quat-A_TPose.png).",
                      "Pistol_Shoot — at 0.2/0.5/0.8 all frames read as the same two-handed forward aim as Pistol_Aim_Neutral; no recoil or trigger motion distinguishes a shot without the prop/effect, so it stays unwired rather than duplicating an aim clip under a shoot name."],
        "verification_method": "Blender 4.2.3 headless renders of the glTF mannequin (mesh + joint spheres) via render_preview.py at mid-frame (0.5), plus second frames (0.25/0.75, or 0.2/0.8 for Pistol_Shoot) for Dance_Loop, Hit_Head, Pistol_Reload, Pistol_Shoot, Spell_Simple_Enter, Spell_Simple_Exit. Every newly wired clip was viewed by eye; clips whose only distinct read depended on an unseen prop are noted as pose-only in their notes.",
    },
    "fbx_enumeration": [
        ["A_TPose", "1-76"], ["Crouch_Fwd_Loop", "1-61"], ["Crouch_Idle_Loop", "1-89"],
        ["Dance_Loop", "1-31"], ["Death01", "1-73"], ["Driving_Loop", "1-51"],
        ["Fixing_Kneeling", "1-157"], ["Hit_Chest", "1-11"], ["Hit_Head", "1-14"],
        ["Idle_Loop", "1-76"], ["Idle_Talking_Loop", "1-89"], ["Idle_Torch_Loop", "1-39"],
        ["Interact", "1-61"], ["Jog_Fwd_Loop", "1-29"], ["Jump_Land", "1-39"],
        ["Jump_Loop", "1-76"], ["Jump_Start", "1-41"], ["PickUp_Table", "1-26"],
        ["Pistol_Aim_Down", "1-6"], ["Pistol_Aim_Neutral", "1-6"], ["Pistol_Aim_Up", "1-6"],
        ["Pistol_Idle_Loop", "1-51"], ["Pistol_Reload", "1-51"], ["Pistol_Shoot", "1-20"],
        ["Punch_Cross", "1-31"], ["Punch_Jab", "1-27"], ["Push_Loop", "1-81"],
        ["Roll", "1-45"], ["Roll_RM", "1-45"], ["Sitting_Enter", "1-40"],
        ["Sitting_Exit", "1-32"], ["Sitting_Idle_Loop", "1-51"], ["Sitting_Talking_Loop", "1-89"],
        ["Spell_Simple_Enter", "1-17"], ["Spell_Simple_Exit", "1-14"],
        ["Spell_Simple_Idle_Loop", "1-64"], ["Spell_Simple_Shoot", "1-16"],
        ["Sprint_Loop", "1-21"], ["Swim_Fwd_Loop", "1-41"], ["Swim_Idle_Loop", "1-101"],
        ["Sword_Attack", "1-47"], ["Sword_Attack_RM", "1-47"], ["Sword_Idle", "1-51"],
        ["Walk_Formal_Loop", "1-41"], ["Walk_Loop", "1-41"]],
    "item3_intro": "Stays unwired. See pending_not_wired intro reason (batch 3 checks added). No segment invented.",
    "item4_retarget_prep": "See RETARGET-NOTES.md in this dir and the manifest retarget_notes summary below. NO clip is claimed retargeted; every retarget_status stays 'pending'.",
    "scripts": ["update_manifest_batch3.py", "render_joint.py (reused)", "render_preview.py (reused)",
                "/tmp/b3_fbx_analyze.py, /tmp/b3_fbx_punch.py, /tmp/b3_fbx_list.py, /tmp/b3_quat.sh, /tmp/b3_second.sh (batch-3 scratch, in /tmp, not staging)"],
}
m["retarget_notes"] = {
    "doc": "western-heart-anims/RETARGET-NOTES.md (full per-clip tables + coordinator needs list)",
    "status": "PREP ONLY. No clip has been retargeted. All 73 wired clips keep retarget_status 'pending' until a render on the target rig proves otherwise.",
    "target": "WH-Canonical-22 (staging/lab/skeleton/canonical_skeleton.json: Root, Hips, Spine, Chest, Neck, Head, L/R Shoulder/Arm/ForeArm/Hand, L/R UpLeg/Leg/Foot/ToeBase; Mixamo-compatible names, Y-up, identity rest rotations)",
    "top10": ["quat-idle", "quat-walk", "quat-run", "quat-attack-punch", "quat-hit", "quat-faint",
              "cmu-attack-punch-14-01", "cmu-guard-13-17", "cmu-attack-front-kick-144-05", "fbx-attack-front-kick-144-05"],
    "coordinator_must_provide": [
        "Target rig files for Dorowani and Gabu (paths under sprites-bake/rigged/, confirmed by the rigging coordinator — this batch did not read that dir) + their bone-name lists.",
        "Whether those rigs use WH-Canonical-22 names exactly or another naming (e.g. GameRig) — if another naming, the full source-name -> target-name map.",
        "Spine collapse rule: Quaternius has 3 spine bones (DEF-spine.001/002/003) and cmu_to_wh maps CMU Spine/Spine1 to WH Spine1/Spine2, but Canonical-22 has only Spine + Chest. Coordinator rules which bones fold into Chest and which are dropped.",
        "Bind pose + rest-rotation convention of each target rig (Canonical-22 assumes identity rests in a Tekken stance; a T-pose rig with non-identity rests needs world-delta conversion, per the mixamo49 rest_note).",
        "Root-motion policy for Roll_RM / Sword_Attack_RM (keep travelling root vs bake in place).",
        "Finger/toe policy (WH-22 has no fingers; ToeBase is optional — drop, or map where the creature rig has them).",
        "Trim exports before retarget: guard = 13_17 frames 3176-3296 ONLY (whole file is boxing); mixed sequences 86_01/86_06/144_13/144_20 need clip_trim decisions (wired-clips.json: UNMAPPED).",
        "Output format + frame rate for retargeted clips (sources: CMU BVH 120 fps staged at 30, Quaternius glTF 24 fps, community FBX ~30 fps) and unit scale (glTF meters vs FBX/BVH units) into WH meters.",
        "A render on the target rig per clip before any clip may be called retargeted."],
}

# --- 4. Assertions: untouched entries byte-identical; upgraded differ only in 3 fields ---
assert len(m["clips"]) == 73, len(m["clips"])
for old, newc in zip(orig_clips, m["clips"][:37]):
    if old["id"] in upgrades:
        diff = {k for k in old if old[k] != newc[k]}
        assert diff <= {"verification", "preview", "notes"}, (old["id"], diff)
        assert newc["verification"] == "verified-joint-render" and newc["preview"] is not None
    else:
        assert old == newc, f"non-upgraded entry changed: {old['id']}"
json.dump(m, open(P, "w"), indent=1)
print("OK: clips", len(m["clips"]), "counts", m["counts"])
print("upgraded:", sorted(upgrades))
print("new quat clips:", len(new))
