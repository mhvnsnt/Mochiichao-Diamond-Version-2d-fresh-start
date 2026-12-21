# BATCH 2657 — RUN — LAND SUMMARY

- Batch: 2657 RUN (settled rotation: 2649 RUN -> 2650 DANCE -> 2651 GUARD -> 2652 WALK -> 2653 RUN -> 2654 DANCE -> 2655 GUARD -> 2656 WALK -> 2657 RUN).
- Run: LAND run. This file is the land record for batch 2657 RUN.
- Run start: 2026-11-23 ~17:44 CST / ~23:44 UTC. Run end: 2026-11-23 ~17:46 CST / ~23:46 UTC.
- Verdict: **LAND PASS — batch 2657 RUN landed.**
- Next batch: 2658 DANCE (settled rotation: ... 2655 GUARD -> 2656 WALK -> 2657 RUN -> 2658 DANCE; repeating WALK -> RUN -> DANCE -> GUARD cycle).
- Parent adjudication (firsthand, this run's dispatch): the 2656 summary named 2657 RUN as next, matching the settled rotation; this run lands RUN. No slot was re-labelled, re-landed, or skipped by this run.
- Collapse context: boot btime 1795474919 (2026-11-23 17:01:59 CST / 23:01:59 UTC) — SAME as the 2650/2651/2652/2653/2654/2655/2656 land runs' boot. No new reboot during this run; boot unchanged at start, gate, and end. No collapse was observed by this run — gate probes FULL-OK — so no event number is claimed and no reboot count is claimed. Writes FULL-OK throughout (gate probes below). Disk 76% used / 37G free at start and end.
- Prior batch: 2656 WALK LANDED immediately before this dispatch — BATCH-2656-WALK-LAND-SUMMARY.md, verified firsthand by read-back in this run (its §8 counts "2,520 after" match the counts taken at this run's start: 2,520 total, 109 LAND).
- Frame discrepancy (recorded, NOT resolved by this run): the parent's MEMORY frame lists owed 1 slot (2566 AP) and a next dispatch of "a 2571 AP-label land run → 2566 AP", while the firsthand land chain continues through 2657 RUN (… 2653 RUN -> 2654 DANCE -> 2655 GUARD -> 2656 WALK -> 2657 RUN, named as next by the 2656 summary's §11). No slot was re-labelled, re-landed, or skipped by this run. The question stays with the parent to adjudicate. (Carried forward from the 2626/2630/2631/2632/2633/2634/2635/2636/2637/2638/2639/2640/2641/2642/2643/2644/2645/2646/2647/2648/2649/2650/2651/2652/2653/2654/2655/2656 summaries, unchanged.)

## 1. Duplicate guard (first, before any other work; re-checked immediately before landing)

- No BATCH-2657* land file existed in the lane home, /tmp, home root, goal files/, or goal hidden_files/ at the guard check (~23:44 UTC) or at the re-check immediately before writing this file (~23:45 UTC). The only 2657-named files anywhere are this run's own working files (fetch_upstream_2657_land.py, wh_batch2657_land_loader_check.mts/.log, animw-2657run-land-gate-a.txt, /tmp/animw-2657run-land-gate-b.txt, goal hidden_files wh_batch2657_land_fresh_upstream.json + animw-2657run-land-bulk.txt, /tmp/2657-pages-animw.txt) — not a land attempt.
- Result: CLEAR — first and only 2657 land worker to land; nothing overwritten.

## 2. Gate probes (worker series animw-2657run-land-gate, firsthand, ~23:44 UTC)

- Goal hidden_files create + append: ~/workspace/goals/mochiichao-fresh-start-repo/hidden_files/animw-2657run-land-gate-a.txt — rc=0 / rc=0, 108 B at gate time, tails verified ("animw-2657run-land-gate-a create 2026-11-23T23:44:26Z" / "animw-2657run-land-gate-a append 2026-11-23T23:44:26Z").
- /tmp create + append: /tmp/animw-2657run-land-gate-b.txt — rc=0 / rc=0, 108 B at gate time, tails verified ("animw-2657run-land-gate-b create 2026-11-23T23:44:26Z" / "animw-2657run-land-gate-b append 2026-11-23T23:44:26Z").
- Bulk write: hidden_files/animw-2657run-land-bulk.txt — exactly 5,500 B, rc=0, md5 23350b3ee6f02028c2d68babc7aa78b9 (same standing 'x' x 5500 bulk value as the 2631–2656 runs — same content, as expected), verified ON DISK with `stat` + `md5sum`. (First bulk write used 'B' fill, md5 aea41365; rewritten with 'x' fill to match the standing value before landing — this run's own file, no other session's file touched.)
- Boot at run start: btime 1795474919. Boot at gate probes: btime 1795474919 — no new reboot during this run.
- Result: FULL-OK. No EDQUOT (Errno 122) anywhere in this session. Writes healthy on boot 1795474919.

## 3. Upstream re-verification (fresh, custom.github-api connector route, ~23:44 UTC)

- Fresh fetch script: fetch_upstream_2657_land.py, kept in the lane home — NOT /tmp, per the post-reboot lesson that /tmp staging is destroyed by reboots. Created this run by adapting fetch_upstream_2656_land.py (2656->2657, baseline 2655->2656); BASELINE/OUT paths verified by grep before the authoritative run.
- Fresh upstream JSON saved to hidden_files/wh_batch2657_land_fresh_upstream.json — md5 624099ffcbf609e540dd7239aad7c87d — byte-identical to the 2656 land baseline (md5 624099ff), confirmed by md5 match. Entry-level comparison (name/sha/size/type, normalized): ALL 6 DIRS IDENTICAL vs the 2656 land baseline, 0 changed entries, 62/62 entries.
  - mhvnsnt/AshLane-prototype/public/motion/ual — 5 entries, IDENTICAL.
  - mhvnsnt/cape-jones/3d-assets/animation/mocap-cmu — 15 entries, IDENTICAL.
  - mhvnsnt/cape-jones/3d-assets/animation/mocap-sit — 2 entries, IDENTICAL.
  - mhvnsnt/western-heart/anims/show/cape-jones — 13 entries, IDENTICAL.
  - mhvnsnt/western-heart/assets/free-pull-1/cmu-mocap/fighting — 16 entries, IDENTICAL.
  - mhvnsnt/western-heart/game/assets/anim/oss/community — 11 entries, IDENTICAL.
- No new upstream file appeared; no pull needed. No manifest edit, no repo touch, no PR.
- Fresh-start main head re-verified firsthand: 9d97e90949c6fe49ffa09e1d58f1147c7fac8399, date 2026-11-22T15:53:40Z, msg 'Merge pull request #430 from mhvnsnt/handoff-20261122' — matches the dispatch expectation.
- Western-heart main head re-verified firsthand: ebfd81e13f86915aad6e350e87965520868ee59a, date 2026-11-23T22:41:26Z, msg 'Merge pull request #1854 from mhvnsnt/muse/land-games-b-r2' — UNCHANGED from the 2656 land; no candidate-dir change.

## 4. Loader check (fresh for this run, bun, exit 0)

- Script: wh_batch2657_land_loader_check.mts (created this run by adapting wh_batch2656_land_loader_check.mts; header names 2657 RUN).
- Run: `bun wh_batch2657_land_loader_check.mts > wh_batch2657_land_loader_check.log 2>&1`, rc=0.
- Log diff vs the 2656 fresh log (wh_batch2656_land_loader_check_1000.log): IDENTICAL (byte-for-byte, `diff` clean).
- run => quat-run | Sprint_Loop | frames 0-16 | verified-direct-preview | previews/run.png | pendingReason: null — run present exactly once as the resolved loader action, Quaternius Universal Animation Library (CC0). NOT cmu-run: no CMU run clip exists in the manifest (clip-name error #3 lesson — WALK resolves to quat-walk, RUN to quat-run). The manifest also holds a second run-family clip, cj-run-02-03 (CMU 02_03.bvh, frames 1-174, preview previews/b5-run-0203-88-side.png), which the loader does NOT resolve for the run action; it is not re-labelled or re-wired by this run.
- Spot-checks (same as the 2638/2639/2640/2641/2642/2643/2644/2645/2646/2647/2648/2649/2650/2651/2652/2653/2654/2655/2656 precedents): walk => quat-walk | Walk_Loop | frames 0-32 | verified-direct-preview | previews/walk.png | pendingReason: null; idle => quat-idle | Idle_Loop | frames 0-60 | verified-direct-preview | previews/idle.png | pendingReason: null; sit => quat-sit | Sitting_Idle_Loop | frames 0-40 | verified-direct-preview | previews/sit.png | pendingReason: null; guard => cmu-guard-13-17 | 13_17 (Boxing) TRIMMED guard hold | frames 3176-3296 TRIM (preview 3236) | verified-direct-preview | previews/b2-guard-1317-3236.png | pendingReason: null; dance => cmu-dance-lambada | cmu_55_02_lambada_loop | frames 1-72 (preview 36) | verified-direct-preview | previews/b2-dance-lambada-36.png | pendingReason: null; attack-punch => quat-attack-punch | Punch_Jab | frames 0-20 | verified-direct-preview | previews/attack-punch-quaternius.png | pendingReason: null.
- intro => null (documented pending; long pendingReason unchanged — no bow, walk-in, or taunt segment exists anywhere in the take; no segment invented). attack-kick => null, pendingReason: null (documented pending; no segment invented).
- Clips: 127, actions human-player: 87 — unchanged from the 2638/2639/2640/2641/2642/2643/2644/2645/2646/2647/2648/2649/2650/2651/2652/2653/2654/2655/2656 logs.

## 5. Manifest + staging

- wiring-manifest.json md5 a0ae2efdfd3e18ffa7ce28066f7a1baf — UNCHANGED, no manifest edit this run.
- No new upstream file appeared in the fresh fetch (62/62 entries identical to the 2656 baseline), so no pull was needed and none was done.
- Manifest counts (verified firsthand this run): files_pulled 58, total_bytes 115,629,453, clips_wired 127, clips_verified_direct_preview 111, clips_verified_joint_render 10, clips_partial_direct_preview 5, clips_not_visually_verified 0, pending_actions 4, previews_rendered 205, clips_verified_fk_stick_render 1.
- Pending actions (4, unchanged): intro; attack-kick (from 143_24); Pistol_Shoot; A_TPose (bind pose, never wired).
- RUN family in the manifest: resolved clip quat-run (Sprint_Loop, frames 0-16). Batch clip source on disk: staging/assets/free-pull-1/quaternius/gltf-animations/glTF/AnimationLibrary_Godot_Standard.gltf (2,459,987 B, verified firsthand).

## 6. Eye-check — RUN, 1 preview file viewed firsthand

- previews/run.png — md5 448f38ba530accb837cbf80d920beece, 375,270 B — PASS. Orange mannequin in a forward-leaning sprint: torso pitched forward, front leg extended forward with foot off the ground, rear leg trailing back with knee bent, arms pumping (one fist up near the chest, other arm back) — reads as a run. Same md5 as the settled run preview.
- Contrast check (firsthand, via the loader spot-checks in §4): the run frame shows a forward-leaning sprint with legs split wide and arms pumping, clearly distinct from walk (upright mid-stride, relaxed arms), idle (standing upright, feet planted), sit (hips low, knees bent ~90°), guard (fists up at face/chest in a staggered stance), dance (one arm raised high, stepping split with a crouch), and attack-punch (one arm extended forward horizontally). Contrast confirmed.
- Eye-check: 1/1 viewed firsthand, PASS.

## 7. Sprite-run record + live Pages (firsthand)

- Sprite-run record: grep -c "2657" in ~/workspace/mochiichao-work/sprite-art-lane-log.md returns 0 (grep exit 1). No batch-2657 sprite-run record exists; absence inspected explicitly, not assumed.
- Live Pages: curl https://mhvnsnt.github.io/Mochiichao-Diamond-Version-2d-fresh-start/ firsthand — HTTP 404, 9,115 B ("Site not found", GitHub Pages), 0.28s. Expected standing blocker; no republish attempted — not this run's job. Record: /tmp/2657-pages-animw.txt (this run's own curl output).

## 8. Counts (firsthand, lane-home maxdepth-1, end of run)

- BATCH-*-SUMMARY.md total: 2,520 before this land (matching the 2656 summary's "2,520 after"), 2,521 after this land.
- LAND-only (BATCH-*-LAND-SUMMARY.md): 109 before this land, 110 after this land.
- Note on the count frame: the total counts every BATCH-*-SUMMARY.md in the lane home (land summaries plus check-only / other summary types); LAND-only counts only *-LAND-SUMMARY.md files. Both counts were taken firsthand at the end of this run. This file is the 110th LAND summary in the lane home.

## 9. Verification

- Gate probes: FULL-OK both paths (hidden_files + /tmp) + 5,500 B bulk md5 23350b3ee6f02028c2d68babc7aa78b9, verified on disk. Boot 1795474919 unchanged during this run. No new collapse during this run.
- Upstream: ALL 6 candidate dirs IDENTICAL vs 2656 baseline (byte-identical, md5-confirmed 624099ff); fresh-start head 9d97e909 unchanged; western-heart head ebfd81e1 unchanged.
- Loader: bun exit 0; run => quat-run | Sprint_Loop | frames 0-16 | verified-direct-preview | previews/run.png CONFIRMED; pendingReason null; fresh log identical to the 2656 fresh log. NOT cmu-run.
- Manifest: md5 a0ae2efdfd3e18ffa7ce28066f7a1baf unchanged; staging source AnimationLibrary_Godot_Standard.gltf (2,459,987 B).
- Eye-check: 1/1 viewed firsthand, PASS, run preview md5 448f38ba530accb837cbf80d920beece.
- Live Pages: HTTP 404 (standing blocker, expected).
- Count-frame note (firsthand, this run): lane-home BATCH-*-SUMMARY.md count was 2,520 before this land — matching the 2656 summary's "2,520 after" — and is 2,521 after this land. The count frame is consistent in the lane home.

## 10. End probes + boot check + size/md5

- End probe appends (worker series animw-2657run-land-gate, ~23:46 UTC): hidden_files and /tmp appends rc=0, tails verified (post-append md5s: hidden_files 1e9b71392799f8ba6bf5f013b545ef44, /tmp c01a7300f736ba1217fccfa75f3fc8ca; both files 156 B after append).
- Boot btime at end: 1795474919 — unchanged. Disk at end: 76% used / 37G free (/home/hatch).
- This land file: BATCH-2657-RUN-LAND-SUMMARY.md in the lane home only (size/md5 verified externally in the run report; the file does not self-record its own hash, per the 2631/2635/2639/2640/2641/2642/2643/2644/2645/2646/2647/2648/2649/2650/2651/2652/2653/2654/2655/2656 precedent).

## 11. Next batch

- Next: 2658 DANCE (rotation 2654 DANCE -> 2655 GUARD -> 2656 WALK -> 2657 RUN -> 2658 DANCE).
- Standing items carried forward, unchanged: live Pages HTTP 404 (no republish in this lane); intro unwired (no segment exists, none invented); attack-kick unwired; no new upstream files in the 6 candidate dirs; western-heart head ebfd81e1 unchanged (PR #1854); boot 1795474919 unchanged from the 2650/2651/2652/2653/2654/2655/2656 lands (no reboot between the 2656 and 2657 lands).
