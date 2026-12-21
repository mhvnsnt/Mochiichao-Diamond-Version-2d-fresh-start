#!/usr/bin/env python3
"""Batch 7: wire UAL2 Idle_No_Loop (the motion-proof batch 4 asked for).

Batch 4 left Idle_No_Loop unwired because stills alone show only a bowed
head, and said a motion-proof (head-yaw track) would be needed to wire it.
Batch 7 supplies that proof from two independent reads of the ALREADY
STAGED file (no new pull):
  1. glTF sampler read of staging-ual2 UAL2_Standard.glb: Head local
     rotation yaw oscillates +14.8deg -> -6.4deg, repeating ~2.5 cycles
     over keys ~14-38 of 76 (first ~1.25s of 2.5s), then static ~11deg.
     Controls on the same file are flat: Idle_Rail_Loop and Yes head-yaw
     range 0.6deg.
  2. Blender 4.2.3 facing-axis track (b7_probe_facing.py): the head's
     world Z-axis X-component swings +0.152 -> -0.223 -> +0.03 -> -0.244
     -> -0.224 -> +0.038 across Blender frames 10-30, while the
     Idle_Rail_Loop control stays at +0.139 constant. The head stays
     bowed through the shake (bone direction ~18deg off rest), which is
     why stills only ever showed a bowed head.
Eye-check renders (b4_render.py, front preset, same mesh render as batch 4):
  previews/b7-ual2-Idle_No_Loop-14-front.png (Blender frame 14, shake
  extreme) and previews/b7-ual2-Idle_No_Loop-20-front.png (frame 20).
  Honest limit, stated in the clip note: on the featureless mannequin
  head the twist does NOT read in any single still, so this clip is
  partial-direct-preview (same honesty rule as batch-3 Hit_Head and
  batch-4 Yes), NOT verified-direct-preview. The shake claim rests on
  the two tracks + the author's clip name, not on one frame.
Also refined, outcome unchanged: Pistol_Shoot pending reason now records
  the batch-7 sampler comparison (2-keyframe 0->0.625s drift to a
  near-identical pose, no recoil) plus re-read of the batch-3 renders.
No new file pulled, no push, no work-clone git changes, no src/assets
changes, sprites-bake/rigged untouched. All 125 pre-existing clips must
stay byte-identical (canonical-JSON comparison, as in prior batches).
"""
import json, os
from collections import Counter

P = "wiring-manifest.json"
m = json.load(open(P))

def canon(c):
    return json.dumps(c, sort_keys=True)

before = {c["id"]: canon(c) for c in m["clips"]}
assert len(before) == 125, len(before)
assert [p["action"] for p in m["pending_not_wired"]] == [
    "intro", "attack-kick (from 143_24)", "Pistol_Shoot", "Idle_No_Loop", "A_TPose"], \
    [p["action"] for p in m["pending_not_wired"]]

NEW_CLIP = {
    "id": "ual2-reaction-no",
    "characters": ["human-player", "human-npc"],
    "action": "reaction-no",
    "source_repo": "mhvnsnt/AshLane-prototype",
    "source_path": "public/motion/ual/UAL2_Standard.glb",
    "staged_path": "staging-ual2/public/motion/ual/UAL2_Standard.glb",
    "bytes": 7914300,
    "format": "GLB",
    "license": "CC0 1.0 (Quaternius Universal Animation Library, free standard set; AshLane-prototype/public/motion/ual/LICENSE.txt)",
    "clip_name": "Idle_No_Loop",
    "verification": "partial-direct-preview",
    "preview": "previews/b7-ual2-Idle_No_Loop-14-front.png",
    "retarget_status": "pending",
    "retarget_target": "WH-Canonical-22",
    "notes": ("BATCH 7: head-shake 'no', PARTIAL. The shake does NOT read in any "
              "single still on the featureless mannequin head (both b7 front renders "
              "show the same bowed-head standing pose, as did batch-4's stills), so "
              "this is partial, not verified-direct. Proof is the motion track, from "
              "two independent reads of the staged GLB: (1) glTF Head local-rotation "
              "yaw oscillates +14.8deg to -6.4deg, ~2.5 cycles over keys ~14-38 of 76 "
              "(first ~1.25s), then static; controls Idle_Rail_Loop/Yes yaw range "
              "0.6deg. (2) Blender facing-axis track (b7_probe_facing.py): head world "
              "Z-axis X-component swings +0.152/-0.223/+0.03/-0.244/-0.224/+0.038 over "
              "Blender frames 10-30, Rail control constant +0.139. Head stays bowed "
              "through the shake (bone direction ~18deg off rest), then returns to "
              "rest by frame 45; static hold ~frames 39-60. Trim to frames ~10-30 "
              "before single-gesture use; the full 0-60 clip is shake + hold. "
              "Second render previews/b7-ual2-Idle_No_Loop-20-front.png kept."),
    "frames": "0-60 (shake beat ~10-30; static hold ~39-60)",
}
assert os.path.exists(NEW_CLIP["staged_path"])
assert os.path.exists(NEW_CLIP["preview"])
assert os.path.exists("previews/b7-ual2-Idle_No_Loop-20-front.png")
assert os.path.exists("b7_probe_head.py") and os.path.exists("b7_probe_facing.py")

m["clips"].append(NEW_CLIP)
m["pending_not_wired"] = [p for p in m["pending_not_wired"] if p["action"] != "Idle_No_Loop"]
for p in m["pending_not_wired"]:
    if p["action"] == "Pistol_Shoot":
        p["reason"] += (" Batch 7 refinement (outcome unchanged): sampler-level "
            "comparison of the staged glTF shows Pistol_Shoot is NOT byte-identical "
            "to Pistol_Aim_Neutral -- it is a 2-keyframe 0->0.625s drift from the aim "
            "pose to a near-identical pose (max arm-node rotation diff ~0.12, root "
            "~0.01); re-read of the batch-3 renders at 0.2/0.8 confirms both frames "
            "are the same two-handed aim with no recoil or kickback. A slow "
            "near-identical drift is not a shoot beat without a prop/effect, so it "
            "stays unwired; no segment invented.")
if "reaction-no" not in m["action_vocabulary"]:
    m["action_vocabulary"].append("reaction-no")
m["batch"] = m["batch"] + " + Batch 7"
m["batch7"] = {
    "item1_idle_no_wired": "UAL2 Idle_No_Loop -> ual2-reaction-no (reaction-no), partial-direct-preview; batch-4's asked-for motion-proof supplied (glTF yaw track + Blender facing-axis track + flat controls). UAL2 now 42/43 wired; only A_TPose (bind pose) remains unwired from UAL2.",
    "item2_pistol_shoot_refined": "Pistol_Shoot stays pending; batch-7 sampler read refines 'reads identically' to '2-keyframe near-identical drift, no recoil' (see pending reason). No new staged file changes intro / 143_24-kick / A_TPose.",
    "item3_ual1_ual2_enumeration_recheck": "UAL1 glTF 46 animations: 44 wired, unwired = A_TPose + Pistol_Shoot only. UAL2 GLB 43 animations: 42 wired, unwired = A_TPose only. All 126 clips' staged files + verification previews exist on disk (0 missing).",
    "item4_retarget": "NOT attempted. All 126 clips retarget_status pending. sprites-bake/rigged/ not read, relied on, or touched.",
    "guardrails_applied_batch7": "Local staging only; no pull (Idle_No proof came from the already-staged UAL2 GLB); no push, no work-clone git changes, no src/assets changes. No Tekken-derived or unclear-origin file touched. Blender 4.2.3 at ~/workspace/tools/blender-4.2.3-linux-x64 (PATH blender absent; batch-4 path used).",
}
json.dump(m, open(P, "w"), indent=1)

# assertions (re-read, canonical comparison)
m2 = json.load(open(P))
after = {c["id"]: canon(c) for c in m2["clips"]}
assert len(after) == 126, len(after)
diff = [k for k in before if before[k] != after[k]]
assert not diff, diff
assert [p["action"] for p in m2["pending_not_wired"]] == [
    "intro", "attack-kick (from 143_24)", "Pistol_Shoot", "A_TPose"]
assert "reaction-no" in m2["action_vocabulary"]
assert all(c["retarget_status"] == "pending" for c in m2["clips"])
missing = [c["id"] for c in m2["clips"]
           if not os.path.exists(c["staged_path"]) or not os.path.exists(c["preview"])]
assert not missing, missing
print("OK clips", len(after), "untouched-identical", len(before), "new", "ual2-reaction-no")
print(Counter(c["verification"] for c in m2["clips"]))
print("distinct clip actions", len(set(c["action"] for c in m2["clips"])))
print("pending", [p["action"] for p in m2["pending_not_wired"]])
