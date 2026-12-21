# RE-LAND LOSS NOTE — batches 2464–2467 (written by the 2469 run, 2026-11-19 ~02:40 CST, after VM reboot #28)

## What was destroyed
VM reboot #28 (boot Nov 19 08:31 UTC) wiped /tmp (tmpfs). The entire 2463–2468 /tmp-only chain was destroyed: batch summaries, run logs, upstream JSONs, and pre-authored scripts for batches 2464–2467. Batches 2463 and 2468 were reconstructed from content read during the 2469 run (see BATCH-2463-SUMMARY.md and BATCH-2468-SUMMARY.md, marked RECONSTRUCTED).

## What is LOST for 2464–2467 (do not guess or re-invent)
- Per-batch summary texts, run-log texts, upstream JSON files, loader/gh script copies, and daily-log entry drafts for batches 2464, 2465, 2466, 2467.
- Per-batch eye-check md5/size firsthand readings and exact run times for those four batches.

## What is KNOWN about 2464–2467 (grounded, not guessed)
- Batch numbers and order: 2464, 2465, 2466, 2467 ran as /tmp-only check runs during the quota block (~01:37–02:17 CST), between the 2463 run (~01:27) and the 2468 run (~02:17).
- Eye-check slots per the rotation SIT→WALK→IDLE→RUN→ATTACK-PUNCH→DANCE→GUARD→SIT: 2463 GUARD (verified), 2464 SIT, 2465 WALK, 2466 IDLE, 2467 RUN, 2468 ATTACK-PUNCH (verified), 2469 DANCE (verified). The 2463 summary states "Next: batch 2464, eye-check SIT"; the rotation is consistent across the verified batches.
- Upstream state throughout the chain: md5 81dbbd3cfd32687a2368223b52f7932b, all 6 dirs identical vs 2462 (verified by the 2463 and 2468 runs; the 2468 run's diff fell back to the 2462 home file).
- Manifest state throughout: a0ae2efd, 127 clips, staging 58 files / 115,629,453 B, previews 205 (verified by the 2463, 2468, and 2469 runs).
- Consecutive counts: 2463 = 436th, 2468 = 441st, 2469 = 442nd; home-landed stayed 412th (2462) until 2469 landed as 413th.
- The 2468 run noted the 2464/2465 runs made the same stale-label gate-probe error (pairs mislabeled 2463a/b, 2464a/b), relabelled in the 2468 record.

## Where partial substance may survive
- Goal timeline entries and lane/main chat reports from the 2464–2467 runs (runtime-stored, not home disk) — not re-verified by this run.
- This loss note is the authoritative record of the gap; do not fabricate per-batch details to fill it.
