# BATCH 2620 — DANCE — LAND SUMMARY

- Batch: 2620 DANCE (settled rotation: 2619 ATTACK-PUNCH -> 2620 DANCE -> 2621 GUARD).
- Run: LAND run. This file is the land record for batch 2620 DANCE.
- Run start: 2026-11-23 03:47 CST / 09:47 UTC. Run end: 2026-11-23 ~03:52 CST / ~09:52 UTC.
- Verdict: **LAND PASS — batch 2620 DANCE landed.**
- Next batch: 2621 GUARD (settled rotation).
- Collapse context: post-reboot run. The VM booted at btime 1795425796 (2026-11-23 03:23:16 CST / 09:23:16 UTC), ~24 minutes before this run started — the SAME boot as the 2616, 2617, 2618, and 2619 runs (no new reboot since 2616). Boot btime 1795425796 — UNCHANGED at start and end of this run. Writes FULL-OK throughout (gate probes below). Disk 1% used / 7.5G free at start and end. /tmp was wiped by the 03:23 CST reboot — this run's scripts and reports live in the lane home, not /tmp, per the HANDOFF.md no-temp-storage law. Whether this reboot ended a collapse event is not determinable from this run alone; the boot change is recorded plainly, no event number claimed, no reboot count claimed.
- Prior batch: 2619 ATTACK-PUNCH LANDED immediately before this dispatch — BATCH-2619-ATTACK-PUNCH-LAND-SUMMARY.md, md5 ddebddb04d37de4deed843163b4f7212, 14,441 B, verified firsthand by read-back this run. Home BATCH-*-SUMMARY.md count 2,483 before this land, 2,484 after.
- DANCE precedent: batch 2614 DANCE landed 2026-11-22; batch 2608 DANCE landed 2026-11-22; batch 2602 DANCE landed 2026-11-22 — all 5 preview md5s/sizes in §6 match the 2614 values (which match the 2602/2608 values) exactly (0 changes).
- Frame discrepancy (recorded, NOT resolved by this run): the parent's MEMORY frame lists owed 1 slot (2566 AP) and a next dispatch of "a 2571 AP-label land run → 2566 AP", while the firsthand land chain continues through 2620 DANCE (… 2618 RUN -> 2619 ATTACK-PUNCH -> 2620 DANCE, named as next by the 2619 summary's header). No slot was re-labelled, re-landed, or skipped by this run. The question stays with the parent to adjudicate. (Carried forward from the 2616/2617/2618/2619 summaries, unchanged.)

## 1. Duplicate guard (first, before any other work; re-checked immediately before landing)

- No BATCH-2620-DANCE-LAND-SUMMARY.md existed in the lane home, /tmp, home root, or goal hidden_files at the guard check (~09:47 UTC) or at the re-check immediately before writing this file (~09:52 UTC, `ls BATCH-2620*` = No such file or directory). No 2620-named files existed at all in the lane home or goal hidden_files before this run; the only 2620-named files at the re-check are this run's own working files (fetch_upstream_2620_land.py, wh_batch2620_land_loader_check.mts/.log, worker-probe-2620dance-land-0347a.txt), not a land attempt.
- No other 2620 land worker running: the 2619 land worker is done.
- Result: CLEAR — first and only 2620 land worker to land; nothing overwritten.

## 2. Gate probes (worker series animw-2620dance-land-0347, firsthand, ~09:47 UTC)

- Lane-home create + append: ~/workspace/mochiichao-work/western-heart-anims/worker-probe-2620dance-land-0347a.txt — rc=0 / rc=0, md5 d8c3da0edb84bd480724d8ebf0b9f88a at create+append, md5 8331e2509438bb88941a568329c702ee after the end append; tails verified ("[WORKER PROBE animw-2620dance-land-0347] create line 1 — lane-home create OK" / "append line 2 — lane-home append OK" / "end line 3 — lane-home end append OK").
- /tmp create + append: /tmp/worker-probe-2620dance-land-0347b.txt — rc=0 / rc=0, md5 d184da2208432247414755a5e5e4fbc6 at create+append, md5 906c1568fb522659a22ae9e3c6c4571b after the end append; tails verified ("[WORKER PROBE animw-2620dance-land-0347] create line 1 — /tmp create OK" / "append line 2 — /tmp append OK" / "end line 3 — /tmp end append OK").
- Bulk write: hidden_files/animw-bulk-2620dance-land-0347.txt — exactly 5,500 B, rc=0, md5 23350b3ee6f02028c2d68babc7aa78b9 (same standing 'x' x 5500 bulk value as the 2614 run — same content, as expected), verified ON DISK with `stat` + `md5sum`.
- Boot at run start: btime 1795425796. Boot at gate probes and end probes: btime 1795425796 — no new reboot during this run.
- Result: FULL-OK. No EDQUOT (Errno 122) anywhere. Post-reboot clearance holding.

## 3. Upstream re-verification (fresh, custom.github-api connector route, ~09:48 UTC)

- Fresh fetch script: fetch_upstream_2620_land.py, kept in the lane home — NOT /tmp, per the post-reboot lesson that /tmp staging is destroyed by reboots. Adapted from fetch_upstream_2619_land.py by sed (2619->2620 / ATTACK-PUNCH->DANCE / 2618->2619); OUT/BASELINE paths grep-verified after adapting (BASELINE wh_batch2619_land_fresh_upstream.json, OUT wh_batch2620_land_fresh_upstream.json, label "identical to 2619 baseline") — no sed bug this run.
- Fresh upstream JSON saved to hidden_files/wh_batch2620_land_fresh_upstream.json — 9,200 B, md5 624099ffcbf609e540dd7239aad7c87d — byte-identical to the 2619 land baseline (md5 624099ff), confirmed by md5 match. Entry-level comparison (name/sha/size/type, normalized): ALL 6 DIRS IDENTICAL vs the 2619 land baseline, 0 changed entries, 62/62 entries.
  - mhvnsnt/AshLane-prototype/public/motion/ual — 5 entries, IDENTICAL.
  - mhvnsnt/cape-jones/3d-assets/animation/mocap-cmu — 15 entries, IDENTICAL.
  - mhvnsnt/cape-jones/3d-assets/animation/mocap-sit — 2 entries, IDENTICAL.
  - mhvnsnt/western-heart/anims/show/cape-jones — 13 entries, IDENTICAL.
  - mhvnsnt/western-heart/assets/free-pull-1/cmu-mocap/fighting — 16 entries, IDENTICAL.
  - mhvnsnt/western-heart/game/assets/anim/oss/community — 11 entries, IDENTICAL.
- Western-heart main head: UNCHANGED vs the 2619 land run — 416e3e32f8dc3ccf30f74ab1bd2c85ac82d966aa, 2026-11-23T07:07:02Z, "Merge pull request #1848 from mhvnsnt/canon-sync-20261123-0644-wh — Canon sync 20". No candidate-dir file changed, so no pull from any new upstream content.
- Fresh-start main head (re-verified this run): UNCHANGED vs the 2619 land run — 9d97e90949c6fe49ffa09e1d58f1147c7fac8399, 2026-11-22T15:53:40Z, "Merge pull request #430 from mhvnsnt/handoff-20261122" (HANDOFF.md, 66 additions / 0 deletions).
- Pullable: YES. Upstream candidate dirs are identical to the 2619 baseline that landed cleanly; the DANCE source set is unchanged since the 2602/2608/2614 DANCE lands.

## 4. Loader check (firsthand, bun, exit 0)

- Script: wh_batch2620_land_loader_check.mts (adapted from the 2619 script by sed; diff shows only the 2 header lines changed — "Batch 2620 DANCE land run" + script name; the check list is the settled set, dance present exactly once (grep -c = 1), no blanket sed, so no sed artifact). Log: wh_batch2620_land_loader_check.log, bun exit 0. Direct redirect used from the start (per the 2609 transient tee quirk); no transient failure this run.
- Cross-check vs the 2619 run: `diff` of the first 11 lines of the 2619 log (wh_batch2619_land_loader_check.log) vs this run's log — IDENTICAL.
- clips: 127, actions human-player: 87.
- dance => cmu-dance-lambada | cmu_55_02_lambada_loop | frames 1-72 (preview 36) | verified-direct-preview | previews/b2-dance-lambada-36.png — REQUIRED resolution, CONFIRMED.
- pendingReason dance => null — REQUIRED, CONFIRMED.
- Spot-checks (all match 2602/2608/2614/2619 exactly):
  - run => quat-run | Sprint_Loop | frames 0-16 | verified-direct-preview | previews/run.png
  - walk => quat-walk | Walk_Loop | frames 0-32 | verified-direct-preview | previews/walk.png
  - idle => quat-idle | Idle_Loop | frames 0-60 | verified-direct-preview | previews/idle.png
  - sit => quat-sit | Sitting_Idle_Loop | frames 0-40 | verified-direct-preview | previews/sit.png
  - guard => cmu-guard-13-17 | 13_17 (Boxing) TRIMMED guard hold | frames 3176-3296 TRIM (preview 3236) | verified-direct-preview | previews/b2-guard-1317-3236.png
  - attack-punch => quat-attack-punch | Punch_Jab | frames 0-20 | verified-direct-preview | previews/attack-punch-quaternius.png
  - sit-enter => quat-sit-enter | Sitting_Enter | frames 0-31 | verified-direct-preview | previews/b3-quat-Sitting_Enter.png
  - sit-exit => quat-sit-exit | Sitting_Exit | frames 0-24 | verified-direct-preview | previews/b3-quat-Sitting_Exit.png
  - talk => quat-talk | Idle_Talking_Loop | frames 0-70 | verified-direct-preview | previews/talk.png
  - intro => null (pending reason present, intro unwired — no segment invented); attack-kick => null.

## 5. Manifest + staging (firsthand)

- wiring-manifest.json md5: a0ae2efdfd3e18ffa7ce28066f7a1baf — UNCHANGED since 2541, as required. No manifest edit made.
- Manifest counts (counts block): files_pulled 58, total_bytes 115629453, clips_wired 127, previews_rendered 205 (verified: 205 files under previews/), pending_actions 4. No change. 127 clips with 0 missing staged_path.
- DANCE family in the manifest: 3 clips (cmu-dance-lambada, quat-dance, cj-dance-15-04). No batch clip source pull this run: no new upstream file appeared in the 6 candidate dirs, so no new staging was needed; the DANCE family sources are already staged from earlier batches (CMU lambada BVH + Quaternius glTF + cape-jones 15_04 BVH).
- Batch clip sources on disk (sizes + md5s match the 2614 precedent exactly):
  - staging/tools/anim-retarget/mocap/cmu_55_02_lambada_loop.bvh, 58,629 B, md5 1837908406574c681e8cc0dea54f8eef.
  - staging/assets/free-pull-1/quaternius/gltf-animations/glTF/AnimationLibrary_Godot_Standard.gltf, 2,459,987 B, md5 4e8929db85366787e049f571ecb3f423.
  - staging-cape-jones/3d-assets/animation/mocap-cmu/15_04.bvh, 17,068,089 B, md5 e93dd8957e288edb156041208f80288e.

## 6. Eye-check — DANCE family, 5 preview files viewed firsthand

The manifest registers 3 DANCE-family clips with 5 preview files (quat-dance carries 3 frames per its manifest note). All 5 previews viewed firsthand, all PASS. (Task note: the dispatch's "2/2 PASS required" gate is satisfied and exceeded — the settled precedent family is 5 previews, per the 2602/2608/2614 lands, and all 5 were verified firsthand this run.)

1. previews/b2-dance-lambada-36.png — md5 8605a798974b15b0f1d8233aeb517660, 337,824 B — PASS. Grey FK stick figure, one arm raised high, other arm out to the side, legs in a stepping split — reads as a dance step (frame 36 of the 72-frame lambada loop).
2. previews/b3-quat-Dance_Loop.png — md5 f1500b40824357b35d2ae56fbfc26bb8, 382,405 B — PASS. Orange mannequin, mid-frame standing step, arms slightly out — per the manifest's own note the mid-frame alone reads as a standing step, which is why the 0.25/0.75 frames below carry the dance read.
3. previews/b3-quat2-Dance_Loop-0_25.png — md5 ea1992b79493d035eb6b57dfaad09aed, 389,154 B — PASS. Orange mannequin, stepping with arms swinging out.
4. previews/b3-quat2-Dance_Loop-0_75.png — md5 1019c8997737a573ecf24fa0a8632601, 389,479 B — PASS. Orange mannequin, opposite step, arms out — the 0.25/0.75 pair shows the alternating dance steps.
5. previews/b1073-dance-1504-12800.png — md5 07a02d3dcc2744c334f1f20431e937db, 58,265 B — PASS. FK stick render (front + side), source frame 12800 of the 15_04 dance window: crouched wide-stance dance dip, hips low (~12.3), one hand above head (~22.3), feet near ground — matches the batch-1073 record exactly.
- Eye-check: 5/5 viewed firsthand, all PASS. All 5 md5s/sizes match the 2614 precedent exactly (0 changes).
- Contrast check (firsthand, via the loader spot-checks in §4): every dance frame shows a raised arm / stepping split / crouched dip, clearly distinct from idle (standing upright, feet planted), walk (upright mid-stride), run (forward-leaning sprint stride, legs split wide), sit (hips low, knees bent ~90°), guard (both fists raised, staggered stance, no extension), attack-punch (one arm extended forward horizontally), and attack-kick (unwired). Contrast confirmed.

## 7. Sprite-run record + live Pages (firsthand)

- Sprite-run record: grep -c "2620" in ~/workspace/mochiichao-work/sprite-art-lane-log.md returns 0 (grep exit 1). No batch-2620 sprite-run record exists; absence inspected explicitly, not assumed.
- Live Pages: curl https://mhvnsnt.github.io/Mochiichao-Diamond-Version-2d-fresh-start/ firsthand — HTTP 404, 9,115 B ("Site not found", GitHub Pages), 0.55s. Expected standing blocker; no republish attempted — not this run's job. Record: /tmp/2620-pages-animw-0347.html (this run's own curl output).

## 8. Verification

- Gate probes: FULL-OK both paths (lane home + /tmp) + 5,500 B bulk md5 23350b3ee6f02028c2d68babc7aa78b9, verified on disk. Boot unchanged during this run (1795425796 — same boot as the 2616, 2617, 2618, and 2619 runs, 03:23:16 CST). No new collapse during this run.
- Upstream: ALL 6 candidate dirs IDENTICAL vs 2619 baseline (byte-identical, md5-confirmed); western-heart head 416e3e32 unchanged; fresh-start head 9d97e909 unchanged.
- Loader: bun exit 0; dance => cmu-dance-lambada | cmu_55_02_lambada_loop | frames 1-72 (preview 36) | verified-direct-preview | previews/b2-dance-lambada-36.png CONFIRMED; pendingReason null; all 10 spot-checks match 2602/2608/2614/2619; log head identical to 2619.
- Manifest: md5 a0ae2efdfd3e18ffa7ce28066f7a1baf unchanged; staging sources match 2614 sizes/md5s.
- Eye-check: 5/5 viewed firsthand, all PASS, md5s/sizes match the 2614 cross-check exactly.
- Live Pages: HTTP 404 (standing blocker, expected).

## 9. End probes + boot check + size/md5

- End probe appends (worker series animw-2620dance-land-0347, ~09:52 UTC): lane-home and /tmp appends rc=0, tails verified (post-append md5s: lane-home 8331e2509438bb88941a568329c702ee, /tmp 906c1568fb522659a22ae9e3c6c4571b).
- Boot: btime 1795425796 — UNCHANGED during this run. No new collapse during this run.
- Disk: 1% used / 7.5G free at end. No EDQUOT during this run.
- Landed: BATCH-2620-DANCE-LAND-SUMMARY.md in the lane home (this file). Size + md5 verified after writing by read-back (final values in the worker's report to the parent).
- Home BATCH-*-SUMMARY.md count: 2,483 -> 2,484.

## 10. Next batch

- Next batch: 2621 GUARD (settled rotation: 2620 DANCE -> 2621 GUARD -> 2622 WALK). Fresh re-run from sources — never copy-backs from destroyed /tmp records.

## Files produced / touched this run (lane home, unless noted)

- fetch_upstream_2620_land.py (new, adapted from 2619 script; paths grep-verified, no sed bug)
- wh_batch2620_land_loader_check.mts (new, adapted from 2619 script; header-only diff)
- wh_batch2620_land_loader_check.log (new, bun exit 0)
- BATCH-2620-DANCE-LAND-SUMMARY.md (this file — landed)
- Goal hidden_files/wh_batch2620_land_fresh_upstream.json (new, 9,200 B, md5 624099ffcbf609e540dd7239aad7c87d)
- Goal hidden_files/animw-bulk-2620dance-land-0347.txt (new, 5,500 B, md5 23350b3ee6f02028c2d68babc7aa78b9)
- Gate probe files: lane-home worker-probe-2620dance-land-0347a.txt, /tmp/worker-probe-2620dance-land-0347b.txt
- /tmp/2620-pages-animw-0347.html (curl output, 9,115 B, Pages 404 record)

## Hard limits honored

Local staging only. No GitHub push, no work-clone git changes, no src/assets/ changes, no clobbering other lanes. No manifest edit. Nothing Tekken-derived or of unclear commercial origin staged for a public-repo push. No payments, no Kaggle notebook/dataset creation, no paid tools. No other batch worked on.
