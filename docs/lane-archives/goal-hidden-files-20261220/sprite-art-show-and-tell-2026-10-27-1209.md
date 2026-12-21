# Sprite Art show-and-tell run — 2026-10-27 ~12:09 CDT (scheduled 11:56 CDT)
Previous watermark: sprite-art-show-and-tell-2026-10-27-1056.json (main f5fa59a4136a92baef842228c4987eb49db09f85, PR #319 merged).

## NEW since the last watermark
- Gabu hand-fix bake: renders-fixed/ now 3/27 frames (11%), all 256x256 RGBA PNG, ready clip complete — gabu_ready_front_f1.png (10:50 CDT, 59,441 B), f15.png (11:04, 58,891 B), f30.png (11:16, 59,415 B). Log: continuation-bake-run.log, FIX APPLIED, glTF import finished, no completion line. This was 0 frames at the 2026-10-27 09:49 report and is NOT in the 10:56 JSON, so it is reported here as new. Remaining 24 frames owed: attack 5 + attack side 3 + walk 8 + idle 4 + hit 4. No Blender running at check time, so the ready-only job has ended, not just slowed (render cadence ~13 min/frame, last frame 11:16, checked 12:09).
- Two PRs OPENED (not merged) since the 10:56 watermark: #320 (2026-10-27 12:00 CDT, 19 files, +1,713/−0, mergeable True, branch feature/show-research-five-series-1) "Show research: five-series production research layer (docs only)" under show/production/research/; #321 (12:03 CDT, 1 file, +10/−0, mergeable True, branch feature/repo-agents-disc-to-repo) "Docs: record DISC-TO-REPO RULE in repo AGENTS.md". Neither is a sprite-art sheet merge; both are docs-only and open, not shipped.
- Open PR count: 4 (at 10:56: #296, #282, #256, #186) → 6 (adds #320, #321; #296 still UNGATED DO NOT MERGE, #186 still HELD).

## UNCHANGED
- Live main head UNCHANGED: f5fa59a4136a92baef842228c4987eb49db09f85, 2026-10-27T16:48:05Z, merge PR #319 (wiring learnsets live, 47 species). No new merge since the last watermark.
- Bake render counts unchanged: sheets-rigged/dorowani/renders/ 27, sheets-rigged/gabu/renders/ 31, rigged/v2-proof/ 67.
- Lane log last content entry still 2026-10-27 ~09:16 CDT (push-then-clean rule); CHECKPOINT-V2-VERIFICATION.md unchanged (2026-10-27 01:19 CDT); CHECKPOINT-COORDINATOR.md unchanged (2026-10-26 03:37 CDT).
- Disk: 26G free / 75% used (was 5.3G / 95% at 09:49 — easing, do not quote old figures).
- Other running work seen at check time is NOT this lane: bw2-30 upload_chunk.py, wh_batch157_check.py. No sprite-art Blender running.

## Spawn decision — ONE checkpointed continuation for the Gabu hand-fix
- Condition: known owed item (hand-fix, 24/27 frames owed), no worker running, no new frame since 11:16 CDT (ready clip closed, job ended with no completion line). One subagent dispatched this run to resume skip-if-on-disk, single Blender only, local staging only, NO PR, NO git ops, NO GLB upload, NO deletions, NO relaunch loops. Its result is NOT claimed here; it arrives via the dispatched agent.
- No other worker spawned this run.

## FOR THE MAIN AGENT
- Reportable to the Sprite Art lane chat this run, one message per result batch, with files attached/shown (not just described):
  1. Gabu hand-fix progress: ready clip 3/3 done (f1/f15/f30, 256px PNGs in ~/workspace/mochiichao-work/sprites-bake/gabu-handfix-20261027/renders-fixed/) — show the three frames; 24/27 frames still owed, continuation dispatched. Do NOT present the hand-fix bake as complete.
  2. PRs #320 and #321 OPENED (docs only, not merged): #320 show-research five-series layer, 19 files; #321 DISC-TO-REPO rule in repo AGENTS.md, 1 file. Present as opened/staged, not shipped.
- Do NOT claim playable from any of this: main head unchanged, no Pages rebuild/playtest verified by this check. Do NOT re-report #319 as new (already the watermark head).
- Still owed, not new: #296 ungated; #186 held; pass1-vs-2c re-bake decision; back view absent; hand-fix remaining 24 frames (continuation dispatched); hand-moving GIF re-send.

## Addendum — dispatched hand-fix continuation completed, BLOCKED (2026-10-27 ~12:24 CDT)
- Continuation checkpoint: ~/workspace/mochiichao-work/sprites-bake/gabu-handfix-20261027/continuation-checkpoint-20261027.md; log continuation-bake-run2-20261027.log.
- Launched 12:17 CDT (Blender PID 6704, skip-if-on-disk variant bake_fixed_resume_20261027.py, original untouched), glTF import finished 12:20:31 CDT, FIX APPLIED, 3 ready frames SKIPPED (not re-rendered), then first new render (attack front f1) aborted.
- Blocker: "Couldn't open libEGL.so.1: libEGL.so.1: cannot open shared object file: No such file or directory" at 12:21 CDT. Frames rendered this run: 0 new. Total unchanged: 3/27. No Blender running now. No relaunch per hard limits; next resume must resolve the EGL/library environment first — re-running unchanged is expected to die the same way. Disk NOT the cause (26G free).
