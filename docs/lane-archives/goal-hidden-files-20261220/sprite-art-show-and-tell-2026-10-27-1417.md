# Sprite Art show-and-tell run — 2026-10-27 ~14:17 CDT (scheduled 14:16 CDT)
Previous watermark: sprite-art-show-and-tell-2026-10-27-1416.md (main 345272f5, Gabu hand-fix 25/27, bake stopped).

## NEW since the last watermark
- NO new frames, NO new merge, NO new PR since 14:16. Gabu hand-fix still 25/27 (93%) in ~/workspace/mochiichao-work/sprites-bake/gabu-handfix-20261027/renders-fixed/; run-3 log still ends at gabu_attack_side_preview_f8.png (14:00:56 CDT), no BAKE_DONE, no new error.
- CONTINUATION SPAWNED THIS RUN (the threshold set by the 14:16 run is met: second consecutive check finding 25/27 with no worker): exactly ONE checkpointed continuation of the Gabu hand-fix bake, to render the remaining 2 attack-side previews. Brief: broad Blender check first (stop if any Blender alive), verify libEGL before launch, single detached Blender using the existing skip-if-on-disk script bake_fixed_resume_20261027.py, same GLB and out dir, new log continuation-bake-run4-20261027.log, verify first new frame lands then leave it running, append outcome to continuation-checkpoint-20261027.md. Hard limits: local staging only, no PR, no git ops, no work-clone changes, no GLB upload, no deletions, no second Blender, no relaunch loop. This run itself launched no Blender directly; the spawned continuation owns the launch, and its result is pending at watermark time — do NOT report 27/27 until that continuation verifies it.

## UNCHANGED
- Main head verified via GitHub API this run: 345272f5935479f8dc2c9bf0df1d1e70fd881ed4 (#334 Cave guide, 17:55:44Z). No new merge since.
- Open PRs: still 13, same set (#337, #336, #335, #328, #327, #326, #323, #322, #320, #296 UNGATED, #282, #256 draft, #186 HELD). None is a Sprite Art lane PR.
- Bake counts unchanged: sheets-rigged/dorowani/renders/ 27, sheets-rigged/gabu/renders/ 31, rigged/v2-proof/ 67.
- Lane files unchanged: sprite-art-lane-log.md mtime 2026-10-27 09:19 CDT; sprite-art/CHECKPOINT-COORDINATOR.md 2026-10-26; rigged/CHECKPOINT-V2-VERIFICATION.md 2026-10-27 01:19 CDT.
- Disk: 26G free / 74% used.
- Other running work, not duplicated: push_opponent_codetrue_resume2.py PID 1777 (opponent-art ship, other lane, still running since 14:02 CDT). No direct subagents were running before this run's spawn.

## FOR THE MAIN AGENT
- Reportable to the Sprite Art lane chat this run: no new art landed since 14:16 — the only change is the action taken: one checkpointed bake continuation spawned for the final 2 Gabu hand-fix frames (25/27 → 27/27 pending). Do NOT report 27/27 or a completed bake yet; the continuation's verification is still pending.
- Do NOT re-report the 12:55 merges wave (#321/#329/#330/#331/#332/#333/#334) or the 25/27 count as new progress.
- Still owed, not new: #296 ungated; #186 held; pass1-vs-2c re-bake decision; back view absent; Pages rebuild + playtest after the #330/#333/#334 merges. No playable claim: no build/deploy/live playtest was verified by this check.

## Run 4 outcome (continuation result received after the 14:17 check, verified on disk)
- Run 4 LAUNCHED ONCE and DIED at the first new render — no relaunch, per hard limits. Frames still 25/27 (93%); remaining 2 are attack-side previews f15 and f22. All 25 existing frames were SKIPPED, zero re-renders.
- Pre-launch: no Blender running; system libEGL.so.1 ABSENT (apt-installed libegl1 does not survive VM replacement); persistent copy ~/workspace/tools/egl-real used via LD_LIBRARY_PATH. glTF import finished in 17.66s, FIX APPLIED region=82738 bad_sums=0, then death at attack-side preview f15: EGL Error 0x300C EGL_BAD_PARAMETER (x4), then epoxy assertion failure "Couldn't find current GLX or EGL context." Log: continuation-bake-run4-20261027.log, frozen 2026-10-27 19:20:11 UTC; no Blender running after. Outcome appended to continuation-checkpoint-20261027.md; run-3 log untouched; no PR/git/deletions/second Blender.
- Blocker for the next resume (labelled analysis, not a log fact): egl-real supplies libEGL.so.1 but not a working EEVEE_NEXT GPU context; the prior egl-real success was a Workbench job, not this EEVEE_NEXT bake. Next step before any further resume: restore system libEGL via apt (the lane's known fix) or pick another renderer path — re-running the same egl-real launch is expected to die the same way.
