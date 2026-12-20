#!/usr/bin/env python3
"""Stage 2 Batch 4 manifest update. Extends wiring-manifest.json; does NOT
rewrite batch-1/2/3 clip entries except the two family-verified BVH upgrades
(cmu-attack-punch-144-20, cmu-attack-punch-144-13). Asserts every other
pre-existing clip entry is byte-identical (canonical JSON) after the edit."""
import json, hashlib, copy
P = "wiring-manifest.json"
m = json.load(open(P))
def canon(e): return hashlib.sha256(json.dumps(e, sort_keys=True).encode()).hexdigest()
before = {c["id"]: canon(c) for c in m["clips"]}
assert len(before) == 73, len(before)
UPGRADED = {"cmu-attack-punch-144-20", "cmu-attack-punch-144-13"}

for c in m["clips"]:
    if c["id"] == "cmu-attack-punch-144-20":
        c["verification"] = "verified-direct-preview"
        c["preview"] = "previews/b4-cmu-14420-971-side.png"
        c["notes"] = ("BATCH 4 UPGRADE: verified-direct-preview on its OWN BVH renders (not the FBX twin). "
          "Arm-extension hunt (right-arm peaks, frame 0 T-pose ignored): frame 971 (Blender frame; hunt index 970) "
          "side render shows one arm fully extended forward horizontally, other hand tucked at chest, fighting stance "
          "(right-arm shoulder-hand 9.9, reach 10.8). Diag render b4-cmu-14420-971.png also kept. "
          "Was family-verified in batches 1-3. retarget_status still pending.")
    if c["id"] == "cmu-attack-punch-144-13":
        c["verification"] = "verified-direct-preview"
        c["preview"] = "previews/b4-cmu-14413-855-side.png"
        c["notes"] = ("BATCH 4 UPGRADE: verified-direct-preview on its OWN BVH renders (not the FBX twin). "
          "Arm-extension hunt (left-arm peaks, frame 0 T-pose ignored): frame 855 (Blender frame; hunt index 854) "
          "side render shows one arm fully extended forward horizontally, other arm bent up, fighting stance "
          "(left-arm shoulder-hand 9.3, reach 11.1). Diag render b4-cmu-14413-855.png reads as guard-ish (arms bent, "
          "hand near face), so the SIDE render is the verification frame, same camera lesson as batch 1/2 kicks. "
          "Was family-verified in batches 1-3. retarget_status still pending.")

SRC = "mhvnsnt/AshLane-prototype"
STAGED = "staging-ual2/public/motion/ual/UAL2_Standard.glb"
LIC = "CC0 1.0 (Quaternius Universal Animation Library, free standard set; AshLane-prototype/public/motion/ual/LICENSE.txt)"
def ual2(cid, action, clip_name, preview, frames, notes, verification="verified-direct-preview"):
    return {"id": cid, "characters": ["human-player", "human-npc"], "action": action,
      "source_repo": SRC, "source_path": "public/motion/ual/UAL2_Standard.glb", "staged_path": STAGED,
      "bytes": 7914300, "format": "GLB", "license": LIC, "clip_name": clip_name,
      "verification": verification, "preview": preview, "retarget_status": "pending",
      "retarget_target": "WH-Canonical-22", "notes": notes, "frames": frames}
V = "verified-direct-preview"
new = [
 ual2("ual2-chest-open","interact-chest","Chest_Open","previews/b4-ual2-Chest_Open.png","0-32",
   "Bent-over reach to a low chest: torso bent, both hands down at knee height. Chest prop itself is not in the staging render; pose + clip name only."),
 ual2("ual2-climb","climb","ClimbUp_1m","previews/b4-ual2-ClimbUp_1m.png","0-16",
   "Climbing scramble: crouched, one arm reaching up, legs in a climb step."),
 ual2("ual2-consume","consume","Consume","previews/b4-ual2-Consume.png","0-32",
   "Eat/drink pose: standing, both hands raised to the mouth."),
 ual2("ual2-farm-harvest","farm-harvest","Farm_Harvest","previews/b4-ual2-Farm_Harvest.png","0-60",
   "Harvest bend: deep forward bend, hands down pulling at ground level."),
 ual2("ual2-farm-plant","farm-plant","Farm_PlantSeed","previews/b4-ual2-Farm_PlantSeed.png","0-66",
   "Planting reach: bent over, one hand down toward the ground, other arm back."),
 ual2("ual2-farm-water","farm-water","Farm_Watering","previews/b4-ual2-Farm_Watering.png","0-91",
   "Standing lean, right arm held out down-forward in a watering sway across mid/0.25/0.75 (previews/b4-ual2-Farm_Watering-0_25.png, -0_75.png); can prop absent, so the watering read is partial, not a clean distinct proof.", "partial-direct-preview"),
 ual2("ual2-hit-knockback","hit-knockback","Hit_Knockback","previews/b4-ual2-Hit_Knockback.png","0-20",
   "Knocked flat on the back, legs up: a knockback fall, distinct from the Death01 faint and the Hit_Chest flinch."),
 ual2("ual2-idle-foldarms","idle-foldarms","Idle_FoldArms_Loop","previews/b4-ual2-Idle_FoldArms_Loop.png","0-60",
   "Standing idle, arms folded across the chest."),
 ual2("ual2-idle-lantern","idle-lantern","Idle_Lantern_Loop","previews/b4-ual2-Idle_Lantern_Loop.png","0-60",
   "Standing idle holding a lantern forward at chest height: one hand raised cupped forward, other at side. Lantern prop itself is not in the staging render; hand pose only (same honesty note as batch-3 Idle_Torch)."),
 ual2("ual2-call","call","Idle_Rail_Call","previews/b4-ual2-Idle_Rail_Call.png","0-60",
   "Beckoning/call gesture: leaning forward, one hand raised waving/calling. A call gesture, NOT an intro (no walk-in, bow, or taunt)."),
 ual2("ual2-idle-lean","idle-lean","Idle_Rail_Loop","previews/b4-ual2-Idle_Rail_Loop.png","0-60",
   "Leaning idle: torso forward, both hands down together in front as if on a rail. Rail prop absent; lean pose only."),
 ual2("ual2-shield-break","shield-break","Idle_Shield_Break","previews/b4-ual2-Idle_Shield_Break-0_25.png","0-25",
   "Shield-break stagger verified on the 0.25 frame: arms flung wide, torso leaning back. Mid reads as a one-arm-forward recoil and 0.75 as arms coming back to guard (previews/b4-ual2-Idle_Shield_Break-0_75.png); 0.25 is the verification frame."),
 ual2("ual2-idle-shield","idle-shield","Idle_Shield_Loop","previews/b4-ual2-Idle_Shield_Loop.png","0-60",
   "Shield idle: standing, both hands forward at waist/chest in a shield-hold pose. Shield prop absent; hand pose only."),
 ual2("ual2-talk-phone","talk-phone","Idle_TalkingPhone_Loop","previews/b4-ual2-Idle_TalkingPhone_Loop.png","0-70",
   "Phone talk: one hand up at the ear, other hand at the chest. Distinct from quat-talk (both hands gesturing)."),
 ual2("ual2-rise","rise","LayToIdle","previews/b4-ual2-LayToIdle.png","0-36",
   "Rise transition: mid-frame rising from the ground, one hand on the floor, legs bent. A transition, like sit-enter, not a held pose."),
 ual2("ual2-attack-hook","attack-hook","Melee_Hook","previews/b4-ual2-Melee_Hook-0_75.png","0-11",
   "Hook swing verified on the 0.75 frame: torso twisted, one arm extended forward in a hook arc, other arm back, lunging. Mid was a crouched guard chamber and 0.25 a fist-up windup (previews/b4-ual2-Melee_Hook-0_25.png); 0.75 is the verification frame."),
 ual2("ual2-attack-hook-recover","attack-hook-recover","Melee_Hook_Rec","previews/b4-ual2-Melee_Hook_Rec.png","0-14",
   "Hook recovery segment: standing, arms swinging down/out after the swing. A recovery, not a full attack; use after Melee_Hook, not standalone."),
 ual2("ual2-idle-ninja","idle-ninja","NinjaJump_Idle_Loop","previews/b4-ual2-NinjaJump_Idle_Loop.png","0-48",
   "Crouched ninja ready stance: deep crouch, one arm extended sideways, one leg raised bent."),
 ual2("ual2-jump-land-ninja","jump-land","NinjaJump_Land","previews/b4-ual2-NinjaJump_Land.png","0-30",
   "Ninja landing crouch: knees bent, torso forward, arms down. Second jump-land clip (batch-3 Jump_Land is the plain variant); clip_name distinguishes."),
 ual2("ual2-jump-start-ninja","jump-start","NinjaJump_Start","previews/b4-ual2-NinjaJump_Start.png","0-23",
   "Ninja jump launch: airborne, one leg extended back, arms out. Second jump-start clip (batch-3 Jump_Start is the plain variant)."),
 ual2("ual2-throw","throw","OverhandThrow","previews/b4-ual2-OverhandThrow.png","0-32",
   "Overhand throw follow-through: torso bent, one arm swung down-forward, other up-back."),
 ual2("ual2-shield-dash","shield-dash","Shield_Dash","previews/b4-ual2-Shield_Dash.png","0-26",
   "Shield dash: leaning forward sprint with the shield arm forward. Shield prop absent; arm pose + lean only."),
 ual2("ual2-attack-shield-bash","attack-shield-bash","Shield_OneShot","previews/b4-ual2-Shield_OneShot.png","0-20",
   "Shield bash one-shot: standing, both hands thrust forward in a push/bash. Shield prop absent; two-handed forward thrust is the read."),
 ual2("ual2-slide-exit","slide-exit","Slide_Exit","previews/b4-ual2-Slide_Exit.png","0-12",
   "Slide exit: seated low, legs forward, one hand on the ground, rising out of the slide."),
 ual2("ual2-slide","slide","Slide_Loop","previews/b4-ual2-Slide_Loop.png","0-48",
   "Slide loop: low sliding pose, legs forward, torso leaning back, arms out."),
 ual2("ual2-slide-start","slide-start","Slide_Start","previews/b4-ual2-Slide_Start.png","0-20",
   "Slide start: low lunge/slide initiation, legs extended forward."),
 ual2("ual2-guard-sword","guard-sword","Sword_Block","previews/b4-ual2-Sword_Block.png","0-29",
   "Sword block stance: knees bent, one arm forward-down, other arm back. Sword prop absent; guard arm pose only."),
 ual2("ual2-attack-sword-dash","attack-sword-dash","Sword_Dash","previews/b4-ual2-Sword_Dash.png","0-37",
   "Sword dash lunge: deep lunge, one arm thrust down-forward, other up-back."),
 ual2("ual2-attack-sword-heavy","attack-sword-heavy","Sword_Heavy_Combo","previews/b4-ual2-Sword_Heavy_Combo.png","0-104",
   "Heavy sword combo swing turn at mid-frame: torso twisted, arms in a swing follow-through. A combo sequence (104 frames); needs a trim before single-move use. Sword prop absent."),
 ual2("ual2-attack-sword-a","attack-sword","Sword_Regular_A","previews/b4-ual2-Sword_Regular_A.png","0-10",
   "Sword swing down-stroke: wide stance, one arm swung down-forward across the body. Third attack-sword clip (batch-3 Sword_Attack + Sword_Attack_RM are the others); clip_name distinguishes."),
 ual2("ual2-attack-sword-a-recover","attack-sword-recover","Sword_Regular_A_Rec","previews/b4-ual2-Sword_Regular_A_Rec.png","0-23",
   "Sword A recovery segment: standing, one arm extended forward-down settling after the swing. A recovery, not a full attack."),
 ual2("ual2-attack-sword-b","attack-sword","Sword_Regular_B","previews/b4-ual2-Sword_Regular_B.png","0-12",
   "Sword thrust/lunge swing: deep lunge, one arm thrust forward, other down-back. Fourth attack-sword clip."),
 ual2("ual2-attack-sword-b-recover","attack-sword-recover","Sword_Regular_B_Rec","previews/b4-ual2-Sword_Regular_B_Rec.png","0-24",
   "Sword B recovery segment: crouched, arms swinging down after the swing. A recovery, not a full attack."),
 ual2("ual2-attack-sword-c","attack-sword","Sword_Regular_C","previews/b4-ual2-Sword_Regular_C.png","0-48",
   "Sword high swing arc: torso twisted, one arm raised high back, other forward-down. Fifth attack-sword clip."),
 ual2("ual2-attack-sword-combo","attack-sword-combo","Sword_Regular_Combo","previews/b4-ual2-Sword_Regular_Combo.png","0-72",
   "Sword regular combo swing arc at mid-frame: wide stance, one arm up high, other down-forward. A combo sequence (72 frames); needs a trim before single-move use."),
 ual2("ual2-farm-chop","farm-chop","TreeChopping_Loop","previews/b4-ual2-TreeChopping_Loop-0_75.png","0-23",
   "Tree-chopping verified on the 0.75 frame: one arm raised high overhead (axe windup), other down at the waist; 0.25 is the down-swing (previews/b4-ual2-TreeChopping_Loop-0_25.png). Mid alone read as a generic standing swing setup, so 0.75 is the verification frame. Axe prop absent."),
 ual2("ual2-walk-carry","walk-carry","Walk_Carry_Loop","previews/b4-ual2-Walk_Carry_Loop.png","0-48",
   "Carry walk: mid-stride, both hands forward cupped as if carrying. Carried object absent; hand pose + stride only."),
 ual2("ual2-reaction-yes","reaction-yes","Yes","previews/b4-ual2-Yes-0_25.png","0-60",
   "Yes nod, PARTIAL: the read rests on head-pitch change across frames (upright + hand forward at 0.25, this preview; bowed at mid/0.75, previews/b4-ual2-Yes.png, b4-ual2-Yes-0_75.png), not on any single clean frame. Same honesty rule as batch-3 Hit_Head.", "partial-direct-preview"),
 ual2("ual2-idle-zombie","idle-zombie","Zombie_Idle_Loop","previews/b4-ual2-Zombie_Idle_Loop.png","0-32",
   "Zombie idle: hunched, head down, arms dangling."),
 ual2("ual2-attack-zombie-scratch","attack-zombie-scratch","Zombie_Scratch","previews/b4-ual2-Zombie_Scratch.png","0-43",
   "Zombie scratch swipe: torso twisted, one arm reaching down-forward, other up-back, lunging legs."),
 ual2("ual2-walk-zombie","walk-zombie","Zombie_Walk_Fwd_Loop","previews/b4-ual2-Zombie_Walk_Fwd_Loop.png","0-32",
   "Zombie walk: hunched shambling stride, arms forward-down."),
]
assert len(new) == 41, len(new)
m["clips"].extend(new)
m["batch"] = "Stage 2 Batch 1 + Batch 2 + Batch 3 + Batch 4"
for w in ["interact-chest","climb","consume","farm-harvest","farm-plant","farm-water","hit-knockback",
  "idle-foldarms","idle-lantern","call","idle-lean","shield-break","idle-shield","talk-phone","rise",
  "attack-hook","attack-hook-recover","idle-ninja","throw","shield-dash","attack-shield-bash",
  "slide","slide-start","slide-exit","guard-sword","attack-sword-dash","attack-sword-heavy",
  "attack-sword-recover","attack-sword-combo","farm-chop","walk-carry","reaction-yes",
  "idle-zombie","attack-zombie-scratch","walk-zombie"]:
    if w not in m["action_vocabulary"]: m["action_vocabulary"].append(w)
m["library_files_pulled"].append(
  "staging-ual2/public/motion/ual/UAL2_Standard.glb (7,914,300 bytes; Quaternius UAL2, CC0, 43 animations incl. A_TPose; 41 wired in batch 4, A_TPose + Idle_No_Loop not wired) + LICENSE.txt (124 bytes)")
m["index_files_pulled"] = [s.replace("UAL2 lives in AshLane-prototype, not western-heart, and was NOT pulled",
  "UAL2 pulled in batch 4 from AshLane-prototype (see library_files_pulled)") for s in m["index_files_pulled"]]
m["restricted_skipped"].append(
  "game/assets/anim/oss/cyborgx/stance.glb (batch 4 re-check: dir holds ONLY stance.glb, 211,388 bytes, no per-file provenance; same size class as the cape-jones cyborg-x bakes, so it stays RESTRICTED (motion: candidate) per INVENTORY.md \u00a71D \u2014 NOT pulled)")
m["counts"] = {"files_pulled": 46, "total_bytes": 83184449, "clips_wired": 114,
  "clips_verified_direct_preview": 101, "clips_verified_joint_render": 9,
  "clips_partial_direct_preview": 4, "clips_family_verified": 0,
  "clips_not_visually_verified": 0, "pending_actions": 2, "previews_rendered": 182}
# pending reasons: append batch-4 checks
for p in m["pending_not_wired"]:
    if p["action"] == "intro":
        p["reason"] += (" Batch 4 checked the newly pulled UAL2 set (43 animations) for an intro read: "
          "Idle_Rail_Call is a beckoning/call gesture (wired as call, not intro), LayToIdle is a rise transition, "
          "and no clip shows a bow, walk-in, or taunt. Intro still unwired; no segment invented.")
    if p["action"] == "attack-kick (from 143_24)":
        p["reason"] += (" Batch 4 adds no new kick source: UAL2's 43 animations contain no kick (melee hook, sword, shield, slide, zombie scratch only, by clip name + mid-frame read).")
m["batch4"] = {"date": "2026-10-25", "files_pulled_new": 2,
  "files_pulled_new_list": ["staging-ual2/public/motion/ual/UAL2_Standard.glb (7,914,300)",
    "staging-ual2/public/motion/ual/LICENSE.txt (124)"],
  "bytes_pulled_new": 7914424,
  "guardrails_applied_batch4": "Local staging only; no push, no work-clone git changes, no src/assets changes, sprites-bake/rigged untouched (not read or written). No baked cape-jones GLBs, no roster/game-model GLBs, no T3/T7/teardown banks, no textures/music/arenas. No file over 30 MB (largest new: UAL2_Standard.glb 7,914,300). Blender 4.2.3 verified present at ~/workspace/tools/blender-4.2.3-linux-x64; nothing extracted into /tmp. UAL2 pulled via GitHub Contents API (custom.github-api surrogate, api.github.com only) from mhvnsnt/AshLane-prototype, bytes via public download_url.",
  "item1_cmu_bvh_upgrades": ["cmu-attack-punch-144-20 -> verified-direct-preview (frame 971 SIDE; diag also kept)",
    "cmu-attack-punch-144-13 -> verified-direct-preview (frame 855 SIDE; diag reads guard-ish, side is the verification frame)",
    "Frame hunt: per-arm shoulder-hand distance + forward reach, frame 0 T-pose excluded (it maximises shoulder-hand distance for both arms)."],
  "item2_survey": ["UAL2 pointer in UAL-CC0.json -> PULLED (AshLane-prototype/public/motion/ual/UAL2_Standard.glb, CC0, 43 animations, 7,914,300 bytes < 30 MB)",
    "Other free-pull-1 sets -> NONE: cmu-mocap holds only the 16 fighting BVHs (all already staged); quaternius holds only the already-staged libraries; ambientcg = textures only; kenney = audio/particles (no clip sets); tk-fighting-game = a submodule pointer, not an in-repo clip set, provenance unestablished -> not pulled",
    "oss/cyborgx stance -> LEFT RESTRICTED: dir holds only stance.glb (211,388 bytes) with no per-file provenance; same size class as the cape-jones cyborg-x bakes (T7-Alisa-derived rig pipeline) -> RESTRICTED (motion: candidate), not pulled",
    "Quaternius part GLBs (8, CC0) -> NOT pulled: they are meshes, not clips, and the batch guardrail excludes model GLBs; they remain a possible later character-body input, not a clip wire"],
  "item2_ual2_enumeration": "GLB JSON chunk lists 43 animations; Blender import lists 43 actions (Clip_root names, 52-pose-bone 'root' armature, mixamorig: node names). 41 wired (39 verified-direct-preview + 2 partial: Farm_Watering, Yes). NOT wired: A_TPose (bind pose, like UAL1) and Idle_No_Loop (all three stills show the same bowed head; no shake beat visible in stills, so no 'no' claim is made on stills alone).",
  "item3_intro_and_14324_kick": "Both stay unwired (see pending_not_wired batch-4 notes). No segment invented.",
  "item4_retarget": "NOT attempted. All 114 clips retarget_status pending. RETARGET-NOTES.md batch-4 appendix added (UAL2 = mixamo-named family, same spine problem). sprites-bake/rigged/ not read, relied on, or touched."}
m["batch4_not_wired"] = [
  {"clip_name": "A_TPose (UAL2)", "source": "staging-ual2/public/motion/ual/UAL2_Standard.glb", "reason": "Bind pose, not a clip (same as UAL1 A_TPose in batch 3)."},
  {"clip_name": "Idle_No_Loop (UAL2)", "source": "staging-ual2/public/motion/ual/UAL2_Standard.glb", "reason": "Mid/0.25/0.75 stills all show the same bowed-head standing pose; no head-shake beat is visible in stills, so 'no' is not claimed on stills alone. Motion-proof (e.g. head-yaw track) would be needed to wire it."}]
m["retarget_notes"]["status"] = "PREP ONLY. No clip has been retargeted. All 114 wired clips keep retarget_status 'pending' until a render on the target rig proves otherwise."
json.dump(m, open(P, "w"), indent=1)
# assertion
m2 = json.load(open(P))
after = {c["id"]: canon(c) for c in m2["clips"]}
assert len(after) == 114
diff = [k for k in before if k not in UPGRADED and before[k] != after[k]]
assert not diff, diff
changed = [k for k in UPGRADED if before[k] != after[k]]
print("OK clips", len(after), "upgraded-changed", changed, "untouched-identical", len(before)-len(UPGRADED))
from collections import Counter
print(Counter(c["verification"] for c in m2["clips"]))
print("actions", len(set(c["action"] for c in m2["clips"])))
