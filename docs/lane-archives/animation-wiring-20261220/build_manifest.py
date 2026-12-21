#!/usr/bin/env python3
"""Build wiring-manifest.json for Stage 2 Batch 1 from staged files.
Only clips with a preview verdict (verified / partial / family-verified)
go in `clips`. Guard/intro/front-kick BVH takes go in `pending`.
Nothing here claims a retarget onto Dorowani/Gabu or onto WH-Canonical-22
has been performed: every clip is retarget-pending until a render on the
target rig proves it."""
import json, os
BASE = os.path.expanduser("~/workspace/mochiichao-work/western-heart-anims")
ST = os.path.join(BASE, "staging")
PV = "previews"

def clip(cid, chars, action, src, staged, fmt, lic, clip_name, ver, preview, notes, frames=None):
    d = {"id": cid, "characters": chars, "action": action, "source_repo": "mhvnsnt/western-heart",
         "source_path": src, "staged_path": "staging/" + staged, "bytes": os.path.getsize(os.path.join(ST, staged)),
         "format": fmt, "license": lic, "clip_name": clip_name, "verification": ver,
         "preview": (PV + "/" + preview) if preview else None, "retarget_status": "pending",
         "retarget_target": "WH-Canonical-22", "notes": notes}
    if frames: d["frames"] = frames
    return d

H = ["human-player", "human-npc"]
GLTF = "assets/free-pull-1/quaternius/gltf-animations/glTF/AnimationLibrary_Godot_Standard.gltf"
BVH = "assets/free-pull-1/cmu-mocap/fighting/%s.bvh"
FBX = "game/assets/anim/oss/community/%s.fbx"
CC0 = "CC0 1.0 (Quaternius Universal Animation Library, free standard set)"
CMU = "CMU Graphics Lab Motion Capture Database, free for commercial use per western-heart free-pull INVENTORY.md (NSF EIA-0196217 credit)"

clips = [
    clip("quat-idle", H, "idle", "assets/free-pull-1/quaternius/gltf-animations/glTF/AnimationLibrary_Godot_Standard.gltf", GLTF, "glTF", CC0, "Idle_Loop", "verified-direct-preview", "idle.png", "Standing idle, arms relaxed. glTF carries its own mesh in the render; retarget to WH-Canonical-22 still pending.", "0-60"),
    clip("quat-walk", H, "walk", "assets/free-pull-1/quaternius/gltf-animations/glTF/AnimationLibrary_Godot_Standard.gltf", GLTF, "glTF", CC0, "Walk_Loop", "verified-direct-preview", "walk.png", "Walk stride, one leg forward / one back.", "0-32"),
    clip("quat-run", H, "run", "assets/free-pull-1/quaternius/gltf-animations/glTF/AnimationLibrary_Godot_Standard.gltf", GLTF, "glTF", CC0, "Sprint_Loop", "verified-direct-preview", "run.png", "Forward-leaning sprint stride. Jog_Fwd_Loop not wired (not previewed).", "0-16"),
    clip("quat-talk", H, "talk", "assets/free-pull-1/quaternius/gltf-animations/glTF/AnimationLibrary_Godot_Standard.gltf", GLTF, "glTF", CC0, "Idle_Talking_Loop", "verified-direct-preview", "talk.png", "Hands raised, gesturing; distinct from idle.", "0-70"),
    clip("quat-sit", H, "sit", "assets/free-pull-1/quaternius/gltf-animations/glTF/AnimationLibrary_Godot_Standard.gltf", GLTF, "glTF", CC0, "Sitting_Idle_Loop", "verified-direct-preview", "sit.png", "Seated, knees bent, hands on thighs.", "0-40"),
    clip("quat-hit", H, "hit", "assets/free-pull-1/quaternius/gltf-animations/glTF/AnimationLibrary_Godot_Standard.gltf", GLTF, "glTF", CC0, "Hit_Chest", "partial-direct-preview", "hit.png", "Only a slight flinch/recoil at frame 4 of 8; present but subtle, not a dramatic hit reaction.", "0-8"),
    clip("quat-faint", H, "faint", "assets/free-pull-1/quaternius/gltf-animations/glTF/AnimationLibrary_Godot_Standard.gltf", GLTF, "glTF", CC0, "Death01", "verified-direct-preview", "faint.png", "Flat on back, arms out, at frame 45 of 57.", "0-57"),
    clip("quat-attack-punch", H, "attack-punch", "assets/free-pull-1/quaternius/gltf-animations/glTF/AnimationLibrary_Godot_Standard.gltf", GLTF, "glTF", CC0, "Punch_Jab", "verified-direct-preview", "attack-punch-quaternius.png", "Fists up in boxing guard, one fist forward at frame 12 of 20.", "0-20"),
    clip("cmu-attack-punch-14-01", H, "attack-punch", "assets/free-pull-1/cmu-mocap/fighting/14_01.bvh", BVH % "14_01", "BVH", CMU, "14_01 (Boxing)", "verified-direct-preview", "attack-punch.png", "One arm fully extended horizontally, other tucked; frame 4235 of 5595.", "1-5595"),
    clip("cmu-attack-punch-144-20", H, "attack-punch", "assets/free-pull-1/cmu-mocap/fighting/144_20.bvh", BVH % "144_20", "BVH", CMU, "144_20 (Punch sequence)", "family-verified", None, "Same punch family as 14_01 (verified); this take not individually previewed. wired-clips.json maps 28 moves to its FBX twin.", "1-2271"),
    clip("cmu-attack-punch-144-13", H, "attack-punch", "assets/free-pull-1/cmu-mocap/fighting/144_13.bvh", BVH % "144_13", "BVH", CMU, "144_13 (Punch sequence)", "family-verified", None, "Same punch family as 14_01 (verified); this take not individually previewed.", "1-1947"),
    clip("cmu-attack-karate-kick-135-11", H, "attack-karate-kick", "assets/free-pull-1/cmu-mocap/fighting/135_11.bvh", BVH % "135_11", "BVH", CMU, "135_11 (Karate, yoko-geri)", "verified-direct-preview", "attack-karate-kick.png", "Leg fully extended horizontally, body leaning; clear kick extension at frame 350 of 2447. This is the batch's verified kick representative.", "1-2447"),
    clip("cmu-attack-block-144-26", H, "attack-block", "assets/free-pull-1/cmu-mocap/fighting/144_26.bvh", BVH % "144_26", "BVH", CMU, "144_26 (Block)", "verified-direct-preview", "attack-block-14426.png", "Both feet planted wide, forearms up in front of torso, one forearm horizontal across; frame 1674 of 3348.", "1-3348"),
    clip("cmu-attack-block-144-07", H, "attack-block", "assets/free-pull-1/cmu-mocap/fighting/144_07.bvh", BVH % "144_07", "BVH", CMU, "144_07 (Block)", "verified-direct-preview", "attack-block-14407b.png", "Forearms crossed in front of torso, feet planted (one foot slightly lifted); frame 613 of 2449. Second block frame at 0.5 (attack-block.png) was less clean, so 144_26 is the preferred block.", "1-2449"),
    clip("cmu-attack-mixed-86-06", H, "attack-mixed", "assets/free-pull-1/cmu-mocap/fighting/86_06.bvh", BVH % "86_06", "BVH", CMU, "86_06 (Kicking / punching / knee)", "verified-direct-preview", "attack-mixed.png", "Knee raised in a knee-strike chamber, arms in fighting pose; frame 3777 of 9940. Long multi-move sequence: needs trimming before use as a single move.", "1-9940"),
    # community FBX bases: wired, but the one direct FBX render was disjointed
    clip("fbx-attack-punch-144-20", H, "attack-punch", "game/assets/anim/oss/community/144_20.fbx", FBX % "144_20", "FBX", CMU + " (community conversion; wired-clips.json: Punch_Sequence, retarget pending-gpu-retarget, clip_trim/hit_frame UNMAPPED)", "144_20.fbx", "not-visually-verified", None, "Blender FBX import of its 144_05 twin produced a disjointed stick figure (attack-front-kick-fbx.png), so NO FBX clip is claimed eye-verified. Motion verified via the BVH take of the same number; FBX itself needs a clean import/retarget pass.", None),
    clip("fbx-attack-punch-144-13", H, "attack-punch", "game/assets/anim/oss/community/144_13.fbx", FBX % "144_13", "FBX", CMU + " (community conversion; wired-clips.json: Left_Punch_Sequence001, retarget pending)", "144_13.fbx", "not-visually-verified", None, "See fbx-attack-punch-144-20 note; BVH counterpart take verified at family level.", None),
    clip("fbx-attack-mixed-86-01", H, "attack-mixed", "game/assets/anim/oss/community/86_01.fbx", FBX % "86_01", "FBX", CMU + " (community conversion; wired-clips.json: jumps kicks and punches, mixed sequence, trim required, retarget pending)", "86_01.fbx", "family-verified", None, "Mixed sequence, trim required; not individually previewed.", None),
    clip("fbx-attack-mixed-86-06", H, "attack-mixed", "game/assets/anim/oss/community/86_06.fbx", FBX % "86_06", "FBX", CMU + " (community conversion; wired-clips.json: knee kicking, mixed sequence, trim required, retarget pending)", "86_06.fbx", "family-verified", None, "BVH twin 86_06 directly previewed as attack-mixed; FBX itself not eye-verified.", None),
]

pending = [
    {"action": "guard", "characters": H, "source_path": "assets/free-pull-1/cmu-mocap/fighting/13_17.bvh", "staged_path": "staging/" + (BVH % "13_17"), "reason": "13_17 at 0.5 (previews/guard.png) reads as a leaning strike, not a guard hold. 13_17 is a boxing sequence, not a static guard; a guard hold must be isolated by trimming, not by whole-file mapping. Also the cape-jones guard source per SOURCES.md, so a trim hunt is queued, not a claim."},
    {"action": "intro", "characters": H, "source_path": "assets/free-pull-1/cmu-mocap/fighting/13_17.bvh", "staged_path": "staging/" + (BVH % "13_17"), "reason": "Same file as guard: prefight intro is a trimmed segment of the 13_17 boxing sequence, not the whole file. No intro segment was isolated and previewed in this batch."},
    {"action": "attack-front-kick", "characters": H, "source_path": "assets/free-pull-1/cmu-mocap/fighting/144_05.bvh + 144_09.bvh", "staged_path": "staging/" + (BVH % "144_05") + " and staging/" + (BVH % "144_09"), "reason": "Sampled frames read as knee chamber / fighting stance, not kick extension: 144_05 at 0.287 (attack-front-kick.png), 0.32 (fk-14405-032.png); 144_09 at 0.58 (attack-front-kick-14409.png), 0.62 (fk-14409-062.png). Foot-height apex search picked chamber frames. Next batch needs a knee-angle / leg-extension frame hunt. Kick coverage in this batch comes from verified attack-karate-kick (135_11)."},
    {"action": "wave", "characters": H, "source_path": "cape-jones motion only (CMU 13_26, via mhvnsnt/cape-jones repo)", "staged_path": None, "reason": "No wave clip exists in western-heart as a candidate file: the wave motion is a cape-jones baked GLB (RESTRICTED, T7-Alisa rig) whose CMU source (13_26) lives in the separate cape-jones repo, not western-heart. Queued: pull 13_26 BVH from cape-jones and re-retarget, never pull the baked GLB."},
    {"action": "reaction-anger / reaction-laugh", "characters": H, "source_path": "cape-jones motion only (CMU 18_10 / 13_14)", "staged_path": None, "reason": "Same as wave: reactions exist only as cape-jones baked GLBs (RESTRICTED) in western-heart; their CMU sources live in the cape-jones repo. Queued for a cape-jones motion re-retarget, not a baked-file pull."},
    {"action": "attack-front-kick (FBX)", "characters": H, "source_path": "game/assets/anim/oss/community/144_05.fbx + 144_09.fbx", "staged_path": "staging/game/assets/anim/oss/community/144_05.fbx", "reason": "FBX front-kick entries removed from wired clips: direct Blender preview of 144_05.fbx was disjointed (attack-front-kick-fbx.png, torso detached from legs) and the BVH twins are also pending-frame-hunt. Not wired until a clean FBX import/retarget render proves the motion."},
    {"action": "attack-spin / attack-spin-kick / attack-jump-kick", "characters": H, "source_path": "game/assets/anim/oss/community/144_28.fbx, 88_06.fbx, 90_05.fbx", "staged_path": "staging/game/assets/anim/oss/community/144_28.fbx", "reason": "No preview was rendered for the spin / spin-kick / jump-kick families in this batch (only wired-clips.json descriptions exist), so these FBX bases are NOT wired. Queued for a preview render in the next batch before wiring."},
]

manifest = {
    "format": "mochiichao-wiring-manifest/1",
    "batch": "Stage 2 Batch 1",
    "date": "2026-10-25",
    "source_repo": "mhvnsnt/western-heart",
    "staging_dir": "western-heart-anims/staging (mirrors repo subpaths)",
    "authority": "western-heart-anims/INVENTORY.md §5 pull order and status rules; unknown origin defaults to RESTRICTED",
    "guardrails_applied": "No baked cape-jones GLBs, no roster/game-model GLBs, no T3/T7/teardown banks, no WWF/WMXIX/Urban Reign banks, no arena/stage assets, no textures, no music. No repo clone. No file over 30 MB pulled (largest pulled: UAL1_Standard.fbx 24,908,124 bytes). No push, no work-clone git changes, no src/assets changes, sprites-bake/rigged untouched.",
    "characters": {
        "human-player": "Generic human player slot (NOT a named roster creature)",
        "human-npc": "Generic human NPC slot (NOT a named roster creature)",
    },
    "action_vocabulary": ["idle", "walk", "run", "guard", "attack-<name>", "hit", "faint", "intro", "reaction-<name>", "talk", "wave", "sit"],
    "bone_mapping": {
        "target_skeleton": "WH-Canonical-22 (lab/skeleton/canonical_skeleton.json, 22 bones, Mixamo-compatible names, Y-up)",
        "cmu_to_wh": "staging/tools/anim-retarget/bone_maps/cmu_to_wh.json (CMU LowerBack/Spine/Spine1 -> WH Spine/Spine1/Spine2; fingers and hip-joint helpers dropped)",
        "mixamo_to_wh": "staging/tools/anim-retarget/bone_maps/mixamo_to_wh.json (52-bone, strips mixamo: prefix)",
        "retarget_maps": "staging/lab/skeleton/retarget_maps.json",
        "note": "These maps are the documented retarget path (tools/anim-retarget/retarget_rot.py, the cape-jones-proven path). No retarget was performed in this batch.",
    },
    "retarget_pending_creatures": {
        "dorowani": "NOT wired. No Dorowani/Gabu clip is claimed retargeted. Humanoid clips are retarget-pending to Dorowani/Gabu until the rigging coordinator (owner of sprites-bake/rigged/) confirms their skeleton matches WH-Canonical-22 and a render on the creature rig proves it.",
        "gabu": "NOT wired. Same as Dorowani.",
    },
    "index_files_pulled": [
        "staging/anims/show/INDEX.json (slot->CMU source map; baked arrays stale per inventory)",
        "staging/anims/show/CLIP-INDEX.json (6 planned scenes)",
        "staging/anims/show/cape-jones/SOURCES.md (CMU credit + T7-Alisa rig note; the reason the baked GLBs stay RESTRICTED)",
        "staging/moveset-library/animations/UAL-CC0.json (86-clip CC0 map; UAL2 lives in AshLane-prototype, not western-heart, and was NOT pulled)",
        "staging/game/assets/anim/oss/community/wired-clips.json (55-move map, all retarget_status=pending-gpu-retarget, clip_trim/hit_frame UNMAPPED)",
    ],
    "library_files_pulled": [
        "staging/assets/free-pull-1/quaternius/animations/UAL1_Standard.fbx (24,908,124 bytes; library file, clips enumerated via its glTF mirror, not individually previewed)",
        "staging/assets/free-pull-1/quaternius/gltf-animations/glTF/AnimationLibrary_Godot_Standard.gltf + .bin (46 animations incl. A_TPose; the 8 previewed Quaternius clips are named in `clips`)",
    ],
    "clips": clips,
    "pending_not_wired": pending,
    "restricted_skipped": [
        "anims/show/cape-jones/*.glb (12 baked GLBs, T7-Alisa-derived rig; motion is CMU but the files stay RESTRICTED)",
        "moveset-library/animations/ANIMATION-INDEX.json (RESTRICTED: its indexed clips are overwhelmingly commercial)",
        "moveset-library/animations/WMXIX-CLIP-INDEX.json (RESTRICTED: WWE WrestleMania XIX)",
        "moveset-library/animations/OWNER-MOTION-BANK.json + owner-motion-bank/ (75 files, Mixamo account-holder terms, not open redistribution)",
        "game/assets/anim/oss/cyborgx/stance.glb (RESTRICTED, same 211,388-byte class as cape-jones bakes)",
        "game/assets/anim/made/ (5 MADE JSONs, T3-derived ADAPTs)",
        "game/assets/anim/t3/ + assets/anim/t3/ (779 T3 JSONs), game/assets/anim/t7/ (MOTA banks, clips UNRESOLVED)",
        "teardown/wwf-no-mercy/, teardown/wmxix/, teardown/urban-reign/, teardown/tekken3/, teardown/tekken6/ (all commercial banks)",
        "roster/*/ + game/assets/models/ (250 + 64 GLBs, commercial/unstated origin), all textures, music, arena/stage assets",
    ],
    "counts": {
        "files_pulled": 34,
        "total_bytes": 62493442,
        "clips_wired": len(clips),
        "clips_verified_direct_preview": sum(1 for c in clips if c["verification"] == "verified-direct-preview"),
        "clips_partial_direct_preview": sum(1 for c in clips if c["verification"] == "partial-direct-preview"),
        "clips_family_verified": sum(1 for c in clips if c["verification"] == "family-verified"),
        "clips_not_visually_verified": sum(1 for c in clips if c["verification"] == "not-visually-verified"),
        "pending_actions": len(pending),
        "previews_rendered": len([f for f in os.listdir(os.path.join(BASE, PV)) if f.endswith(".png")]),
    },
}
with open(os.path.join(BASE, "wiring-manifest.json"), "w") as f:
    json.dump(manifest, f, indent=1)
print("clips:", len(clips), "pending:", len(pending))
print("verified:", manifest["counts"]["clips_verified_direct_preview"], "partial:", manifest["counts"]["clips_partial_direct_preview"], "family:", manifest["counts"]["clips_family_verified"], "not-visual:", manifest["counts"]["clips_not_visually_verified"])
