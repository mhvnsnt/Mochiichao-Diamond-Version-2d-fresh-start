#!/usr/bin/env python3
"""Stage 2 Batch 5 manifest update. Extends wiring-manifest.json; does NOT
rewrite batch-1..4 clip entries (no upgrades in batch 5). Asserts every
pre-existing clip entry is byte-identical (canonical JSON) after the edit.
Appends the batch-5 cape-jones clips + a batch5 summary block, updates
`batch`, `counts`, and `pending_not_wired` (intro + 143_24-kick stay pending,
with the batch-5 check appended to the intro reason)."""
import json, hashlib
P = "wiring-manifest.json"
m = json.load(open(P))
def canon(e): return hashlib.sha256(json.dumps(e, sort_keys=True).encode()).hexdigest()
before = {c["id"]: canon(c) for c in m["clips"]}
assert len(before) == 114, len(before)

SRC = "mhvnsnt/cape-jones"
LIC = "CMU Graphics Lab Motion Capture Database, free for commercial use per western-heart free-pull INVENTORY.md (NSF EIA-0196217 credit)"
def cj(cid, action, take, size, preview, frames, notes, verification="verified-direct-preview"):
    return {"id": cid, "characters": ["human-player", "human-npc"], "action": action,
      "source_repo": SRC, "source_path": f"3d-assets/animation/mocap-cmu/{take}.bvh",
      "staged_path": f"staging-cape-jones/3d-assets/animation/mocap-cmu/{take}.bvh",
      "bytes": size, "format": "BVH", "license": LIC, "clip_name": f"{take} (cape-jones motion)",
      "verification": verification, "preview": preview, "retarget_status": "pending",
      "retarget_target": "WH-Canonical-22", "notes": notes, "frames": frames}

new = [
 cj("cj-walk-02-01", "walk", "02_01", 260091, "previews/b5-walk-0201-173-side.png", "1-344",
   "MOTION ONLY from cape-jones; baked walk.glb never pulled (RESTRICTED). Mid-stride walk at Blender frame 173 (side): one leg forward, one back, arms swinging. Slot mapping: WH anims/show/INDEX.json walk <- cape-jones 02_01.bvh."),
 cj("cj-walk-07-01", "walk", "07_01", 241649, "previews/b5-walk-0701-159-side.png", "1-317",
   "MOTION ONLY from cape-jones; baked walk.glb never pulled (RESTRICTED). Mid-stride walk at Blender frame 159 (side): one leg forward, one back. Second walk source in INDEX.json walk slot (02_01 + 07_01)."),
 cj("cj-run-02-03", "run", "02_03", 135012, "previews/b5-run-0203-88-side.png", "1-174",
   "MOTION ONLY from cape-jones; baked run.glb never pulled (RESTRICTED). Run stride at Blender frame 88 (side): longer stride + faster cadence than the walk takes (FK mean speed 0.44 vs ~0.2 for walks). INDEX.json run <- 02_03.bvh."),
 cj("cj-idle-140-06", "idle", "140_06", 2692800, "previews/b5-idle-14006-1782.png", "1-3563",
   "MOTION ONLY from cape-jones; baked idle.glb never pulled (RESTRICTED). Standing idle at Blender frame 1782: feet planted, arms relaxed at sides. Long mostly-still take (FK speed ~0.02 in most windows); INDEX.json idle <- 140_06.bvh (+ 140_07)."),
 cj("cj-idle-140-07", "idle", "140_07", 933574, "previews/b5-idle-14007-619.png", "1-1236",
   "MOTION ONLY from cape-jones; baked idle.glb never pulled (RESTRICTED). Standing idle at Blender frame 619: feet planted, arms relaxed. Near-motionless take (FK speed 0.01-0.02). Second INDEX.json idle source."),
 cj("cj-sit-13-05", "sit", "13_05", 3335785, "previews/b5-sit-1305-2501-side.png", "1-4404",
   "MOTION ONLY from cape-jones; baked sit_idle.glb never pulled (RESTRICTED). Seated hold at Blender frame 2501 (side): hips low (~10 units vs ~18.5 standing), thigh horizontal, shin down, foot forward. The take is sit/stand cycles (seated holds ~600-1100 and ~2200+, standing between), so the clip needs a trim to the seated hold before single-pose use; first seated hold at frame 801 also rendered (previews/b5-sit-1305-801-side.png). INDEX.json sit_idle <- 13_05.bvh."),
 cj("cj-sit-stand-13-01", "sit-exit", "13_01", 1747390, "previews/b5-sitstand-1301-951-side.png", "1-2314",
   "MOTION ONLY from cape-jones; baked sit_stand.glb never pulled (RESTRICTED). Mid-rise at Blender frame 951 (side): knees bent, torso leaning forward, hips midway between the ~15.7 perched hold and ~18.7 standing — the rise out of the seat in the 900-1000 window. The take is sit/stand cycles (perched holds ~700-900 and ~1700-2100, standing between), so the clip needs a trim to the rise segment before use as sit-exit; perched hold at frame 1801 (previews/b5-sitstand-1301-1801-side.png) and standing frame 1001 (previews/b5-sitstand-1301-1001-side.png) also rendered. INDEX.json sit_stand <- 13_01.bvh (+ 13_29)."),
 cj("cj-sit-stand-13-29", "sit", "13_29", 3450144, "previews/b5-sitstand-1329-3951-side.png", "1-4593",
   "MOTION ONLY from cape-jones; baked sit_stand.glb never pulled (RESTRICTED). Seated hold at Blender frame 3951 (side): hips low (~9.3 in the 3900-4000 FK window vs ~18.5 standing), thigh horizontal forward, legs folded. CORRECTION TO THE FIRST PROBE: frames 150/2297 read as standing because this take stays standing for its first ~3800 frames and only sits near the end (sit ~3900-4000, stand ~4100, sit ~4300-4400, stand ~4500); the 4001 frame is the tail of the first sit (already rising), not the hold. Second seated hold at frame 4351 also rendered (previews/b5-sitstand-1329-4351-side.png). The take is sit/stand cycles, so the clip needs a trim to a seated hold before single-pose use. INDEX.json sit_stand <- 13_29.bvh."),
 cj("cj-talk-18-08", "talk", "18_08", 1567012, "previews/b5-talk-1808-1251.png", "1-2087",
   "MOTION ONLY from cape-jones; baked talk_gesture.glb never pulled (RESTRICTED). Talk gesture at Blender frame 1251: standing, one hand raised gesturing near face height (FK hand-head rises to -3.4 in the 1200-1300 window vs ~-10.6 at rest). INDEX.json talk_gesture <- 18_08.bvh."),
 cj("cj-drink-13-09", "drink", "13_09", 822966, "previews/b5-drink-1309-851.png", "1-1103",
   "MOTION ONLY from cape-jones; baked drink.glb never pulled (RESTRICTED). Drink pose at Blender frame 851: standing, one hand raised to mouth height (FK hand-head -3.9 in the 800-900 window vs -8.9 at rest); cup prop absent, so the drink read is hand-to-mouth pose + INDEX.json drink <- 13_09 slot mapping, not a prop read. New action word 'drink' (distinct from UAL2 'consume', which is a two-hands-to-mouth eat/drink clip). Second probe at frame 351 also rendered (previews/b5-drink-1309-351.png)."),
]
m["clips"].extend(new)
m["batch"] = "Stage 2 Batch 1 + Batch 2 + Batch 3 + Batch 4 + Batch 5"
for a in ("drink", "sit-exit"):
    if a not in m["action_vocabulary"]:
        m["action_vocabulary"].append(a)
# intro + 143_24-kick stay pending; append the batch-5 check to the intro reason
for p in m["pending_not_wired"]:
    if p["action"] == "intro":
        p["reason"] += (" Batch 5 checked the newly pulled cape-jones long-tail set (10 BVHs: walk/run/idle/sit/sit-stand/talk/drink) "
          "for an intro read: none shows a bow, walk-in, or taunt — the takes are locomotion, idle, seated, gesture, and drink poses. "
          "Intro still unwired; no segment invented.")
m["counts"] = {"files_pulled": 56, "total_bytes": 98370872, "clips_wired": 124,
  "clips_verified_direct_preview": 111, "clips_verified_joint_render": 9,
  "clips_partial_direct_preview": 4, "clips_family_verified": 0,
  "clips_not_visually_verified": 0, "pending_actions": 2, "previews_rendered": 200}
m["batch5"] = {
  "date": "2026-10-25",
  "files_pulled_new": 10,
  "files_pulled_new_list": [
    "staging-cape-jones/3d-assets/animation/mocap-cmu/02_01.bvh (260,091)",
    "staging-cape-jones/3d-assets/animation/mocap-cmu/07_01.bvh (241,649)",
    "staging-cape-jones/3d-assets/animation/mocap-cmu/02_03.bvh (135,012)",
    "staging-cape-jones/3d-assets/animation/mocap-cmu/140_06.bvh (2,692,800)",
    "staging-cape-jones/3d-assets/animation/mocap-cmu/140_07.bvh (933,574)",
    "staging-cape-jones/3d-assets/animation/mocap-cmu/13_05.bvh (3,335,785)",
    "staging-cape-jones/3d-assets/animation/mocap-cmu/13_01.bvh (1,747,390)",
    "staging-cape-jones/3d-assets/animation/mocap-cmu/13_29.bvh (3,450,144)",
    "staging-cape-jones/3d-assets/animation/mocap-cmu/18_08.bvh (1,567,012)",
    "staging-cape-jones/3d-assets/animation/mocap-cmu/13_09.bvh (822,966)"],
  "bytes_pulled_new": 15186423,
  "guardrails_applied_batch5": "Local staging only; no push, no work-clone git changes, no src/assets changes, sprites-bake/rigged untouched (not read or written). No baked cape-jones GLBs, no roster/game-model GLBs, no T3/T7/teardown banks, no textures/music/arenas. No file over 30 MB (largest new: 13_29.bvh 3,450,144). Blender 4.2.3 at ~/workspace/tools/blender-4.2.3-linux-x64; system libEGL.so.1 was missing on this VM and was installed via apt (libegl1) before rendering — no tarball extraction into /tmp. Cape-jones pulls via GitHub Contents API (custom.github-api surrogate, api.github.com only), bytes via public download_url.",
  "dir_listing_evidence": {
    "mocap-cmu": ["02_01.bvh", "02_03.bvh", "07_01.bvh", "13_01.bvh", "13_05.bvh", "13_09.bvh", "13_14.bvh", "13_26.bvh", "13_29.bvh", "140_06.bvh", "140_07.bvh", "18_08.bvh", "18_10.bvh", "MANIFEST.md"],
    "mocap-sit": ["113_15.fbx", "README.md"]},
  "not_found_or_not_pulled": [
    "113_15: NO .bvh exists in mocap-cmu (listing above has no 113_15 entry); it exists ONLY as mocap-sit/113_15.fbx. NOT pulled: batch 5 pulls motion BVHs only, and the task bars baked GLBs — an FBX from mocap-sit is outside the BVH-only pull rule, so sit_couch stays unwired pending a decision on whether mocap-sit FBX motion is in scope for a later batch."],
  "clips_wired_new": 10,
  "previews_rendered_new": 18,
  "intro_and_143_24_kick": "Both stay unwired; no genuine segment/apex found in any newly staged file (intro: no bow/walk-in/taunt in any of the 10 takes; 143_24-kick: no new evidence — the 143_24 take itself was already staged in batch 2 and its kick read was already rejected there; batch 5 adds no new take bearing on it). No segment invented.",
  "retarget": "NOT attempted. All 124 clips retarget_status pending. RETARGET-NOTES.md coordinator items (spine ruling + target rig files + bone names) still open.",
  "render_note": "Blender frame = FK index + 1 (BVH import starts at frame 1). Side camera used for walk/run/sit/sit-stand (stride and seat read in profile); diag for idle/talk/drink (hand/arm read).",
}
with open(P, "w") as f:
    json.dump(m, f, indent=1)
after = {c["id"]: canon(c) for c in m["clips"]}
assert len(after) == 124, len(after)
diff = [k for k in before if before[k] != after[k]]
assert diff == [], diff
print("OK: 114 pre-existing entries byte-identical; 10 new clips appended; total 124")
