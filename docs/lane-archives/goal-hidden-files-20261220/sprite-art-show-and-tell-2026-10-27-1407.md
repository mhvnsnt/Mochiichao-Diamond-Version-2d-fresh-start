# Sprite Art show-and-tell run — 2026-10-27 ~14:07 CDT (scheduled 13:56 CDT)
Previous watermark: sprite-art-show-and-tell-2026-10-27-1355.md (main 345272f5, Gabu hand-fix 22/27, open PRs 13).

## NEW since the last watermark
- Gabu hand-fix bake: 22/27 → 23/27 frames (85%), in ~/workspace/mochiichao-work/sprites-bake/gabu-handfix-20261027/renders-fixed/.
  - The one new frame: gabu_hit_front_f10.png (59,151 bytes, landed 13:57 CDT) — the frame the 13:55 run reported as currently rendering.
  - Still owed: 4/27 — hit remaining 1 + attack-side previews 3 (attack front 5/5, walk 8/8, idle 4/4, hit 3/4, ready 3/3 skipped-not-rerendered).
  - Still running: single Blender PID 2930 (launched ~12:59 CDT, run 3), now rendering frame 15 per the run-3 log tail. Do NOT spawn another Blender while it lives. This run spawned nothing.
  - No image attached in this watermark — the frame is a bake render, not a new likeness for Mars's eyes; the 13:55 run's show-first note stands.

## UNCHANGED
- Main head verified via GitHub API this run: 345272f5935479f8dc2c9bf0df1d1e70fd881ed4 (same as 13:55; no new merge since).
- Open PRs: still 13, same list (#335, #336, #337, #328, #327, #326, #323, #322, #320, #296 UNGATED, #282, #256, #186 HELD). None is a Sprite Art lane PR.
- Bake counts unchanged: sheets-rigged/dorowani/renders/ 27, sheets-rigged/gabu/renders/ 31, rigged/v2-proof/ 67.
- Lane files unchanged: sprite-art-lane-log.md mtime 2026-10-27 09:19 CDT; sprite-art/CHECKPOINT-COORDINATOR.md 2026-10-26; rigged/CHECKPOINT-V2-VERIFICATION.md 2026-10-27 01:19 CDT.
- Disk: 26G free / 74% used (same as 13:55).
- Other running work, not duplicated: push_opponent_codetrue_resume2.py PID 2122 (opponent-art ship, other lane, still running).

## FOR THE MAIN AGENT
- Reportable to the Sprite Art lane chat this run: Gabu hand-fix progress 23/27 (85%), +1 frame (hit f10) since 13:55, bake still running (PID 2930) — not complete, not claimed as done; remaining 4 are hit 1 + attack-side 3.
- Do NOT re-report the 12:55 merges wave (#321/#329/#330/#331/#332/#333/#334) or the 22/27 count as new.
- Still owed, not new: #296 ungated; #186 held; pass1-vs-2c re-bake decision; back view absent; hand-fix remaining 4 frames (bake running); Pages rebuild + playtest after the #330/#333/#334 merges. No playable claim: no build/deploy/live playtest was verified by this check.
