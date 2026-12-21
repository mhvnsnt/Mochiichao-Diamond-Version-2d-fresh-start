# Sprite Art show-and-tell — 04:16 CST run (scheduled 04:16:32)

## NEW since the 01:56 run: SEVEN landings (2580–2586), all LAND PASS

Watermark was the 01:56 run (2579 GUARD landed, home count 2,443). No show-and-tell
run file exists between 01:56 and this run, so 2580–2586 are all first reported here.
Each land file verified firsthand this run (size + md5 + verdict + eye-check count):

| Batch | Land file | Size | md5 | Eye-check (per land file) | Loader (per land file) |
|---|---|---|---|---|---|
| 2580 SIT | BATCH-2580-SIT-LAND-SUMMARY.md | 14,960 B | b00adb38107260d4f9803a38afd0467b | 8/8 | sit => quat-sit, frames 0-40, previews/sit.png |
| 2581 WALK | BATCH-2581-WALK-LAND-SUMMARY.md | 15,454 B | dbeda1d62efa6aa32697ae89eda3932e | 7/7 | walk => quat-walk, frames 0-32, previews/walk.png |
| 2582 RUN | BATCH-2582-RUN-LAND-SUMMARY.md | 13,058 B | 0a28835061e99e38147402b6b736a1ae | 2/2 | run => quat-run, frames 0-16, previews/run.png |
| 2583 ATTACK-PUNCH | BATCH-2583-ATTACK-PUNCH-LAND-SUMMARY.md | 14,688 B | 800dae69417fe5476e28cb25faa9cf9f | 10/10 | attack-punch => quat-attack-punch, frames 0-20, previews/attack-punch-quaternius.png |
| 2584 DANCE | BATCH-2584-DANCE-LAND-SUMMARY.md | 14,896 B | d20e4d269a323fcfa4901232cce53dba | 5/5 | dance => cmu-dance-lambada, frames 1-72, previews/b2-dance-lambada-36.png |
| 2585 GUARD | BATCH-2585-GUARD-LAND-SUMMARY.md | 13,593 B | 9af835e13272dd9bd53e2a3cb564c586 | 3/3 | guard => cmu-guard-13-17, frames 3176-3296 TRIM, previews/b2-guard-1317-3236.png |
| 2586 SIT | BATCH-2586-SIT-LAND-SUMMARY.md | 16,472 B | 5fdf36f8b4010ad55b06ee1ade8ec488 | 8/8 | sit => quat-sit, frames 0-40, previews/sit.png |

Home BATCH-*-SUMMARY.md count 2,443 -> **2,450**. All in
`~/workspace/mochiichao-work/western-heart-anims/`. Upstream fresh JSON md5 `624099ff`
unchanged across all seven; western-heart head 9f65d26a unchanged; manifest md5
`a0ae2efd` unchanged since 2541; staging 58 files / 115,629,453 B.

### Lead eye preview verified firsthand this run (not md5-only)
- `previews/sit.png` (2586 SIT lead) — md5 `e2b5b39e92410ad78d3176a8ed98d044`,
  391,031 B — matches the 2586 land file exactly. Viewed: orange mannequin seated,
  knees bent ~90°, hands resting on knees, feet flat on the floor. Unmistakably a
  seated idle, not standing and not a transition. PASS.

### Collapse / clearance
- Boot btime 1795341058 (Nov 22 09:50:58 UTC, reboot #60) unchanged; no new collapse
  during this run. Disk 76% / 37G free. No gate probes run by this check (writes
  already proven FULL-OK by the 2586 worker's probes ~10:14–10:16 UTC + parent
  04:10 run probes; no EDQUOT anywhere).

## No new sprite-art progress (unchanged since 01:56)
- Bake unchanged: PNG 534, JSON 375; renders-v2 44 (22 Dorowani + 22 Gabu);
  sheets-rigged Dorowani 27/27, Gabu 31/31; v2-proof 67 files. No Blender running.
- Lane log / checkpoints unchanged (log mtime Nov 17; V2-VERIFICATION Oct 27;
  COORDINATOR Oct 26). No "2586" record in the sprite-art lane log (grep 0, explicit).
- Game repo main still `76adf22d` (Merge PR #427, 2026-11-13T16:43:40Z), live via API
  this run (gh_check_showtell_0416_20261122.out.json). Open PRs 14, unchanged:
  [47, 48, 49, 51, 52, 53, 54, 55, 56, 57, 58, 312, 428, 429]. #428 + #429 still
  pending Mars. No merges. Pages API 404 + gh-pages branch 404 (standing blocker).

## Workers
- 2587 WALK is already in flight under another owner: lane-home files
  animw-2587a.txt, parent-probe-2587a.txt, wh_batch2587_check_run.py exist; no
  BATCH-2587 land file yet. No active direct subagent of mine. Do NOT spawn —
  a worker already exists for the next step. This is run 1 with no land file for
  2587, so the 2+ run spawn rule does not trigger either way.

## Delivery
- Seven lane-chat messages sent this run to the "Mochiichao – Sprite Art" chat
  (e982873e-de97-4499-a7d0-597f8019178d), one per landed batch (2580 SIT, 2581 WALK,
  2582 RUN, 2583 ATTACK-PUNCH, 2584 DANCE, 2585 GUARD, 2586 SIT), each with its
  lead preview image to show, per the body (one message per result batch).
- Need from Mars unchanged: PR #428 + #429 decisions + A1 cleanup list; 2587 WALK
  is next per rotation (worker already in flight).
