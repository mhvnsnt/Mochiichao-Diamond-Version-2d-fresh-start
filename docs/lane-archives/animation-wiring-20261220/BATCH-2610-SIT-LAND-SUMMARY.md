# BATCH 2610 — SIT — LAND SUMMARY

- Batch: 2610 SIT (settled rotation: 2609 GUARD -> 2610 SIT -> 2611 WALK).
- Run: LAND run. This file is the land record for batch 2610 SIT.
- Run start: 2026-11-22 19:37 CST / 2026-11-23 01:37 UTC. Run end: 2026-11-22 ~19:41 CST / ~01:41 UTC.
- Verdict: **LAND PASS — batch 2610 SIT landed.**
- Next batch: 2611 WALK (settled rotation).
- Collapse context: post-reboot run. The VM booted at btime 1795395925 (2026-11-22 19:05:25 CST / 2026-11-23 01:05:25 UTC), ~32 minutes before this run started — the SAME boot as the 2607, 2608 and 2609 runs (no new reboot since). Boot btime 1795395925 — UNCHANGED at start and end of this run. Writes FULL-OK throughout (gate probes below). Disk 76% used / 37G free at start and end. /tmp was wiped by the 19:05 CST reboot — this run's scripts and reports live in the lane home, not /tmp, per the HANDOFF.md no-temp-storage law. Whether this reboot ended a collapse event is not determinable from this run alone; the boot change is recorded plainly, no event number claimed.
- Prior batch: 2609 GUARD LANDED immediately before this dispatch — BATCH-2609-GUARD-LAND-SUMMARY.md, md5 5fa5329659f1572aa1f36d09132d3bd1, verified firsthand by read-back this run. Home BATCH-*-SUMMARY.md count 2,473 before this land, 2,474 after.
- SIT precedent: batch 2604 SIT landed 2026-11-22 17:17 CST — BATCH-2604-SIT-LAND-SUMMARY.md; all 8 preview md5s/sizes in §6 match the 2604 values (which match the 2598 values) exactly (0 changes).

## 1. Duplicate guard (first, before any other work; re-checked immediately before landing)

- No BATCH-2610-SIT-LAND-SUMMARY.md existed in the lane home, /tmp, home root, or goal hidden_files at the guard check (~01:37 UTC) or at the re-check immediately before writing this file (~01:41 UTC, 0 matches printed). The grep for '2610' across lane summaries matched only the 2594/2595/2608/2609 files naming "2610 SIT" as next batch — expected, not a 2610 land summary, no conflict.
- No other 2610 land worker running: no 2610 land worker exists for this batch; the 2609 land worker is done.
- Result: CLEAR — first and only 2610 land worker; nothing overwritten.

## 2. Gate probes (worker series animw-2610sit-land-1937, firsthand, ~01:37–01:41 UTC)

- Lane-home create + append: ~/workspace/mochiichao-work/western-heart-anims/worker-probe-2610sit-land-1937a.txt — rc=0 / rc=0, md5 96e789d57e1a58541e25eb146ec65727 at create+append, md5 352590b9cfef170b6a3526ee02ff2ab9 after the end append; tails verified ("[WORKER PROBE animw-2610sit-land-1937] create line 1 — lane-home create OK" / "append line 2 — lane-home append OK" / "end line 3 — lane-home end append OK").
- /tmp create + append: /tmp/worker-probe-2610sit-land-1937b.txt — rc=0 / rc=0, md5 997e4fb47feee6680b8aa1115d4e3525 at create+append, md5 84e35de66baee77a4ffc07ec8c3d3307 after the end append; tails verified ("[WORKER PROBE animw-2610sit-land-1937] create line 1 — /tmp create OK" / "append line 2 — /tmp append OK" / "end line 3 — /tmp end append OK").
- Bulk write: hidden_files/animw-bulk-2610sit-land-1937.txt — exactly 5,500 B, rc=0, md5 23350b3ee6f02028c2d68babc7aa78b9 (same standing 'x' x 5500 bulk value as the 2598/2602/2603/2604/2609 runs — same content, as expected), verified ON DISK with `stat` + `md5sum`.
- Boot at run start: btime 1795395925. Boot at gate probes and end probes: btime 1795395925 — no new reboot during this run.
- Result: FULL-OK. No EDQUOT (Errno 122) anywhere. Post-reboot clearance holding.

## 3. Upstream re-verification (fresh, custom.github-api connector route, ~01:38 UTC)

- Fresh fetch script: fetch_upstream_2610_land.py, kept in the lane home — NOT /tmp, per the post-reboot lesson that /tmp staging is destroyed by reboots. Adapted from fetch_upstream_2609_land.py by sed (2609->2610 / GUARD->SIT / 2608->2609); OUT/BASELINE paths grep-verified after adapting (BASELINE wh_batch2609_land_fresh_upstream.json, OUT wh_batch2610_land_fresh_upstream.json, label "identical to 2609 baseline") — no sed bug this run.
- Fresh upstream JSON saved to hidden_files/wh_batch2610_land_fresh_upstream.json — 9,200 B, md5 624099ffcbf609e540dd7239aad7c87d — byte-identical to the 2609 land baseline (md5 624099ff), confirmed by `cmp`. Entry-level comparison (name/sha/size/type, normalized): ALL 6 DIRS IDENTICAL vs the 2609 land baseline, 0 changed entries, 62/62 entries.
  - mhvnsnt/AshLane-prototype/public/motion/ual — 5 entries, IDENTICAL.
  - mhvnsnt/cape-jones/3d-assets/animation/mocap-cmu — 15 entries, IDENTICAL.
  - mhvnsnt/cape-jones/3d-assets/animation/mocap-sit — 2 entries, IDENTICAL.
  - mhvnsnt/western-heart/anims/show/cape-jones — 13 entries, IDENTICAL.
  - mhvnsnt/western-heart/assets/free-pull-1/cmu-mocap/fighting — 16 entries, IDENTICAL.
  - mhvnsnt/western-heart/game/assets/anim/oss/community — 11 entries, IDENTICAL.
- Western-heart main head: UNCHANGED vs the 2609 land run — fd055e8b0e74fd75c0b5ad6a8e264cc4c76f4ba1, 2026-11-22T22:43:46Z, "Merge pull request #1846 from mhvnsnt/canon-sync-20261122-2214z". No candidate-dir file changed, so no pull from any new upstream content.
- Fresh-start main head (re-verified this run): UNCHANGED vs the 2609 land run — 9d97e90949c6fe49ffa09e1d58f1147c7fac8399, 2026-11-22T15:53:40Z, "Merge pull request #430 from mhvnsnt/handoff-20261122" (HANDOFF.md, 66 additions / 0 deletions).
- Pullable: YES. Upstream is identical to the 2609 baseline that landed cleanly; the SIT source set is unchanged since the 2604 SIT land.

## 4. Loader check (firsthand, bun, exit 0)

- Script: wh_batch2610_land_loader_check.mts (adapted from the 2609 script by sed on the header comment only — "Batch 2610 SIT land run"; the check list is the settled set, sit already present exactly once, no blanket s/sit/g applied, so no sed artifact — diff shows only the 2 header lines changed). Log: wh_batch2610_land_loader_check.log, bun exit 0. Direct redirect used from the start (per the 2609 transient tee quirk); no transient failure this run.
- clips: 127, actions human-player: 87.
- sit => quat-sit | Sitting_Idle_Loop | frames 0-40 | verified-direct-preview | previews/sit.png — REQUIRED resolution, CONFIRMED.
- pendingReason sit => null — REQUIRED, CONFIRMED.
- Spot-checks (all match 2604/2609 exactly):
  - run => quat-run | Sprint_Loop | frames 0-16 | verified-direct-preview | previews/run.png
  - walk => quat-walk | Walk_Loop | frames 0-32 | verified-direct-preview | previews/walk.png
  - idle => quat-idle | Idle_Loop | frames 0-60 | verified-direct-preview | previews/idle.png
  - guard => cmu-guard-13-17 | 13_17 (Boxing) TRIMMED guard hold | frames 3176-3296 TRIM (preview 3236) | verified-direct-preview | previews/b2-guard-1317-3236.png
  - dance => cmu-dance-lambada | cmu_55_02_lambada_loop | frames 1-72 (preview 36) | verified-direct-preview | previews/b2-dance-lambada-36.png
  - attack-punch => quat-attack-punch | Punch_Jab | frames 0-20 | verified-direct-preview | previews/attack-punch-quaternius.png
  - sit-enter => quat-sit-enter | Sitting_Enter | frames 0-31 | verified-direct-preview | previews/b3-quat-Sitting_Enter.png
  - sit-exit => quat-sit-exit | Sitting_Exit | frames 0-24 | verified-direct-preview | previews/b3-quat-Sitting_Exit.png
  - talk => quat-talk | Idle_Talking_Loop | frames 0-70 | verified-direct-preview | previews/talk.png
  - intro => null (pending reason present, intro unwired — no segment invented); attack-kick => null.

## 5. Manifest + staging (firsthand)

- wiring-manifest.json md5: a0ae2efdfd3e18ffa7ce28066f7a1baf — UNCHANGED since 2541, as required. No manifest edit made.
- Manifest counts (counts block): files_pulled 58, total_bytes 115629453, clips_wired 127, previews_rendered 205 (verified: 205 files under previews/), pending_actions 4. No change. 127 clips with 0 missing staged_path.
- SIT family in the manifest: 8 clips (quat-sit, quat-sit-enter, quat-sit-exit, quat-talk-seated, cj-sit-13-05, cj-sit-stand-13-01, cj-sit-stand-13-29, cj-sit-couch-113-15). No batch clip source pull this run: no new upstream file appeared in the 6 candidate dirs, so no new staging was needed; the SIT family sources are already staged from earlier batches (Quaternius glTF + CMU 13_05 / 13_01 / 13_29 BVHs + 113_15 FBX).
- Batch clip sources on disk (sizes + md5s match the 2604 run exactly):
  - staging/assets/free-pull-1/quaternius/gltf-animations/glTF/AnimationLibrary_Godot_Standard.gltf, 2,459,987 B, md5 4e8929db85366787e049f571ecb3f423.
  - staging-cape-jones/3d-assets/animation/mocap-cmu/13_05.bvh, 3,335,785 B, md5 a0da61a41eacf21f5691d6fcbe67734d.
  - staging-cape-jones/3d-assets/animation/mocap-cmu/13_01.bvh, 1,747,390 B, md5 d2dc1356b89233813e79dbce39db3653.
  - staging-cape-jones/3d-assets/animation/mocap-cmu/13_29.bvh, 3,450,144 B, md5 09f3bec4f9ab54666b76c8598add1cc1.
  - staging-cape-jones/3d-assets/animation/mocap-sit/113_15.fbx, 190,492 B, md5 7c5815674f40df381d8bc8488b04fcd5.

## 6. Eye-check — SIT family, 8 preview files viewed firsthand

The manifest registers 8 SIT-family clips (actions sit / sit-enter / sit-exit / sit-couch, plus quat-talk-seated filed under action "talk" — the 2574 correction, applied here from the start). All 8 md5s/sizes match the 2604 cross-check values exactly (0 changes):
1. previews/sit.png — md5 e2b5b39e92410ad78d3176a8ed98d044, 391,031 B — PASS. Orange mannequin seated, knees bent ~90°, hands resting on the knees, feet flat on the floor. Unmistakably a seated idle, not standing (hips low, knees bent) and not a transition (upright, hands settled).
2. previews/b3-quat-Sitting_Enter.png — md5 41c1303f03d81eb2e35b836ad5e67603, 392,763 B — PASS. Orange mannequin bent forward, knees bent, lowering toward a seat, hands near the knees — a sit-down transition, distinct from the upright seated idle.
3. previews/b3-quat-Sitting_Exit.png — md5 d871814d175dc0461d7ed4628c179c57, 391,050 B — PASS. Orange mannequin bent forward, knees bent, hands near the knees, rising from the seat — a stand-up transition. Honest note (same as 2574/2580/2586/2592/2598/2604): enter and exit previews are visually near-identical at these single frames (both show the bent-forward mid-transition pose); they are distinct clips (Sitting_Enter frames 0-31 vs Sitting_Exit frames 0-24) and both read as transitions, not as the seated idle.
4. previews/b3-quat-Sitting_Talking_Loop.png — md5 da83037610ddfea160d4a25322257344, 390,408 B — PASS. Orange mannequin seated, knees bent ~90°, feet flat, hands raised in front in a talking gesture — unmistakably seated while talking, distinct from the standing talk loop (upright, arms down at sides) and from the seated idle (hands resting on knees).
5. previews/b5-sit-1305-2501-side.png — md5 0d80b1223d095039c203291bd270aa94, 332,815 B — PASS. Grey FK stick figure, side view: seated pose, hips low, knees bent, one leg extended forward/down, torso upright. Clearly seated.
6. previews/b5-sitstand-1301-951-side.png — md5 d45fae451c07e3deb943f3d33e9ab249, 336,021 B — PASS. Grey FK stick figure, side view: torso leaning forward, knees deeply bent, hips low, arms hanging — a mid-rise from seated, i.e. a sit-stand transition.
7. previews/b5-sitstand-1329-3951-side.png — md5 af57fe7f55ff8c25fc36d88d6de4acfd, 336,342 B — PASS with honest note (same as 2574/2580/2586/2592/2598/2604). Grey FK stick figure: the pose reads as reclined/seated with legs extended forward horizontally and torso tilted back — a seated phase of the 13_29 sit-stand take, not a standing pose. The stick render is hard to parse at this frame, so this is the weakest read of the eight; it is still a seated/reclined posture, distinct from walk/run/idle/attack.
8. previews/b6-sitcouch-11315-106-side.png — md5 3019183259b893c27bd6a7673acab420, 335,395 B — PASS. Grey FK stick figure, side view: unmistakably seated in a chair — torso upright, thighs horizontal, shins vertical, feet flat, hands together in the lap.
- Eye-check: 8/8 viewed firsthand, all PASS.
- Contrast check (firsthand, via the loader spot-checks in §4): the sit frames show hips low with knees bent ~90° (seated) or bent-forward mid-transitions, clearly distinct from idle (standing upright, feet planted, arms down), walk (upright mid-stride, no forward pitch), run (forward-leaning sprint stride), guard (fists raised, staggered stance), dance (raised arm / stepping split), and attack-punch (arm extended forward horizontally). Contrast confirmed.

## 7. Frame discrepancy (recorded, NOT resolved by this run)

- The parent's MEMORY frame lists owed 1 slot (2566 AP) and a next dispatch of "a 2571 AP-label land run → 2566 AP", while the firsthand land chain continues through 2610 SIT (… 2606 RUN -> 2607 ATTACK-PUNCH -> 2608 DANCE -> 2609 GUARD -> 2610 SIT, named as next by the 2609 summary's header). No slot was re-labelled, re-landed, or skipped by this run. The question stays with the parent to adjudicate.

## 8. Sprite-run record + live Pages (firsthand)

- Sprite-run record: grep -c "2610" in ~/workspace/mochiichao-work/sprite-art-lane-log.md returns 99 — but every match inspected is a FALSE POSITIVE: all are "20261025" / "20261026" date substrings (162 total "2610" substring occurrences, all inside dates). A targeted grep for "batch 2610" / "2610 sit" / "2610-sit" returns 0 (grep exit 1). No batch-2610 sprite-run record exists; absence inspected explicitly, not assumed.
- Live Pages: curl https://mhvnsnt.github.io/Mochiichao-Diamond-Version-2d-fresh-start/ firsthand — HTTP 404, 9,115 B ("Site not found", GitHub Pages). Expected standing blocker; no republish attempted — not this run's job.

## 9. Verification

- Gate probes: FULL-OK both paths (lane home + /tmp) + 5,500 B bulk md5 23350b3ee6f02028c2d68babc7aa78b9, verified on disk. Boot unchanged during this run (1795395925); same boot as 2607/2608/2609, no new reboot. No new collapse during this run.
- Upstream: ALL 6 candidate dirs IDENTICAL vs 2609 baseline (byte-identical, cmp-confirmed); western-heart head fd055e8b unchanged; fresh-start head 9d97e909 unchanged.
- Loader: bun exit 0; sit => quat-sit | Sitting_Idle_Loop | frames 0-40 | verified-direct-preview | previews/sit.png CONFIRMED; pendingReason null; all 10 spot-checks match 2604/2609.
- Manifest: md5 a0ae2efdfd3e18ffa7ce28066f7a1baf unchanged; staging sources match 2604 sizes/md5s.
- Eye-check: 8/8 viewed firsthand, all PASS, md5s/sizes match the 2604 cross-check exactly.
- Live Pages: HTTP 404 (standing blocker, expected).

## 10. End probes + boot check + size/md5

- End probe appends (worker series animw-2610sit-land-1937, ~01:41 UTC): lane-home and /tmp appends rc=0, tails verified (see §2 for post-append md5s).
- Boot: btime 1795395925 — UNCHANGED during this run. No new collapse during this run.
- Disk: 76% used / 37G free at end. No EDQUOT during this run.
- Landed: BATCH-2610-SIT-LAND-SUMMARY.md in the lane home (this file). Size + md5 verified after writing by read-back (final values in the worker's report to the parent).
- Home BATCH-*-SUMMARY.md count: 2,473 -> 2,474.

## 11. Next batch

- Next batch: 2611 WALK (settled rotation: 2610 SIT -> 2611 WALK -> 2612 RUN). Fresh re-run from sources — never copy-backs from destroyed /tmp records.

## Files produced / touched this run (lane home, unless noted)

- fetch_upstream_2610_land.py (new, adapted from 2609 script; paths grep-verified, no sed bug)
- wh_batch2610_land_loader_check.mts (new, adapted from 2609 script; header-only diff)
- wh_batch2610_land_loader_check.log (new, bun exit 0)
- BATCH-2610-SIT-LAND-SUMMARY.md (this file — landed)
- Goal hidden_files/wh_batch2610_land_fresh_upstream.json (new, 9,200 B, md5 624099ffcbf609e540dd7239aad7c87d)
- Goal hidden_files/animw-bulk-2610sit-land-1937.txt (new, 5,500 B, md5 23350b3ee6f02028c2d68babc7aa78b9)
- Gate probe files: lane-home worker-probe-2610sit-land-1937a.txt, /tmp/worker-probe-2610sit-land-1937b.txt
- /tmp/2610-pages.html (curl output, 9,115 B, Pages 404 record)

## Hard limits honored

Local staging only. No GitHub push, no work-clone git changes, no src/assets/ changes, no clobbering other lanes. No manifest edit. Nothing Tekken-derived or of unclear commercial origin staged for a public-repo push. No payments, no Kaggle notebook/dataset creation, no paid tools. No other batch worked on.
