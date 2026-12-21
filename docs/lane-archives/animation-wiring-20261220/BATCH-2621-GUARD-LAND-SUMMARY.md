# BATCH 2621 — GUARD — LAND SUMMARY

- Batch: 2621 GUARD (settled rotation: 2620 DANCE -> 2621 GUARD -> 2622 WALK).
- Run: LAND run. This file is the land record for batch 2621 GUARD.
- Run start: 2026-11-23 03:53 CST / 09:53 UTC. Run end: 2026-11-23 ~03:55 CST / ~09:55 UTC.
- Verdict: **LAND PASS — batch 2621 GUARD landed.**
- Next batch: 2622 WALK (settled rotation).
- Collapse context: post-reboot run. The VM booted at btime 1795425796 (2026-11-23 03:23:16 CST / 09:23:16 UTC), ~30 minutes before this run started — the SAME boot as the 2616, 2617, 2618, 2619, and 2620 runs (no new reboot since 2616). Boot btime 1795425796 — UNCHANGED at start and end of this run. Writes FULL-OK throughout (gate probes below). Disk 76% used / 37G free at start and end. /tmp was wiped by the 03:23 CST reboot — this run's scripts and reports live in the lane home, not /tmp, per the HANDOFF.md no-temp-storage law. Whether this reboot ended a collapse event is not determinable from this run alone; the boot change is recorded plainly, no event number claimed, no reboot count claimed.
- Prior batch: 2620 DANCE LANDED immediately before this dispatch — BATCH-2620-DANCE-LAND-SUMMARY.md, md5 663450b8504c14baad4fea53765a5ed4, 15,288 B, verified firsthand by read-back this run. Home BATCH-*-SUMMARY.md count 2,484 before this land, 2,485 after (lane-home maxdepth-1 find; see §8 note on the count frame).
- GUARD precedent: batch 2616 GUARD landed 2026-11-23 03:27 CST; batch 2609 GUARD landed 2026-11-22; batch 2603 GUARD landed 2026-11-22 — all 5 eye-check md5s/sizes in §6 match the 2616 values (which match the 2603/2609 values) exactly (0 changes).
- Frame discrepancy (recorded, NOT resolved by this run): the parent's MEMORY frame lists owed 1 slot (2566 AP) and a next dispatch of "a 2571 AP-label land run → 2566 AP", while the firsthand land chain continues through 2621 GUARD (… 2619 ATTACK-PUNCH -> 2620 DANCE -> 2621 GUARD, named as next by the 2620 summary's header). No slot was re-labelled, re-landed, or skipped by this run. The question stays with the parent to adjudicate. (Carried forward from the 2616/2617/2618/2619/2620 summaries, unchanged.)

## 1. Duplicate guard (first, before any other work; re-checked immediately before landing)

- No BATCH-2621-GUARD-LAND-SUMMARY.md existed in the lane home, /tmp, home root, or goal hidden_files at the guard check (~09:53 UTC) or at the re-check immediately before writing this file (~09:54 UTC, `ls BATCH-2621*` = No such file or directory). The only 2621-named files at the re-check are this run's own working files (fetch_upstream_2621_land.py, wh_batch2621_land_loader_check.mts/.log, worker-probe-2621guard-land-0353a.txt, /tmp/worker-probe-2621guard-land-0353b.txt, /tmp/2621-pages-animw-0353.html, goal hidden_files wh_batch2621_land_fresh_upstream.json + animw-bulk-2621guard-land-0353.txt), not a land attempt.
- No other 2621 land worker running: the 2620 land worker is done.
- Result: CLEAR — first and only 2621 land worker to land; nothing overwritten.

## 2. Gate probes (worker series animw-2621guard-land-0353, firsthand, ~09:53 UTC)

- Lane-home create + append: ~/workspace/mochiichao-work/western-heart-anims/worker-probe-2621guard-land-0353a.txt — rc=0 / rc=0, md5 3d2fd87c8480e227a5f7126e4eef1baa at create+append, md5 befc4182e0234cf41fc51fce4760f0b2 after the end append; tails verified ("[WORKER PROBE animw-2621guard-land-0353] create line 1 — lane-home create OK" / "append line 2 — lane-home append OK" / "end line 3 — lane-home end append OK").
- /tmp create + append: /tmp/worker-probe-2621guard-land-0353b.txt — rc=0 / rc=0, md5 0535de8a63a49c1cb88ac7f12ccfa0c9 at create+append, md5 373767712f7401ffb2a80bea8eddfa59 after the end append; tails verified ("[WORKER PROBE animw-2621guard-land-0353] create line 1 — /tmp create OK" / "append line 2 — /tmp append OK" / "end line 3 — /tmp end append OK").
- Bulk write: hidden_files/animw-bulk-2621guard-land-0353.txt — exactly 5,500 B, rc=0, md5 23350b3ee6f02028c2d68babc7aa78b9 (same standing 'x' x 5500 bulk value as the 2616/2620 runs — same content, as expected), verified ON DISK with `stat` + `md5sum`.
- Boot at run start: btime 1795425796. Boot at gate probes and end probes: btime 1795425796 — no new reboot during this run.
- Result: FULL-OK. No EDQUOT (Errno 122) anywhere. Post-reboot clearance holding.

## 3. Upstream re-verification (fresh, custom.github-api connector route, ~09:53 UTC)

- Fresh fetch script: fetch_upstream_2621_land.py, kept in the lane home — NOT /tmp, per the post-reboot lesson that /tmp staging is destroyed by reboots. Adapted from fetch_upstream_2620_land.py by sed (2620->2621 / DANCE->GUARD / 2619->2620); OUT/BASELINE paths grep-verified after adapting (BASELINE wh_batch2620_land_fresh_upstream.json, OUT wh_batch2621_land_fresh_upstream.json, label "identical to 2620 baseline") — no sed bug this run, no stale 2619/DANCE refs.
- Fresh upstream JSON saved to hidden_files/wh_batch2621_land_fresh_upstream.json — 9,200 B, md5 624099ffcbf609e540dd7239aad7c87d — byte-identical to the 2620 land baseline (md5 624099ff), confirmed by md5 match. Entry-level comparison (name/sha/size/type, normalized): ALL 6 DIRS IDENTICAL vs the 2620 land baseline, 0 changed entries, 62/62 entries.
  - mhvnsnt/AshLane-prototype/public/motion/ual — 5 entries, IDENTICAL.
  - mhvnsnt/cape-jones/3d-assets/animation/mocap-cmu — 15 entries, IDENTICAL.
  - mhvnsnt/cape-jones/3d-assets/animation/mocap-sit — 2 entries, IDENTICAL.
  - mhvnsnt/western-heart/anims/show/cape-jones — 13 entries, IDENTICAL.
  - mhvnsnt/western-heart/assets/free-pull-1/cmu-mocap/fighting — 16 entries, IDENTICAL.
  - mhvnsnt/western-heart/game/assets/anim/oss/community — 11 entries, IDENTICAL.
- Western-heart main head: UNCHANGED vs the 2620 land run — 416e3e32f8dc3ccf30f74ab1bd2c85ac82d966aa, 2026-11-23T07:07:02Z, "Merge pull request #1848 from mhvnsnt/canon-sync-20261123-0644-wh — Canon sync 20". No candidate-dir file changed, so no pull from any new upstream content.
- Fresh-start main head (re-verified this run): UNCHANGED vs the 2620 land run — 9d97e90949c6fe49ffa09e1d58f1147c7fac8399, 2026-11-22T15:53:40Z, "Merge pull request #430 from mhvnsnt/handoff-20261122" (HANDOFF.md, 66 additions / 0 deletions).
- Pullable: YES. Upstream candidate dirs are identical to the 2620 baseline that landed cleanly; the GUARD source set is unchanged since the 2603/2609/2616 GUARD lands.

## 4. Loader check (firsthand, bun, exit 0)

- Script: wh_batch2621_land_loader_check.mts (adapted from the 2620 script by sed; diff shows only the 2 header lines changed — "Batch 2621 GUARD land run" + script name; the check list is the settled set, guard present exactly once (grep -c = 1), no blanket sed, so no sed artifact). Log: wh_batch2621_land_loader_check.log, bun exit 0. Direct redirect used from the start (per the 2609 transient tee quirk); no transient failure this run.
- Cross-check vs the 2620 run: `diff` of the first 11 lines of the 2620 log (wh_batch2620_land_loader_check.log) vs this run's log — IDENTICAL.
- clips: 127, actions human-player: 87.
- guard => cmu-guard-13-17 | 13_17 (Boxing) TRIMMED guard hold | frames 3176-3296 TRIM (preview 3236) | verified-direct-preview | previews/b2-guard-1317-3236.png — REQUIRED resolution, CONFIRMED.
- pendingReason guard => null — REQUIRED, CONFIRMED.
- Spot-checks (all match 2609/2616/2620 exactly):
  - run => quat-run | Sprint_Loop | frames 0-16 | verified-direct-preview | previews/run.png
  - walk => quat-walk | Walk_Loop | frames 0-32 | verified-direct-preview | previews/walk.png
  - idle => quat-idle | Idle_Loop | frames 0-60 | verified-direct-preview | previews/idle.png
  - sit => quat-sit | Sitting_Idle_Loop | frames 0-40 | verified-direct-preview | previews/sit.png
  - dance => cmu-dance-lambada | cmu_55_02_lambada_loop | frames 1-72 (preview 36) | verified-direct-preview | previews/b2-dance-lambada-36.png
  - attack-punch => quat-attack-punch | Punch_Jab | frames 0-20 | verified-direct-preview | previews/attack-punch-quaternius.png
  - sit-enter => quat-sit-enter | Sitting_Enter | frames 0-31 | verified-direct-preview | previews/b3-quat-Sitting_Enter.png
  - sit-exit => quat-sit-exit | Sitting_Exit | frames 0-24 | verified-direct-preview | previews/b3-quat-Sitting_Exit.png
  - talk => quat-talk | Idle_Talking_Loop | frames 0-70 | verified-direct-preview | previews/talk.png
  - intro => null (pending reason present, intro unwired — no segment invented); attack-kick => null.

## 5. Manifest + staging (firsthand)

- wiring-manifest.json md5: a0ae2efdfd3e18ffa7ce28066f7a1baf — UNCHANGED since 2541, as required. No manifest edit made.
- Manifest counts (counts block): files_pulled 58, total_bytes 115629453, clips_wired 127, previews_rendered 205 (verified: 205 files under previews/), pending_actions 4. No change. 127 clips with 0 missing staged_path.
- GUARD family in the manifest: 3 clips, all staged, all with previews on disk:
  - cmu-guard-13-17 — CMU 13_17 boxing BVH TRIMMED guard hold, staged at staging/assets/free-pull-1/cmu-mocap/fighting/13_17.bvh (3,675,245 B on disk), frames 3176-3296 TRIM (preview 3236), verified-direct-preview.
  - quat-guard-enter — Quaternius Punch_Enter (glTF), staged in AnimationLibrary_Godot_Standard.gltf (2,459,987 B on disk), frames 0-20, verified-direct-preview.
  - ual2-guard-sword — UAL2 Sword_Block, staged at staging-ual2/public/motion/ual/UAL2_Standard.glb (7,914,300 B on disk), frames 0-29, verified-direct-preview.
- GUARD family source sizes match the 2616 precedent exactly (3,675,245 / 2,459,987 / 7,914,300 B); glTF md5 4e8929db85366787e049f571ecb3f423 matches the 2616 record. On-disk md5s this run: 13_17.bvh 808fb346d6bdf8bc2f29394283519d45, UAL2_Standard.glb f45bace11b1268608fcaea194a17c1ba.
- No batch clip source pull this run: no new upstream file appeared in the 6 candidate dirs, so no new staging was needed; the GUARD family sources are already staged from earlier batches.

## 6. Eye-check — GUARD family, 3 clips / 5 verification previews viewed firsthand

Each image looked at firsthand this run (no PASS from md5 alone). All 5 md5s/sizes match the 2603/2609/2616 cross-check values exactly (0 changes):
1. previews/b2-guard-1317-3236.png — md5 572dbcce1e9e95ced921fd38a9800822, 343,278 B — PASS. Grey FK stick figure in a boxing guard: both forearms raised and crossed/held up in front of the face and chest, legs in a staggered stance, one foot forward. Unmistakably a guard hold, not a punch (no fist extended), not idle (arms raised, staggered stance).
2. previews/b3-quat-Punch_Enter.png — md5 6300c69db666290eca34df1d2aceaf60, 380,967 B — PASS. Orange mannequin, both fists raised tight to the face/chin in a guard, elbows in, head slightly bowed, one foot stepping forward — a guard entry. A thin grey bar near the feet is a rig/render artifact, not part of the pose (same artifact class noted in prior runs).
3. previews/b4-ual2-Sword_Block.png — md5 808c2ceb8b5c385dcfcf5b7d5c44119b, 390,012 B — PASS. Orange mannequin in a wide defensive crouch, both arms extended out to the sides and slightly forward, knees bent, weight low — a block-ready stance matching the Sword_Block clip name. Honest note: the arms are extended outward rather than crossed in front, so it reads as a block-ready stance rather than a classic fists-up guard — but it is a defensive pose, distinct from attack (no strike extension), idle (crouched, arms out), walk/run (no stride).
4. previews/guard.png — md5 ab7673031fbbbc7f8fc3bc7414975662, 352,000 B — PASS. Grey FK stick figure, same render style as frame 3236: arms raised and held up in front of the torso in a guard frame, legs in a staggered stance, torso leaning forward. A guard read from the same 13_17 source take, a different frame from the 3236 hold (arms more extended forward/down).
5. previews/b2-intro-1317-100.png — md5 40452b43d7d3985524993c4eed2802da, 345,674 B — PASS. Grey FK stick figure, frame 100 of the same 13_17 take: both arms raised up in front of the face, legs in a narrow staggered stance — an early-take guard/stance frame. Honest note: the arms sit higher and straighter than in the 3236 hold, so it reads as an opening stance rather than the settled hold — the 3236 trim remains the held guard.
- Eye-check: 5/5 PASS. No new render was needed: all verification frames are the staged previews, re-read firsthand this run.
- Contrast check (firsthand, via the loader spot-checks in §4): the guard frames show fists raised / arms held up in a staggered stance, clearly distinct from idle (standing upright, feet planted, arms down), walk (upright mid-stride, no forward pitch), run (forward-leaning sprint stride), sit (hips low, knees bent ~90°, seated), dance (raised arm / stepping split), and attack-punch (arm extended forward horizontally). Contrast confirmed.

## 7. Sprite-run record + live Pages (firsthand)

- Sprite-run record: grep -c "2621" in ~/workspace/mochiichao-work/sprite-art-lane-log.md returns 0 (grep exit 1) — no batch-2621 sprite-run record exists; absence inspected explicitly, not assumed.
- Live Pages: curl https://mhvnsnt.github.io/Mochiichao-Diamond-Version-2d-fresh-start/ firsthand — HTTP 404, 9,115 B ("Site not found", GitHub Pages), 0.63s. Expected standing blocker; no republish attempted — not this run's job. Record: /tmp/2621-pages-animw-0353.html (this run's own curl output).

## 8. Verification

- Gate probes: FULL-OK both paths (lane home + /tmp) + 5,500 B bulk md5 23350b3ee6f02028c2d68babc7aa78b9, verified on disk. Boot unchanged during this run (1795425796 — same boot as the 2616, 2617, 2618, 2619, and 2620 runs, 03:23:16 CST). No new collapse during this run.
- Upstream: ALL 6 candidate dirs IDENTICAL vs 2620 baseline (byte-identical, md5-confirmed); western-heart head 416e3e32 unchanged; fresh-start head 9d97e909 unchanged.
- Loader: bun exit 0; guard => cmu-guard-13-17 | 13_17 (Boxing) TRIMMED guard hold | frames 3176-3296 TRIM (preview 3236) | verified-direct-preview | previews/b2-guard-1317-3236.png CONFIRMED; pendingReason null; all 10 spot-checks match 2609/2616/2620; log head identical to 2620.
- Manifest: md5 a0ae2efdfd3e18ffa7ce28066f7a1baf unchanged; staging sources match 2616 sizes.
- Eye-check: 5/5 viewed firsthand, all PASS, md5s/sizes match the 2603/2609/2616 cross-check exactly.
- Live Pages: HTTP 404 (standing blocker, expected).
- Count-frame note (firsthand, this run): the dispatch said the parent's "2,483/2,484" count frame "was NOT reproducible by find under ~/workspace/mochiichao-work or ~/workspace — both returned 73". My own finds this run returned DIFFERENT numbers from both: lane home (maxdepth 1) 2,484 before this land; recursive find under ~/workspace/mochiichao-work 2,484; recursive find under ~/workspace 2,541. The 2,484 lane-home figure DOES reproduce the 2620 summary's "2,484 after" count, so the 2,483 -> 2,484 frame is consistent in the lane home. The "73" figure was not reproduced by any of my three finds and is flagged as not adopted. After this land: lane home 2,485.

## 9. End probes + boot check + size/md5

- End probe appends (worker series animw-2621guard-land-0353, ~09:55 UTC): lane-home and /tmp appends rc=0, tails verified (post-append md5s: lane-home befc4182e0234cf41fc51fce4760f0b2, /tmp 373767712f7401ffb2a80bea8eddfa59).
- Boot: btime 1795425796 — UNCHANGED during this run. No new collapse during this run.
- Disk: 76% used / 37G free at end. No EDQUOT during this run.
- Landed: BATCH-2621-GUARD-LAND-SUMMARY.md in the lane home (this file). Size + md5 verified after writing by read-back (final values in the worker's report to the parent).
- Home BATCH-*-SUMMARY.md count: 2,484 -> 2,485 (lane home).

## 10. Next batch

- Next batch: 2622 WALK (settled rotation: 2621 GUARD -> 2622 WALK -> 2623 RUN). Fresh re-run from sources — never copy-backs from destroyed /tmp records.

## Files produced / touched this run (lane home, unless noted)

- BATCH-2621-GUARD-LAND-SUMMARY.md (this file — landed)
- fetch_upstream_2621_land.py (new, adapted from 2620 script; paths grep-verified, no sed bug)
- wh_batch2621_land_loader_check.mts (new, adapted from 2620 script; header-only diff)
- wh_batch2621_land_loader_check.log (new, bun exit 0)
- Goal hidden_files/wh_batch2621_land_fresh_upstream.json (new, 9,200 B, md5 624099ffcbf609e540dd7239aad7c87d)
- Goal hidden_files/animw-bulk-2621guard-land-0353.txt (new, 5,500 B, md5 23350b3ee6f02028c2d68babc7aa78b9)
- Gate probe files: lane-home worker-probe-2621guard-land-0353a.txt, /tmp/worker-probe-2621guard-land-0353b.txt
- /tmp/2621-pages-animw-0353.html (curl output, 9,115 B, Pages 404 record)

## Hard limits honored

Local staging only. No GitHub push, no work-clone git changes, no src/assets/ changes, no clobbering other lanes. No manifest edit. Nothing Tekken-derived or of unclear commercial origin staged for a public-repo push. No payments, no Kaggle notebook/dataset creation, no paid tools. No other batch worked on.
