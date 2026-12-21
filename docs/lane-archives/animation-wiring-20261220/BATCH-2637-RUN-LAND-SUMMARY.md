# BATCH 2637 — RUN — LAND SUMMARY

- Batch: 2637 RUN (settled rotation: 2636 WALK -> 2637 RUN).
- Run: LAND run. This file is the land record for batch 2637 RUN.
- Run start: 2026-11-23 06:13 CST / 12:13 UTC. Run end: 2026-11-23 ~06:16 CST / ~12:16 UTC.
- Verdict: **LAND PASS — batch 2637 RUN landed.**
- Next batch: 2638 DANCE (settled rotation: 2637 RUN -> 2638 DANCE).
- Collapse context: post-reboot run. The VM booted at btime 1795434231 (2026-11-23 05:43:51 CST / 11:43:51 UTC), ~30 minutes before this run started — the SAME boot as the 2632, 2633, 2634, 2635, and 2636 runs (btime 1795434231), so no reboot occurred between the 2636 run (~06:07 CST) and this run. The dispatch expected btime 1795434231; that value was verified firsthand at run start, at gate, and at end. Boot btime 1795434231 — UNCHANGED at start, gate, and end of this run. Writes FULL-OK throughout (gate probes below). Disk 76% used / 37G free at start (per the 2636 run; this run observed overlay 7.5G total, 73M used, 1% — the 2636 disk figure was not re-measured this run, only the overlay line above). Whether this reboot ended a collapse event is not determinable from this run alone; the boot change is recorded plainly, no event number claimed, no reboot count claimed.
- Prior batch: 2636 WALK LANDED immediately before this dispatch — BATCH-2636-WALK-LAND-SUMMARY.md, 12,696 B, md5 bc86bc5f1748d6a16a93ca3f022f73ec, verified firsthand by read-back this run (stat + md5sum + head). Precedent 2633 RUN: BATCH-2633-RUN-LAND-SUMMARY.md, 12,712 B, md5 b7c4cbce7cf775968b873ca7ade1c6ba, read firsthand this session.
- RUN precedent: batch 2633 RUN landed 2026-11-23 ~05:57 CST; batch 2628 RUN landed 2026-11-23 04:30 CST; batch 2623 RUN landed 2026-11-23 04:07 CST; batch 2618 RUN landed 2026-11-23 03:43 CST; batch 2612 RUN landed 2026-11-22 22:19 CST; batch 2606 RUN landed 2026-11-22 17:37 CST — run resolves identically in all of them (quat-run | Sprint_Loop | frames 0-16 | verified-direct-preview | previews/run.png | pendingReason null), 0 changes.
- Frame discrepancy (recorded, NOT resolved by this run): the parent's MEMORY frame lists owed 1 slot (2566 AP) and a next dispatch of "a 2571 AP-label land run → 2566 AP", while the firsthand land chain continues through 2637 RUN (… 2633 RUN -> 2634 DANCE -> 2635 GUARD -> 2636 WALK -> 2637 RUN, named as next by the 2636 summary's header). No slot was re-labelled, re-landed, or skipped by this run. The question stays with the parent to adjudicate. (Carried forward from the 2626/2630/2631/2632/2633/2634/2635/2636 summaries, unchanged.)

## 1. Duplicate guard (first, before any other work; re-checked immediately before landing)

- No BATCH-2637* or *2637* file existed in the lane home, /tmp, home root, or goal hidden_files at the guard check (~12:13 UTC) or at the re-check immediately before writing this file (~12:15 UTC, `ls BATCH-2637*` = No such file or directory in the lane home; the only 2637-named files anywhere are this run's own working files: fetch_upstream_2637_land.py, wh_batch2637_land_loader_check.mts/.log, worker-probe-2637run-land-0610a.txt, /tmp/worker-probe-2637run-land-0610b.txt, goal hidden_files wh_batch2637_land_fresh_upstream.json + animw-bulk-2637run-land-0610.txt). No parallel-parent 2637 worker probe files were found anywhere.
- No other 2637 land worker visibly in flight: no 2637 land file anywhere.
- Result: CLEAR — first and only 2637 land worker to land; nothing overwritten.

## 2. Gate probes (worker series animw-2637run-land-0610, firsthand, ~12:13 UTC)

- Goal hidden_files create + append: ~/workspace/goals/mochiichao-fresh-start-repo/hidden_files/worker-probe-2637run-land-0610a.txt — rc=0 / rc=0, 86 B, md5 e6495310a4e72fb3f0073f12bc18c57d at gate time, tails verified ("animw-2637run-land-0610a gate probe create" / "animw-2637run-land-0610a gate probe append").
- /tmp create + append: /tmp/worker-probe-2637run-land-0610b.txt — rc=0 / rc=0, md5 b117e63f9c3153458dc336fa5e783789 at gate time, tails verified ("animw-2637run-land-0610b gate probe create" / "animw-2637run-land-0610b gate probe append").
- Bulk write: hidden_files/animw-bulk-2637run-land-0610.txt — exactly 5,500 B, rc=0, md5 23350b3ee6f02028c2d68babc7aa78b9 (same standing 'x' x 5500 bulk value as the 2631/2632/2633/2634/2635/2636 runs — same content, as expected), verified ON DISK with `stat` + `md5sum`.
- Boot at run start: btime 1795434231. Boot at gate probes: btime 1795434231 — no new reboot during this run.
- Result: FULL-OK. No EDQUOT (Errno 122) anywhere. Post-reboot clearance holding.

## 3. Upstream re-verification (fresh, custom.github-api connector route, ~12:14 UTC)

- Fresh fetch script: fetch_upstream_2637_land.py, kept in the lane home — NOT /tmp, per the post-reboot lesson that /tmp staging is destroyed by reboots. Adapted from fetch_upstream_2636_land.py by sed (2636->2637 / 2635->2636 / WALK->RUN); BASELINE / OUT paths grep-verified after adapting (BASELINE hidden_files/wh_batch2636_land_fresh_upstream.json, OUT hidden_files/wh_batch2637_land_fresh_upstream.json, label "identical to 2636 baseline") — no sed bug this run, no stale 2635/WALK refs.
- Fresh upstream JSON saved to hidden_files/wh_batch2637_land_fresh_upstream.json — 9,200 B, md5 624099ffcbf609e540dd7239aad7c87d — byte-identical to the 2636 land baseline (md5 624099ff), confirmed by md5 match. Entry-level comparison (name/sha/size/type, normalized): ALL 6 DIRS IDENTICAL vs the 2636 land baseline, 0 changed entries, 62/62 entries.
- Baseline re-verified firsthand before the fetch: hidden_files/wh_batch2636_land_fresh_upstream.json — 9,200 B, md5 624099ffcbf609e540dd7239aad7c87d, as expected.
- Dirs (fresh): mhvnsnt/AshLane-prototype/public/motion/ual 5 entries OK; mhvnsnt/cape-jones/3d-assets/animation/mocap-cmu 15 entries OK; mhvnsnt/cape-jones/3d-assets/animation/mocap-sit 2 entries OK; mhvnsnt/western-heart/anims/show/cape-jones 13 entries OK; mhvnsnt/western-heart/assets/free-pull-1/cmu-mocap/fighting 16 entries OK; mhvnsnt/western-heart/game/assets/anim/oss/community 11 entries OK.
- No new upstream file appeared; no pull needed. No manifest edit, no repo touch, no PR.
- Fresh-start main head re-verified firsthand: 9d97e90949c6fe49ffa09e1d58f1147c7fac8399, date 2026-11-22T15:53:40Z, msg 'Merge pull request #430 from mhvnsnt/handoff-20261122' — matches the dispatch expectation.
- Western-heart main head re-verified firsthand: 72fead4357bf256c390cc0a91e5dddd28a288578, date 2026-11-23T11:03:41Z, msg 'Merge pull request #1849 from mhvnsnt/overnight-canon-deadlift-alley-oop-2026112' — matches the dispatch expectation.

## 4. Loader check (fresh for this run, bun, exit 0)

- Script: wh_batch2637_land_loader_check.mts, adapted from wh_batch2636_land_loader_check.mts by sed (2636->2637 / WALK->RUN, header only); no stale 2636/WALK refs (grep-verified).
- Run: `bun wh_batch2637_land_loader_check.mts > wh_batch2637_land_loader_check.log 2>&1`, rc=0.
- Log diff vs the 2636 log: IDENTICAL (byte-for-byte, `diff` clean) — the log carries no batch label, so no label difference appears.
- run => quat-run | Sprint_Loop | frames 0-16 | verified-direct-preview | previews/run.png | staging/assets/free-pull-1/quaternius/gltf-animations/glTF/AnimationLibrary_Godot_Standard.gltf | pendingReason: null — run present exactly once, same clip/frames/preview as the 2633 RUN precedent.
- Spot-checks (same as the 2636 precedent): walk => quat-walk | Walk_Loop | frames 0-32 | verified-direct-preview | previews/walk.png | pendingReason: null; idle => quat-idle | Idle_Loop | frames 0-60 | verified-direct-preview | previews/idle.png | pendingReason: null; sit => quat-sit | Sitting_Idle_Loop | frames 0-40 | verified-direct-preview | previews/sit.png | pendingReason: null; guard => cmu-guard-13-17 | 13_17 (Boxing) TRIMMED guard hold | frames 3176-3296 TRIM (preview 3236) | verified-direct-preview | previews/b2-guard-1317-3236.png | pendingReason: null; dance => cmu-dance-lambada | cmu_55_02_lambada_loop | frames 1-72 (preview 36) | verified-direct-preview | previews/b2-dance-lambada-36.png | pendingReason: null; attack-punch => quat-attack-punch | Punch_Jab | frames 0-20 | verified-direct-preview | previews/attack-punch-quaternius.png | pendingReason: null.
- intro => null (documented pending; long pendingReason unchanged — no bow, walk-in, or taunt segment exists anywhere in the take; no segment invented). attack-kick => null, pendingReason: null (documented pending; no segment invented).
- Clips: 127, actions human-player: 87 — unchanged from the 2636 log.

## 5. Manifest + staging

- wiring-manifest.json md5 a0ae2efdfd3e18ffa7ce28066f7a1baf — UNCHANGED, no manifest edit this run.
- No new upstream file appeared in the fresh fetch (62/62 entries identical to the 2636 baseline), so no pull was needed and none was done.

## 6. Eye-check (firsthand view of previews/run.png this run)

- File: previews/run.png, 375,270 B, md5 448f38ba530accb837cbf80d920beece, PNG 640 x 640 RGBA.
- What I see: an orange/gold humanoid mannequin in a clear sprint pose on a light-grey studio floor against a dark-grey background — torso leaning forward, head down, one leg bent forward under the body and the other leg extended back with the foot raised off the ground, arms pumping (one gloved fist near the chest, the other arm bent at the side). White joint spheres are visible at the shoulders, elbows, wrists, knees, and ankles; a thin grey rod-like line sits near the trailing foot (part of the preview render/rig display). The pose reads unambiguously as a run/sprint, matching the Sprint_Loop clip the loader resolves. No distortion, no missing limb, no wrong clip.

## 7. Counts

- BATCH-*-SUMMARY.md files in the lane home before this land: 2,500. After this land: 2,501.
- LAND-only (BATCH-*-LAND-SUMMARY.md) before this land: 89. After this land: 90.
- This file is the 90th LAND summary in the lane home.

## 8. End probes + prior-file integrity (same series, new files, ~12:16 UTC)

- End probes (worker series animw-2637run-land-0610, firsthand, ~12:16 UTC): hidden_files/worker-probe-2637run-land-0610a-end.txt — create + append rc=0 / rc=0, 84 B, md5 d84a37b6eaa15664554ce71a84fc0f09, tails verified ("animw-2637run-land-0610a end probe create" / "animw-2637run-land-0610a end probe append"); /tmp/worker-probe-2637run-land-0610b-end.txt — create + append rc=0 / rc=0, md5 3540920e8826da29c24c4afd5e95d555, tails verified. Result: FULL-OK.
- 2636 file re-verified intact by read-back at end: BATCH-2636-WALK-LAND-SUMMARY.md, 12,696 B, md5 bc86bc5f1748d6a16a93ca3f022f73ec (unchanged).
- Boot at end: btime 1795434231 — unchanged.
