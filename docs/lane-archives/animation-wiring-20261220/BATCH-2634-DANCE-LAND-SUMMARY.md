# BATCH 2634 — DANCE — LAND SUMMARY

- Batch: 2634 DANCE (settled rotation: 2632 WALK -> 2633 RUN -> 2634 DANCE).
- Run: LAND run. This file is the land record for batch 2634 DANCE.
- Run start: 2026-11-23 05:58 CST / 11:58 UTC. Run end: 2026-11-23 ~06:00 CST / ~12:00 UTC.
- Verdict: **LAND PASS — batch 2634 DANCE landed.**
- Next batch: 2635 GUARD (settled rotation).
- Collapse context: post-reboot run. The VM booted at btime 1795434231 (2026-11-23 05:43:51 CST / 11:43:51 UTC), ~15 minutes before this run started — the SAME boot as the 2632 and 2633 runs (btime 1795434231), so no reboot occurred between the 2633 run (~05:53 CST) and this run. The dispatch expected btime 1795434231; that value was verified firsthand at run start. Boot btime 1795434231 — UNCHANGED at start and end of this run. Writes FULL-OK throughout (gate probes below). Disk 76% used / 37G free at start and end. /tmp 512M, 1% used at end. Whether this reboot ended a collapse event is not determinable from this run alone; the boot change is recorded plainly, no event number claimed, no reboot count claimed.
- Prior batch: 2633 RUN LANDED immediately before this dispatch — BATCH-2633-RUN-LAND-SUMMARY.md, 12,712 B, md5 b7c4cbce7cf775968b873ca7ade1c6ba, verified firsthand by read-back this run. Precedent 2630 DANCE: BATCH-2630-DANCE-LAND-SUMMARY.md, 15,771 B, md5 de6ede8d68fc5454c178d56f2b3659d4, verified firsthand this session.
- DANCE precedent: batch 2630 DANCE landed 2026-11-23 04:40 CST; batch 2625 DANCE landed earlier the same day — dance resolves identically in all of them (cmu-dance-lambada | cmu_55_02_lambada_loop | frames 1-72 | verified-direct-preview | previews/b2-dance-lambada-36.png | pendingReason null), 0 changes.
- Frame discrepancy (recorded, NOT resolved by this run): the parent's MEMORY frame lists owed 1 slot (2566 AP) and a next dispatch of "a 2571 AP-label land run → 2566 AP", while the firsthand land chain continues through 2634 DANCE (… 2632 WALK -> 2633 RUN -> 2634 DANCE, named as next by the 2633 summary's header). No slot was re-labelled, re-landed, or skipped by this run. The question stays with the parent to adjudicate. (Carried forward from the 2626/2630/2631/2632/2633 summaries, unchanged.)

## 1. Duplicate guard (first, before any other work; re-checked immediately before landing)

- No BATCH-2634* or *2634* file existed in the lane home, /tmp, home root, or goal hidden_files at the guard check (~11:58 UTC) or at the re-check immediately before writing this file (~11:59 UTC, `ls BATCH-2634*` = No such file or directory). The only 2634-named files at the re-check are this run's own working files (fetch_upstream_2634_land.py, wh_batch2634_land_loader_check.mts/.log, worker-probe-2634dance-land-0600a.txt, /tmp/worker-probe-2634dance-land-0600b.txt, goal hidden_files wh_batch2634_land_fresh_upstream.json + animw-bulk-2634dance-land-0600.txt, /tmp/2634-pages-animw-0600.html), not a land attempt. No parallel-parent 2634 worker probe files were found anywhere.
- No other 2634 land worker visibly in flight: no 2634 land file anywhere.
- Result: CLEAR — first and only 2634 land worker to land; nothing overwritten.

## 2. Gate probes (worker series animw-2634dance-land-0600, firsthand, ~11:58 UTC)

- Goal hidden_files create + append: ~/workspace/goals/mochiichao-fresh-start-repo/hidden_files/worker-probe-2634dance-land-0600a.txt — rc=0 / rc=0, md5 2bd527e4bde4deadaebf63ec599dc629 at gate time, tails verified ("animw-2634dance-land-0600a gate probe create" / "animw-2634dance-land-0600a gate probe append").
- /tmp create + append: /tmp/worker-probe-2634dance-land-0600b.txt — rc=0 / rc=0, md5 35a940756ee3cb13430cb30761918a92 at gate time, tails verified ("animw-2634dance-land-0600b gate probe create" / "animw-2634dance-land-0600b gate probe append").
- Bulk write: hidden_files/animw-bulk-2634dance-land-0600.txt — exactly 5,500 B, rc=0, md5 23350b3ee6f02028c2d68babc7aa78b9 (same standing 'x' x 5500 bulk value as the 2630/2631/2632/2633 runs — same content, as expected), verified ON DISK with `stat` + `md5sum`.
- Boot at run start: btime 1795434231. Boot at gate probes and end probes: btime 1795434231 — no new reboot during this run.
- Result: FULL-OK. No EDQUOT (Errno 122) anywhere. Post-reboot clearance holding.

## 3. Upstream re-verification (fresh, custom.github-api connector route, ~11:59 UTC)

- Fresh fetch script: fetch_upstream_2634_land.py, kept in the lane home — NOT /tmp, per the post-reboot lesson that /tmp staging is destroyed by reboots. Adapted from fetch_upstream_2633_land.py by sed (2633->2634 / 2632->2633 / RUN->DANCE); BASELINE / OUT paths grep-verified after adapting (BASELINE wh_batch2633_land_fresh_upstream.json, OUT wh_batch2634_land_fresh_upstream.json, label "identical to 2633 baseline") — no sed bug this run, no stale 2632/RUN refs (the 3 remaining "2633" strings in the script are the intended baseline references: docstring + print label + BASELINE path).
- Fresh upstream JSON saved to hidden_files/wh_batch2634_land_fresh_upstream.json — 9,200 B, md5 624099ffcbf609e540dd7239aad7c87d — byte-identical to the 2633 land baseline (md5 624099ff), confirmed by md5 match. Entry-level comparison (name/sha/size/type, normalized): ALL 6 DIRS IDENTICAL vs the 2633 land baseline, 0 changed entries, 62/62 entries.
  - mhvnsnt/AshLane-prototype/public/motion/ual — 5 entries, IDENTICAL.
  - mhvnsnt/cape-jones/3d-assets/animation/mocap-cmu — 15 entries, IDENTICAL.
  - mhvnsnt/cape-jones/3d-assets/animation/mocap-sit — 2 entries, IDENTICAL.
  - mhvnsnt/western-heart/anims/show/cape-jones — 13 entries, IDENTICAL.
  - mhvnsnt/western-heart/assets/free-pull-1/cmu-mocap/fighting — 16 entries, IDENTICAL.
  - mhvnsnt/western-heart/game/assets/anim/oss/community — 11 entries, IDENTICAL.
- Western-heart main head: UNCHANGED vs the 2633 land run — 72fead4357bf256c390cc0a91e5dddd28a288578, 2026-11-23T11:03:41Z, "Merge pull request #1849 from mhvnsnt/overnight-canon-deadlift-alley-oop-2026112". No candidate-dir file changed, so no pull from any new upstream content.
- Fresh-start main head (re-verified this run): UNCHANGED vs the 2633 land run — 9d97e90949c6fe49ffa09e1d58f1147c7fac8399, 2026-11-22T15:53:40Z, "Merge pull request #430 from mhvnsnt/handoff-20261122" (HANDOFF.md pickup).
- Pullable: YES. Upstream candidate dirs are identical to the 2633 baseline that landed cleanly; the DANCE source set is unchanged since the 2625/2630 DANCE lands.

## 4. Loader check (wh_batch2634_land_loader_check.mts, bun, firsthand, ~11:59 UTC)

- Adapted from wh_batch2633_land_loader_check.mts (header only — the check set is identical across slots) by sed (2633->2634 / 2632->2633 / RUN->DANCE), kept in the lane home. Log: wh_batch2634_land_loader_check.log.
- Exit code: 0. Clips: 127, actions human-player: 87. Log diff vs wh_batch2633_land_loader_check.log: IDENTICAL.
- dance => cmu-dance-lambada | cmu_55_02_lambada_loop | frames 1-72 (preview 36) | verified-direct-preview | previews/b2-dance-lambada-36.png | staging/tools/anim-retarget/mocap/cmu_55_02_lambada_loop.bvh | pendingReason: null — dance present exactly once, same clip/frames/preview as the 2630 DANCE precedent.
- Spot-check set all resolved as in the 2633 precedent: run (quat-run Sprint_Loop frames 0-16), walk (quat-walk Walk_Loop frames 0-32), idle (quat-idle Idle_Loop frames 0-60), sit (quat-sit Sitting_Idle_Loop frames 0-40), guard (cmu-guard-13-17 frames 3176-3296 TRIM, preview 3236), attack-punch (quat-attack-punch Punch_Jab frames 0-20), sit-enter, sit-exit, talk — all verified-direct-preview, pendingReason null. intro => null (same documented pendingReason as 2633: no bow/walk-in/taunt segment exists in 13_17; no segment invented). attack-kick => null, pendingReason null.
- Result: PASS.

## 5. Manifest + staging (firsthand)

- wiring-manifest.json md5: a0ae2efdfd3e18ffa7ce28066f7a1baf — UNCHANGED since 2541, as required. No manifest edit made.
- DANCE family in the manifest: 3 clips (cmu-dance-lambada, quat-dance, cj-dance-15-04). No batch clip source pull this run: no new upstream file appeared in the 6 candidate dirs, so no new staging was needed; the DANCE family sources are already staged from earlier batches (CMU lambada BVH + Quaternius glTF + cape-jones 15_04 BVH).
- Batch clip sources on disk (sizes + md5s match the 2630 DANCE precedent exactly):
  - staging/tools/anim-retarget/mocap/cmu_55_02_lambada_loop.bvh, 58,629 B, md5 1837908406574c681e8cc0dea54f8eef.
  - staging/assets/free-pull-1/quaternius/gltf-animations/glTF/AnimationLibrary_Godot_Standard.gltf, 2,459,987 B, md5 4e8929db85366787e049f571ecb3f423.
  - staging-cape-jones/3d-assets/animation/mocap-cmu/15_04.bvh, 17,068,089 B, md5 e93dd8957e288edb156041208f80288e.

## 6. Eye-check — DANCE family, 5 preview files viewed firsthand

The manifest registers 3 DANCE-family clips with 5 preview files (quat-dance carries 3 frames per its manifest note). All 5 previews viewed firsthand in this session, all PASS.

1. previews/b2-dance-lambada-36.png — md5 8605a798974b15b0f1d8233aeb517660, 337,824 B — PASS. Grey FK stick figure, one arm raised high, other arm out to the side, legs in a stepping split — reads as a dance step (frame 36 of the 72-frame lambada loop).
2. previews/b3-quat-Dance_Loop.png — md5 f1500b40824357b35d2ae56fbfc26bb8, 382,405 B — PASS. Orange mannequin, mid-frame standing step, arms slightly out — per the manifest's own note the mid-frame alone reads as a standing step, which is why the 0.25/0.75 frames below carry the dance read.
3. previews/b3-quat2-Dance_Loop-0_25.png — md5 ea1992b79493d035eb6b57dfaad09aed, 389,154 B — PASS. Orange mannequin, stepping with arms swinging out.
4. previews/b3-quat2-Dance_Loop-0_75.png — md5 1019c8997737a573ecf24fa0a8632601, 389,479 B — PASS. Orange mannequin, opposite step, arms out — the 0.25/0.75 pair shows the alternating dance steps.
5. previews/b1073-dance-1504-12800.png — md5 07a02d3dcc2744c334f1f20431e937db, 58,265 B — PASS. FK stick render (front + side), source frame 12800 of the 15_04 dance window: crouched wide-stance dance dip, hips low (~12.3), one hand above head (~22.3), feet near ground — matches the batch-1073 record exactly.
- Eye-check: 5/5 viewed firsthand, all PASS. All 5 md5s/sizes match the 2630 cross-check exactly (0 changes).
- Contrast check (firsthand, via the loader spot-checks in §4): every dance frame shows a raised arm / stepping split / crouched dip, clearly distinct from idle (standing upright, feet planted), walk (upright mid-stride), run (forward-leaning sprint stride, legs split wide), sit (hips low, knees bent ~90°), guard (both fists raised, staggered stance, no extension), attack-punch (one arm extended forward horizontally), and attack-kick (unwired). Contrast confirmed.

## 7. Sprite-run record + live Pages (firsthand)

- Sprite-run record: grep -c "2634" in ~/workspace/mochiichao-work/sprite-art-lane-log.md returns 1 (grep exit 0) — but the single match is the string "1028x2634", an image dimension in a 2026-10-26 direction-audit line, NOT a batch-2634 sprite-run record. No batch-2634 sprite-run record exists; absence inspected explicitly, not assumed.
- Live Pages: curl https://mhvnsnt.github.io/Mochiichao-Diamond-Version-2d-fresh-start/ firsthand — HTTP 404, 9,115 B ("Site not found", GitHub Pages), 0.47s. Expected standing blocker; no republish attempted — not this run's job. Record: /tmp/2634-pages-animw-0600.html (this run's own curl output).

## 8. Counts (firsthand, lane-home maxdepth-1 find, end of run)

- BATCH-*-SUMMARY.md total: 2,498 (was 2,497 before this land).
- LAND-only (BATCH-*-LAND-SUMMARY.md): 87 (was 86 before this land).
- Note on the count frame: the total counts every BATCH-*-SUMMARY.md in the lane home (land summaries plus check-only / other summary types); LAND-only counts only *-LAND-SUMMARY.md files. Both counts were taken firsthand at the end of this run.

## 9. Verification

- Gate probes: FULL-OK both paths (hidden_files + /tmp) + 5,500 B bulk md5 23350b3ee6f02028c2d68babc7aa78b9, verified on disk. Boot unchanged during this run (1795434231 — same boot as the 2632/2633 runs; no reboot between runs or during this run). No new collapse during this run.
- Upstream: ALL 6 candidate dirs IDENTICAL vs 2633 baseline (byte-identical, md5-confirmed 624099ff); western-heart head 72fead43 unchanged; fresh-start head 9d97e909 unchanged.
- Loader: bun exit 0; dance => cmu-dance-lambada | cmu_55_02_lambada_loop | frames 1-72 (preview 36) | verified-direct-preview | previews/b2-dance-lambada-36.png CONFIRMED; pendingReason null; log identical to 2633.
- Manifest: md5 a0ae2efdfd3e18ffa7ce28066f7a1baf unchanged; staging sources match 2630 sizes/md5s.
- Eye-check: 5/5 viewed firsthand, all PASS, md5s/sizes match the 2630 cross-check exactly.
- Live Pages: HTTP 404 (standing blocker, expected).
- Count-frame note (firsthand, this run): lane-home BATCH-*-SUMMARY.md count was 2,497 before this land — matching the 2633 summary's "2,497 after" — and is 2,498 after this land. The count frame is consistent in the lane home.

## 10. End probes + boot check + size/md5

- End probe appends (worker series animw-2634dance-land-0600, ~11:59 UTC): hidden_files and /tmp appends rc=0, tails verified (post-append md5s: hidden_files 2ab09875352b7f12b2557ce1808945a6, /tmp c4fa025f6fbe7213eb63a2eb03073c00; both files 134 B after append).
- Boot btime at end: 1795434231 — unchanged. Disk at end: 76% used / 37G free (/home/hatch), /tmp 512M, 1% used.
- This land file: BATCH-2634-DANCE-LAND-SUMMARY.md in the lane home only (size/md5 verified externally in the run report; the file does not self-record its own hash, per the 2630/2633 precedent).

## 11. Next batch

- Next: 2635 GUARD (rotation 2632 WALK -> 2633 RUN -> 2634 DANCE -> 2635 GUARD).
- Standing items carried forward, unchanged: live Pages HTTP 404 (no republish in this lane); intro unwired (no segment exists, none invented); attack-kick unwired; no new upstream files in the 6 candidate dirs; western-heart head unchanged at PR #1849 with no candidate-dir change.
