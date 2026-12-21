# Sprite Art show-and-tell run — 2026-10-26 08:46 CDT
Previous check: sprite-art-show-and-tell-2026-10-26-0836.md (08:36 CDT run).
Checks: sprite-art-lane-log.md, sprite-art/CHECKPOINT-COORDINATOR.md, sprites-bake/rigged/CHECKPOINT-V2-VERIFICATION.md, bake render counts, meshsep/rerig gates, running processes, live main head via git ls-remote (9a1430b15e4453caa66af72c888484608d4f759c).

NEW since 08:36 run:
- GABU FRESH RE-RIG v1 BUILT — sprites-bake/rigged/gabu/rerig-v1/gabu-rerig-v1.glb, 141,749,604 bytes, 08:44 CDT, from gabu/v2-fixed/gabu-v2-fixed.glb. Manifest + rerig.log same dir. Purity checks in log: cross-family slots 0 in all 4 slots, weight sums min/max 1.000000, shoulder weights remaining 0, IBM checks ~0 (9.11e-06 pre-recompute, 0 after). Vertex rules: arm_purified 255,448; head 474,587; leg 512,817; shoulder_reassigned 29,490; shell_or_torsofront_gradient 124,274; tail 188,064; torso 14,577; tan-shell verts 516,227. Shoulder pivots moved local x 0.10 -> 0.40 / -0.10 -> -0.40, arm world positions recomputed matrix-exact, 24 translation channel accessors edited. This is a BUILT re-rig file, not yet a verified/proven re-rig — no preview PNGs exist yet.
- RERIG GATE SWEEP RUNNING, 1/6 = 17% done — wrapper PID 14656, worker PID 15018 on clip faint at check time. Attack gate landed 08:47: gate_rerigv1_attack.json, 30 frames, 14,937 edges checked, edge p999 8.046, edge max 76.196, max disp 0.2401 m. Against the 2.5 bar used in the diagnosis, attack does NOT pass on this gate run. Faint/hit/ready/walk/idle gates not yet landed — no full-sweep verdict yet, do not present rerig v1 as passing or failing overall. preview_rerig.py also landed 08:45 in the same dir (previews not yet run).
- MAIN HEAD UNCHANGED: 9a1430b15e4453caa66af72c888484608d4f759c via git ls-remote HEAD — same as last run. No new Sprite Art PR merged since the last run.

UNCHANGED:
- Lane log mtime 08:34:57 (no new entry since 08:36 run); CHECKPOINT-COORDINATOR.md 03:37, CHECKPOINT-V2-VERIFICATION.md 03:32, V2-VERIFICATION-REPORT.md 03:32 — all unchanged.
- Dorowani bake renders 27/27 = 100%; Gabu bake renders 18/31 = 58% (same 18 files; still invalidated pass1 renders per the 08:32 diagnosis — do NOT show any of the 18 as representative). No bake Blender running.
- v2-proof 67 files, unchanged. Meshsep gate_t04_idle.json was already reported in the 08:36 run; no new meshsep gate since.
- MEMORY diff received during this run is other lanes (Title publish19 verified not needed + live playtest, Castagnoli V4/V5) and is NOT reported as Sprite Art progress. It does corroborate main head 9a1430b1.

NO CONTINUATION SPAWNED: the rerig gate worker is already running (one worker, do not duplicate); Gabu bake remains diagnosis-blocked (re-point + fresh re-rig proof first, not another resume); Batch A / articulation remain Mars-gated. Owed list not at 100%, so no next-plan draft triggered. No subagent children of this run.
