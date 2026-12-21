# BATCH 2660 — WALK — LAND SUMMARY

- Batch: 2660 WALK (settled rotation: 2650 DANCE -> 2651 GUARD -> 2652 WALK -> 2653 RUN -> 2654 DANCE -> 2655 GUARD -> 2656 WALK -> 2657 RUN -> 2658 DANCE -> 2659 GUARD -> 2660 WALK).
- Run: LAND run. This file is the land record for batch 2660 WALK.
- Run start: 2026-11-23 ~23:47 CST / 2026-11-24 ~05:47 UTC. Run end: 2026-11-23 ~23:53 CST / 2026-11-24 ~05:53 UTC.
- Verdict: **LAND PASS — batch 2660 WALK landed.**
- Next batch: 2661 RUN (settled rotation: ... 2658 DANCE -> 2659 GUARD -> 2660 WALK -> 2661 RUN; repeating WALK -> RUN -> DANCE -> GUARD cycle).
- Parent adjudication (firsthand, this run's dispatch): the 2659 summary named 2660 WALK as next, matching the settled rotation; this run lands WALK. No slot was re-labelled, re-landed, or skipped by this run.
- Collapse context: this run ARRIVED mid-collapse and landed after clearance. Home-disk writes were FULL-FAIL (EDQUOT) at this run's first gate probes (~05:48 UTC) on every home path, while /tmp stayed FULL-OK. Twelve check-only runs for 2660 WALK (base + RUN2–RUN12, 03:53–05:41 UTC) had already covered the batch in /tmp during the block. A VM reboot at 05:49:25 UTC (btime 1795499365, new vs the block boot 1795492030 = 03:47:10 UTC) cleared the block: this run's re-probes at ~05:50 UTC were FULL-OK on all paths. The reboot also wiped /tmp — all 2660 check-only records are gone; nothing was copied back, fresh re-runs only. No collapse event number is claimed by this run; the parent numbers the event. Onset bracket carried from the run-1 check-only record (firsthand there): last FULL-OK home write ~/memory/2026-11-23.md mtime 2026-11-24 03:11:07 UTC; first FULL-FAIL run 1's gate probes ~03:48:57 UTC; onset in (03:11:07, 03:48:57] UTC; the 03:47:10 UTC reboot sits inside the bracket and did NOT clear the block. This run's first FULL-FAIL was ~05:48 UTC, clearance gate FULL-OK ~05:50 UTC. Block active at least ~2h01m from the bracket close to this run's last pre-clearance failure.
- Service-restart note: this run's first upstream-fetch exec was interrupted by the service restart that accompanied the 05:49:25 UTC reboot; the fetch script and its output did not exist afterwards, so the fetch was re-created from the 2659 script and re-run cleanly after clearance — no partial result was adopted.
- Prior batch: 2659 GUARD LANDED immediately before this dispatch — BATCH-2659-GUARD-LAND-SUMMARY.md, verified firsthand by read-back in this run (13,156 B, md5 f65a9b008204531ff9aa67e053ddce40, mtime 2026-11-23 23:55 UTC; its §8 counts "2,523 after" match the counts taken at this run's start: 2,523 total, 112 LAND).
- Frame discrepancy (recorded, NOT resolved by this run): the parent's MEMORY frame lists owed 1 slot (2566 AP) and a next dispatch of "a 2571 AP-label land run → 2566 AP", while the firsthand land chain continues through 2660 WALK (… 2655 GUARD -> 2656 WALK -> 2657 RUN -> 2658 DANCE -> 2659 GUARD -> 2660 WALK, named as next by the 2659 summary's §11). No slot was re-labelled, re-landed, or skipped by this run. The question stays with the parent to adjudicate. (Carried forward from the 2626/2630/2631/2632/2633/2634/2635/2636/2637/2638/2639/2640/2641/2642/2643/2644/2645/2646/2647/2648/2649/2650/2651/2652/2653/2654/2655/2656/2657/2658/2659 summaries, unchanged.)

## 1. Duplicate guard (first, before any other work; re-checked immediately before landing)

- No BATCH-2660* land file existed in the lane home, /tmp, home root, goal files/, or goal hidden_files/ at the guard check (~05:48 UTC, pre-clearance) or at the re-check immediately before writing this file (~05:51 UTC, post-clearance). The only 2660-named files anywhere at the first check were the /tmp check-only records (base + RUN2–RUN12, wiped by the 05:49 reboot) plus the parent's own stale probes from 2026-11-22 00:47 UTC (parent-probe-2660b.txt, parent-bulk-2660.txt in goal hidden_files — not touched, not a land attempt) plus this run's own working files (fetch_upstream_2660_land.py, wh_batch2660_land_loader_check.mts/.log, animw-2660walk-land-gate-a.txt, /tmp/animw-2660walk-land-gate-b.txt, goal hidden_files wh_batch2660_land_fresh_upstream.json + animw-2660walk-land-bulk.txt + 2660-pages-animw.txt).
- Result: CLEAR — first and only 2660 land worker to land; nothing overwritten.

## 2. Gate probes (worker series animw-2660walk-land-gate, firsthand)

- Pre-clearance (~05:48 UTC, boot 1795492030): goal hidden_files create + append: rc=1 / rc=1, "Disk quota exceeded" (Errno 122); lane-home create (.probe-animw-2660a): rc=1, EDQUOT; home-root create (~/probe-animw-2660a.txt): rc=1, EDQUOT; /tmp create + append: rc=0 / rc=0, tails verified; 5,500 B bulk to hidden_files: FAILED, OSError Errno 122.
- Post-clearance re-probes (~05:50 UTC, boot 1795499365): goal hidden_files create + append (animw-2660walk-land-gate-a.txt): rc=0 / rc=0, tails verified ("animw-2660walk-land-gate-a create 2026-11-24T05:50:49Z" / "animw-2660walk-land-gate-a append 2026-11-24T05:50:49Z"); lane-home create (.probe-animw-2660a): rc=0; home-root create (~/probe-animw-2660a.txt): rc=0; /tmp create + append: rc=0.
- Bulk write: hidden_files/animw-2660walk-land-bulk.txt — exactly 5,500 B, rc=0, md5 23350b3ee6f02028c2d68babc7aa78b9 (same standing 'x' x 5500 bulk value as the 2631–2659 runs — same content, as expected), verified ON DISK with `stat` + `md5sum`.
- Boot at run start: btime 1795492030. Boot at gate probes (pre-clearance): btime 1795492030. Boot at re-probes and end: btime 1795499365 — the 05:49:25 UTC reboot happened during this run (between the first gate probes and the re-probes).
- Result: FULL-OK post-clearance. No EDQUOT anywhere after the 05:49:25 UTC reboot. Writes healthy on boot 1795499365.

## 3. Upstream re-verification (fresh, custom.github-api connector route, ~05:51 UTC)

- Fresh fetch script: fetch_upstream_2660_land.py, kept in the lane home — NOT /tmp, per the post-reboot lesson that /tmp staging is destroyed by reboots. Created this run by adapting fetch_upstream_2659_land.py (2659->2660, baseline 2658->2659, docstring GUARD->WALK); BASELINE/OUT paths verified by grep before the authoritative run.
- Fresh upstream JSON saved to hidden_files/wh_batch2660_land_fresh_upstream.json — md5 624099ffcbf609e540dd7239aad7c87d — byte-identical to the 2659 land baseline (md5 624099ff), confirmed by md5 match. Entry-level comparison (name/sha/size/type, normalized): ALL 6 DIRS IDENTICAL vs the 2659 land baseline, 0 changed entries, 62/62 entries.
  - mhvnsnt/AshLane-prototype/public/motion/ual — 5 entries, IDENTICAL.
  - mhvnsnt/cape-jones/3d-assets/animation/mocap-cmu — 15 entries, IDENTICAL.
  - mhvnsnt/cape-jones/3d-assets/animation/mocap-sit — 2 entries, IDENTICAL.
  - mhvnsnt/western-heart/anims/show/cape-jones — 13 entries, IDENTICAL.
  - mhvnsnt/western-heart/assets/free-pull-1/cmu-mocap/fighting — 16 entries, IDENTICAL.
  - mhvnsnt/western-heart/game/assets/anim/oss/community — 11 entries, IDENTICAL.
- No new upstream file appeared; no pull needed. No manifest edit, no repo touch, no PR.
- Fresh-start main head re-verified firsthand: 9d97e90949c6fe49ffa09e1d58f1147c7fac8399, date 2026-11-22T15:53:40Z, msg 'Merge pull request #430 from mhvnsnt/handoff-20261122' — matches the dispatch expectation.
- Western-heart main head re-verified firsthand: ebfd81e13f86915aad6e350e87965520868ee59a, date 2026-11-23T22:41:26Z, msg 'Merge pull request #1854 from mhvnsnt/muse/land-games-b-r2' — UNCHANGED from the 2659 land; no candidate-dir change.

## 4. Loader check (fresh for this run, bun, exit 0)

- Script: wh_batch2660_land_loader_check.mts (created this run by adapting wh_batch2659_land_loader_check.mts; header names 2660 WALK).
- Run: `bun wh_batch2660_land_loader_check.mts > wh_batch2660_land_loader_check.log 2>&1`, rc=0.
- Log diff vs the 2659 fresh log (wh_batch2659_land_loader_check.log): IDENTICAL (byte-for-byte, `diff` clean).
- walk => quat-walk | Walk_Loop | frames 0-32 | verified-direct-preview | previews/walk.png | pendingReason: null — walk present exactly once as the resolved loader action, Quaternius Walk_Loop.
- Spot-checks (same as the 2638/2639/2640/2641/2642/2643/2644/2645/2646/2647/2648/2649/2650/2651/2652/2653/2654/2655/2656/2657/2658/2659 precedents): run => quat-run | Sprint_Loop | frames 0-16 | verified-direct-preview | previews/run.png | pendingReason: null; idle => quat-idle | Idle_Loop | frames 0-60 | verified-direct-preview | previews/idle.png | pendingReason: null; sit => quat-sit | Sitting_Idle_Loop | frames 0-40 | verified-direct-preview | previews/sit.png | pendingReason: null; guard => cmu-guard-13-17 | 13_17 (Boxing) TRIMMED guard hold | frames 3176-3296 TRIM (preview 3236) | verified-direct-preview | previews/b2-guard-1317-3236.png | pendingReason: null; dance => cmu-dance-lambada | cmu_55_02_lambada_loop | frames 1-72 (preview 36) | verified-direct-preview | previews/b2-dance-lambada-36.png | pendingReason: null; attack-punch => quat-attack-punch | Punch_Jab | frames 0-20 | verified-direct-preview | previews/attack-punch-quaternius.png | pendingReason: null.
- intro => null (documented pending; long pendingReason unchanged — no bow, walk-in, or taunt segment exists anywhere in the take; no segment invented). attack-kick => null, pendingReason: null (documented pending; no segment invented).
- Clips: 127, actions human-player: 87 — unchanged from the 2638/2639/2640/2641/2642/2643/2644/2645/2646/2647/2648/2649/2650/2651/2652/2653/2654/2655/2656/2657/2658/2659 logs.

## 5. Manifest + staging

- wiring-manifest.json md5 a0ae2efdfd3e18ffa7ce28066f7a1baf — UNCHANGED, no manifest edit this run.
- No new upstream file appeared in the fresh fetch (62/62 entries identical to the 2659 baseline), so no pull was needed and none was done.
- Manifest counts (verified firsthand this run, from the manifest `counts` block): files_pulled 58, total_bytes 115,629,453, clips_wired 127, clips_verified_direct_preview 111, clips_verified_joint_render 10, clips_partial_direct_preview 5, clips_not_visually_verified 0, pending_actions 4, previews_rendered 205, clips_verified_fk_stick_render 1.
- Pending actions (4, unchanged): intro; attack-kick (from 143_24); Pistol_Shoot; A_TPose (bind pose, never wired).
- WALK family in the manifest: 1 clip (quat-walk, Walk_Loop, frames 0-32). Batch clip source on disk: staging/assets/free-pull-1/quaternius/gltf-animations/glTF/AnimationLibrary_Godot_Standard.gltf (2,459,987 B, verified firsthand — matches the manifest `bytes` field).

## 6. Eye-check — WALK, 1 preview file viewed firsthand

- previews/walk.png — md5 2cadfb9aca0e68e8d3acdf7b2654cd9b, 378,836 B — PASS. Orange mannequin mid-stride: one leg forward, one leg back, arms relaxed at the sides, upright torso — reads as a walk. Same md5 as the 2652/2656 WALK checks and the 2660 check-only runs 2–12.
- Contrast check (firsthand, via the loader spot-checks in §4): the walk frame shows an upright mid-stride with relaxed arms, clearly distinct from run (forward-leaning sprint, legs split wide, arms pumping), idle (standing upright, feet planted, arms down), sit (hips low, knees bent ~90°), guard (fists up at face/chest in a staggered stance), dance (one arm raised high with a stepping split and crouch), and attack-punch (one arm extended forward horizontally). Contrast confirmed.
- Eye-check: 1/1 viewed firsthand, PASS.

## 7. Sprite-run record + live Pages (firsthand)

- Sprite-run record: grep -c "2660" in ~/workspace/mochiichao-work/sprite-art-lane-log.md returns 0 (grep exit 1). No batch-2660 sprite-run record exists; absence inspected explicitly, not assumed.
- Live Pages: curl https://mhvnsnt.github.io/Mochiichao-Diamond-Version-2d-fresh-start/ firsthand — HTTP 404, 9,115 B ("Site not found", GitHub Pages), 1.03s. Expected standing blocker; no republish attempted — not this run's job. Record: hidden_files/2660-pages-animw.txt (this run's own curl output; kept in hidden_files rather than /tmp so a reboot cannot wipe it).

## 8. Counts (firsthand, lane-home maxdepth-1, end of run)

- BATCH-*-SUMMARY.md total: 2,523 before this land (matching the 2659 summary's "2,523 after"), 2,524 after this land.
- LAND-only (BATCH-*-LAND-SUMMARY.md): 112 before this land, 113 after this land.
- Note on the count frame: the total counts every BATCH-*-SUMMARY.md in the lane home (land summaries plus check-only / other summary types); LAND-only counts only *-LAND-SUMMARY.md files. Both counts were taken firsthand at the end of this run. This file is the 113th LAND summary in the lane home.

## 9. Verification

- Gate probes: FULL-FAIL pre-clearance (EDQUOT, all home paths, /tmp OK) then FULL-OK post-clearance (both paths + 5,500 B bulk md5 23350b3ee6f02028c2d68babc7aa78b9, verified on disk). Boot 1795499365 unchanged during the land portion of this run. Clearance via the 05:49:25 UTC reboot, gate met firsthand ~05:50 UTC.
- Upstream: ALL 6 candidate dirs IDENTICAL vs 2659 baseline (byte-identical, md5-confirmed 624099ff); fresh-start head 9d97e909 unchanged; western-heart head ebfd81e1 unchanged.
- Loader: bun exit 0; walk => quat-walk | Walk_Loop | frames 0-32 | verified-direct-preview | previews/walk.png CONFIRMED; pendingReason null; fresh log identical to the 2659 fresh log.
- Manifest: md5 a0ae2efdfd3e18ffa7ce28066f7a1baf unchanged; staging source AnimationLibrary_Godot_Standard.gltf (2,459,987 B).
- Eye-check: previews/walk.png md5 2cadfb9a, 378,836 B — 1/1 viewed firsthand, PASS.
- Live Pages: HTTP 404, 9,115 B (standing blocker; no republish — not this run's job).
- Sprite-run record: grep "2660" in sprite-art-lane-log.md = 0 — no record; absence inspected explicitly.

## 10. End probes (firsthand, ~05:52 UTC)

- Goal hidden_files append: animw-2660walk-land-gate-a.txt — rc=0, tail verified.
- /tmp append: animw-2660walk-land-gate-b.txt — rc=0, tail verified.
- Boot at end: btime 1795499365 — unchanged. Disk 76% used / 37G free at end.

## 11. Next step

- Next batch: 2661 RUN (settled rotation: ... 2659 GUARD -> 2660 WALK -> 2661 RUN). Not dispatched by this run; one step only.
- Guardrails kept: local staging only; no push, no PR, no work-clone git changes, no src/assets changes, no repo writes. Open-origin clips only (Quaternius CC0 / CMU). Nothing overwritten from another session.
