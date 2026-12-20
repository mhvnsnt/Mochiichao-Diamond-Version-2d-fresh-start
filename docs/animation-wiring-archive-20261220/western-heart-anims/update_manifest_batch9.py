#!/usr/bin/env python3
"""Batch 9: wire Quaternius Pistol_Shoot as the 128th clip.
Fresh sampler proof (b9_gltf_probe.py) overturns the batch-7 pending reason:
Pistol_Shoot is a 16-keyframe 0-0.625s recoil impulse, not a 2-keyframe drift.
No new file pulled (source glTF already staged). Local staging only.
Usage: python3 update_manifest_batch9.py
"""
import json

PATH = "wiring-manifest.json"
m = json.load(open(PATH))

assert len(m["clips"]) == 127, len(m["clips"])
assert len(m["pending_not_wired"]) == 4, len(m["pending_not_wired"])
assert m["counts"]["clips_wired"] == 127
assert m["counts"]["pending_actions"] == 4
assert not any(c["id"] == "quat-attack-pistol-shoot" for c in m["clips"])
assert any(p["action"] == "Pistol_Shoot" for p in m["pending_not_wired"])

new_clip = {
    "id": "quat-attack-pistol-shoot",
    "characters": ["human-player", "human-npc"],
    "action": "attack-pistol-shoot",
    "source_repo": "mhvnsnt/western-heart",
    "source_path": "assets/free-pull-1/quaternius/gltf-animations/glTF/AnimationLibrary_Godot_Standard.gltf",
    "staged_path": "staging/assets/free-pull-1/quaternius/gltf-animations/glTF/AnimationLibrary_Godot_Standard.gltf",
    "bytes": 2459987,
    "format": "glTF",
    "license": "CC0 1.0 (Quaternius Universal Animation Library, free standard set)",
    "clip_name": "Pistol_Shoot",
    "verification": "verified-fk-stick-render",
    "preview": "previews/b9-quat-Pistol_Shoot-0042.png",
    "retarget_status": "pending",
    "retarget_target": "WH-Canonical-22",
    "notes": "BATCH 9: genuine recoil beat, overturns the batch-7 '2-keyframe drift, no recoil' pending reason (that read compared endpoints only). Fresh sampler proof from the staged glTF (b9_gltf_probe.py): Pistol_Shoot is 159 channels, 0-0.625s; 8 rotation channels carry 16 keys at 24fps (nodes DEF-head, DEF-hand/forearm/upper_arm.L, DEF-hand/forearm/upper_arm/shoulder.R); all other channels are 2-key and identical to Pistol_Aim_Neutral. Peak excursion vs Aim_Neutral at t=0.0417 (1 frame in): forearm.R 21.15 deg, forearm.L 17.33 deg, hand.R 12.24 deg (peak t=0.2083), upper_arm.R 11.29 deg, shoulder.R 10.71 deg, upper_arm.L 10.46 deg, hand.L 10.00 deg, head 6.38 deg (peak t=0.125). Hands pull back ~5cm (Z 0.374->0.322 R, 0.333->0.281 L) and return to the aim pose by t=0.625. Eye-check on 4 pure-Python FK stick renders (b9_fk_render.py, no Blender on this VM): peak t=0.0417 shows the arms snapped back/up from the two-handed aim; t=0.0, t=0.625 and the Aim_Neutral control all read as the same two-handed forward aim. Honest limit: recoil is arms+head only; torso, hips and legs are static, and the pistol prop is not in the staging render.",
    "frames": "0-15",
}
m["clips"].append(new_clip)

m["pending_not_wired"] = [
    p for p in m["pending_not_wired"] if p["action"] != "Pistol_Shoot"
]
assert len(m["pending_not_wired"]) == 3

if "attack-pistol-shoot" not in m["action_vocabulary"]:
    m["action_vocabulary"].append("attack-pistol-shoot")

m["counts"]["clips_wired"] = 128
m["counts"]["clips_verified_fk_stick_render"] = 2
m["counts"]["pending_actions"] = 3
m["counts"]["previews_rendered"] = 209

m["batch9"] = {
    "date": "2026-11-24",
    "upstream_relist": "6 candidate dirs via GitHub Contents API; 62/62 entries identical to the 2661 land baseline (md5 624099ff); western-heart head moved ebfd81e1 -> a130bdf4 (PR #1855, Land Urban Reign, 2026-11-24T06:05:12Z) with zero candidate-dir changes; fresh-start head unchanged 9d97e909",
    "files_pulled_new": 0,
    "files_pulled_new_list": [],
    "bytes_pulled_new": 0,
    "clips_wired_new": 1,
    "clips_wired_new_list": ["quat-attack-pistol-shoot"],
    "previews_rendered_new": [
        "previews/b9-quat-Pistol_Shoot-0042.png",
        "previews/b9-quat-Pistol_Shoot-0000.png",
        "previews/b9-quat-Pistol_Shoot-0625.png",
        "previews/b9-quat-Pistol_Aim_Neutral-0000.png",
    ],
    "pending_correction": "Pistol_Shoot pending reason overturned: batch-7 '2-keyframe drift, no recoil' came from an endpoint-only comparison; fresh full-sampler proof shows a 16-keyframe 0-0.625s recoil impulse (peak t=0.0417). Pistol_Shoot removed from pending_not_wired; pending drops 4 -> 3 (intro, attack-kick (143_24), A_TPose).",
    "guardrails_applied_batch9": "Local staging only; no new file pulled (source glTF already staged); no push, no work-clone git changes, no src/assets changes, sprites-bake/rigged untouched; Quaternius CC0 open origin only (no Tekken-derived material).",
}

with open(PATH, "w") as f:
    json.dump(m, f, indent=1)
    f.write("\n")
print("clips:", len(m["clips"]), "pending:", len(m["pending_not_wired"]),
      "vocab:", len(m["action_vocabulary"]))
print("counts:", json.dumps(m["counts"]))
