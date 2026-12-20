#!/usr/bin/env python3
"""Stage 2 Batch 2 manifest extension. Appends clips, replaces the pending
list, updates counts/vocabulary. Asserts the 19 batch-1 clip entries are
byte-identical before writing (extend, never rewrite batch-1 entries)."""
import json, copy, os

P = os.path.expanduser("~/workspace/mochiichao-work/western-heart-anims/wiring-manifest.json")
m = json.load(open(P))
orig_clips = copy.deepcopy(m["clips"])
assert len(orig_clips) == 19, len(orig_clips)
orig_ids = [c["id"] for c in orig_clips]

CMU = "CMU Graphics Lab Motion Capture Database, free for commercial use per western-heart free-pull INVENTORY.md (NSF EIA-0196217 credit)"
CH = ["human-player", "human-npc"]
WH = "mhvnsnt/western-heart"
CJ = "mhvnsnt/cape-jones"

def clip(cid, action, repo, src, staged, nbytes, fmt, lic, name, ver, prev, notes, frames):
    return {"id": cid, "characters": CH, "action": action, "source_repo": repo,
            "source_path": src, "staged_path": staged, "bytes": nbytes, "format": fmt,
            "license": lic, "clip_name": name, "verification": ver, "preview": prev,
            "retarget_status": "pending", "retarget_target": "WH-Canonical-22",
            "notes": notes, "frames": frames}

new = [
    clip("cmu-attack-front-kick-144-05", "attack-front-kick", WH,
         "assets/free-pull-1/cmu-mocap/fighting/144_05.bvh",
         "staging/assets/free-pull-1/cmu-mocap/fighting/144_05.bvh", 2115639, "BVH", CMU,
         "144_05 (Front kick)", "verified-direct-preview", "previews/b2-fk-14405-802-side.png",
         "Leg straight, extended up-forward, foot above head height; standing leg planted. Batch 1 read this frame as a knee chamber because the kick points at the batch-1 camera and foreshortens; the side view (render_frame2.py, preset side) resolves it as extension. Batch-1 frame number was the same (0.287 of 2787 = frame 802).",
         "1-2787 (preview 802)"),
    clip("cmu-attack-front-kick-144-09", "attack-front-kick", WH,
         "assets/free-pull-1/cmu-mocap/fighting/144_09.bvh",
         "staging/assets/free-pull-1/cmu-mocap/fighting/144_09.bvh", 2572011, "BVH", CMU,
         "144_09 (Front kick)", "verified-direct-preview", "previews/b2-fk-14409-1960-side.png",
         "Leg fully straight, extended up-forward, foot high; standing leg planted. Side view resolves the batch-1 chamber read (same foreshortening cause as 144_05).",
         "1-3383 (preview 1960)"),
    clip("cmu-guard-13-17", "guard", WH,
         "assets/free-pull-1/cmu-mocap/fighting/13_17.bvh",
         "staging/assets/free-pull-1/cmu-mocap/fighting/13_17.bvh", 3675245, "BVH", CMU,
         "13_17 (Boxing) TRIMMED guard hold", "verified-direct-preview", "previews/b2-guard-1317-3236.png",
         "TRIM, NOT WHOLE FILE: low-motion window 3176-3296 (mean joint speed 0.10, hands ~2 units below head = face height), preview frame 3236 shows feet planted, fists up in front of face/chest, torso upright. The whole 13_17 file is a boxing sequence and must NOT be used as guard. Also the cape-jones guard source per SOURCES.md.",
         "3176-3296 TRIM (preview 3236)"),
    clip("cmu-attack-front-kick-135-04", "attack-front-kick", WH,
         "assets/free-pull-1/cmu-mocap/fighting/135_04.bvh",
         "staging/assets/free-pull-1/cmu-mocap/fighting/135_04.bvh", 994158, "BVH", CMU,
         "135_04 (Karate, mae-geri)", "verified-direct-preview", "previews/b2-kick-13504-582-side.png",
         "Mae-geri front kick: leg extended horizontally forward, foot at hip height, standing leg planted. Second apex at frame 812 (right leg, up-forward diagonal, preview b2-kick-13504-812-side.png).",
         "1-1317 (preview 582; second apex 812)"),
    clip("cmu-attack-roundhouse-kick-135-07", "attack-roundhouse-kick", WH,
         "assets/free-pull-1/cmu-mocap/fighting/135_07.bvh",
         "staging/assets/free-pull-1/cmu-mocap/fighting/135_07.bvh", 1119538, "BVH", CMU,
         "135_07 (Karate, mawashi-geri)", "verified-direct-preview", "previews/b2-kick-13507-443-side.png",
         "Mawashi-geri roundhouse: leg fully straight, extended up-forward (foot 27.5 units high, knee 180 deg at apex). Second apex at frame 773 (right leg, preview b2-kick-13507-773-side.png).",
         "1-1473 (preview 443; second apex 773)"),
    clip("cmu-attack-punch-17-10", "attack-punch", WH,
         "assets/free-pull-1/cmu-mocap/fighting/17_10.bvh",
         "staging/assets/free-pull-1/cmu-mocap/fighting/17_10.bvh", 2106429, "BVH", CMU,
         "17_10 (Boxing)", "verified-direct-preview", "previews/b2-punch-1710-2160.png",
         "One arm fully extended horizontally, other bent; feet in fighting stance. Right-arm extension peak (ext 0.967, reach 12.0).",
         "1-2784 (preview 2160)"),
    clip("cmu-attack-punch-143-23", "attack-punch", WH,
         "assets/free-pull-1/cmu-mocap/fighting/143_23.bvh",
         "staging/assets/free-pull-1/cmu-mocap/fighting/143_23.bvh", 621290, "BVH", CMU,
         "143_23 (Punching / kicking)", "verified-direct-preview", "previews/b2-punch-14323-227.png",
         "Arm fully extended horizontally at frame 227 (left-arm ext 0.986); second punch at 694 (right arm, preview b2-punch-14323-694.png). NOTE: this take's feet never leave the ground (max foot height 0.7 units over 815 frames) — it is punching only, despite the inventory's 'punching/kicking' label; no kick is wired from it. Mid-frame 407 reads as a fighting stance, not a punch.",
         "1-815 (preview 227; second punch 694)"),
    clip("cmu-attack-punch-135-09", "attack-punch", WH,
         "assets/free-pull-1/cmu-mocap/fighting/135_09.bvh",
         "staging/assets/free-pull-1/cmu-mocap/fighting/135_09.bvh", 1629354, "BVH", CMU,
         "135_09 (Karate, oi-zuki)", "verified-direct-preview", "previews/b2-punch-13509-984.png",
         "Oi-zuki lunge punch: arm extended forward, lunge stance, other arm bent. Preview 984; frame 522 also reads as a punch (preview b2-punch-13509-522.png).",
         "1-2151 (preview 984; also 522)"),
    clip("cmu-attack-knee-143-24", "attack-knee", WH,
         "assets/free-pull-1/cmu-mocap/fighting/143_24.bvh",
         "staging/assets/free-pull-1/cmu-mocap/fighting/143_24.bvh", 761432, "BVH", CMU,
         "143_24 (Punching / kicking)", "verified-direct-preview", "previews/b2-kick-14324-295-side.png",
         "Knee raise, NOT a full extension: thigh forward, knee bent, foot at mid height (max foot height 15.8 units, knee ~85 deg at peak). The second leg event at frame 621 reads as a low extended leg in a leaning pose, not a clean kick apex (preview b2-kick-14324-621-side.png), so no kick is wired from this take — only the knee.",
         "1-1006 (preview 295)"),
    clip("cmu-dance-lambada", "dance", WH,
         "tools/anim-retarget/mocap/cmu_55_02_lambada_loop.bvh",
         "staging/tools/anim-retarget/mocap/cmu_55_02_lambada_loop.bvh", 58629, "BVH", CMU,
         "cmu_55_02_lambada_loop", "verified-direct-preview", "previews/b2-dance-lambada-36.png",
         "Dance loop: arms wide (one raised), stepping legs, hips in a dance step. 72-frame loop at 24 fps (frame time 0.0417), mid-frame 36. New action word 'dance' (social/NPC use, not combat).",
         "1-72 (preview 36)"),
    clip("cj-wave-13-26", "wave", CJ,
         "3d-assets/animation/mocap-cmu/13_26.bvh",
         "staging-cape-jones/3d-assets/animation/mocap-cmu/13_26.bvh", 2288964, "BVH", CMU,
         "13_26 (cape-jones motion)", "verified-direct-preview", "previews/b2-wave-1326-1350.png",
         "MOTION ONLY from cape-jones: the baked cape-jones wave.glb was NEVER pulled (RESTRICTED, T7-Alisa-derived rig). Raised-arm greeting pose at frame 1350 (between hand peaks 1291/1377, hand near head height). Slot mapping: western-heart anims/show/INDEX.json wave <- cape-jones 13_26.bvh, corroborated by SOURCES.md.",
         "1-3029 (preview 1350)"),
    clip("cj-reaction-anger-18-10", "reaction-anger", CJ,
         "3d-assets/animation/mocap-cmu/18_10.bvh",
         "staging-cape-jones/3d-assets/animation/mocap-cmu/18_10.bvh", 1371839, "BVH", CMU,
         "18_10 (cape-jones motion)", "verified-direct-preview", "previews/b2-anger-1810-1522.png",
         "MOTION ONLY from cape-jones; baked react_anger.glb never pulled (RESTRICTED). Agitated wide-arm gesture at frame 1522: arms thrown out, one hand raised near face, wide stance. Honest limit: a stick figure has no face, so 'anger' rests on this gesture plus the WH INDEX react_anger <- 18_10 slot mapping, not on a facial read.",
         "1-1806 (preview 1522)"),
    clip("cj-reaction-laugh-13-14", "reaction-laugh", CJ,
         "3d-assets/animation/mocap-cmu/13_14.bvh",
         "staging-cape-jones/3d-assets/animation/mocap-cmu/13_14.bvh", 1824950, "BVH", CMU,
         "13_14 (cape-jones motion)", "verified-direct-preview", "previews/b2-laugh-1314-1168.png",
         "MOTION ONLY from cape-jones; baked react_laugh.glb never pulled (RESTRICTED). Arms-up exuberant gesture at frame 1168 (left hand above head height), head tilted; frame 901 is a hand-speed burst (preview b2-laugh-1314-901.png). 'Laugh' rests on this gesture plus the WH INDEX react_laugh <- 13_14 slot mapping (no facial read on a stick figure).",
         "1-2425 (preview 1168; also 901)"),
    clip("fbx-attack-front-kick-144-05", "attack-front-kick", WH,
         "game/assets/anim/oss/community/144_05.fbx",
         "staging/game/assets/anim/oss/community/144_05.fbx", 400012, "FBX", CMU + " (community conversion; wired-clips.json: kick base, clip_trim/hit_frame UNMAPPED)",
         "144_05.fbx", "verified-joint-render", "previews/b2-fbxjoint-14405-146-side.png",
         "JOINT RENDER, not head->tail: the FBX skeleton stores hip/abdomen/neck/buttock bones with use_connect=False and rest offsets that do not meet (rest: hip tail z=98.26 vs abdomen head z=105.49), so a head->tail stick render draws a torso/leg gap (diagnostic preview b2-fbx-14405-348.png). That is a file-layout property, NOT an import-setting issue (default import, scale/axis correct; leg/arm chains are connected in pose) and NOT a bad conversion (rotations intact: right-foot height peaks 136-141 units at frames 146/202). Side joint render at 146 shows the leg extended up-forward, nearly straight, foot high; second apex 202 (preview b2-fbxjoint-14405-202-side.png). BVH twin 144_05 is separately wired as cmu-attack-front-kick-144-05; this FBX entry is NOT claimed verified on the BVH twin — it has its own joint render.",
         "1-697 (preview 146; second apex 202)"),
    clip("fbx-attack-front-kick-144-09", "attack-front-kick", WH,
         "game/assets/anim/oss/community/144_09.fbx",
         "staging/game/assets/anim/oss/community/144_09.fbx", 454956, "FBX", CMU + " (community conversion; wired-clips.json: kick base, clip_trim/hit_frame UNMAPPED)",
         "144_09.fbx", "verified-joint-render", "previews/b2-fbxjoint-14409-491-side.png",
         "JOINT RENDER (same FBX rest-gap cause as 144_05; see that entry). Raised-leg extension peak: frame 491, ext 0.995, foot 144.7 units high; side joint render shows the leg fully straight, extended up-forward. BVH twin 144_09 is separately wired; this entry stands on its own joint render.",
         "1-846 (preview 491)"),
    clip("fbx-attack-spin-144-28", "attack-spin", WH,
         "game/assets/anim/oss/community/144_28.fbx",
         "staging/game/assets/anim/oss/community/144_28.fbx", 345324, "FBX", CMU + " (community conversion; wired-clips.json: Right_Spin_reach, clip_trim/hit_frame UNMAPPED)",
         "144_28.fbx", "verified-joint-render", "previews/b2-fbxjoint-14428-91.png",
         "JOINT RENDER (same FBX rest-gap cause; see fbx-attack-front-kick-144-05). Spin evidence is numeric + visual: hip yaw swings repeatedly to 90-125 deg (peaks frame 91 at 125 deg, frame 151 at 97 deg) with the right foot lifting to ~18 units; joint render at 91 shows the torso twisted with one arm reaching out. Frame 200 reads as a neutral transition pose (preview b2-fbxjoint-14428-mid.png) and is NOT the verification frame.",
         "1-572 (preview 91, hip yaw 125 deg)"),
    clip("fbx-attack-spin-kick-88-06", "attack-spin-kick", WH,
         "game/assets/anim/oss/community/88_06.fbx",
         "staging/game/assets/anim/oss/community/88_06.fbx", 111612, "FBX", CMU + " (community conversion; wired-clips.json: jump and spin kick, clip_trim/hit_frame UNMAPPED)",
         "88_06.fbx", "verified-joint-render", "previews/b2-fbxjoint-8806-21.png",
         "JOINT RENDER (same FBX rest-gap cause; see fbx-attack-front-kick-144-05). Airborne spin kick at frame 21 of only 58: body rotated ~90 deg, one leg extended straight up, both feet off the ground (left foot 170.2 units high, right foot 88.9 at frame 16-21). Frame 16 is a spin-transition pose (preview b2-fbxjoint-8806-16.png). Covers both the spin-kick and jump-kick pending actions in one clip; wired as attack-spin-kick with the jump evidence in this note.",
         "1-58 (preview 21; also 16)"),
    clip("fbx-attack-jump-kick-90-05", "attack-jump-kick", WH,
         "game/assets/anim/oss/community/90_05.fbx",
         "staging/game/assets/anim/oss/community/90_05.fbx", 144508, "FBX", CMU + " (community conversion; wired-clips.json: kick moves incl. Falcon's Perch / Longleap, clip_trim/hit_frame UNMAPPED)",
         "90_05.fbx", "verified-joint-render", "previews/b2-fbxjoint-9005-71.png",
         "JOINT RENDER (same FBX rest-gap cause; see fbx-attack-front-kick-144-05). Airborne kick at frame 71 of 129: kicked leg extended forward, both feet off the ground (left foot 154.9, right foot 73.8 units high), hip yaw swinging through the move (peak 162 deg at frame 66). Frame 66 is a mid-swing kick (preview b2-fbxjoint-9005-66.png).",
         "1-129 (preview 71; also 66)"),
]

m["clips"] = orig_clips + new
assert [c["id"] for c in m["clips"][:19]] == orig_ids
assert m["clips"][:19] == orig_clips

m["batch"] = "Stage 2 Batch 1 + Batch 2"
m["prior_batch"] = "Stage 2 Batch 1 (19 clips, unchanged above)"
m["staging_dir_cape_jones"] = "western-heart-anims/staging-cape-jones (cape-jones motion BVHs ONLY; no baked GLBs, no other cape-jones files)"
m["batch2"] = {
    "date": "2026-10-25",
    "files_pulled_new": 10,
    "files_pulled_new_list": [
        "staging/assets/free-pull-1/cmu-mocap/fighting/17_10.bvh (2,106,429)",
        "staging/assets/free-pull-1/cmu-mocap/fighting/143_23.bvh (621,290)",
        "staging/assets/free-pull-1/cmu-mocap/fighting/143_24.bvh (761,432)",
        "staging/assets/free-pull-1/cmu-mocap/fighting/135_04.bvh (994,158)",
        "staging/assets/free-pull-1/cmu-mocap/fighting/135_07.bvh (1,119,538)",
        "staging/assets/free-pull-1/cmu-mocap/fighting/135_09.bvh (1,629,354)",
        "staging/tools/anim-retarget/mocap/cmu_55_02_lambada_loop.bvh (58,629)",
        "staging-cape-jones/3d-assets/animation/mocap-cmu/13_26.bvh (2,288,964)",
        "staging-cape-jones/3d-assets/animation/mocap-cmu/18_10.bvh (1,371,839)",
        "staging-cape-jones/3d-assets/animation/mocap-cmu/13_14.bvh (1,824,950)",
    ],
    "bytes_pulled_new": 12776583,
    "guardrails_applied_batch2": "Local staging only; no push, no work-clone git changes, no src/assets changes, sprites-bake/rigged untouched. No baked cape-jones GLBs, no roster/game-model GLBs, no T3/T7/teardown banks, no textures/music/arenas. No file over 30 MB (largest new: 13_26.bvh 2,288,964). Blender 4.2.3 reinstalled to ~/workspace/tools/blender-4.2.3-linux-x64 (the batch-1 install was ephemeral; /tmp is a 512 MB tmpfs and overflowed on the 351 MB tarball, which is why the first extraction died at 168 MB).",
    "method_notes": [
        "BVH frame hunts used a pure-Python FK script (analyze_bvh.py): leg extension ratio + foot height + reach for kicks, arm extension ratio for punches, 120-frame low-motion windows + hand height for the guard hold.",
        "CAMERA LESSON (corrects batch 1): the batch-1 diag camera sits on the -Y side, so kicks aimed at it foreshorten and read as chambers. Batch 2 verifies kicks with a side camera (render_frame2.py preset 'side', camera on +X, TRACK_TO up_axis UP_Y — UP_Z aims a Blender camera straight up/down and renders blank, two such renders were deleted). Batch-1 front-kick 'chamber' frames were the true apexes all along (144_05 frame 802, 144_09 frame 1960).",
        "FBX diagnosis: default Blender FBX import is correct (scale/axis fine); the 'disjointed' look is the file's own skeleton layout (hip/abdomen/neck/buttock use_connect=False, rest offsets do not meet) plus a head->tail stick renderer. Fixed by a joint-to-joint renderer (render_joint.py); FBX clips wired from it carry verification=verified-joint-render, distinct from verified-direct-preview.",
        "Cape-jones motions were pulled ONLY as .bvh files from mhvnsnt/cape-jones 3d-assets/animation/mocap-cmu/ via the GitHub API (pull_batch2.py); the dir listing was read first (14 BVHs + MANIFEST.md) and only 13_26/18_10/13_14 were fetched. No GLB was listed, fetched, or opened.",
    ],
    "scripts": ["pull_batch2.py", "analyze_bvh.py", "render_frame2.py", "render_joint.py", "update_manifest_batch2.py"],
}

m["pending_not_wired"] = [
    {
        "action": "intro",
        "characters": CH,
        "source_path": "assets/free-pull-1/cmu-mocap/fighting/13_17.bvh",
        "staged_path": "staging/assets/free-pull-1/cmu-mocap/fighting/13_17.bvh",
        "reason": "No intro-distinct segment found in batch 2 either. 13_17 is continuous boxing: sampled frames 100 (stepping, arms up), 500 (wide fighting stance, arms in guard), 3236 (guard hold, now wired as guard), and 4780 (extended-arm strike pose) all read as stance/guard/punch, none as an entry, bow, or taunt intro. Western-heart's own INDEX.json calls prefight_intro a 'fight stance/intro clip' without identifying a trim. Wiring an intro would require inventing a segment, so intro stays unwired; the guard trim (3176-3296) is the stance an intro would settle into.",
    },
    {
        "action": "attack-kick (from 143_24)",
        "characters": CH,
        "source_path": "assets/free-pull-1/cmu-mocap/fighting/143_24.bvh",
        "staged_path": "staging/assets/free-pull-1/cmu-mocap/fighting/143_24.bvh",
        "reason": "143_24 is wired as attack-knee (frame 295), not as a kick: its left-leg peak is a knee raise (foot 15.8 units, knee ~85 deg) and its right-leg event at 621 reads as a low extended leg in a leaning pose, not a clean kick apex. No kick clip is claimed from this take.",
    },
]

for extra in ["attack-roundhouse-kick", "attack-knee", "attack-spin", "attack-spin-kick", "attack-jump-kick", "dance"]:
    if extra not in m["action_vocabulary"]:
        m["action_vocabulary"].append(extra)

m["counts"] = {
    "files_pulled": 44,
    "total_bytes": 75270025,
    "clips_wired": 37,
    "clips_verified_direct_preview": 25,
    "clips_verified_joint_render": 5,
    "clips_partial_direct_preview": 1,
    "clips_family_verified": 4,
    "clips_not_visually_verified": 2,
    "pending_actions": 2,
    "previews_rendered": 55,
}
m["counts_note"] = "previews_rendered counts every PNG kept under previews/ (20 batch-1 + 35 batch-2, including diagnostic frames such as the 13_17 intro/tail samples and the FBX head->tail diagnostic). Clips wired in batch 2: 18 (13 verified-direct-preview + 5 verified-joint-render). Batch-1 clip entries (first 19) are unchanged."

with open(P, "w") as f:
    json.dump(m, f, indent=1)
print("OK clips:", len(m["clips"]), "pending:", len(m["pending_not_wired"]))
print("batch-1 unchanged:", m["clips"][:19] == orig_clips)
