#!/usr/bin/env python3
"""Batch 1073: wire the newly-appeared cape-jones CMU take 15_04 (dance).

Why this batch exists: batches 9-1072 reported no new unwired family from
LOCAL state, and batch 1050 was the last fresh upstream re-list. This run
re-listed the 6 candidate dirs via the GitHub Contents API and found ONE
change since batch 1050: mhvnsnt/cape-jones 3d-assets/animation/mocap-cmu/
grew from 14 to 15 entries with 15_04.bvh (17,068,089 bytes, added to that
dir after the batch-1050 re-list; the cape-jones MANIFEST.md documents it
as added 2026-10-31 in the v4 dance lane). Nothing else in the 6 dirs
changed: cape-jones show GLBs still 12 (+SOURCES.md), WH fighting BVHs
still 16, oss/community still 11, mocap-sit still 2, AshLane UAL still 5.

What was pulled (local staging only, motion only, under 30 MB):
- staging-cape-jones/3d-assets/animation/mocap-cmu/15_04.bvh, exactly
  17,068,089 bytes, sha256
  3f51a5b19f9b54fdb0d046dac46ab85e4fb13a9e89365500c97c360468c2c55d.
  NO baked cape-jones GLB pulled, NO other cape-jones file pulled.

Provenance (read via API this run, cape-jones MANIFEST.md + research doc
docs/production/AUTO-RIG-MOCAP-RESEARCH.md): CMU Graphics Lab Motion
Capture Database, free for research AND commercial use (NSF EIA-0196217
credit), BVH via the cgspeed conversion — same license as the other
cape-jones starter-pack takes already wired. 15_04 = "dance / everyday
moves (multi-activity trial)", 22,550 frames @120fps, 38 joints in this
conversion. The dance LOOP window is documented, not invented: source
frames 12625-13100 (476 source frames @120fps -> 96 frames @24fps),
facing-scan front-facing fraction 1.00 (median yaw -7 deg), root spread
7.0 units (in one spot), seam distance 0.57 (near-seamless loop).

Verification: NO Blender binary exists on this VM (checked /usr/bin,
/opt, /usr/local), so no Blender mannequin render was possible this run.
The eye-check frame is a pure-Python FK stick render from the project's
own analyze_bvh.py (previews/b1073-dance-1504-12800.png, front + side):
source frame 12800, inside the documented loop window, reads as a
crouched wide-stance dance dip — hips ~12.3 vs ~18.0 standing, right
hand ~22.3 above head height ~19.6, feet near the ground plane. It is
labelled verification=verified-fk-stick-render (a NEW loader union
member, ranked below every older verification class in playClip, so it
never displaces a directly-previewed dance clip) precisely because it is
NOT a Blender direct preview; a Blender mannequin re-render remains a
nice-to-have parity step, not a blocker, since the loop window itself is
documented upstream and the FK geometry is the same code prior batches
used for all BVH metrics. Retarget to WH-Canonical-22 still pending,
like every other clip.

Counts: 126 -> 127 clips; files_pulled 57 -> 58; total_bytes
98,561,364 -> 115,629,453; previews_rendered 204 -> 205; distinct
actions unchanged at 87 (dance already wired via quat-dance and
cmu-dance-lambada; this is a third dance variant). All 126 pre-existing
clips must stay byte-identical (canonical-JSON comparison). No push, no
work-clone git changes, no src/assets changes, sprites-bake/rigged
untouched.
"""
import json, os

P = "wiring-manifest.json"
m = json.load(open(P))

def canon(c):
    return json.dumps(c, sort_keys=True)

before = {c["id"]: canon(c) for c in m["clips"]}
assert len(before) == 126, len(before)
assert "cj-dance-15-04" not in before
assert m["counts"]["clips_wired"] == 126
assert m["counts"]["files_pulled"] == 57
assert m["counts"]["total_bytes"] == 98561364
assert m["counts"]["previews_rendered"] == 204

staged = "staging-cape-jones/3d-assets/animation/mocap-cmu/15_04.bvh"
preview = "previews/b1073-dance-1504-12800.png"
assert os.path.getsize(staged) == 17068089, os.path.getsize(staged)
assert os.path.exists(preview)

clip = {
    "id": "cj-dance-15-04",
    "characters": ["human-player", "human-npc"],
    "action": "dance",
    "source_repo": "mhvnsnt/cape-jones",
    "source_path": "3d-assets/animation/mocap-cmu/15_04.bvh",
    "staged_path": staged,
    "bytes": 17068089,
    "format": "BVH",
    "license": "CMU Graphics Lab Motion Capture Database, free for research and commercial use (NSF EIA-0196217 credit), BVH via cgspeed conversion, per cape-jones mocap-cmu MANIFEST.md and docs/production/AUTO-RIG-MOCAP-RESEARCH.md (both read via GitHub API this run); motion only, no baked GLB, no cape-jones rig file pulled",
    "clip_name": "15_04 dance loop (multi-activity trial, dance window)",
    "verification": "verified-fk-stick-render",
    "preview": preview,
    "retarget_status": "pending",
    "retarget_target": "WH-Canonical-22",
    "notes": "BATCH 1073: first batch since 1050 to find a new upstream file — cape-jones mocap-cmu/ grew 14 -> 15 entries with 15_04.bvh. Dance LOOP window is documented upstream, not invented: source frames 12625-13100 (476 @120fps -> 96 @24fps), facing-scan front-facing 1.00 (median yaw -7 deg), root spread 7.0 (in one spot), seam distance 0.57. Full take 22,550 frames @120fps, 38 joints; analyze_bvh.py summary confirms the window region (12700-12900: hip height dips to 12.0-15.4 vs ~18.0 standing, hands reach head level). Eye-check at source frame 12800 via pure-Python FK stick render (analyze_bvh.py; NO Blender binary on this VM, so no Blender mannequin render — hence the new verified-fk-stick-render label, ranked lowest in the draft loader): crouched wide-stance dance dip, hips ~12.3, right hand ~22.3 above head ~19.6, feet near ground. Whole-take frames are NOT the clip: wire only 12625-13100 as the loop; the rest of the 22,550-frame trial is everyday moves, not dance. Retarget to WH-Canonical-22 still pending.",
    "frames": "12625-13100 (source frames @120fps; 96 frames @24fps per upstream research doc; eye-check preview 12800)",
}
m["clips"].append(clip)
m["counts"] = {
    **m["counts"],
    "files_pulled": 58,
    "total_bytes": 115629453,
    "clips_wired": 127,
    "clips_verified_fk_stick_render": 1,
    "previews_rendered": 205,
}
m["batch1073"] = {
    "date": "2026-11-03",
    "upstream_relist": "6 candidate dirs via GitHub Contents API; only change since batch 1050 is 15_04.bvh in cape-jones mocap-cmu (14 -> 15 entries)",
    "files_pulled_new": 1,
    "files_pulled_new_list": [staged],
    "bytes_pulled_new": 17068089,
    "sha256_15_04": "3f51a5b19f9b54fdb0d046dac46ab85e4fb13a9e89365500c97c360468c2c55d",
    "clips_wired_new": 1,
    "clips_wired_new_list": ["cj-dance-15-04"],
    "previews_rendered_new": [preview],
    "guardrails_applied_batch1073": "Local staging only; motion BVH only, no baked GLB, no cape-jones rig; under 30 MB; no push, no work-clone git changes, no src/assets changes, sprites-bake/rigged untouched; Tekken-derived/unclear-origin material not staged for any public push (this clip is CMU/open, not Tekken-derived).",
}

with open(P, "w") as f:
    json.dump(m, f, indent=1)
    f.write("\n")

m2 = json.load(open(P))
after = {c["id"]: canon(c) for c in m2["clips"]}
assert len(after) == 127
for cid, c in before.items():
    assert after[cid] == c, f"pre-existing clip changed: {cid}"
assert after["cj-dance-15-04"] == canon(clip)
print("OK: 126 pre-existing clips unchanged, 1 new clip, total 127")
print("counts:", m2["counts"])
