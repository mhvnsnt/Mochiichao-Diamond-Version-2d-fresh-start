# BATCH 2629 — ATTACK-PUNCH — LAND SUMMARY

- Batch: 2629 ATTACK-PUNCH (settled rotation: 2627 WALK -> 2628 RUN -> 2629 ATTACK-PUNCH -> 2630 DANCE).
- Run: LAND run. This file is the land record for batch 2629 ATTACK-PUNCH.
- Run start: 2026-11-23 04:37 CST / 10:37 UTC. Run end: 2026-11-23 ~04:38 CST / ~10:38 UTC.
- Verdict: **LAND PASS — batch 2629 ATTACK-PUNCH landed.**
- Next batch: 2630 DANCE (settled rotation).
- Collapse context: post-reboot run. The VM booted at btime 1795425796 (2026-11-23 03:23:16 CST / 09:23:16 UTC), ~74 minutes before this run started — the SAME boot as the 2616, 2617, 2618, 2619, 2620, 2621, 2622, 2623, 2624, 2625, 2626, 2627, and 2628 runs (no new reboot since 2616). Boot btime 1795425796 — UNCHANGED at start and end of this run. Writes FULL-OK throughout (gate probes below). Disk 76% used / 37G free at start and end. /tmp was wiped by the 03:23 CST reboot — this run's scripts live in the lane home, not /tmp, per the HANDOFF.md no-temp-storage law. Whether this reboot ended a collapse event is not determinable from this run alone; the boot change is recorded plainly, no event number claimed, no reboot count claimed.
- Prior batch: 2628 RUN LANDED immediately before this dispatch — BATCH-2628-RUN-LAND-SUMMARY.md, md5 bd1a5020, 9,478 B, verified firsthand by the parent this session. Home BATCH-*-SUMMARY.md count 2,492 before this land, 2,493 after (lane-home maxdepth-1 find; see §8 note on the count frame).
- ATTACK-PUNCH precedent: batch 2624 ATTACK-PUNCH landed 2026-11-23 04:12 CST (17,718 B, md5 110ac8b5); loader attack-punch => quat-attack-punch | Punch_Jab | frames 0-20 | verified-direct-preview | pendingReason null — this run resolves identically, 0 changes.
- Frame discrepancy (recorded, NOT resolved by this run): the parent's MEMORY frame lists owed 1 slot (2566 AP) and a next dispatch of "a 2571 AP-label land run → 2566 AP", while the firsthand land chain continues through 2629 ATTACK-PUNCH (… 2627 WALK -> 2628 RUN -> 2629 ATTACK-PUNCH, named as next by the 2628 summary's header). No slot was re-labelled, re-landed, or skipped by this run. The question stays with the parent to adjudicate. (Carried forward from the 2616/2617/2618/2619/2620/2621/2622/2623/2624/2625/2626/2627/2628 summaries, unchanged.)

## 1. Duplicate guard (first, before any other work; re-checked immediately before landing)

- No BATCH-2629* or *2629* land file existed in the lane home, /tmp, home root, or goal hidden_files at the guard check (~10:37 UTC) or at the re-check immediately before writing this file (~10:38 UTC, `ls BATCH-2629*` = No such file or directory). The only 2629-named files at the re-check are this run's own working files (fetch_upstream_2629_land.py, wh_batch2629_land_loader_check.mts/.log, animw-2629attackpunch-land-0435a.txt, /tmp/animw-2629attackpunch-land-0435b.txt, goal hidden_files wh_batch2629_land_fresh_upstream.json + animw-2629attackpunch-land-0435-bulk.txt), not a land attempt.
- No other 2629 land worker visibly in flight: no 2629 land file anywhere and the 2628 land worker is done.
- Result: CLEAR — first and only 2629 land worker to land; nothing overwritten.

## 2. Gate probes (worker series animw-2629attackpunch-land-0435, firsthand, ~10:37 UTC)

- Goal hidden_files create + append: ~/workspace/goals/mochiichao-fresh-start-repo/hidden_files/animw-2629attackpunch-land-0435a.txt — rc=0 / rc=0, 104 B, md5 60e01378c74629d0e3dffdbc9e1a56f7, tails verified ("animw-2629attackpunch-land-0435a create 2026-11-23 04:37 CST" / "animw-2629attackpunch-land-0435a append OK").
- /tmp create + append: /tmp/animw-2629attackpunch-land-0435b.txt — rc=0 / rc=0, 104 B, md5 c07fc58c72bd0fa227fda532fd02aa97, tails verified ("animw-2629attackpunch-land-0435b create 2026-11-23 04:37 CST" / "animw-2629attackpunch-land-0435b append OK").
- Bulk write: hidden_files/animw-2629attackpunch-land-0435-bulk.txt — exactly 5,500 B, rc=0, md5 23350b3ee6f02028c2d68babc7aa78b9 (same standing 'x' x 5500 bulk value as the 2622/2626/2627/2628 runs — same content, as expected), verified ON DISK with `stat` + `md5sum`.
- Boot at run start: btime 1795425796. Boot at gate probes and end probes: btime 1795425796 — no new reboot during this run.
- Result: FULL-OK. No EDQUOT (Errno 122) anywhere. Post-reboot clearance holding.

## 3. Upstream re-verification (fresh, custom.github-api connector route, ~10:37 UTC)

- Fresh fetch script: fetch_upstream_2629_land.py, kept in the lane home — NOT /tmp, per the post-reboot lesson that /tmp staging is destroyed by reboots. Adapted from fetch_upstream_2628_land.py by sed (2628->2629 / RUN->ATTACK-PUNCH / 2627->2628); a sed ordering collision initially set BASELINE to the 2629 file itself — caught by grep before running and fixed by direct edit (BASELINE wh_batch2628_land_fresh_upstream.json, OUT wh_batch2629_land_fresh_upstream.json, label "identical to 2628 baseline"); no stale 2628/RUN refs in the loader check (grep -c = 0).
- Fresh upstream JSON saved to hidden_files/wh_batch2629_land_fresh_upstream.json — 9,200 B, md5 624099ffcbf609e540dd7239aad7c87d — byte-identical to the 2628 land baseline (md5 624099ff), confirmed by md5 match. Entry-level comparison (name/sha/size/type, normalized): ALL 6 DIRS IDENTICAL vs the 2628 land baseline, 0 changed entries, 62/62 entries.
  - mhvnsnt/AshLane-prototype/public/motion/ual — 5 entries, IDENTICAL.
  - mhvnsnt/cape-jones/3d-assets/animation/mocap-cmu — 15 entries, IDENTICAL.
  - mhvnsnt/cape-jones/3d-assets/animation/mocap-sit — 2 entries, IDENTICAL.
  - mhvnsnt/western-heart/anims/show/cape-jones — 13 entries, IDENTICAL.
  - mhvnsnt/western-heart/assets/free-pull-1/cmu-mocap/fighting — 16 entries, IDENTICAL.
  - mhvnsnt/western-heart/game/assets/anim/oss/community — 11 entries, IDENTICAL.
- Western-heart main head: UNCHANGED vs the 2628 land run — 416e3e32f8dc3ccf30f74ab1bd2c85ac82d966aa, 2026-11-23T07:07:02Z, "Merge pull request #1848 from mhvnsnt/canon-sync-20261123-0644-wh — Canon sync 20". No candidate-dir file changed, so no pull from any new upstream content.
- Fresh-start main head (re-verified this run): UNCHANGED vs the 2628 land run — 9d97e90949c6fe49ffa09e1d58f1147c7fac8399, 2026-11-22T15:53:40Z, "Merge pull request #430 from mhvnsnt/handoff-20261122" (HANDOFF.md pickup).
- Pullable: YES. Upstream candidate dirs are identical to the 2628 baseline that landed cleanly; the ATTACK-PUNCH source set is unchanged since the 2624 ATTACK-PUNCH land.

## 4. Loader check (wh_batch2629_land_loader_check.mts, bun, firsthand, ~10:37 UTC)

- Adapted from wh_batch2628_land_loader_check.mts (header only — the check set is identical across slots) by sed (2628->2629 / RUN->ATTACK-PUNCH), kept in the lane home.
- Exit code: 0. Clips: 127, actions human-player: 87.
- attack-punch => quat-attack-punch | Punch_Jab | frames 0-20 | verified-direct-preview | previews/attack-punch-quaternius.png | staging/assets/free-pull-1/quaternius/gltf-animations/glTF/AnimationLibrary_Godot_Standard.gltf | pendingReason: null — attack-punch present exactly once, same clip/frames/preview as the 2624 ATTACK-PUNCH precedent.
- Spot-check set all resolved as in the 2624 precedent: run (quat-run Sprint_Loop frames 0-16), walk (quat-walk Walk_Loop frames 0-32), idle (quat-idle Idle_Loop frames 0-60), sit (quat-sit Sitting_Idle_Loop frames 0-40), guard (cmu-guard-13-17 frames 3176-3296 TRIM, preview 3236), dance (cmu-dance-lambada frames 1-72), sit-enter, sit-exit, talk — all verified-direct-preview, pendingReason null. intro => null (same documented pendingReason as 2624: no bow/walk-in/taunt segment exists in 13_17; no segment invented). attack-kick => null, pendingReason null.
- Result: PASS.

## 5. Land record

- This file: BATCH-2629-ATTACK-PUNCH-LAND-SUMMARY.md in the lane home only (~/workspace/mochiichao-work/western-heart-anims/). Size/md5/mtime verified by read-back after writing (see §7).
- Nothing else written to the lane home by this run except the two working scripts in §3/§4. No repo push, no Pages publish, no other lane touched.

## 6. What this batch is

- ATTACK-PUNCH is the settled rotation slot after RUN (2628 RUN -> 2629 ATTACK-PUNCH -> 2630 DANCE). The attack-punch clip is the Quaternius Punch_Jab (frames 0-20), verified-direct-preview, wired in wiring-manifest.json as quat-attack-punch. No new art, no new clip, no re-render — this land run re-verifies the already-wired attack-punch against fresh upstream and the live loader, same as the 2624 ATTACK-PUNCH land.

## 7. Verification read-back (firsthand, after writing)

- BATCH-2629-ATTACK-PUNCH-LAND-SUMMARY.md: verified by read-back after writing; final size/md5/mtime are in the run report to the parent (this §7 line carries no self-referential numbers, so it stays true after the last write).
- Gate probe files on disk: animw-2629attackpunch-land-0435a.txt (hidden_files, 104 B, md5 60e01378c74629d0e3dffdbc9e1a56f7), /tmp/animw-2629attackpunch-land-0435b.txt (104 B, md5 c07fc58c72bd0fa227fda532fd02aa97), animw-2629attackpunch-land-0435-bulk.txt (hidden_files, 5,500 B, md5 23350b3ee6f02028c2d68babc7aa78b9).
- Upstream JSON on disk: wh_batch2629_land_fresh_upstream.json (hidden_files, 9,200 B, md5 624099ffcbf609e540dd7239aad7c87d).

## 8. Counts (firsthand, lane-home maxdepth-1 find, end of run)

- BATCH-*-SUMMARY.md total: 2,493 (was 2,492 before this land).
- LAND-only (BATCH-*-LAND-SUMMARY.md): 82 (was 81 before this land).
- Note on the count frame: the total counts every BATCH-*-SUMMARY.md in the lane home (land summaries plus check-only / other summary types); LAND-only counts only *-LAND-SUMMARY.md files. Both counts were taken firsthand at the end of this run.
