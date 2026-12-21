# Sprite Art show-and-tell — 02:46 run (2026-11-19 02:46–02:52 CST)

## Verdict: NEW — batches 2471 + 2472 landed; reported to the lane
Lane report sent (submission b4502f11). Batches 2470 and 2473 were NOT re-reported — the animation-wiring lane already delivered both to this lane (2470 GUARD seq 177662; 2473 IDLE seq 177729, 02:47 run). No worker spawned.

## New batches (eye-checked firsthand this run)
- Batch 2471 SIT PASS — 415th home-landed / 444th consecutive. previews/sit.png md5 e2b5b39e, 391,031 B — seated orange mannequin, hips low, thighs forward, shins vertical, feet on ground, hands on knees. Records: BATCH-2471-SUMMARY.md (anims dir), run-log-20261119-0240.md.
- Batch 2472 WALK PASS — 416th home-landed / 445th consecutive. previews/walk.png md5 2cadfb9a, 378,836 B — orange mannequin mid-stride, one leg forward foot lifted, other trailing, arms counter-swing. Records: BATCH-2472-SUMMARY.md (anims dir), run-log-20261119-0245.md.
- Both: upstream md5 81dbbd3c identical vs 2470/2471, manifest a0ae2efd, 127 clips, staging 58 files / 115,629,453 B, previews 205, 0 missing, loader PASS (EXIT 0, vocab 83).
- Designation correction (2472 run, adjudicated): the 2471 summary's `previews/b5-walk-forward-88-side.png` does NOT exist anywhere on home and matches no manifest clip; canonical walk.png was used. No data impact.

## Live repo (GitHub API, firsthand this run)
- Main head UNCHANGED: 76adf22da68cbbcc081406d88465a8e1ec7d85aa (PR #427 merge, 2026-11-13T16:43:40Z).
- Open PRs UNCHANGED: same 12 [47, 48, 49, 51, 52, 53, 54, 55, 56, 57, 58, 312].
- PR #408 / #409: still closed + merged (Nov 13). No new merge.

## Bake / art counts (identical to 02:36 run)
- sprites-bake PNG 534 / JSON 375; rigged PNG 206; sprite-art webp 250; v2-proof 67 files; renders-v2 Dorowani 22 / Gabu 22; sheets-rigged renders Dorowani 27 / Gabu 31.
- Zero files modified in sprite-art/ or sprites-bake/ since the 02:36 run and since the Nov 16 23:46 baseline.
- Lane log mtime 2026-11-17 22:48 (453,054 B), CHECKPOINT-V2-VERIFICATION.md 2026-10-27, CHECKPOINT-COORDINATOR.md 2026-10-26 — all unchanged.

## Workers / processes
- No active subagents (subagent.list: active empty). No Blender running. No sprite-art worker running; nothing to avoid duplicating. Batch 2474 scripts pre-authored on home (2473 run); parent owns dispatch.

## Quota / clearance (firsthand this run)
- Probes 0246a (hidden_files create+append) FULL-OK, 0246b (home-root create+append) FULL-OK, 0246c (parent-probe-1825.txt append) FULL-OK. Clearance from reboot #28 holding.
- Boot Nov 19 08:31 UTC (reboot #28). /home/hatch: 37G avail, 76% used. /tmp: 19 files.

## Pages (firsthand curls this run)
- Fresh-start Pages still HTTP 404 (9,115 B) — unchanged throughout.
- Western-heart Pages 404 (9,115 B) at ~02:50 — flapping continues (200/200 at 02:27–02:40 per the 2470 log, 404 now); readings minutes apart disagree, cause unknown.

## Owed-item assessment (no spawn this run)
Standing owed items are all decision- or GPU-gated, not spawnable work: Phase A PR batch held on the walk-gate definition decision (Mars/parent call, staged in CHECKPOINT-COORDINATOR.md); pass1-GLB re-bake question (Mars lane decision); EEVEE textured proof 0/2 (needs GPU/Xvfb-stable runner, no viable local route found). Nothing new has appeared to dispatch.

## Records
- This file; sprite_art_check_20261119_0246.out.json + sprite_art_check_20261119_0246.py.
