# BATCH 2651 — GUARD — LAND SUMMARY

- Batch: 2651 GUARD (settled rotation: 2643 GUARD -> 2644 WALK -> 2645 RUN -> 2646 DANCE -> 2647 GUARD -> 2648 WALK -> 2649 RUN -> 2650 DANCE -> 2651 GUARD).
- Run: LAND run. This file is the land record for batch 2651 GUARD.
- Run start: 2026-11-23 ~17:15 CST / ~23:15 UTC. Run end: 2026-11-23 ~17:16 CST / ~23:16 UTC.
- Verdict: **LAND PASS — batch 2651 GUARD landed.**
- Next batch: 2652 WALK (settled rotation: ... 2650 DANCE -> 2651 GUARD -> 2652 WALK; repeating WALK -> RUN -> DANCE -> GUARD cycle).
- Parent adjudication (firsthand, this run's dispatch): the 2650 summary's "2651 WALK" breaks its own stated cycle and the observed 2687-2699 rotation (DANCE -> GUARD); the parent adjudicated the next slot as 2651 GUARD, and this run lands GUARD. No slot was re-labelled, re-landed, or skipped by this run.
- Collapse context: boot btime 1795474919 (2026-11-23 17:01:59 CST / 23:01:59 UTC) — SAME as the 2650 land run's boot. No new reboot during this run; boot unchanged at start, gate, and end. No collapse was observed by this run — gate probes FULL-OK — so no event number is claimed and no reboot count is claimed. Writes FULL-OK throughout (gate probes below). Disk 76% used / 37G free at start and end.
- Prior batch: 2650 DANCE LANDED immediately before this dispatch — BATCH-2650-DANCE-LAND-SUMMARY.md, verified firsthand by read-back in this run (12,419 B, md5 f24d46979325a3e23233c467bbb7efc0, matching the dispatch expectation; this run re-confirmed its presence by the counts in §8 matching its "2,514 after / 103 after").
- Frame discrepancy (recorded, NOT resolved by this run): the parent's MEMORY frame lists owed 1 slot (2566 AP) and a next dispatch of "a 2571 AP-label land run → 2566 AP", while the firsthand land chain continues through 2651 GUARD (… 2643 GUARD -> 2644 WALK -> 2645 RUN -> 2646 DANCE -> 2647 GUARD -> 2648 WALK -> 2649 RUN -> 2650 DANCE -> 2651 GUARD, named as next by the parent's adjudication of the 2650 summary's §11). No slot was re-labelled, re-landed, or skipped by this run. The question stays with the parent to adjudicate. (Carried forward from the 2626/2630/2631/2632/2633/2634/2635/2636/2637/2638/2639/2640/2641/2642/2643/2644/2645/2646/2647/2648/2649/2650 summaries, unchanged.)

## 1. Duplicate guard (first, before any other work; re-checked immediately before landing)

- No BATCH-2651* land file existed in the lane home, /tmp, home root, goal files/, or goal hidden_files/ at the guard check (~23:15 UTC) or at the re-check immediately before writing this file (~23:16 UTC). The only 2651-named files anywhere are the parent's probe files (goal hidden_files parent-probe-2651b.txt, parent-bulk-2651.txt) and this run's own working files (fetch_upstream_2651_land.py, wh_batch2651_land_loader_check.mts/.log, animw-2651guard-land-1000a.txt, /tmp/animw-2651guard-land-1000b.txt, goal hidden_files wh_batch2651_land_fresh_upstream.json + animw-bulk-2651guard-land-1000.txt, /tmp/2651-pages-animw-1000.html) — not a land attempt.
- Result: CLEAR — first and only 2651 land worker to land; nothing overwritten.

## 2. Gate probes (worker series animw-2651guard-land-1000, firsthand, ~23:15 UTC)

- Goal hidden_files create + append: ~/workspace/goals/mochiichao-fresh-start-repo/hidden_files/animw-2651guard-land-1000a.txt — rc=0 / rc=0, 78 B at gate time, tails verified ("animw-2651guard-land-1000a gate create" / "animw-2651guard-land-1000a gate append").
- /tmp create + append: /tmp/animw-2651guard-land-1000b.txt — rc=0 / rc=0, 78 B at gate time, tails verified ("animw-2651guard-land-1000b gate create" / "animw-2651guard-land-1000b gate append").
- Bulk write: hidden_files/animw-bulk-2651guard-land-1000.txt — exactly 5,500 B, rc=0, md5 23350b3ee6f02028c2d68babc7aa78b9 (same standing 'x' x 5500 bulk value as the 2631–2650 runs — same content, as expected), verified ON DISK with `stat` + `md5sum`.
- Boot at run start: btime 1795474919. Boot at gate probes: btime 1795474919 — no new reboot during this run.
- Result: FULL-OK. No EDQUOT (Errno 122) anywhere in this session. Writes healthy on boot 1795474919.

## 3. Upstream re-verification (fresh, custom.github-api connector route, ~23:15 UTC)

- Fresh fetch script: fetch_upstream_2651_land.py, kept in the lane home — NOT /tmp, per the post-reboot lesson that /tmp staging is destroyed by reboots. Created this run by adapting fetch_upstream_2650_land.py (2650->2651, baseline 2649->2650); BASELINE/OUT paths verified by grep before the authoritative run.
- Fresh upstream JSON saved to hidden_files/wh_batch2651_land_fresh_upstream.json — md5 624099ffcbf609e540dd7239aad7c87d — byte-identical to the 2650 land baseline (md5 624099ff), confirmed by md5 match. Entry-level comparison (name/sha/size/type, normalized): ALL 6 DIRS IDENTICAL vs the 2650 land baseline, 0 changed entries, 62/62 entries.
  - mhvnsnt/AshLane-prototype/public/motion/ual — 5 entries, IDENTICAL.
  - mhvnsnt/cape-jones/3d-assets/animation/mocap-cmu — 15 entries, IDENTICAL.
  - mhvnsnt/cape-jones/3d-assets/animation/mocap-sit — 2 entries, IDENTICAL.
  - mhvnsnt/western-heart/anims/show/cape-jones — 13 entries, IDENTICAL.
  - mhvnsnt/western-heart/assets/free-pull-1/cmu-mocap/fighting — 16 entries, IDENTICAL.
  - mhvnsnt/western-heart/game/assets/anim/oss/community — 11 entries, IDENTICAL.
- No new upstream file appeared; no pull needed. No manifest edit, no repo touch, no PR.
- Fresh-start main head re-verified firsthand: 9d97e90949c6fe49ffa09e1d58f1147c7fac8399, date 2026-11-22T15:53:40Z, msg 'Merge pull request #430 from mhvnsnt/handoff-20261122' — matches the dispatch expectation.
- Western-heart main head re-verified firsthand: ebfd81e13f86915aad6e350e87965520868ee59a, date 2026-11-23T22:41:26Z, msg 'Merge pull request #1854 from mhvnsnt/muse/land-games-b-r2' — UNCHANGED from the 2650 land; no candidate-dir change.

## 4. Loader check (fresh for this run, bun, exit 0)

- Script: wh_batch2651_land_loader_check.mts (created this run by adapting wh_batch2650_land_loader_check.mts; header names 2651 GUARD).
- Run: `bun wh_batch2651_land_loader_check.mts > wh_batch2651_land_loader_check_1000.log 2>&1`, rc=0.
- Log diff vs the 2650 fresh log (wh_batch2650_land_loader_check_1000.log): IDENTICAL (byte-for-byte, `diff` clean).
- guard => cmu-guard-13-17 | 13_17 (Boxing) TRIMMED guard hold | frames 3176-3296 TRIM (preview 3236) | verified-direct-preview | previews/b2-guard-1317-3236.png | pendingReason: null — guard present exactly once, same clip/frames/preview as the settled spot-check set.
- Spot-checks (same as the 2638/2639/2640/2641/2642/2643/2644/2645/2646/2647/2648/2649/2650 precedents): run => quat-run | Sprint_Loop | frames 0-16 | verified-direct-preview | previews/run.png | pendingReason: null; walk => quat-walk | Walk_Loop | frames 0-32 | verified-direct-preview | previews/walk.png | pendingReason: null; idle => quat-idle | Idle_Loop | frames 0-60 | verified-direct-preview | previews/idle.png | pendingReason: null; sit => quat-sit | Sitting_Idle_Loop | frames 0-40 | verified-direct-preview | previews/sit.png | pendingReason: null; dance => cmu-dance-lambada | cmu_55_02_lambada_loop | frames 1-72 (preview 36) | verified-direct-preview | previews/b2-dance-lambada-36.png | pendingReason: null; attack-punch => quat-attack-punch | Punch_Jab | frames 0-20 | verified-direct-preview | previews/attack-punch-quaternius.png | pendingReason: null.
- intro => null (documented pending; long pendingReason unchanged — no bow, walk-in, or taunt segment exists anywhere in the take; no segment invented). attack-kick => null, pendingReason: null (documented pending; no segment invented).
- Clips: 127, actions human-player: 87 — unchanged from the 2638/2639/2640/2641/2642/2643/2644/2645/2646/2647/2648/2649/2650 logs.

## 5. Manifest + staging

- wiring-manifest.json md5 a0ae2efdfd3e18ffa7ce28066f7a1baf — UNCHANGED, no manifest edit this run.
- No new upstream file appeared in the fresh fetch (62/62 entries identical to the 2650 baseline), so no pull was needed and none was done.
- GUARD family in the manifest: 1 clip (cmu-guard-13-17, manifest line 560). Batch clip source on disk: staging/assets/free-pull-1/cmu-mocap/fighting/13_17.bvh (3,675,245 B, verified firsthand).

## 6. Eye-check — GUARD, 1 preview file viewed firsthand

- previews/b2-guard-1317-3236.png — md5 572dbcce1e9e95ced921fd38a9800822, 343,278 B — PASS. Grey stick-figure mannequin in a boxing guard stance: both fists up at face/chest height, staggered stance with one leg forward and one back, knees slightly bent — reads as a guard hold.
- Contrast check (firsthand, via the loader spot-checks in §4): the guard frame shows fists up at face/chest in a staggered stance, clearly distinct from walk (upright mid-stride, relaxed arms), idle (standing upright, feet planted), sit (hips low, knees bent ~90°), dance (one arm raised high, stepping split with crouch), run (forward-leaning sprint, legs split wide, arms pumping), and attack-punch (one arm extended forward horizontally). Contrast confirmed.
- Eye-check: 1/1 viewed firsthand, PASS.

## 7. Sprite-run record + live Pages (firsthand)

- Sprite-run record: grep -c "2651" in ~/workspace/mochiichao-work/sprite-art-lane-log.md returns 0 (grep exit 1). No batch-2651 sprite-run record exists; absence inspected explicitly, not assumed.
- Live Pages: curl https://mhvnsnt.github.io/Mochiichao-Diamond-Version-2d-fresh-start/ firsthand — HTTP 404, 9,115 B ("Site not found", GitHub Pages), 0.52s. Expected standing blocker; no republish attempted — not this run's job. Record: /tmp/2651-pages-animw-1000.html (this run's own curl output).

## 8. Counts (firsthand, lane-home maxdepth-1, end of run)

- BATCH-*-SUMMARY.md total: 2,514 before this land (matching the 2650 summary's "2,514 after"), 2,515 after this land.
- LAND-only (BATCH-*-LAND-SUMMARY.md): 103 before this land, 104 after this land.
- Note on the count frame: the total counts every BATCH-*-SUMMARY.md in the lane home (land summaries plus check-only / other summary types); LAND-only counts only *-LAND-SUMMARY.md files. Both counts were taken firsthand at the end of this run. This file is the 104th LAND summary in the lane home.

## 9. Verification

- Gate probes: FULL-OK both paths (hidden_files + /tmp) + 5,500 B bulk md5 23350b3ee6f02028c2d68babc7aa78b9, verified on disk. Boot 1795474919 unchanged during this run. No new collapse during this run.
- Upstream: ALL 6 candidate dirs IDENTICAL vs 2650 baseline (byte-identical, md5-confirmed 624099ff); fresh-start head 9d97e909 unchanged; western-heart head ebfd81e1 unchanged.
- Loader: bun exit 0; guard => cmu-guard-13-17 | 13_17 (Boxing) TRIMMED guard hold | frames 3176-3296 TRIM (preview 3236) | verified-direct-preview | previews/b2-guard-1317-3236.png CONFIRMED; pendingReason null; fresh log identical to the 2650 fresh log.
- Manifest: md5 a0ae2efdfd3e18ffa7ce28066f7a1baf unchanged; staging source 13_17.bvh (3,675,245 B).
- Eye-check: 1/1 viewed firsthand, PASS, guard preview md5 572dbcce1e9e95ced921fd38a9800822.
- Live Pages: HTTP 404 (standing blocker, expected).
- Count-frame note (firsthand, this run): lane-home BATCH-*-SUMMARY.md count was 2,514 before this land — matching the 2650 summary's "2,514 after" — and is 2,515 after this land. The count frame is consistent in the lane home.

## 10. End probes + boot check + size/md5

- End probe appends (worker series animw-2651guard-land-1000, ~23:16 UTC): hidden_files and /tmp appends rc=0, tails verified (post-append md5s: hidden_files 6191b14db52ad7b3467ba07d85d99053, /tmp d909885e75a70e35132c88a39820e2ca; both files 116 B after append).
- Boot btime at end: 1795474919 — unchanged. Disk at end: 76% used / 37G free (/home/hatch).
- This land file: BATCH-2651-GUARD-LAND-SUMMARY.md in the lane home only (size/md5 verified externally in the run report; the file does not self-record its own hash, per the 2631/2635/2639/2640/2641/2642/2643/2644/2645/2646/2647/2648/2649/2650 precedent).

## 11. Next batch

- Next: 2652 WALK (rotation 2643 GUARD -> 2644 WALK -> 2645 RUN -> 2646 DANCE -> 2647 GUARD -> 2648 WALK -> 2649 RUN -> 2650 DANCE -> 2651 GUARD -> 2652 WALK).
- Standing items carried forward, unchanged: live Pages HTTP 404 (no republish in this lane); intro unwired (no segment exists, none invented); attack-kick unwired; no new upstream files in the 6 candidate dirs; western-heart head ebfd81e1 unchanged (PR #1854); boot 1795474919 unchanged from the 2650 land (no reboot between the 2650 and 2651 lands); the parent session's 2651 probe files remain on disk — harmless, no cleanup attempted.
