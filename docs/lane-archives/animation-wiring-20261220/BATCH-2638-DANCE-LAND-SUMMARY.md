# BATCH 2638 — DANCE — LAND SUMMARY

- Batch: 2638 DANCE (settled rotation: 2637 RUN -> 2638 DANCE).
- Run: LAND run. This file is the land record for batch 2638 DANCE.
- Run start: 2026-11-23 06:17 CST / 12:17 UTC. Run end: 2026-11-23 ~06:19 CST / ~12:19 UTC.
- Verdict: **LAND PASS — batch 2638 DANCE landed.**
- Next batch: 2639 GUARD (settled rotation: 2638 DANCE -> 2639 GUARD).
- Collapse context: post-reboot run. The VM booted at btime 1795434231 (2026-11-23 05:43:51 CST / 11:43:51 UTC), ~34 minutes before this run started — the SAME boot as the 2632, 2633, 2634, 2635, 2636, and 2637 runs (btime 1795434231), so no reboot occurred between the 2637 run (~06:13 CST) and this run. The dispatch expected btime 1795434231; that value was verified firsthand at run start, at gate, and at end. Boot btime 1795434231 — UNCHANGED at start, gate, and end of this run. Writes FULL-OK throughout (gate probes below). Disk 76% used / 37G free at start and end. Whether this reboot ended a collapse event is not determinable from this run alone; the boot change is recorded plainly, no event number claimed, no reboot count claimed.
- Prior batch: 2637 RUN LANDED immediately before this dispatch — BATCH-2637-RUN-LAND-SUMMARY.md, 10,696 B, md5 2d78f55780b6620c375c673f8b32c642, verified firsthand by read-back this run (stat + md5sum + head). Precedent 2634 DANCE: BATCH-2634-DANCE-LAND-SUMMARY.md, 14,173 B, md5 34633e49 (per the 06:06 memory flush; read firsthand this session).
- DANCE precedent: batch 2634 DANCE landed 2026-11-23 ~06:00 CST; batch 2630 DANCE landed 2026-11-23 04:40 CST; batch 2625 DANCE landed earlier the same day — dance resolves identically in all of them (cmu-dance-lambada | cmu_55_02_lambada_loop | frames 1-72 | verified-direct-preview | previews/b2-dance-lambada-36.png | pendingReason null), 0 changes.
- Frame discrepancy (recorded, NOT resolved by this run): the parent's MEMORY frame lists owed 1 slot (2566 AP) and a next dispatch of "a 2571 AP-label land run → 2566 AP", while the firsthand land chain continues through 2638 DANCE (… 2634 DANCE -> 2635 GUARD -> 2636 WALK -> 2637 RUN -> 2638 DANCE, named as next by the 2637 summary's header). No slot was re-labelled, re-landed, or skipped by this run. The question stays with the parent to adjudicate. (Carried forward from the 2626/2630/2631/2632/2633/2634/2635/2636/2637 summaries, unchanged.)

## 1. Duplicate guard (first, before any other work; re-checked immediately before landing)

- No BATCH-2638* or *2638* file existed in the lane home, /tmp, home root, or goal hidden_files at the guard check (~12:17 UTC) or at the re-check immediately before writing this file (~12:18 UTC, `ls BATCH-2638*` = No such file or directory in the lane home; the only 2638-named files anywhere are this run's own working files: fetch_upstream_2638_land.py, wh_batch2638_land_loader_check.mts/.log, worker-probe-2638dance-land-0617a.txt, /tmp/worker-probe-2638dance-land-0617b.txt, goal hidden_files wh_batch2638_land_fresh_upstream.json + animw-bulk-2638dance-land-0617.txt). No parallel-parent 2638 worker probe files were found anywhere.
- No other 2638 land worker visibly in flight: no 2638 land file anywhere.
- Result: CLEAR — first and only 2638 land worker to land; nothing overwritten.

## 2. Gate probes (worker series animw-2638dance-land-0617, firsthand, ~12:18 UTC)

- Goal hidden_files create + append: ~/workspace/goals/mochiichao-fresh-start-repo/hidden_files/worker-probe-2638dance-land-0617a.txt — rc=0 / rc=0, 90 B, md5 7729475fd4ecca1d1bdfbfb0d02c54a9 at gate time, tails verified ("animw-2638dance-land-0617a gate probe create" / "animw-2638dance-land-0617a gate probe append").
- /tmp create + append: /tmp/worker-probe-2638dance-land-0617b.txt — rc=0 / rc=0, 90 B, md5 15689c17d293f5359f4ece509ad12a6d at gate time, tails verified ("animw-2638dance-land-0617b gate probe create" / "animw-2638dance-land-0617b gate probe append").
- Bulk write: hidden_files/animw-bulk-2638dance-land-0617.txt — exactly 5,500 B, rc=0, md5 23350b3ee6f02028c2d68babc7aa78b9 (same standing 'x' x 5500 bulk value as the 2631/2632/2633/2634/2635/2636/2637 runs — same content, as expected), verified ON DISK with `stat` + `md5sum`.
- Boot at run start: btime 1795434231. Boot at gate probes: btime 1795434231 — no new reboot during this run.
- Result: FULL-OK. No EDQUOT (Errno 122) anywhere. Post-reboot clearance holding.

## 3. Upstream re-verification (fresh, custom.github-api connector route, ~12:18 UTC)

- Fresh fetch script: fetch_upstream_2638_land.py, kept in the lane home — NOT /tmp, per the post-reboot lesson that /tmp staging is destroyed by reboots. Adapted from fetch_upstream_2637_land.py by sed (2637->2638 / 2636->2637 / RUN->DANCE); BASELINE / OUT paths grep-verified after adapting (BASELINE hidden_files/wh_batch2637_land_fresh_upstream.json, OUT hidden_files/wh_batch2638_land_fresh_upstream.json, label "identical to 2637 baseline") — no sed bug this run, no stale 2636/RUN refs.
- Fresh upstream JSON saved to hidden_files/wh_batch2638_land_fresh_upstream.json — 9,200 B, md5 624099ffcbf609e540dd7239aad7c87d — byte-identical to the 2637 land baseline (md5 624099ff), confirmed by md5 match. Entry-level comparison (name/sha/size/type, normalized): ALL 6 DIRS IDENTICAL vs the 2637 land baseline, 0 changed entries, 62/62 entries.
- Dirs (fresh): mhvnsnt/AshLane-prototype/public/motion/ual 5 entries OK; mhvnsnt/cape-jones/3d-assets/animation/mocap-cmu 15 entries OK; mhvnsnt/cape-jones/3d-assets/animation/mocap-sit 2 entries OK; mhvnsnt/western-heart/anims/show/cape-jones 13 entries OK; mhvnsnt/western-heart/assets/free-pull-1/cmu-mocap/fighting 16 entries OK; mhvnsnt/western-heart/game/assets/anim/oss/community 11 entries OK.
- No new upstream file appeared; no pull needed. No manifest edit, no repo touch, no PR.
- Fresh-start main head re-verified firsthand: 9d97e90949c6fe49ffa09e1d58f1147c7fac8399, date 2026-11-22T15:53:40Z, msg 'Merge pull request #430 from mhvnsnt/handoff-20261122' — matches the dispatch expectation.
- Western-heart main head re-verified firsthand: 72fead4357bf256c390cc0a91e5dddd28a288578, date 2026-11-23T11:03:41Z, msg 'Merge pull request #1849 from mhvnsnt/overnight-canon-deadlift-alley-oop-2026112' — matches the dispatch expectation.

## 4. Loader check (fresh for this run, bun, exit 0)

- Script: wh_batch2638_land_loader_check.mts, adapted from wh_batch2637_land_loader_check.mts by sed (2637->2638 / 2636->2637 / RUN->DANCE, header only); no stale 2637/RUN refs (grep-verified).
- Run: `bun wh_batch2638_land_loader_check.mts > wh_batch2638_land_loader_check.log 2>&1`, rc=0.
- Log diff vs the 2637 log: IDENTICAL (byte-for-byte, `diff` clean) — the log carries no batch label, so no label difference appears.
- dance => cmu-dance-lambada | cmu_55_02_lambada_loop | frames 1-72 (preview 36) | verified-direct-preview | previews/b2-dance-lambada-36.png | staging/tools/anim-retarget/mocap/cmu_55_02_lambada_loop.bvh | pendingReason: null — dance present exactly once, same clip/frames/preview as the 2634 DANCE precedent.
- Spot-checks (same as the 2637 precedent): run => quat-run | Sprint_Loop | frames 0-16 | verified-direct-preview | previews/run.png | pendingReason: null; walk => quat-walk | Walk_Loop | frames 0-32 | verified-direct-preview | previews/walk.png | pendingReason: null; idle => quat-idle | Idle_Loop | frames 0-60 | verified-direct-preview | previews/idle.png | pendingReason: null; sit => quat-sit | Sitting_Idle_Loop | frames 0-40 | verified-direct-preview | previews/sit.png | pendingReason: null; guard => cmu-guard-13-17 | 13_17 (Boxing) TRIMMED guard hold | frames 3176-3296 TRIM (preview 3236) | verified-direct-preview | previews/b2-guard-1317-3236.png | pendingReason: null; attack-punch => quat-attack-punch | Punch_Jab | frames 0-20 | verified-direct-preview | previews/attack-punch-quaternius.png | pendingReason: null.
- intro => null (documented pending; long pendingReason unchanged — no bow, walk-in, or taunt segment exists anywhere in the take; no segment invented). attack-kick => null, pendingReason: null (documented pending; no segment invented).
- Clips: 127, actions human-player: 87 — unchanged from the 2637 log.

## 5. Manifest + staging

- wiring-manifest.json md5 a0ae2efdfd3e18ffa7ce28066f7a1baf — UNCHANGED, no manifest edit this run.
- No new upstream file appeared in the fresh fetch (62/62 entries identical to the 2637 baseline), so no pull was needed and none was done.
- DANCE family in the manifest: 3 clips (cmu-dance-lambada, quat-dance, cj-dance-15-04). Batch clip sources on disk (sizes + md5s match the 2634 DANCE precedent exactly):
  - staging/tools/anim-retarget/mocap/cmu_55_02_lambada_loop.bvh, 58,629 B, md5 1837908406574c681e8cc0dea54f8eef.
  - staging/assets/free-pull-1/quaternius/gltf-animations/glTF/AnimationLibrary_Godot_Standard.gltf, 2,459,987 B, md5 4e8929db85366787e049f571ecb3f423.
  - staging-cape-jones/3d-assets/animation/mocap-cmu/15_04.bvh, 17,068,089 B, md5 e93dd8957e288edb156041208f80288e.

## 6. Eye-check — DANCE family, 5 preview files viewed firsthand

The manifest registers 3 DANCE-family clips with 5 preview files (quat-dance carries 3 frames per its manifest note). All 5 previews viewed firsthand in this session, all PASS. All 5 md5s/sizes match the 2634 DANCE precedent exactly (0 changes).

1. previews/b2-dance-lambada-36.png — md5 8605a798974b15b0f1d8233aeb517660, 337,824 B — PASS. Grey FK stick figure, one arm raised high, other arm out to the side, legs in a stepping split — reads as a dance step (frame 36 of the 72-frame lambada loop).
2. previews/b3-quat-Dance_Loop.png — md5 f1500b40824357b35d2ae56fbfc26bb8, 382,405 B — PASS. Orange mannequin, mid-frame standing step, arms slightly out — per the manifest's own note the mid-frame alone reads as a standing step, which is why the 0.25/0.75 frames below carry the dance read.
3. previews/b3-quat2-Dance_Loop-0_25.png — md5 ea1992b79493d035eb6b57dfaad09aed, 389,154 B — PASS. Orange mannequin, stepping with arms swinging out.
4. previews/b3-quat2-Dance_Loop-0_75.png — md5 1019c8997737a573ecf24fa0a8632601, 389,479 B — PASS. Orange mannequin, opposite step, arms out — the 0.25/0.75 pair shows the alternating dance steps.
5. previews/b1073-dance-1504-12800.png — md5 07a02d3dcc2744c334f1f20431e937db, 58,265 B — PASS. FK stick render (front + side), source frame 12800 of the 15_04 dance window: crouched wide-stance dance dip, hips low (~12.3), one hand above head (~22.3), feet near ground — matches the batch-1073 record exactly.
- Eye-check: 5/5 viewed firsthand, all PASS.
- Contrast check (firsthand, via the loader spot-checks in §4): every dance frame shows a raised arm / stepping split / crouched dip, clearly distinct from idle (standing upright, feet planted), walk (upright mid-stride), run (forward-leaning sprint stride, legs split wide), sit (hips low, knees bent ~90°), guard (both fists raised, staggered stance, no extension), attack-punch (one arm extended forward horizontally), and attack-kick (unwired). Contrast confirmed.

## 7. Counts

- BATCH-*-SUMMARY.md files in the lane home before this land: 2,501. After this land: 2,502.
- LAND-only (BATCH-*-LAND-SUMMARY.md) before this land: 90. After this land: 91.
- This file is the 91st LAND summary in the lane home.

## 8. End probes + prior-file integrity (same series, new files, ~12:18 UTC)

- End probes (worker series animw-2638dance-land-0617, firsthand, ~12:18 UTC): hidden_files/worker-probe-2638dance-land-0617a-end.txt — create + append rc=0 / rc=0, 88 B, md5 d1a335955bb3609f5d62219c2d477962, tails verified ("animw-2638dance-land-0617a end probe create" / "animw-2638dance-land-0617a end probe append"); /tmp/worker-probe-2638dance-land-0617b-end.txt — create + append rc=0 / rc=0, 88 B, md5 9d1d27dce72a3dbcec53694efd4c042c, tails verified. Result: FULL-OK.
- 2637 file re-verified intact by read-back at end: BATCH-2637-RUN-LAND-SUMMARY.md, 10,696 B, md5 2d78f55780b6620c375c673f8b32c642 (unchanged).
- Boot at end: btime 1795434231 — unchanged.
