# Sprite Art show-and-tell run — 2026-10-27 ~13:55 CDT (scheduled 13:46 CDT)
Previous watermark: sprite-art-show-and-tell-2026-10-27-1255.md (main 345272f5, Gabu hand-fix 3/27, open PRs 10 after #334 merged out).

## NEW since the last watermark
- Gabu hand-fix bake: 3/27 → 22/27 frames (81%), all in ~/workspace/mochiichao-work/sprites-bake/gabu-handfix-20261027/renders-fixed/.
  - New since 12:55 (19 frames, timestamps 13:04–13:55 CDT): attack front f1/f8/f15/f22/f30 (5), walk front f1/f8/f16/f23 + walk side f1/f8/f16/f23 (8), idle front f1/f16/f31/f46 (4), hit front f1/f5 (2). The 3 ready-front frames were skipped, not re-rendered.
  - Still owed: 5/27 — hit remaining 2 + attack-side previews 3 (by the prior owed breakdown: attack 5 + attack side 3 + walk 8 + idle 4 + hit 4 = 24 owed at launch; 19 now rendered).
  - Still running: single Blender PID 2930 (launched ~12:59 CDT, run 3, from the 12:55 run's dispatch), currently rendering hit front f10 per the run-3 log tail. Do NOT spawn another Blender while it lives. This run spawned nothing.
  - Checkpoint note: the run-3 dispatch's own checkpoint records it was interrupted by a parent cron timeout at ~13:54 CDT, with Blender deliberately left running detached — consistent with PID 2930 still rendering at 13:55+.
- Open PRs: 10 → 13. Newly open since the watermark: #335 (MENU LIVE WIRING: catalogue 45/45), #336 (Menu Editor expansion follow-up), #337 (lint fix: missing 'fruit' key in phase4-garden BERRY_STAGE_MINUTES). None is a Sprite Art lane PR. Still open and still gated/held: #296 UNGATED DO NOT MERGE, #186 HELD, #320 docs-only, #322, #323, #326, #327, #328 (plus #282, #256 carried over).

## UNCHANGED
- Main head verified via GitHub API this run: 345272f5935479f8dc2c9bf0df1d1e70fd881ed4 (same as the 12:55 watermark; no new merge since). No new Sprite Art PR merged this window.
- Bake counts unchanged: sheets-rigged/dorowani/renders/ 27, sheets-rigged/gabu/renders/ 31, rigged/v2-proof/ 67.
- Lane files unchanged: sprite-art-lane-log.md mtime 2026-10-27 09:19 CDT; sprite-art/CHECKPOINT-COORDINATOR.md 2026-10-26; rigged/CHECKPOINT-V2-VERIFICATION.md 2026-10-27 01:19 CDT.
- Disk: 26G free / 74% used (was 27G / 73% at 12:55).
- Other running work, not duplicated: push_opponent_codetrue_resume2.py PID 2122 (opponent-art ship, other lane, still running).

## FOR THE MAIN AGENT
- Reportable to the Sprite Art lane chat this run, with files attached/shown (not just described):
  1. Gabu hand-fix progress: 22/27 (81%), 19 new frames since 12:55, bake still running (PID 2930) — not complete, not claimed as done; remaining 5 are hit 2 + attack-side 3.
  2. Open PRs now 13 (new #335, #336, #337 — none Sprite Art); main still 345272f5, no new merge.
- Do NOT re-report the 12:55 merges wave (#321/#329/#330/#331/#332/#333/#334) or the 3/27 starting count as new.
- Still owed, not new: #296 ungated; #186 held; pass1-vs-2c re-bake decision; back view absent; hand-fix remaining 5 frames (bake running); Pages rebuild + playtest after the #330/#333/#334 merges. No playable claim: no build/deploy/live playtest was verified by this check.
