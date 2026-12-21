# Sprite Art show-and-tell run — 2026-10-26 12:16 CDT
Previous check: sprite-art-show-and-tell-2026-10-26-1206.md (12:06 CDT run).
Checks: sprite-art-lane-log.md (mtime 12:15 CDT, new PR #173 entry), CHECKPOINT-COORDINATOR.md (03:37 CDT, unchanged), CHECKPOINT-V2-VERIFICATION.md (03:32 CDT, unchanged), live main head via git ls-remote, Gabu/Dorowani bake render counts, running processes, direct subagents (none).

NEW since 12:06 (Sprite Art lane only):

1. PR #173 MERGED — V3-QUEUE APPROVED 11 SHIPPED:
   - Live main head verified via git ls-remote: 22d0020de9e5672a41b482d00252438caaed7485 (was 14f17ba3, UI PR #171, at 12:06).
   - PR: https://github.com/mhvnsnt/Mochiichao-Diamond-Version-2d-fresh-start/pull/173
   - Push log /tmp/push_v3queue11.log: "uploaded 305 files", "merged: 22d0020de9e5672a41b482d00252438caaed7485", "verified on main: 305 files".
   - Lane-log 12:15 entry counts it as 305 upload entries / 301 unique files (242 cells, 11 GIFs, 41 mouth zooms, 4 batch manifests, queue manifest, verification, builder; 4 duplicate zoom entries from the strikechamp_unsuited prefix glob, same paths/bytes, harmless), 0 deletions.
   - Creatures: tyrage, sproutle, kittember, tiidebiite, mythar, ashemit, floatcalf, gabu, strikechamp_unsuited, strikechamp_unsuited_full, punchkid.
   - Razorgater EXCLUDED (wide-mouth fix, separate track) — confirmed 404 on main after merge per lane log. Do NOT report Razorgater as shipped.
   - Show with the actual files on main under sprite-art/animation/expanded-scope/articulation-v2-rework-v3/, not description only.

2. GABU ITER 6 PREVIEW RENDER — BLOCKER CHANGED, NOW RENDERING (no visual verdict yet):
   - At 12:06 the Iter 6 preview attempt had FAILED on libEGL and previews-iter6-keep4/ was EMPTY.
   - New attempt running since 12:15 CDT: Blender PID 6248 (preview_rerig.py, gabu-iter6-keep4-lift.glb, ortho 3.2). glTF import finished in 31.93s, 6 actions present. EGL_BAD_MATCH still prints but is non-fatal here — frames ARE saving.
   - Previews landed by 12:17 CDT (4 files): idle_front.png, idle_side.png, ready_front.png, ready_side.png. Walk clip rendering next (gate_idx 22 -> blender frame 23). Attack/hit/faint previews not yet landed — do NOT call Iter 6 visually passed or failed yet.
   - Gap/stretch numbers from 12:06 unchanged: gap max idle 0.1107 m, ready 0.5931 m, walk 0.373 m, attack 0.7927 m, hit 0.5679 m, faint 0.8703 m; faint lift stretch p999 = 1.0.

UNCHANGED / IN PROGRESS since 12:06:
- V2-rework eyes-only ship: push_v2rework.py still running (PID 2398, started 11:58 CDT; log /home/hatch/workspace/mochiichao-work/push_v2rework.log updated 12:17 CDT, batch-d toxitacle uploads). No PR number yet. Worker active — do NOT spawn a duplicate.
- Gabu bake: still STOPPED; renders still Dorowani 27/27 = 100%, Gabu 24/31 = 77%. Owed 7/31 unchanged.
- Razorgater wide-jaw fix: still staged only, show-first, no PR (articulation-pipev3-wide/razorgater/, GIF + 4 mouth zooms from the 12:06 report).
- CHECKPOINT-COORDINATOR.md and CHECKPOINT-V2-VERIFICATION.md unchanged. No direct subagent children of this run. No worker spawned by this run.
- Spawn-rule check: V3-queue closed by its own worker; Gabu Iter 6 has fresh progress (not 2+ silent runs); V2-rework has an active worker — do NOT spawn a continuation.
- Owed list is NOT at 100%, so no next-plan draft triggered.

FOR THE MAIN AGENT (new since 12:06, Sprite Art lane — show in lane chat with the actual files, not description only):
- PR #173 MERGED: V3-queue approved 11 shipped to main (merge 22d0020de9e5672a41b482d00252438caaed7485, 301 unique files, 0 deletions, Razorgater excluded/404).
- Gabu Iter 6: preview render is now actually producing frames (idle + ready landed, walk next) after the 12:03 libEGL failure — visual verdict still pending, do NOT call it a pass yet.
- V2-rework ship still running — do not duplicate.
