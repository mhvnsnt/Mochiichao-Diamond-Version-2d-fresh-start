# BATCH 2595 — ATTACK-PUNCH — LAND SUMMARY

- Batch: 2595 ATTACK-PUNCH (settled rotation: 2593 WALK -> 2594 RUN -> 2595 ATTACK-PUNCH -> 2596 DANCE next).
- Run start: 2026-11-22 13:15 CST / 19:15 UTC. Run end (land): 2026-11-22 ~13:18 CST / ~19:18 UTC.
- Verdict: LAND PASS.
- Collapse context: post-reboot run. The VM rebooted at btime 1795374045 (2026-11-22 19:00:45 UTC / 13:00:45 CST). Boot btime 1795374045 — UNCHANGED at start and end of this run (record btime + UTC time; boot-number frames differ between lanes, never rely on the frame number alone). Writes FULL-OK throughout (gate probes below). Disk 76% used / 37G free at start and end. /tmp was wiped by the 13:00 CST reboot — this run's scripts and reports live in the lane home, NOT /tmp, per the HANDOFF.md no-temp-storage law.
- Frame discrepancy (recorded, NOT resolved by this run): the parent's MEMORY frame lists owed 1 slot (2566 AP) and a next dispatch of "a 2571 AP-label land run → 2566 AP", while the firsthand land chain continues through 2594 RUN (… 2589 ATTACK-PUNCH -> 2590 DANCE -> 2591 GUARD -> 2592 SIT -> 2593 WALK -> 2594 RUN -> 2595 ATTACK-PUNCH). No slot was re-labelled, re-landed, or skipped by this run. The question stays with the parent to adjudicate.
- Prior batch: 2594 RUN LANDED immediately before this dispatch — BATCH-2594-RUN-LAND-SUMMARY.md, verified firsthand by the parent this run (13,978 B, md5 6e6a688c41cdc4ae3fcdea37b2f197eb). Home BATCH-*-SUMMARY.md count 2,458 before this land -> 2,459 after.
- ATTACK-PUNCH precedent: batch 2589 ATTACK-PUNCH landed 2026-11-22 10:26 UTC — BATCH-2589-ATTACK-PUNCH-LAND-SUMMARY.md, 15,836 B, md5 7d2b0822893d9aa117653406c0e9421e.
- Check-only basis: BATCH-2595-ATTACK-PUNCH-CHECKONLY-20261122-1310.md, 6,885 B, md5 e27a9eaa7256d912ad816d2acb5d8535, verified firsthand by the parent this run — verdict CHECK-ONLY PASS, ready to land.
- Duplicate guard: pre-land collision check found NO BATCH-2595-ATTACK-PUNCH-LAND-SUMMARY.md in the lane home, /tmp, home root, or goal hidden_files (checked at ~19:16 UTC and re-checked immediately before landing, ~19:16 UTC — still clear; the only 2595-named files present were the check-only report, fetch_upstream_2595.py, worker probes 1310a/1310b, and the Nov 17 parent-probe-2595.txt, none of them a land file). This run is the first and only 2595 land worker; no other 2595 land worker running (ps grep empty).

## 1. Gate probes (worker series animw-2595attack-land-1316, firsthand, ~19:16 UTC)

- Lane-home create + append: ~/workspace/mochiichao-work/western-heart-anims/worker-probe-2595attack-land-1316a.txt — rc=0 / rc=0, 144 B, md5 96f93cfc042579173f544179c4adea96, tail verified ("[WORKER PROBE animw-2595attack-land-1316a] append line 2 — lane-home append OK").
- /tmp create + append: /tmp/worker-probe-2595attack-land-1316b.txt — rc=0 / rc=0, 134 B, md5 41a72fc6938dacce829b9b3052d24fa8, tail verified ("[WORKER PROBE animw-2595attack-land-1316b] append line 2 — /tmp append OK").
- Bulk write: hidden_files/worker-bulk-2595attack-land-1316.txt — exactly 5,500 B, rc=0, md5 618385a16c7c3ff023a5bc287147f005, verified ON DISK with `stat` + `md5sum`.
- Parent probes cross-check: parent series 1305a FULL-OK firsthand (creates + appends rc=0 on /tmp, home root, goal hidden_files; 5,501 B bulk rc=0, md5 2baf31062ee393c11889c397e0f67b98), per the check-only report. Consistent with this run's FULL-OK.
- Boot at run start: btime 1795374045. Boot at run end: btime 1795374045 — no new reboot during the run.
- Result: FULL-OK. No EDQUOT (Errno 122) anywhere. Post-reboot clearance holding.

## 2. Upstream re-verification (fresh, custom.github-api connector route, ~19:16 UTC)

- Fresh fetch script: fetch_upstream_2595_land.py in the lane home (adapted from fetch_upstream_2595.py by sed: OUT -> wh_batch2595_land_fresh_upstream.json, BASELINE -> wh_batch2595_checkonly_fresh_upstream.json; the check-only baseline file was NOT overwritten). Script kept in the lane home — NOT /tmp, per the post-reboot lesson that /tmp staging is destroyed by reboots.
- Fresh upstream JSON saved to hidden_files/wh_batch2595_land_fresh_upstream.json — 9,200 B, md5 624099ffcbf609e540dd7239aad7c87d — entry-level comparison (name/sha/size/type, normalized): ALL 6 DIRS IDENTICAL vs the 2595 check-only baseline (upstream JSON md5 624099ff — byte-identical to the 2594 baseline file), 0 changed entries, 62/62 entries.
  - mhvnsnt/AshLane-prototype/public/motion/ual — 5 entries, IDENTICAL.
  - mhvnsnt/cape-jones/3d-assets/animation/mocap-cmu — 15 entries, IDENTICAL.
  - mhvnsnt/cape-jones/3d-assets/animation/mocap-sit — 2 entries, IDENTICAL.
  - mhvnsnt/western-heart/anims/show/cape-jones — 13 entries, IDENTICAL.
  - mhvnsnt/western-heart/assets/free-pull-1/cmu-mocap/fighting — 16 entries, IDENTICAL.
  - mhvnsnt/western-heart/game/assets/anim/oss/community — 11 entries, IDENTICAL.
- Western-heart main head: UNCHANGED vs the 2595 check-only run — 6f1726a3b1f059b4b370df935271d10ac8cbdcb5, 2026-11-22T17:56:06Z, "Merge pull request #911 from mhvnsnt/fix/select-card-defaults-20261023" (select-card audit, outside candidate dirs). No candidate-dir file changed, so no pull from any new upstream content.
- Fresh-start main head: UNCHANGED vs the 2595 check-only run — 9d97e90949c6fe49ffa09e1d58f1147c7fac8399, 2026-11-22T15:53:40Z, "Merge pull request #430 from mhvnsnt/handoff-20261122" (HANDOFF.md, 66 additions / 0 deletions).
- Pullable: YES. Upstream is identical to the 2594 baseline that landed cleanly; the ATTACK-PUNCH source set (fighting BVH dir, 16 entries, incl. 135/143/144/14/17/86 clips) is unchanged since the 2589 ATTACK-PUNCH land.

## 3. What this run did and did not do

- DID: duplicate guard (twice — at start and immediately before landing), gate probes (lane-home + /tmp + 5,500 B bulk), fresh upstream fetch + entry-level diff vs the 2595 check-only baseline, western-heart + fresh-start head checks, this land summary in the lane home, verified by full read-back (size + md5 below).
- DID NOT: touch any repo/PR/Pages publish, delete anything, hand-edit any sheet, re-label/re-land/skip any slot.
- Next step: batch 2596 DANCE, next in the settled rotation (2593 WALK -> 2594 RUN -> 2595 ATTACK-PUNCH -> 2596 DANCE).

## 4. Land verification (read-back, firsthand)

- File: ~/workspace/mochiichao-work/western-heart-anims/BATCH-2595-ATTACK-PUNCH-LAND-SUMMARY.md — verified by full read-back after write; size + md5 recorded in the run report (see §5 end-of-run probes).
- Home BATCH-*-SUMMARY.md count: 2,458 before -> 2,459 after this land.

## 5. End-of-run probes (firsthand, ~19:17 UTC, after the land write)

- Lane-home end append: worker-probe-2595attack-land-1316a.txt — append rc=0, tail verified ("[WORKER PROBE animw-2595attack-land-1316a] end-of-run append — land written, btime re-check follows"), final 246 B, md5 935df266c60ec5d0811819ec45159034.
- /tmp end append: /tmp/worker-probe-2595attack-land-1316b.txt — append rc=0, tail verified ("[WORKER PROBE animw-2595attack-land-1316b] end-of-run append — land written, btime re-check follows"), final 236 B, md5 ecf0a43362e2e977841d24e4893a8a91.
- Boot at run end: btime 1795374045 — UNCHANGED from run start; no new reboot during the run. Disk 76% used / 37G free at run end. Writes FULL-OK throughout; no EDQUOT anywhere.
