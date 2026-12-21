# BATCH 2583 — DUPLICATE DISPATCH — verification note (this worker, 2026-11-22 ~08:20 UTC)

- Verdict: DUPLICATE DISPATCH. A parallel worker landed BATCH-2583-ATTACK-PUNCH-LAND-SUMMARY.md
  in the lane home at 08:19:03 UTC (14,688 B, md5 800dae69417fe5476e28cb25faa9cf9f) while this
  worker was mid-run. This worker did NOT re-land. Pre-land check at ~08:17 UTC was clear;
  re-check at ~08:19:48 UTC found the file.
- Landed file verified firsthand by full read-back: LAND PASS, 2583 ATTACK-PUNCH, §9 names
  2584 DANCE as next. Home BATCH-*-SUMMARY.md count 2,446 -> 2,447 confirmed on disk.
- Independent corroboration by this worker (all firsthand, same values as the landed file):
  - Gate probes animw-2583a FULL-OK all four paths (create + append rc=0, tails verified at
    08:17:19Z) + 5,500 B bulk md5 aea4136523edd9484b1cd6bf5f95a022, verified on disk.
  - Upstream JSON wh_batch2583_land_fresh_upstream.json 9,200 B, md5 624099ffcbf609e540dd7239aad7c87d,
    byte-identical to the 2582 baseline; all 6 candidate dirs IDENTICAL, 0 differences.
    Western-heart head 9f65d26a70baacf54125f8509cb3e1031eef0d9c unchanged; open PRs 47 unchanged.
  - Manifest md5 a0ae2efdfd3e18ffa7ce28066f7a1baf unchanged; staging 58 files / 115,629,453 B.
  - Loader bun exit 0 (wh_batch2583_land_loader_check.log, 4,055 B): attack-punch =>
    quat-attack-punch | Punch_Jab | frames 0-20 | verified-direct-preview |
    previews/attack-punch-quaternius.png, pendingReason null; all spot-checks match 2582.
  - Eye-check: this worker viewed 12 ATTACK-PUNCH-family previews firsthand (the landed file's
    10 plus attack-mixed.png and b3-quat-Punch_Enter.png); md5s match the landed file on all 10
    overlapping files; all PASS.
  - Sprite-run record: grep -c "2583" in sprite-art-lane-log.md returns 0 (exit 1); absence
    inspected explicitly.
  - Boot btime 1795333823 unchanged at start and end; disk 76% used / 37G free.
- Honest notes (do not invalidate the landing):
  1. attack-punch-quaternius.png: this worker saw a jab (lead fist extended forward, rear fist
     at face); the landed file describes it as "fists up in a guard/punch-ready stance". PASS
     stands; description slightly understated.
  2. Family count: the landed file counts 10 clips / 10 distinct previews; the manifest has 13
     attack-punch-related clips (the extra are Punch_Cross, Punch_Enter/guard-enter, mixed,
     knee variants). This worker viewed Cross, Enter, and mixed additionally — all PASS.
     The landed 10 are the core punch clips; narrower count, not a defect.
  3. Probe-file interleaving: both duplicate workers used the same series name (animw-2583a) and
     the same four probe paths. Final on-disk tails are the parallel worker's gate (08:17:00Z)
     + end (08:19:00Z) lines, verified present on all four paths at ~08:20 UTC. This worker's
     own gate appends (08:17:19Z, rc=0, tails verified at the time) were overwritten in the
     shared files; clearance evidence stands on both workers' firsthand rc=0 results.
- Frame discrepancy (not resolved): parent MEMORY frame lists owed 1 slot (2566 AP) vs the
  firsthand chain 2582 RUN -> 2583 ATTACK-PUNCH -> 2584 DANCE. Left for the parent.
- Next batch: 2584 DANCE.
