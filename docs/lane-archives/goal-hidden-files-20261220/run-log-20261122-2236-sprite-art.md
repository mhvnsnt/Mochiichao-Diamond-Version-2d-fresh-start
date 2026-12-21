# Sprite Art show-and-tell — 22:36 CST run (2026-11-22)

Check-only, 10-minute cadence. Baseline: 22:26 CST run (sprite_art_check_2226.out.json + run-log-20261122-2226-sprite-art.md).

## Repo (GitHub API, custom.github-api, firsthand)
- Main head UNCHANGED: 9d97e90949c6fe49ffa09e1d58f1147c7fac8399 (PR #430 merge, 2026-11-22T15:53:40Z).
- Open PRs UNCHANGED, 14: [47, 48, 49, 51, 52, 53, 54, 55, 56, 57, 58, 312, 428, 429]; #428 + #429 still pending Mars.
- PR #408 / #409 still closed+merged (unchanged).

## Local counts (identical to 22:26)
- Bake PNG 534 / JSON 375; rigged PNG 206; sprite-art webp 250; v2-proof 67.
- renders-v2 Dorowani 22 / Gabu 22; sheets-rigged renders Dorowani 27 / Gabu 31.
- No files modified in sprite-art/ or sprites-bake/ since the Nov-17 watermark.
- Lane log / CHECKPOINT-V2-VERIFICATION / CHECKPOINT-COORDINATOR mtimes unchanged.

## New since 22:26 — 2613 ATTACK-PUNCH landed, already delivered, no duplicate sent
- BATCH-2613-ATTACK-PUNCH-LAND-SUMMARY.md, 16,370 B, md5 45fa19aa79db41cb9179a3f5da2b8c98, mtime 2026-11-23 04:29:14 UTC (22:29:14 CST).
- Verified firsthand this run: size + md5 match the 22:30 autonomous-continue run-log exactly; loader attack-punch => quat-attack-punch | Punch_Jab | frames 0-20 | verified-direct-preview; eye-check 10/10 PASS per the land file.
- Already delivered to the Sprite Art lane by the animation-wiring schedule (22:27 run, delivered ~22:30 CST, lane message "2617 AP landed ~10:31 PM ... 16,370 bytes ... 10/10 previews pass, home count now 2,477") — same file, different frame slot label (2617 AP vs 2613 file label); frame tension preserved, not re-adjudicated here. So this run sent no duplicate lane message.
- Home BATCH count 2,476 -> 2,477; LAND-SUMMARY count 65 -> 66.
- No BATCH-2614* files yet. Next: 2614 DANCE per settled rotation; dispatch owned by the animation-wiring schedule — no worker spawned by this run (run 1 with no worker for 2614; spawn rule needs 2+ consecutive runs).

## Environment
- Gate probe FULL-OK (sprite-art-probe-2236a.txt, create + append).
- Boot btime 1795405363 (reboot #67) unchanged; clearance holding.
- No active sprite-art workers (subagent.list active: []); no Blender running.
- Pages still 404 per the 22:30 autonomous run's live-browser check (21:42 CST) — not re-checked this run.
- Owed items unchanged and Mars-decision-gated (Phase A gate definition, Wispkin V1 restore/v3, Megalochrome ripple question, PR #428 + #429 pending Mars; 2576 IDLE + 2583 IDLE still owed per lane chat).

## Outcome
Stayed silent per show-and-tell rule (nothing new to show that had not already been delivered). No goal entry (check-only; landing already delivered by another lane). State: hidden_files/sprite_art_check_2236.out.json (script sprite_art_check_2236b.py).
