# BATCH 2627 — WALK — LAND SUMMARY

- Batch: 2627 WALK (settled rotation: 2626 GUARD -> 2627 WALK -> 2628 RUN).
- Run: LAND run. This file is the land record for batch 2627 WALK.
- Run start: 2026-11-23 04:27 CST / 10:27 UTC. Run end: 2026-11-23 ~04:30 CST / ~10:30 UTC.
- Verdict: **LAND PASS — batch 2627 WALK landed.**
- Next batch: 2628 RUN (settled rotation).
- Collapse context: post-reboot run. The VM booted at btime 1795425796 (2026-11-23 03:23:16 CST / 09:23:16 UTC), ~64 minutes before this run started — the SAME boot as the 2616, 2617, 2618, 2619, 2620, 2621, 2622, 2623, 2624, 2625, and 2626 runs (no new reboot since 2616). Boot btime 1795425796 — UNCHANGED at start and end of this run. Writes FULL-OK throughout (gate probes below). Disk 76% used / 37G free at start and end. /tmp was wiped by the 03:23 CST reboot — this run's scripts live in the lane home, not /tmp, per the HANDOFF.md no-temp-storage law. Whether this reboot ended a collapse event is not determinable from this run alone; the boot change is recorded plainly, no event number claimed, no reboot count claimed.
- Prior batch: 2626 GUARD LANDED immediately before this dispatch — BATCH-2626-GUARD-LAND-SUMMARY.md, md5 5efcbdbdc8bbdcf90e885bddc1d1df81, 9,341 B, verified firsthand by read-back this run. Home BATCH-*-SUMMARY.md count 2,490 before this land, 2,491 after (lane-home maxdepth-1 find; see §8 note on the count frame).
- WALK precedent: batch 2622 WALK landed 2026-11-23 03:58 CST; batch 2617 WALK landed 2026-11-23 03:30 CST; batch 2611 WALK landed 2026-11-22 22:09 CST; batch 2605 WALK landed 2026-11-22 17:27 CST — walk resolves identically in all of them (quat-walk | Walk_Loop | frames 0-32 | verified-direct-preview | previews/walk.png | pendingReason null), 0 changes.
- Frame discrepancy (recorded, NOT resolved by this run): the parent's MEMORY frame lists owed 1 slot (2566 AP) and a next dispatch of "a 2571 AP-label land run → 2566 AP", while the firsthand land chain continues through 2627 WALK (… 2625 DANCE -> 2626 GUARD -> 2627 WALK, named as next by the 2626 summary's header). No slot was re-labelled, re-landed, or skipped by this run. The question stays with the parent to adjudicate. (Carried forward from the 2616/2617/2618/2619/2620/2621/2622/2623/2624/2625/2626 summaries, unchanged.)

## 1. Duplicate guard (first, before any other work; re-checked immediately before landing)

- No BATCH-2627* or *2627* file existed in the lane home, /tmp, home root, or goal hidden_files at the guard check (~10:27 UTC) or at the re-check immediately before writing this file (~10:30 UTC, `ls BATCH-2627*` = No such file or directory). The only 2627-named files at the re-check are this run's own working files (fetch_upstream_2627_land.py, wh_batch2627_land_loader_check.mts, worker-probe-2627walk-land-0427a.txt, /tmp/worker-probe-2627walk-land-0427b.txt, goal hidden_files wh_batch2627_land_fresh_upstream.json + animw-bulk-2627walk-land-0427.txt), not a land attempt.
- No other 2627 land worker visibly in flight: no 2627 files anywhere and the 2626 land worker is done.
- Result: CLEAR — first and only 2627 land worker to land; nothing overwritten.

## 2. Gate probes (worker series animw-2627walk-land-0427, firsthand, ~10:27 UTC)

- Goal hidden_files create + append: ~/workspace/goals/mochiichao-fresh-start-repo/hidden_files/worker-probe-2627walk-land-0427a.txt — rc=0 / rc=0, md5 68e571649d18f5eaa6bb6664fed0e2ff, tails verified ("animw-2627walk-land-0427 probe a create" / "animw-2627walk-land-0427 probe a append").
- /tmp create + append: /tmp/worker-probe-2627walk-land-0427b.txt — rc=0 / rc=0, md5 ce49ef13f3b3e60197d5b355abf40efa, tails verified ("animw-2627walk-land-0427 probe b create" / "animw-2627walk-land-0427 probe b append").
- Bulk write: hidden_files/animw-bulk-2627walk-land-0427.txt — exactly 5,500 B, rc=0, md5 23350b3ee6f02028c2d68babc7aa78b9 (same standing 'x' x 5500 bulk value as the 2622/2626 runs — same content, as expected), verified ON DISK with `stat` + `md5sum`.
- Boot at run start: btime 1795425796. Boot at gate probes and end probes: btime 1795425796 — no new reboot during this run.
- Result: FULL-OK. No EDQUOT (Errno 122) anywhere. Post-reboot clearance holding.

## 3. Upstream re-verification (fresh, custom.github-api connector route, ~10:27 UTC)

- Fresh fetch script: fetch_upstream_2627_land.py, kept in the lane home — NOT /tmp, per the post-reboot lesson that /tmp staging is destroyed by reboots. Adapted from fetch_upstream_2626_land.py by sed (2626->2627 / GUARD->WALK / 2625->2626); OUT/BASELINE paths grep-verified after adapting (BASELINE wh_batch2626_land_fresh_upstream.json, OUT wh_batch2627_land_fresh_upstream.json, label "identical to 2626 baseline") — no sed bug this run, no stale 2625/GUARD refs (grep -c "2625|GUARD" = 0 in both scripts).
- Fresh upstream JSON saved to hidden_files/wh_batch2627_land_fresh_upstream.json — 9,200 B, md5 624099ffcbf609e540dd7239aad7c87d — byte-identical to the 2626 land baseline (md5 624099ff), confirmed by md5 match. Entry-level comparison (name/sha/size/type, normalized): ALL 6 DIRS IDENTICAL vs the 2626 land baseline, 0 changed entries, 62/62 entries.
  - mhvnsnt/AshLane-prototype/public/motion/ual — 5 entries, IDENTICAL.
  - mhvnsnt/cape-jones/3d-assets/animation/mocap-cmu — 15 entries, IDENTICAL.
  - mhvnsnt/cape-jones/3d-assets/animation/mocap-sit — 2 entries, IDENTICAL.
  - mhvnsnt/western-heart/anims/show/cape-jones — 13 entries, IDENTICAL.
  - mhvnsnt/western-heart/assets/free-pull-1/cmu-mocap/fighting — 16 entries, IDENTICAL.
  - mhvnsnt/western-heart/game/assets/anim/oss/community — 11 entries, IDENTICAL.
- Western-heart main head: UNCHANGED vs the 2626 land run — 416e3e32f8dc3ccf30f74ab1bd2c85ac82d966aa, 2026-11-23T07:07:02Z, "Merge pull request #1848 from mhvnsnt/canon-sync-20261123-0644-wh — Canon sync 20". No candidate-dir file changed, so no pull from any new upstream content.
- Fresh-start main head (re-verified this run): UNCHANGED vs the 2626 land run — 9d97e90949c6fe49ffa09e1d58f1147c7fac8399, 2026-11-22T15:53:40Z, "Merge pull request #430 from mhvnsnt/handoff-20261122" (HANDOFF.md pickup).
- Pullable: YES. Upstream candidate dirs are identical to the 2626 baseline that landed cleanly; the WALK source set is unchanged since the 2605/2611/2617/2622 WALK lands.

## 4. Loader check (wh_batch2627_land_loader_check.mts, bun, firsthand, ~10:28 UTC)

- Adapted from wh_batch2626_land_loader_check.mts (header only — the check set is identical across slots) by sed (2626->2627 / GUARD->WALK), kept in the lane home.
- Exit code: 0. Clips: 127, actions human-player: 87.
- walk => quat-walk | Walk_Loop | frames 0-32 | verified-direct-preview | previews/walk.png | staging/assets/free-pull-1/quaternius/gltf-animations/glTF/AnimationLibrary_Godot_Standard.gltf | pendingReason: null — walk present exactly once, same clip/frames/preview as the 2622 WALK precedent.
- Spot-check set all resolved as in the 2622 precedent: run (quat-run Sprint_Loop), idle (quat-idle Idle_Loop), sit (quat-sit Sitting_Idle_Loop), guard (cmu-guard-13-17 frames 3176-3296 TRIM, preview 3236), dance (cmu-dance-lambada frames 1-72), attack-punch (quat-attack-punch Punch_Jab), sit-enter, sit-exit, talk — all verified-direct-preview, pendingReason null. intro => null (same documented pendingReason as 2622: no bow/walk-in/taunt segment exists in 13_17; no segment invented). attack-kick => null, pendingReason null.
- Result: PASS.

## 5. Land record

- This file: BATCH-2627-WALK-LAND-SUMMARY.md in the lane home only (~/workspace/mochiichao-work/western-heart-anims/). Size/md5/mtime verified by read-back after writing (see §7).
- Nothing else written to the lane home by this run except the two working scripts in §3/§4. No repo push, no Pages publish, no other lane touched.

## 6. What this batch is

- WALK is the settled rotation slot after GUARD (2626 GUARD -> 2627 WALK -> 2628 RUN). The walk clip is the Quaternius Walk_Loop (frames 0-32), verified-direct-preview, wired in wiring-manifest.json as quat-walk. No new art, no new clip, no re-render — this land run re-verifies the already-wired walk against fresh upstream and the live loader, same as the 2605/2611/2617/2622 WALK lands.

## 7. Verification read-back (firsthand, after writing)

- BATCH-2627-WALK-LAND-SUMMARY.md: verified by read-back after writing; final size/md5/mtime are in the run report to the parent (this §7 line carries no self-referential numbers, so it stays true after the last write).
- Gate probe files on disk: worker-probe-2627walk-land-0427a.txt (hidden_files), /tmp/worker-probe-2627walk-land-0427b.txt, animw-bulk-2627walk-land-0427.txt (hidden_files, 5,500 B, md5 23350b3ee6f02028c2d68babc7aa78b9).
- Upstream JSON on disk: wh_batch2627_land_fresh_upstream.json (hidden_files, 9,200 B, md5 624099ffcbf609e540dd7239aad7c87d).

## 8. Counts (firsthand, lane-home maxdepth-1 find, end of run)

- BATCH-*-SUMMARY.md total: 2,491 (was 2,490 before this land).
- LAND-only (BATCH-*-LAND-SUMMARY.md): 80 (was 79 before this land).
- Note on the count frame: the total counts every BATCH-*-SUMMARY.md in the lane home (land summaries plus check-only / other summary types); LAND-only counts only *-LAND-SUMMARY.md files. Both counts were taken firsthand at the end of this run.
