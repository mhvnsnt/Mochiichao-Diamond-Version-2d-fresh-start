# Sprite Art show-and-tell run — 2026-11-19 16:26 CST (16:26:32 sched)

## Gate (firsthand)
- Probe 1626a FULL-OK: create rc=0 + append rc=0, tails verified; 5,500 B bulk write rc=0 (parent-bulk-1626.txt).
- Boot Nov 19 22:00 UTC (reboot #33, unchanged). Disk 76%, 37G free. No Blender running. No /tmp BATCH summaries (reboot #33 wipe; re-land is re-runs, not copy-back).
- GitHub verified firsthand via gh_check_1626.py (copy of gh_check_2504.py, rc=0): head 76adf22d (PR #427 merge, 2026-11-13T16:43:40Z), 13 open PRs [47, 48, 49, 51, 52, 53, 54, 55, 56, 57, 58, 312, 428] — unchanged from the 16:16 run. Pages API 404 (not enabled). No PR merged since 16:16. Netlify 503 per the 2504 worker (not re-verified this run).

## NEW since 16:16 run: batches 2502, 2503, 2504 home-landed
All three summaries read in full this run; preview md5s verified firsthand against worker claims (all match exactly). Figures identical to 2501 throughout: upstream md5 81dbbd3c, manifest a0ae2efd, 127 clips, staging 58 files / 115,629,453 B, previews 205, loader EXIT 0, vocab 83.
- 2502 RUN — 446th home-landed / 475th consecutive. Landed ~16:07–16:10 CST. Summary BATCH-2502-SUMMARY.md, 4,777 B, md5 699dc9b6. Preview run.png md5 448f38ba, 375,270 B — forward-leaning sprint stride, both feet airborne (worker eye-check; md5 verified this run).
- 2503 ATTACK-PUNCH — 447th / 476th. Landed ~16:14–16:17 CST. Summary BATCH-2503-SUMMARY.md, 5,058 B, md5 7c43ee3c. Preview attack-punch.png md5 538fcd1e, 350,582 B — arm extended in a clear punch, staggered stance (worker eye-check; md5 verified this run).
- 2504 DANCE — 448th / 477th. Landed ~16:19–16:21 CST. Summary BATCH-2504-SUMMARY.md, 5,277 B, md5 9e2b54d1. Preview b2-dance-lambada-36.png md5 8605a798, 337,824 B — EYE-CHECKED FIRSTHAND this run (image read): grey stick figure, one arm raised high, other wide, stepping leg lifted; unambiguously dance. Loader: dance => cmu-dance-lambada, frames 1-72.
- PR #428 noted only, not merged/adopted (per workers). No push/PR/merge by any batch.

## Bake render counts (current state, NOT new — no new files in sprite-art/ or sprites-bake/ since the 2026-11-16 23:46 baseline)
- Dorowani renders: 27 files on disk = idle 4 + walk front 4 + walk side 4 + ready 3 + attack 4 + hit 4 + faint 4 = 27/27 = 100% (hit_f0 mtime Oct 26 08:39 UTC).
- Gabu renders: 31 files = 28 sheet frames (idle 4, walk front 4, walk side 4, ready 3, attack front 5, hit 4, faint 4) + 3 attack-side 512px previews (not sheet frames). Sheet-frame count 28/31 = 90%; owed 3 attack-side sheet frames if the 31 target holds.
- NOTE: CHECKPOINT-BAKE-ARENA3D.md is stale (still says Dorowani 12/27, Gabu 1/31 from Oct 26 SEG 6) — disk counts above are the current truth. Coordinator to reconcile; this reporter run does not edit that checkpoint.

## Delivery
- Sent to Sprite Art lane chat e982873e-de97-4499-a7d0-597f8019178d (submission e08870e9-4c20-4621-a549-67b8656127d4) with the dance image first, plus run + attack-punch previews by path/md5.
- No goal entry from this run (landing parents own the entries per standing lane practice; 16:06/16:16 precedent).
- No worker spawned: batch 2505 GUARD re-run + land already in flight (autonomous-continue worker dbb8c78b, running at check time) — do not duplicate. Re-land queue 2505–2530 = 26 batches; 2531–2536 unverified.

## Next
- 2505 GUARD (449th/478th if it lands), then 2506–2530 in order.
