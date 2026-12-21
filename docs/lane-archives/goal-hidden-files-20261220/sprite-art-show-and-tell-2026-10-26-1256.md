# Sprite Art show-and-tell run — 2026-10-26 12:56 CDT
Previous check: sprite-art-show-and-tell-2026-10-26-1246.md (12:46 CDT run).
Checks: sprite-art-lane-log.md (mtime 12:51 CDT, no new entry after 12:46), CHECKPOINT-COORDINATOR.md (unchanged), CHECKPOINT-V2-VERIFICATION.md (unchanged), live main head via GitHub API + git ls-remote, Gabu rerig-v1 dir, 3D checkpoint files, running processes, direct subagents (none).

NEW since 12:46 (Sprite Art lane only):

1. GABU RE-RIG ITER 6 — FINAL VERDICT: DOES NOT PASS (recorded in ITERATION-LOG.md, mtime 12:51 CDT):
   - Bridged-cut sweep (full cut / keep4 / keep2): all 2/12 clean (idle only), stretch gate saturated at 1.0, bridge fraction changes nothing visible. NO KNEE.
   - Blend family: v1 stretch fail 5/6 + blades worse; v2 worse (step concentration); v3 worst of the three (gate_iter6_blend3_all.json, 12:50 CDT: attack p999 12.2 / max 76.2, faint p999 27.3 / max 58.8, hit p999 11.5 / max 70.4; idle/ready clean).
   - Weight-field family EXHAUSTED: zone diagnostic — torso band 45.3% Head, source v2 weights noisy (foot verts at LeftArm 1.0). Nothing shippable, nothing shown to Mars (correct — no version passed).
   - Bake stays STOPPED; Dorowani untouched. All Iter 6 files NEW, no deletions, no PR.
   - Iter 7 probe script created 12:53 CDT (iter7_probe.py) but Iter 7 NOT started — 3D paused (see below). Do NOT report Iter 7 as running.
   - Incident in log: a pass1 Gabu retry chain (PID 4521) found running during previews was KILLED on purpose per bake-STOPPED / never-pass1 order; no new pass1 frame written (render dir still 23 files at 12:23 UTC).

2. 3D PAUSE + CHECKPOINT UPLOAD — IN PROGRESS, NOT YET A PR (Mars order ~12:53 CDT):
   - Note + filelist written 12:56 CDT: ~/workspace/mochiichao-work/3d-checkpoint-2026-10-26-note.md, 3d-checkpoint-2026-10-26-filelist.txt (182 files).
   - Upload job running NOW (PID 15368, started 12:57 CDT, another worker's job): 3d-checkpoint-2026-10-26-upload.py, log still in 404 pre-check phase, 0 uploads completed, NO PR number yet. Do NOT spawn a duplicate upload.
   - Scope (all new paths, 0 deletions): rigged/dorowani/v2-fixed + rigged/gabu/v2-fixed manifests/previews, rigged/gabu/rerig-v1 through iter6, rigged/v2-work gates, V2 verification/report/research docs, bake tooling scripts.
   - LOCAL-ONLY (never uploaded): all Dorowani/Gabu Tripo GLB/FBX files, iter6 GLBs, GLB split/blend metadata JSONs. Safety scan: only public research/doc URLs, no signed URLs.
   - Status at pause: Dorowani v2-fixed 6/6 clips pass; Gabu iter6 does not pass; bake STOPPED; Dorowani/Gabu 3D rig sprites to be replaced by 2D sprites in a separate phase.

3. LIVE MAIN HEAD — UNCHANGED:
   - Verified via GitHub API + git ls-remote THIS RUN: 103e191235956167f91fc803b6cab189d29c2776 (PR #176 merge, "Re-lock pass 2026-10-26"). No new merge since 12:46.

UNCHANGED / STILL OWED:
- Shiny-v2 rebuild 51/51 still staged only, NO PR. Footprints-real 37/51 still staged only, NO PR. Razorgater wide-jaw take-4 staged only, show-first. Move->set assignment 51/51 staged only.
- Bake render dirs (older counts, not re-reported as new): Dorowani sheets-rigged renders 27 files, Gabu 24 files — these predate 12:46 (latest mtimes 04:05 / 10:59 CDT); no new bake frames since 12:46. No Blender process running now.
- No direct subagent children of this run. No worker spawned by this run.
- Spawn-rule check: fresh progress landed this run (Iter 6 verdict + 3D checkpoint upload running) — not 2+ silent runs; and a worker is already running the next step (checkpoint upload) — do not duplicate.
- Owed list is NOT at 100%, so no next-plan draft triggered.

FOR THE MAIN AGENT (new since 12:46, Sprite Art lane — show in lane chat):
- GABU RE-RIG ITER 6: DOES NOT PASS — no candidate meets all gates; weight-field work exhausted; Iter 7 (geometry-first repaint / weld soup) not started, 3D paused.
- 3D CHECKPOINT UPLOAD IN PROGRESS (182 files, 0 deletions, GLBs local-only) — no PR number yet; do not report as merged until the upload job returns one.
- Live main head unchanged: 103e1912 (PR #176).
