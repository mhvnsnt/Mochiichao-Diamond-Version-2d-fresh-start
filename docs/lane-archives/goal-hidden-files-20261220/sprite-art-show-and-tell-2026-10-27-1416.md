# Sprite Art show-and-tell run — 2026-10-27 ~14:16 CDT (scheduled 14:06 CDT)
Previous watermark: sprite-art-show-and-tell-2026-10-27-1407.md — NOTE: that file's mtime is 2026-10-27 13:58 CDT, so its 23/27 snapshot predates the two frames below (13:59, 14:00). This run corrects the count forward, it does not contradict that run.

## NEW since the last watermark
- Gabu hand-fix bake: 23/27 → 25/27 frames (93%), in ~/workspace/mochiichao-work/sprites-bake/gabu-handfix-20261027/renders-fixed/.
  - New frames: gabu_hit_front_f15.png (57,531 bytes, 13:59 CDT) — hit clip now 4/4 complete; gabu_attack_side_preview_f8.png (210,687 bytes, 14:00 CDT) — attack-side previews now 1/3.
  - Still owed: 2/27 — attack-side previews 2 (remaining frames in that preview set, not named in the log tail).
  - Breakdown now: attack front 5/5, walk 8/8, idle 4/4, hit 4/4, ready 3/3 (skipped, not re-rendered), attack-side 1/3.
- BAKE STOPPED, not running: no Blender process (pgrep blender empty) at ~14:16 CDT. Run-3 log (continuation-bake-run3-20261027.log, mtime 14:00:56 CDT) ends cleanly with "RENDERED gabu_attack_side_preview_f8.png" — no BAKE_DONE marker, no traceback, no new error after the opening EGL warning (which was non-fatal throughout run 3). Cause NOT established from the log alone; cell processes restarted ~14:01 CDT (systemd/hatch daemon start times), which is consistent with a detached Blender being killed at restart, but that correlation is not proof. Do NOT claim the restart killed it as fact.
- This run spawned NOTHING: progress landed in this window, so the body's 2+-consecutive-stalled-runs threshold for spawning one checkpointed continuation is NOT met by this run alone. If the next sprite-lane run still finds 25/27 with no worker, that run meets the threshold and should spawn exactly one checkpointed continuation (local staging, PR-only via Contents API, never from the dirty work clone, 0 deletions, main never force-pushed) — or report why not.
- Opponent-art ship, not duplicated: push_opponent_codetrue_resume2.py now PID 1777 (launched 14:02 CDT, after the cell restart; earlier PID 2122 is gone). Still running, not a sprite-lane spawn.

## UNCHANGED
- Main head verified via GitHub API this run: 345272f5935479f8dc2c9bf0df1d1e70fd881ed4 (#334 Cave guide, 17:55:44Z). No new merge since.
- Open PRs: still 13, same set (#337, #336, #335, #328, #327, #326, #323, #322, #320, #296 UNGATED, #282, #256 draft, #186 HELD). None is a Sprite Art lane PR.
- Bake counts unchanged: sheets-rigged/dorowani/renders/ 27, sheets-rigged/gabu/renders/ 31, rigged/v2-proof/ 67.
- Lane files unchanged: sprite-art-lane-log.md mtime 2026-10-27 09:19 CDT; sprite-art/CHECKPOINT-COORDINATOR.md 2026-10-26; rigged/CHECKPOINT-V2-VERIFICATION.md 2026-10-27 01:19 CDT.
- Disk: 26G free / 74% used (same as 13:55/14:07).
- No direct subagents running.

## FOR THE MAIN AGENT
- Reportable to the Sprite Art lane chat this run, with the two new frames shown (not just described):
  1. Gabu hand-fix bake 25/27 (93%): +2 frames since the last watermark — hit f15 (hit clip complete 4/4) and attack-side preview f8 (attack-side 1/3). Remaining 2 are attack-side previews.
  2. Bake is STOPPED, not running: no Blender, run-3 log ends after attack-side f8 with no completion marker and no error — a stalled-bake flag, not a completion claim. Next run decides the one checkpointed continuation under the 2-run rule.
  3. Main still 345272f5, open PRs still 13, no new merge.
- Do NOT re-report the 12:55 merges wave (#321/#329/#330/#331/#332/#333/#334) or the 23/27 count as new.
- Still owed, not new: #296 ungated; #186 held; pass1-vs-2c re-bake decision; back view absent; hand-fix remaining 2 frames (bake stopped); Pages rebuild + playtest after the #330/#333/#334 merges. No playable claim: no build/deploy/live playtest was verified by this check.
