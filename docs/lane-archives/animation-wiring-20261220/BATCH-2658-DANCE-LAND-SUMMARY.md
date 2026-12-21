# BATCH 2658 — DANCE — LAND SUMMARY

- Batch: 2658 DANCE (settled rotation: 2649 RUN -> 2650 DANCE -> 2651 GUARD -> 2652 WALK -> 2653 RUN -> 2654 DANCE -> 2655 GUARD -> 2656 WALK -> 2657 RUN -> 2658 DANCE).
- Run: LAND run. This file is the land record for batch 2658 DANCE.
- Run start: 2026-11-23 ~17:47 CST / ~23:47 UTC. Run end: 2026-11-23 ~17:49 CST / ~23:49 UTC.
- Verdict: **LAND PASS — batch 2658 DANCE landed.**
- Next batch: 2659 GUARD (settled rotation: ... 2656 WALK -> 2657 RUN -> 2658 DANCE -> 2659 GUARD; repeating WALK -> RUN -> DANCE -> GUARD cycle).
- Parent adjudication (firsthand, this run's dispatch): the 2657 summary named 2658 DANCE as next, matching the settled rotation; this run lands DANCE. No slot was re-labelled, re-landed, or skipped by this run.
- Collapse context: boot btime 1795474919 (2026-11-23 17:01:59 CST / 23:01:59 UTC) — SAME as the 2650/2651/2652/2653/2654/2655/2656/2657 land runs' boot. No new reboot during this run; boot unchanged at start, gate, and end. No collapse was observed by this run — gate probes FULL-OK — so no event number is claimed and no reboot count is claimed. Writes FULL-OK throughout (gate probes below). Disk 76% used / 37G free at start and end.
- Prior batch: 2657 RUN LANDED immediately before this dispatch — BATCH-2657-RUN-LAND-SUMMARY.md, verified firsthand by read-back in this run (its §8 counts "2,521 after" match the counts taken at this run's start: 2,521 total, 110 LAND).
- Frame discrepancy (recorded, NOT resolved by this run): the parent's MEMORY frame lists owed 1 slot (2566 AP) and a next dispatch of "a 2571 AP-label land run → 2566 AP", while the firsthand land chain continues through 2658 DANCE (… 2654 DANCE -> 2655 GUARD -> 2656 WALK -> 2657 RUN -> 2658 DANCE, named as next by the 2657 summary's §11). No slot was re-labelled, re-landed, or skipped by this run. The question stays with the parent to adjudicate. (Carried forward from the 2626/2630/2631/2632/2633/2634/2635/2636/2637/2638/2639/2640/2641/2642/2643/2644/2645/2646/2647/2648/2649/2650/2651/2652/2653/2654/2655/2656/2657 summaries, unchanged.)

## 1. Duplicate guard (first, before any other work; re-checked immediately before landing)

- No BATCH-2658* land file existed in the lane home, /tmp, home root, goal files/, or goal hidden_files/ at the guard check (~23:47 UTC) or at the re-check immediately before writing this file (~23:48 UTC). The only 2658-named files anywhere are this run's own working files (fetch_upstream_2658_land.py, wh_batch2658_land_loader_check.mts/.log, animw-2658dance-land-gate-a.txt, /tmp/animw-2658dance-land-gate-b.txt, goal hidden_files wh_batch2658_land_fresh_upstream.json + animw-2658dance-land-bulk.txt, /tmp/2658-pages-animw.txt) — not a land attempt.
- Result: CLEAR — first and only 2658 land worker to land; nothing overwritten.

## 2. Gate probes (worker series animw-2658dance-land-gate, firsthand, ~23:47 UTC)

- Goal hidden_files create + append: ~/workspace/goals/mochiichao-fresh-start-repo/hidden_files/animw-2658dance-land-gate-a.txt — rc=0 / rc=0, 112 B at gate time, tails verified ("animw-2658dance-land-gate-a create 2026-11-23T23:47:44Z" / "animw-2658dance-land-gate-a append 2026-11-23T23:47:44Z").
- /tmp create + append: /tmp/animw-2658dance-land-gate-b.txt — rc=0 / rc=0, 112 B at gate time, tails verified ("animw-2658dance-land-gate-b create 2026-11-23T23:47:44Z" / "animw-2658dance-land-gate-b append 2026-11-23T23:47:44Z").
- Bulk write: hidden_files/animw-2658dance-land-bulk.txt — exactly 5,500 B, rc=0, md5 23350b3ee6f02028c2d68babc7aa78b9 (same standing 'x' x 5500 bulk value as the 2631–2657 runs — same content, as expected), verified ON DISK with `stat` + `md5sum`.
- Boot at run start: btime 1795474919. Boot at gate probes: btime 1795474919 — no new reboot during this run.
- Result: FULL-OK. No EDQUOT (Errno 122) anywhere in this session. Writes healthy on boot 1795474919.

## 3. Upstream re-verification (fresh, custom.github-api connector route, ~23:47 UTC)

- Fresh fetch script: fetch_upstream_2658_land.py, kept in the lane home — NOT /tmp, per the post-reboot lesson that /tmp staging is destroyed by reboots. Created this run by adapting fetch_upstream_2657_land.py (2657->2658, baseline 2656->2657); BASELINE/OUT paths verified by grep before the authoritative run.
- Fresh upstream JSON saved to hidden_files/wh_batch2658_land_fresh_upstream.json — md5 624099ffcbf609e540dd7239aad7c87d — byte-identical to the 2657 land baseline (md5 624099ff), confirmed by md5 match. Entry-level comparison (name/sha/size/type, normalized): ALL 6 DIRS IDENTICAL vs the 2657 land baseline, 0 changed entries, 62/62 entries.
  - mhvnsnt/AshLane-prototype/public/motion/ual — 5 entries, IDENTICAL.
  - mhvnsnt/cape-jones/3d-assets/animation/mocap-cmu — 15 entries, IDENTICAL.
  - mhvnsnt/cape-jones/3d-assets/animation/mocap-sit — 2 entries, IDENTICAL.
  - mhvnsnt/western-heart/anims/show/cape-jones — 13 entries, IDENTICAL.
  - mhvnsnt/western-heart/assets/free-pull-1/cmu-mocap/fighting — 16 entries, IDENTICAL.
  - mhvnsnt/western-heart/game/assets/anim/oss/community — 11 entries, IDENTICAL.
- No new upstream file appeared; no pull needed. No manifest edit, no repo touch, no PR.
- Fresh-start main head re-verified firsthand: 9d97e90949c6fe49ffa09e1d58f1147c7fac8399, date 2026-11-22T15:53:40Z, msg 'Merge pull request #430 from mhvnsnt/handoff-20261122' — matches the dispatch expectation.
- Western-heart main head re-verified firsthand: ebfd81e13f86915aad6e350e87965520868ee59a, date 2026-11-23T22:41:26Z, msg 'Merge pull request #1854 from mhvnsnt/muse/land-games-b-r2' — UNCHANGED from the 2657 land; no candidate-dir change.

## 4. Loader check (fresh for this run, bun, exit 0)

- Script: wh_batch2658_land_loader_check.mts (created this run by adapting wh_batch2657_land_loader_check.mts; header names 2658 DANCE).
- Run: `bun wh_batch2658_land_loader_check.mts > wh_batch2658_land_loader_check.log 2>&1`, rc=0.
- Log diff vs the 2657 fresh log (wh_batch2657_land_loader_check.log): IDENTICAL (byte-for-byte, `diff` clean).
- dance => cmu-dance-lambada | cmu_55_02_lambada_loop | frames 1-72 (preview 36) | verified-direct-preview | previews/b2-dance-lambada-36.png | pendingReason: null — dance present exactly once as the resolved loader action, CMU 55_02 lambada loop. The manifest also holds two other dance-family clips, quat-dance (Dance_Loop, frames 0-24, preview previews/b3-quat-Dance_Loop.png) and cj-dance-15-04 (15_04 dance loop, frames 12625-13100, preview previews/b1073-dance-1504-12800.png), which the loader does NOT resolve for the dance action; they are not re-labelled or re-wired by this run.
- Spot-checks (same as the 2638/2639/2640/2641/2642/2643/2644/2645/2646/2647/2648/2649/2650/2651/2652/2653/2654/2655/2656/2657 precedents): run => quat-run | Sprint_Loop | frames 0-16 | verified-direct-preview | previews/run.png | pendingReason: null; walk => quat-walk | Walk_Loop | frames 0-32 | verified-direct-preview | previews/walk.png | pendingReason: null; idle => quat-idle | Idle_Loop | frames 0-60 | verified-direct-preview | previews/idle.png | pendingReason: null; sit => quat-sit | Sitting_Idle_Loop | frames 0-40 | verified-direct-preview | previews/sit.png | pendingReason: null; guard => cmu-guard-13-17 | 13_17 (Boxing) TRIMMED guard hold | frames 3176-3296 TRIM (preview 3236) | verified-direct-preview | previews/b2-guard-1317-3236.png | pendingReason: null; attack-punch => quat-attack-punch | Punch_Jab | frames 0-20 | verified-direct-preview | previews/attack-punch-quaternius.png | pendingReason: null.
- intro => null (documented pending; long pendingReason unchanged — no bow, walk-in, or taunt segment exists anywhere in the take; no segment invented). attack-kick => null, pendingReason: null (documented pending; no segment invented).
- Clips: 127, actions human-player: 87 — unchanged from the 2638/2639/2640/2641/2642/2643/2644/2645/2646/2647/2648/2649/2650/2651/2652/2653/2654/2655/2656/2657 logs.

## 5. Manifest + staging

- wiring-manifest.json md5 a0ae2efdfd3e18ffa7ce28066f7a1baf — UNCHANGED, no manifest edit this run.
- No new upstream file appeared in the fresh fetch (62/62 entries identical to the 2657 baseline), so no pull was needed and none was done.
- Manifest counts (verified firsthand this run, from the manifest `counts` block): files_pulled 58, total_bytes 115,629,453, clips_wired 127, clips_verified_direct_preview 111, clips_verified_joint_render 10, clips_partial_direct_preview 5, clips_not_visually_verified 0, pending_actions 4, previews_rendered 205, clips_verified_fk_stick_render 1.
- Pending actions (4, unchanged): intro; attack-kick (from 143_24); Pistol_Shoot; A_TPose (bind pose, never wired).
- DANCE family in the manifest: resolved clip cmu-dance-lambada (cmu_55_02_lambada_loop, frames 1-72). Batch clip source on disk: staging/tools/anim-retarget/mocap/cmu_55_02_lambada_loop.bvh (58,629 B, verified firsthand).

## 6. Eye-check — DANCE, 1 preview file viewed firsthand

- previews/b2-dance-lambada-36.png — md5 8605a798974b15b0f1d8233aeb517660, 337,824 B — PASS. Grey stick-figure mannequin mid-dance: one arm raised high above the head, other arm extended out to the side, torso leaning, legs in a stepping split with a crouch — reads as a dance step. Same md5 as the settled dance preview.
- Contrast check (firsthand, via the loader spot-checks in §4): the dance frame shows one arm raised high with a stepping split and crouch, clearly distinct from walk (upright mid-stride, relaxed arms), run (forward-leaning sprint, legs split wide, arms pumping), idle (standing upright, feet planted), sit (hips low, knees bent ~90°), guard (fists up at face/chest in a staggered stance), and attack-punch (one arm extended forward horizontally). Contrast confirmed.
- Eye-check: 1/1 viewed firsthand, PASS.

## 7. Sprite-run record + live Pages (firsthand)

- Sprite-run record: grep -c "2658" in ~/workspace/mochiichao-work/sprite-art-lane-log.md returns 0 (grep exit 1). No batch-2658 sprite-run record exists; absence inspected explicitly, not assumed.
- Live Pages: curl https://mhvnsnt.github.io/Mochiichao-Diamond-Version-2d-fresh-start/ firsthand — HTTP 404, 9,115 B ("Site not found", GitHub Pages), 0.46s. Expected standing blocker; no republish attempted — not this run's job. Record: /tmp/2658-pages-animw.txt (this run's own curl output).

## 8. Counts (firsthand, lane-home maxdepth-1, end of run)

- BATCH-*-SUMMARY.md total: 2,521 before this land (matching the 2657 summary's "2,521 after"), 2,522 after this land.
- LAND-only (BATCH-*-LAND-SUMMARY.md): 110 before this land, 111 after this land.
- Note on the count frame: the total counts every BATCH-*-SUMMARY.md in the lane home (land summaries plus check-only / other summary types); LAND-only counts only *-LAND-SUMMARY.md files. Both counts were taken firsthand at the end of this run. This file is the 111th LAND summary in the lane home.

## 9. Verification

- Gate probes: FULL-OK both paths (hidden_files + /tmp) + 5,500 B bulk md5 23350b3ee6f02028c2d68babc7aa78b9, verified on disk. Boot 1795474919 unchanged during this run. No new collapse during this run.
- Upstream: ALL 6 candidate dirs IDENTICAL vs 2657 baseline (byte-identical, md5-confirmed 624099ff); fresh-start head 9d97e909 unchanged; western-heart head ebfd81e1 unchanged.
- Loader: bun exit 0; dance => cmu-dance-lambada | cmu_55_02_lambada_loop | frames 1-72 (preview 36) | verified-direct-preview | previews/b2-dance-lambada-36.png CONFIRMED; pendingReason null; fresh log identical to the 2657 fresh log. NOT quat-dance / cj-dance-15-04 (not re-labelled, not re-wired).
- Manifest: md5 a0ae2efdfd3e18ffa7ce28066f7a1baf unchanged; staging source cmu_55_02_lambada_loop.bvh (58,629 B).
- Eye-check: previews/b2-dance-lambada-36.png md5 8605a798, 337,824 B — 1/1 viewed firsthand, PASS.
- Live Pages: HTTP 404, 9,115 B (standing blocker; no republish — not this run's job).
- Sprite-run record: grep "2658" in sprite-art-lane-log.md = 0 — no record; absence inspected explicitly.

## 10. End probes (firsthand, ~23:49 UTC)

- Goal hidden_files append: animw-2658dance-land-gate-a.txt — rc=0, tail verified.
- /tmp append: animw-2658dance-land-gate-b.txt — rc=0, tail verified.
- Boot at end: btime 1795474919 — unchanged. Disk 76% used / 37G free at end.

## 11. Next step

- Next batch: 2659 GUARD (settled rotation: ... 2657 RUN -> 2658 DANCE -> 2659 GUARD). Not dispatched by this run; one step only.
- Guardrails kept: local staging only; no push, no PR, no work-clone git changes, no src/assets changes, no repo writes. Open-origin clips only (Quaternius CC0 / CMU). Nothing overwritten from another session.
