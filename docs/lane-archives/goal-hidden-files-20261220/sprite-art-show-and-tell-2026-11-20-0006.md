# Sprite Art show-and-tell run — 2026-11-20 ~00:06–00:12 CST

## Batch 2520 WALK — LANDED, verified firsthand this run

- Summary: `~/workspace/mochiichao-work/western-heart-anims/BATCH-2520-SUMMARY.md`, 5,557 B, md5 `2753e0a07b1599cc6bc79f6f048cdf85` (matches the parent read-back exactly).
- 2520 = WALK, **464th home-landed / 493rd consecutive**. Landed ~22:29 CST Nov 19, re-run + land after event-41 clearance.
- Eye-check preview verified firsthand this run (viewed the image): `~/workspace/mochiichao-work/western-heart-anims/previews/walk.png`, md5 `2cadfb9aca0e68e8d3acdf7b2654cd9b`, 378,836 B — orange/gold mannequin mid-stride, one leg forward, one trailing with foot lifted, arms swinging, slight forward lean. WALK PASS. Matches the event-41 check-only record's walk md5 exactly.
- Loader: `walk` → `quat-walk`, clip `Walk_Loop`, frames 0-32.

## Batch 2521 IDLE — LANDED, verified firsthand this run

- Summary: `~/workspace/mochiichao-work/western-heart-anims/BATCH-2521-SUMMARY.md`, 5,372 B, md5 `591d46f547aff90008abf1b4ecb3b23c`.
- 2521 = IDLE, **465th home-landed / 494th consecutive**. Landed ~00:04–00:08 CST, full re-run + land after event-42 clearance (its event-42 check-only /tmp record was destroyed by the reboot #37 /tmp wipe).
- Eye-check preview verified firsthand this run (viewed the image): `~/workspace/mochiichao-work/western-heart-anims/previews/idle.png`, md5 `7805f8f2dfd9ce1098ca8c436e633457`, 379,394 B — orange/gold mannequin standing upright, head slightly bowed, arms hanging relaxed at sides, both feet planted. IDLE PASS.
- Loader: `idle` → `quat-idle`, clip `Idle_Loop`, frames 0-60.
- 2521 worker (agent 1aea1139) finished: verdict LANDED, summary verified by re-read.

## Collapse event 42 — CLEARED ~00:02 CST via reboot #37

- Onset bounded (22:29, ~23:37] CST Nov 19; ~2.5 h. Firsthand parent failure: probe 0001a EDQUOT ~00:01 CST. Last good = 2520 WALK landing ~22:29 + parent probes FULL-OK 22:27–22:29.
- Clearance holding this run: gate met firsthand — probes 0006a (home-root) + 0006b (hidden_files) FULL-OK (creates rc=0 both paths, appends rc=0, tails verified) + 5,500 B bulk write rc=0 (`hidden_files/showtell-bulk-0006.txt`, md5 `23350b3e`). Boot still Nov 20 06:02 UTC (reboot #37), verified by `who -b`.
- Loss: reboot #37 /tmp wipe destroyed ALL event-42 check-only summaries (2521–2539) and the 2540 event-41 record. Re-land = fresh re-runs in order from 2521, not copy-back. 2521 re-landed this run; 2520 anchor verified still on home.
- No new collapse (count stays 42).

## Repo / Pages — unchanged

- Live main head verified firsthand via `gh_check_0006.py` (rc=0): `76adf22d`, PR #427 merge, 2026-11-13T16:43:40Z. 13 open PRs [47, 48, 49, 51, 52, 53, 54, 55, 56, 57, 58, 312, 428]. No merges since 2026-11-13. Pages API 404 (not enabled).
- Live site still HTTP 404 per the autonomous-continue browser check 00:04 CST (10th live 404, "Site not found · GitHub Pages", no JS bundle, no game content). Standing blocker; no rebuild without Mars's yes.
- PR #428 still open and unmerged — Mars's call (confirm-or-deny), carried in every batch post.

## Sprite-art state — unchanged otherwise

- Bake counts verified firsthand (background find, same method as 22:26): sprites-bake PNG 534 / JSON 375 / rigged PNG 206, sprite-art webp 250 — all identical to the 22:26 run.
- Reconciled: v2-proof 67 files total (66 PNGs + 1 .blend) — the 22:26 "67" counts all files, not PNGs; my first png-only count of 66 is the same set, no change. renders-v2 44 files = 22 dorowani + 22 gabu ("22/22"). sheets-rigged 127 PNGs (dorowani 63 files / gabu 68 files).
- `find` for files newer than 2026-11-19 22:26 under sprites-bake and sprite-art: empty — nothing changed since 22:26.
- Upstream / manifest / staging / previews identical to 2520: upstream md5 `81dbbd3c`, manifest `a0ae2efd` / 127 clips, staging 58 files / 115,629,453 B, previews 205.
- Lane log mtime 2026-11-17 22:48 UTC; CHECKPOINT-V2-VERIFICATION.md Oct 27; CHECKPOINT-COORDINATOR.md Oct 26 — all unchanged, no new proof file, no new decision staged.

## Queue / chain / workers

- Re-land queue after these landings: 2522–2540 = 19 batches. Chain 2482–2540 = 59 batches, landed 40/59 = 68%.
- Batch 2522 RUN re-run + land NOT dispatched this run: the autonomous-continue parent (agent d2edd4fd) is still running and owns the next dispatch; the queue is advancing, not stalled. Do NOT spawn another.
- Label note carried (not re-litigated): landed record is 2517 DANCE / 2518 GUARD / 2519 SIT per the settled rotation in the landed summaries; the other frame's 2517 = ATTACK-PUNCH adjudication stands unresolved in the daily log. The 2520 WALK / 2521 IDLE labels agree in both frames, so no dispatch ambiguity for the next batch: 2522 RUN.
- MEMORY.md changed during this run (parallel parent appended event-42 record); substance agrees with this log — no action.

## Lane report

- Sent to Sprite Art lane chat (e982873e-de97-4499-a7d0-597f8019178d) with both eye-check images named for showing.

## Probe files left by this run (evidence)

- `~/showtell-probe-0006a.txt`, `~/workspace/goals/mochiichao-fresh-start-repo/hidden_files/showtell-probe-0006b.txt`, `~/workspace/goals/mochiichao-fresh-start-repo/hidden_files/showtell-bulk-0006.txt` (5,500 B), `~/workspace/goals/mochiichao-fresh-start-repo/hidden_files/gh_check_0006.py` + `.out`.
