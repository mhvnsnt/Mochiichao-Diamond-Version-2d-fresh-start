# BATCH 2661 — RUN — LAND SUMMARY

- Batch: 2661 RUN (settled rotation: 2658 DANCE -> 2659 GUARD -> 2660 WALK -> 2661 RUN).
- Run: LAND run. This file is the land record for batch 2661 RUN.
- Run start: 2026-11-23 ~23:59 CST / 2026-11-24 ~05:59 UTC. Run end: 2026-11-24 ~00:02 CST / 2026-11-24 ~06:02 UTC.
- Verdict: **LAND PASS — batch 2661 RUN landed.**
- Next batch: 2662 DANCE (settled rotation: ... 2659 GUARD -> 2660 WALK -> 2661 RUN -> 2662 DANCE; repeating WALK -> RUN -> DANCE -> GUARD cycle).
- Parent adjudication (firsthand, this run's dispatch): the 2660 summary named 2661 RUN as next, matching the settled rotation; this run lands RUN. No slot was re-labelled, re-landed, or skipped by this run.
- Collapse context: none this run. This run arrived AFTER clearance: home-disk writes were FULL-OK at every probe from the first gate probes (~05:59 UTC) through the end probes (~06:01 UTC). Boot at dispatch 1795499365 (reboot #82, 2026-11-24 05:49:25 UTC), unchanged throughout the run. The parent's own probes 5194a/b + 5,500 B bulk (md5 23350b3e) were FULL-OK at ~05:58 UTC on the same boot. No collapse event number is claimed by this run; the parent numbers events.
- Prior batch: 2660 WALK LANDED immediately before this dispatch — BATCH-2660-WALK-LAND-SUMMARY.md, verified firsthand by read-back in this run (14,373 B, md5 e796f385091784af28dfa5bfbeaaa596, mtime 2026-11-24 05:53 UTC; its §8 counts "2,524 after" match the counts taken at this run's start: 2,524 total, 113 LAND).
- Frame discrepancy (recorded, NOT resolved by this run): the parent's MEMORY frame lists owed 1 slot (2566 AP) and a next dispatch of "a 2571 AP-label land run → 2566 AP", while the firsthand land chain continues through 2661 RUN (… 2656 WALK -> 2657 RUN -> 2658 DANCE -> 2659 GUARD -> 2660 WALK -> 2661 RUN, named as next by the 2660 summary's §11). No slot was re-labelled, re-landed, or skipped by this run. The question stays with the parent to adjudicate. (Carried forward from the 2626/2630/2631/2632/2633/2634/2635/2636/2637/2638/2639/2640/2641/2642/2643/2644/2645/2646/2647/2648/2649/2650/2651/2652/2653/2654/2655/2656/2657/2658/2659/2660 summaries, unchanged.)

## 1. Duplicate guard (first, before any other work; re-checked immediately before landing)

- No BATCH-2661* land file existed in the lane home, /tmp, home root, goal files/, or goal hidden_files/ at the guard check (~05:59 UTC) or at the re-check immediately before writing this file (~06:01 UTC). The only 2661-named files anywhere at either check were this run's own working files (fetch_upstream_2661_land.py, wh_batch2661_land_loader_check.mts/.log, animw-2661run-land-gate-a.txt, animw-2661run-land-gate-b.txt, animw-2661run-land-gate-c.txt, /tmp/animw-2661run-land-gate-d.txt, goal hidden_files wh_batch2661_land_fresh_upstream.json + animw-2661run-land-gate-bulk.txt + 2661-pages-animw.txt).
- Result: CLEAR — first and only 2661 land worker to land; nothing overwritten.

## 2. Gate probes (worker series animw-2661run-land-gate, firsthand)

- Gate probes (~05:59 UTC, boot 1795499365): goal hidden_files create + append (animw-2661run-land-gate-a.txt): rc=0 / rc=0, tails verified ("animw-2661run-land-gate-a create 05:59 UTC" / "animw-2661run-land-gate-a append 05:59 UTC"); lane-home create (animw-2661run-land-gate-b.txt): rc=0, 43 B, md5 b99ed80030a3ccdabb123ac4539c9912; home-root create (~/animw-2661run-land-gate-c.txt): rc=0, 43 B, md5 f85290e6eb52becb38cbcb82e008b6e4; /tmp create + append (animw-2661run-land-gate-d.txt): rc=0 / rc=0, tails verified.
- Bulk write: hidden_files/animw-2661run-land-gate-bulk.txt — exactly 5,500 B, rc=0, md5 23350b3ee6f02028c2d68babc7aa78b9 (same standing 'x' x 5500 bulk value as the 2631–2660 runs — same content, as expected), verified ON DISK with `stat` + `md5sum`.
- Boot at run start: btime 1795499365. Boot at gate probes: btime 1795499365. Boot at end: btime 1795499365 — unchanged throughout the run.
- Result: FULL-OK. No EDQUOT anywhere. Writes healthy on boot 1795499365.

## 3. Upstream re-verification (fresh, custom.github-api connector route, ~06:00 UTC)

- Fresh fetch script: fetch_upstream_2661_land.py, kept in the lane home — NOT /tmp, per the post-reboot lesson that /tmp staging is destroyed by reboots. Created this run by adapting fetch_upstream_2660_land.py (2660->2661, baseline 2659->2660, docstring WALK->RUN); BASELINE/OUT paths verified by grep before the authoritative run.
- Fresh upstream JSON saved to hidden_files/wh_batch2661_land_fresh_upstream.json — md5 624099ffcbf609e540dd7239aad7c87d — byte-identical to the 2660 land baseline (md5 624099ff), confirmed by md5 match. Entry-level comparison (name/sha/size/type, normalized): ALL 6 DIRS IDENTICAL vs the 2660 land baseline, 0 changed entries, 62/62 entries.
  - mhvnsnt/AshLane-prototype/public/motion/ual — 5 entries, IDENTICAL.
  - mhvnsnt/cape-jones/3d-assets/animation/mocap-cmu — 15 entries, IDENTICAL.
  - mhvnsnt/cape-jones/3d-assets/animation/mocap-sit — 2 entries, IDENTICAL.
  - mhvnsnt/western-heart/anims/show/cape-jones — 13 entries, IDENTICAL.
  - mhvnsnt/western-heart/assets/free-pull-1/cmu-mocap/fighting — 16 entries, IDENTICAL.
  - mhvnsnt/western-heart/game/assets/anim/oss/community — 11 entries, IDENTICAL.
- No new upstream file appeared; no pull needed. No manifest edit, no repo touch, no PR.
- Fresh-start main head re-verified firsthand: 9d97e90949c6fe49ffa09e1d58f1147c7fac8399, date 2026-11-22T15:53:40Z, msg 'Merge pull request #430 from mhvnsnt/handoff-20261122' — matches the dispatch expectation.
- Western-heart main head re-verified firsthand: ebfd81e13f86915aad6e350e87965520868ee59a, date 2026-11-23T22:41:26Z, msg 'Merge pull request #1854 from mhvnsnt/muse/land-games-b-r2' — UNCHANGED from the 2660 land; no candidate-dir change.

## 4. Loader check (fresh for this run, bun, exit 0)

- Script: wh_batch2661_land_loader_check.mts (created this run by adapting wh_batch2660_land_loader_check.mts; header names 2661 RUN).
- Run: `bun wh_batch2661_land_loader_check.mts > wh_batch2661_land_loader_check.log 2>&1`, rc=0.
- Log diff vs the 2660 fresh log (wh_batch2660_land_loader_check.log): IDENTICAL (byte-for-byte, `diff` clean).
- run => quat-run | Sprint_Loop | frames 0-16 | verified-direct-preview | previews/run.png | pendingReason: null — run present exactly once as the resolved loader action, Quaternius Sprint_Loop.
- Spot-checks (same as the 2638/2639/2640/2641/2642/2643/2644/2645/2646/2647/2648/2649/2650/2651/2652/2653/2654/2655/2656/2657/2658/2659/2660 precedents): walk => quat-walk | Walk_Loop | frames 0-32 | verified-direct-preview | previews/walk.png | pendingReason: null; idle => quat-idle | Idle_Loop | frames 0-60 | verified-direct-preview | previews/idle.png | pendingReason: null; sit => quat-sit | Sitting_Idle_Loop | frames 0-40 | verified-direct-preview | previews/sit.png | pendingReason: null; guard => cmu-guard-13-17 | 13_17 (Boxing) TRIMMED guard hold | frames 3176-3296 TRIM (preview 3236) | verified-direct-preview | previews/b2-guard-1317-3236.png | pendingReason: null; dance => cmu-dance-lambada | cmu_55_02_lambada_loop | frames 1-72 (preview 36) | verified-direct-preview | previews/b2-dance-lambada-36.png | pendingReason: null; attack-punch => quat-attack-punch | Punch_Jab | frames 0-20 | verified-direct-preview | previews/attack-punch-quaternius.png | pendingReason: null.
- intro => null (documented pending; long pendingReason unchanged — no bow, walk-in, or taunt segment exists anywhere in the take; no segment invented). attack-kick => null, pendingReason: null (documented pending; no segment invented).
- Clips: 127, actions human-player: 87 — unchanged from the 2638/2639/2640/2641/2642/2643/2644/2645/2646/2647/2648/2649/2650/2651/2652/2653/2654/2655/2656/2657/2658/2659/2660 logs.

## 5. Manifest + staging

- wiring-manifest.json md5 a0ae2efdfd3e18ffa7ce28066f7a1baf — UNCHANGED, no manifest edit this run.
- No new upstream file appeared in the fresh fetch (62/62 entries identical to the 2660 baseline), so no pull was needed and none was done.
- Manifest counts (verified firsthand this run, from the manifest `counts` block): files_pulled 58, total_bytes 115,629,453, clips_wired 127, clips_verified_direct_preview 111, clips_verified_joint_render 10, clips_partial_direct_preview 5, clips_not_visually_verified 0, pending_actions 4, previews_rendered 205, clips_verified_fk_stick_render 1.
- Pending actions (4, unchanged, verified firsthand from the manifest `pending_not_wired` list): intro; attack-kick (from 143_24); Pistol_Shoot; A_TPose (bind pose, never wired).
- RUN family in the manifest: 1 clip (quat-run, Sprint_Loop, frames 0-16, verified-direct-preview, previews/run.png, CC0 1.0 Quaternius Universal Animation Library; note: "Forward-leaning sprint stride. Jog_Fwd_Loop not wired (not previewed)."). Batch clip source on disk: staging/assets/free-pull-1/quaternius/gltf-animations/glTF/AnimationLibrary_Godot_Standard.gltf (2,459,987 B, verified firsthand — matches the manifest `bytes` field).

## 6. Eye-check — RUN, 1 preview file viewed firsthand

- previews/run.png — md5 448f38ba530accb837cbf80d920beece, 375,270 B — PASS. Orange mannequin in a forward-leaning sprint: torso pitched forward, one leg extended forward with the foot off the ground, the other leg trailing back, arms pumping (one fist forward at chest, the other back) — reads as a run/sprint.
- Contrast check (firsthand, via the loader spot-checks in §4): the run frame shows a forward-leaning sprint with legs split wide and arms pumping, clearly distinct from walk (upright mid-stride, relaxed arms), idle (standing upright, feet planted, arms down), sit (hips low, knees bent ~90°), guard (fists up at face/chest in a staggered stance), dance (one arm raised high with a stepping split and crouch), and attack-punch (one arm extended forward horizontally). Contrast confirmed.
- Eye-check: 1/1 viewed firsthand, PASS.

## 7. Sprite-run record + live Pages (firsthand)

- Sprite-run record: grep -c "2661" in ~/workspace/mochiichao-work/sprite-art-lane-log.md returns 0 (grep exit 1). No batch-2661 sprite-run record exists; absence inspected explicitly, not assumed.
- Live Pages: curl https://mhvnsnt.github.io/Mochiichao-Diamond-Version-2d-fresh-start/ firsthand — HTTP 404, 9,115 B ("Site not found", GitHub Pages), 0.36s. Expected standing blocker; no republish attempted — not this run's job. Record: hidden_files/2661-pages-animw.txt (this run's own curl output; kept in hidden_files rather than /tmp so a reboot cannot wipe it).

## 8. Counts (firsthand, lane-home maxdepth-1, end of run)

- BATCH-*-SUMMARY.md total: 2,524 before this land (matching the 2660 summary's "2,524 after"), 2,525 after this land.
- LAND-only (BATCH-*-LAND-SUMMARY.md): 113 before this land, 114 after this land.
- Note on the count frame: the total counts every BATCH-*-SUMMARY.md in the lane home (land summaries plus check-only / other summary types); LAND-only counts only *-LAND-SUMMARY.md files. Both counts were taken firsthand at the end of this run. This file is the 114th LAND summary in the lane home.

## 9. Verification

- Gate probes: FULL-OK throughout (both paths + 5,500 B bulk md5 23350b3ee6f02028c2d68babc7aa78b9, verified on disk). Boot 1795499365 unchanged during the run. No EDQUOT anywhere.
- Upstream: ALL 6 candidate dirs IDENTICAL vs 2660 baseline (byte-identical, md5-confirmed 624099ff); fresh-start head 9d97e909 unchanged; western-heart head ebfd81e1 unchanged.
- Loader: bun exit 0; run => quat-run | Sprint_Loop | frames 0-16 | verified-direct-preview | previews/run.png CONFIRMED; pendingReason null; fresh log identical to the 2660 fresh log.
- Manifest: md5 a0ae2efdfd3e18ffa7ce28066f7a1baf unchanged; staging source AnimationLibrary_Godot_Standard.gltf (2,459,987 B).
- Eye-check: previews/run.png md5 448f38ba, 375,270 B — 1/1 viewed firsthand, PASS.
- Live Pages: HTTP 404, 9,115 B (standing blocker; no republish — not this run's job).
- Sprite-run record: grep "2661" in sprite-art-lane-log.md = 0 — no record; absence inspected explicitly.

## 10. End probes (firsthand, ~06:01 UTC)

- Goal hidden_files append: animw-2661run-land-gate-a.txt — rc=0, tail verified.
- /tmp append: animw-2661run-land-gate-d.txt — rc=0, tail verified.
- Boot at end: btime 1795499365 — unchanged. Disk 76% used / 37G free at end.

## 11. Next step

- Next batch: 2662 DANCE (settled rotation: ... 2660 WALK -> 2661 RUN -> 2662 DANCE). Not dispatched by this run; one step only.
- Guardrails kept: local staging only; no push, no PR, no work-clone git changes, no src/assets changes, no repo writes. Open-origin clips only (Quaternius CC0 / CMU). Nothing overwritten from another session.
