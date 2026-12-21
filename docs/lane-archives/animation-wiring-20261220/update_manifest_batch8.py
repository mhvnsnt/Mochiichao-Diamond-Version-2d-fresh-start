#!/usr/bin/env python3
"""Batch 8: full-frame motion-proof for the two wirable pendings — outcome: both stay pending.

Batch 7 wired the last wirable clip from the staged set (UAL2 Idle_No_Loop).
Batch 8 therefore pulls NOTHING new and wires NOTHING new. Instead it replaces
the sampled-frame evidence for the two pendings that could still in principle
be wired from a staged file with full-frame quantitative proof, using the
already-staged BVHs and the prior-batch tool analyze_bvh.py (pure-Python FK):

1. attack-kick (from 143_24) — FULL 1,006-frame kick analysis (b8_kick_14324.log):
   Left leg max foot height 15.8 (frames 294-295, ext 0.836-0.871, knee bent);
   at frame 298 ext 0.922, knee 134deg, footH 15.0, reach 14.3. Right leg max
   foot height 10.7 (frame 621, ext 0.966, knee 150deg, reach 13.8). NO frame
   combines a high foot with an extended leg: high-extension frames are
   standing frames (footH 0-1.5). Calibration on wired kicks in the SAME
   metric: 144_09 front kick footH 24.5, ext 0.998, knee 173deg; 135_07
   karate kick footH 27.5, ext 1.000, knee 180deg. 143_24's best feet are
   36-61% below the wired kicks, and its two candidate apexes were already
   eye-checked in batch 2 (previews/b2-kick-14324-295-side.png,
   b2-kick-14324-621-side.png) and re-read in batch 8: frame 295 is a bent-knee
   raise (thigh up, shin down-forward), frame 621 a low down-forward leg in a
   leaning pose. No clean kick apex exists in this take. Stays pending; no
   kick claimed. This closes the 143_24 question at full-frame level — a
   future batch should NOT re-sample this take for a kick.

2. intro (from 13_17) — FULL 4,841-frame window analysis (b8_summary_1317.log,
   b8_guard_1317.log): every 100-frame window shows hands BELOW head
   (hand-head -2.2 to -6.6, never raised for a taunt), hip height stable
   15.5-18.2 (no bow/crouch drop), feet 1.8-3.7 mean height (no walk-in
   stepping), speed 0.09-0.21 uniform (no travelling entry). The opening
   windows 0-120 match the rest (guard), and the lowest-motion windows sit
   at the END of the take (start 4720, settling), not an intro hold at the
   start. No bow, walk-in, or taunt segment exists anywhere in the take.
   Stays pending; no segment invented.

Unchanged by batch 8: Pistol_Shoot (batch-7 sampler proof stands), A_TPose
(bind pose, never wires). Retarget NOT attempted. No push, no work-clone git
changes, no src/assets changes, sprites-bake/rigged untouched. All 126
pre-existing clips must stay byte-identical (canonical-JSON comparison).
Counts fix: previews_rendered 202 -> 204, because batch 7's 2 new PNGs were
never counted in that field (204 PNGs on disk, verified by count here).
"""
import json, os, glob
from collections import Counter

P = "wiring-manifest.json"
m = json.load(open(P))

def canon(c):
    return json.dumps(c, sort_keys=True)

before = {c["id"]: canon(c) for c in m["clips"]}
assert len(before) == 126, len(before)
assert [p["action"] for p in m["pending_not_wired"]] == [
    "intro", "attack-kick (from 143_24)", "Pistol_Shoot", "A_TPose"], \
    [p["action"] for p in m["pending_not_wired"]]
for log in ["b8_kick_14324.log", "b8_kick_14409_calibration.log",
            "b8_kick_13507_calibration.log", "b8_guard_1317.log",
            "b8_summary_1317.log"]:
    assert os.path.exists(log), log
assert os.path.exists("previews/b2-kick-14324-295-side.png")
assert os.path.exists("previews/b2-kick-14324-621-side.png")
pngs = glob.glob("previews/*.png")
assert len(pngs) == 204, len(pngs)

for p in m["pending_not_wired"]:
    if p["action"] == "attack-kick (from 143_24)":
        p["reason"] += (" Batch 8 full-frame proof (outcome unchanged, question "
            "now closed at full-frame level): analyze_bvh.py kick mode over all "
            "1,006 frames — left max footH 15.8 at frames 294-295 (ext 0.836-0.871, "
            "knee bent; frame 298 ext 0.922, knee 134deg, footH 15.0, reach 14.3); "
            "right max footH 10.7 at frame 621 (ext 0.966, knee 150deg, reach 13.8). "
            "No frame combines high foot + extended leg; high-extension frames are "
            "standing frames (footH 0-1.5). Same-metric wired-kick calibration: "
            "144_09 footH 24.5 / ext 0.998 / knee 173deg; 135_07 footH 27.5 / ext "
            "1.000 / knee 180deg. Batch-8 re-read of the batch-2 eye-check renders "
            "(b2-kick-14324-295-side.png: bent-knee raise; b2-kick-14324-621-side.png: "
            "low down-forward leg in a leaning pose) agrees. No clean kick apex "
            "exists in this take; do not re-sample it for a kick.")
    if p["action"] == "intro":
        p["reason"] += (" Batch 8 full-frame proof (outcome unchanged): "
            "analyze_bvh.py summary + guard modes over all 4,841 frames of 13_17 — "
            "every 100-frame window has hands below head (hand-head -2.2 to -6.6, "
            "never raised for a taunt), hip height stable 15.5-18.2 (no bow/crouch "
            "drop), feet 1.8-3.7 mean height (no walk-in stepping), speed 0.09-0.21 "
            "uniform (no travelling entry). Opening windows 0-120 match the rest "
            "(guard); lowest-motion windows are end-of-take settling (start 4720), "
            "not an intro hold. No bow, walk-in, or taunt segment exists anywhere "
            "in the take; no segment invented.")

m["batch"] = m["batch"] + " + Batch 8"
m["batch8"] = {
    "item1_14324_kick_closed": "Full 1,006-frame kick analysis + wired-kick calibration + batch-8 re-read of batch-2 eye-check renders: no clean kick apex in 143_24 (left max footH 15.8 bent-knee; right max footH 10.7 low extended). Stays pending; do not re-sample this take for a kick.",
    "item2_intro_closed": "Full 4,841-frame window analysis of 13_17: no bow, walk-in, or taunt segment anywhere (hands always below head, hips stable, feet unlifted, no travel). Stays pending; no segment invented.",
    "item3_unchanged": "Pistol_Shoot (batch-7 sampler proof stands) and A_TPose (bind pose, never wires) unchanged. No new clip, no new file pulled.",
    "item4_retarget": "NOT attempted. All 126 clips retarget_status pending. sprites-bake/rigged/ not read, relied on, or touched.",
    "counts_fix": "previews_rendered corrected 202 -> 204: batch 7's 2 new PNGs were never counted in that field; 204 PNGs verified on disk in this batch.",
    "guardrails_applied_batch8": "Local staging only; no pull, no push, no work-clone git changes, no src/assets changes. No Tekken-derived or unclear-origin file touched. Evidence is re-analysis of already-staged CMU BVHs + batch-2 renders only.",
}
m["counts"]["previews_rendered"] = 204
json.dump(m, open(P, "w"), indent=1)

# assertions (re-read, canonical comparison)
m2 = json.load(open(P))
after = {c["id"]: canon(c) for c in m2["clips"]}
assert len(after) == 126, len(after)
diff = [k for k in before if before[k] != after[k]]
assert not diff, diff
assert [p["action"] for p in m2["pending_not_wired"]] == [
    "intro", "attack-kick (from 143_24)", "Pistol_Shoot", "A_TPose"]
assert all(c["retarget_status"] == "pending" for c in m2["clips"])
missing = [c["id"] for c in m2["clips"]
           if not os.path.exists(c["staged_path"]) or not os.path.exists(c["preview"])]
assert not missing, missing
print("OK clips", len(after), "untouched-identical", len(before), "new", 0)
print(Counter(c["verification"] for c in m2["clips"]))
print("distinct clip actions", len(set(c["action"] for c in m2["clips"])))
print("pending", [p["action"] for p in m2["pending_not_wired"]])
print("previews on disk", len(glob.glob("previews/*.png")))
