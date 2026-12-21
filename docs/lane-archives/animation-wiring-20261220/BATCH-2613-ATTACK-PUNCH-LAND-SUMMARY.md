# BATCH 2613 — ATTACK-PUNCH — LAND SUMMARY

- Batch: 2613 ATTACK-PUNCH (settled rotation: 2612 RUN -> 2613 ATTACK-PUNCH -> 2614 DANCE).
- Run: LAND run. This file is the land record for batch 2613 ATTACK-PUNCH.
- Run start: 2026-11-22 22:27 CST / 2026-11-23 04:27 UTC. Run end: 2026-11-22 ~22:31 CST / ~04:31 UTC.
- Verdict: **LAND PASS — batch 2613 ATTACK-PUNCH landed.**
- Next batch: 2614 DANCE (settled rotation).
- Collapse context: post-reboot run. The VM booted at btime 1795405363 (2026-11-22 21:42:43 CST / 2026-11-23 03:42:43 UTC), the same boot as the 2611 and 2612 runs — no new reboot since 2611. Boot btime 1795405363 — UNCHANGED at start and end of this run. Writes FULL-OK throughout (gate probes below). Disk 76% used / 37G free at start and end. /tmp was wiped by the 21:42 CST reboot (confirmed by the 2611 run); this run's scripts and reports live in the lane home, not /tmp, per the HANDOFF.md no-temp-storage law. Whether this reboot ended a collapse event is not determinable from this run alone; the boot change is recorded plainly, no event number claimed.
- Prior batch: 2612 RUN LANDED immediately before this dispatch — BATCH-2612-RUN-LAND-SUMMARY.md, verified firsthand by read-back this run. Home BATCH-*-SUMMARY.md count 2,476 before this land, 2,477 after.
- RUN precedent: batch 2606 RUN landed 2026-11-22 17:37 CST — BATCH-2606-RUN-LAND-SUMMARY.md; the loader spot-checks in §4 match the 2606/2611/2612 values exactly (0 changes).

## 1. Duplicate guard (first, before any other work; re-checked immediately before landing)

- No BATCH-2613-ATTACK-PUNCH-LAND-SUMMARY.md existed in the lane home, /tmp, home root, or goal hidden_files at the guard check (~04:27 UTC) or at the re-check immediately before writing this file (~04:31 UTC, 0 matches printed). The only 2613-named files in goal hidden_files at the re-check were this run's own `animw-bulk-2613punch-land-2227.txt` and `wh_batch2613_land_fresh_upstream.json` — expected, not a 2613 land summary, no conflict.
- No other 2613 land worker running: no 2613 land worker exists for this batch; the 2612 land worker is done.
- Result: CLEAR — first and only 2613 land worker; nothing overwritten.

## 2. Gate probes (worker series animw-2613punch-land-2227, firsthand, ~04:27–04:31 UTC)

- Lane-home create + append: ~/workspace/mochiichao-work/western-heart-anims/worker-probe-2613punch-land-2227a.txt — rc=0 / rc=0, md5 c1f2034ea0d1f1289f37ec3a6ee6347b at create+append, md5 1a7290912f072c74e240b11f456330a7 after the end append; tails verified ("[WORKER PROBE animw-2613punch-land-2227] create line 1 — lane-home create OK" / "append line 2 — lane-home append OK" / "end line 3 — lane-home end append OK").
- /tmp create + append: /tmp/worker-probe-2613punch-land-2227b.txt — rc=0 / rc=0, md5 7ff8c95e0ae10ada5a9ba973903cc8e6 at create+append, md5 a7d033b068542cf3e5e04adc634e5b68 after the end append; tails verified ("[WORKER PROBE animw-2613punch-land-2227] create line 1 — /tmp create OK" / "append line 2 — /tmp append OK" / "end line 3 — /tmp end append OK").
- Bulk write: hidden_files/animw-bulk-2613punch-land-2227.txt — exactly 5,500 B, rc=0, md5 23350b3ee6f02028c2d68babc7aa78b9 (same standing 'x' x 5500 bulk value as the 2606/2611/2612 runs — same content, as expected), verified ON DISK with `stat` + `md5sum`.
- Boot at run start: btime 1795405363. Boot at gate probes and end probes: btime 1795405363 — no new reboot during this run.
- Result: FULL-OK. No EDQUOT (Errno 122) anywhere. Post-reboot clearance holding.

## 3. Upstream re-verification (fresh, custom.github-api connector route, ~04:28 UTC)

- Fresh fetch script: fetch_upstream_2613_land.py, kept in the lane home — NOT /tmp, per the post-reboot lesson that /tmp staging is destroyed by reboots. Adapted from fetch_upstream_2612_land.py by sed (2612->2613 / RUN->ATTACK-PUNCH / 2611->2612); OUT/BASELINE paths grep-verified after adapting (BASELINE wh_batch2612_land_fresh_upstream.json, OUT wh_batch2613_land_fresh_upstream.json, label "identical to 2612 baseline") — no sed bug this run.
- Fresh upstream JSON saved to hidden_files/wh_batch2613_land_fresh_upstream.json — 9,200 B, md5 624099ffcbf609e540dd7239aad7c87d — byte-identical to the 2612 land baseline (md5 624099ff), confirmed by `cmp`-equivalent md5 match. Entry-level comparison (name/sha/size/type, normalized): ALL 6 DIRS IDENTICAL vs the 2612 land baseline, 0 changed entries, 62/62 entries.
  - mhvnsnt/AshLane-prototype/public/motion/ual — 5 entries, IDENTICAL.
  - mhvnsnt/cape-jones/3d-assets/animation/mocap-cmu — 15 entries, IDENTICAL.
  - mhvnsnt/cape-jones/3d-assets/animation/mocap-sit — 2 entries, IDENTICAL.
  - mhvnsnt/western-heart/anims/show/cape-jones — 13 entries, IDENTICAL.
  - mhvnsnt/western-heart/assets/free-pull-1/cmu-mocap/fighting — 16 entries, IDENTICAL.
  - mhvnsnt/western-heart/game/assets/anim/oss/community — 11 entries, IDENTICAL.
- Western-heart main head: UNCHANGED vs the 2612 land run — fd055e8b0e74fd75c0b5ad6a8e264cc4c76f4ba1, 2026-11-22T22:43:46Z, "Merge pull request #1846 from mhvnsnt/canon-sync-20261122-2214z". No candidate-dir file changed, so no pull from any new upstream content.
- Fresh-start main head (re-verified this run): UNCHANGED vs the 2612 land run — 9d97e90949c6fe49ffa09e1d58f1147c7fac8399, 2026-11-22T15:53:40Z, "Merge pull request #430 from mhvnsnt/handoff-20261122" (HANDOFF.md, 66 additions / 0 deletions).
- Pullable: YES. Upstream is identical to the 2612 baseline that landed cleanly; the ATTACK-PUNCH source set is unchanged since the batch-2/3/4 family verifications.

## 4. Loader check (firsthand, bun, exit 0)

- Script: wh_batch2613_land_loader_check.mts (adapted from the 2612 script by sed; diff shows only the 2 header lines changed — "Batch 2613 ATTACK-PUNCH land run" + script name; the check list is the settled set, attack-punch already present exactly once, no blanket s/sit/walk/g applied, so no sed artifact). Log: wh_batch2613_land_loader_check.log, bun exit 0. Direct redirect used from the start (per the 2609 transient tee quirk); no transient failure this run.
- clips: 127, actions human-player: 87.
- attack-punch => quat-attack-punch | Punch_Jab | frames 0-20 | verified-direct-preview | previews/attack-punch-quaternius.png — REQUIRED resolution, CONFIRMED.
- pendingReason attack-punch => null — REQUIRED, CONFIRMED.
- Spot-checks (all match 2606/2611/2612 exactly):
  - run => quat-run | Sprint_Loop | frames 0-16 | verified-direct-preview | previews/run.png
  - walk => quat-walk | Walk_Loop | frames 0-32 | verified-direct-preview | previews/walk.png
  - idle => quat-idle | Idle_Loop | frames 0-60 | verified-direct-preview | previews/idle.png
  - sit => quat-sit | Sitting_Idle_Loop | frames 0-40 | verified-direct-preview | previews/sit.png
  - guard => cmu-guard-13-17 | 13_17 (Boxing) TRIMMED guard hold | frames 3176-3296 TRIM (preview 3236) | verified-direct-preview | previews/b2-guard-1317-3236.png
  - dance => cmu-dance-lambada | cmu_55_02_lambada_loop | frames 1-72 (preview 36) | verified-direct-preview | previews/b2-dance-lambada-36.png
  - sit-enter => quat-sit-enter | Sitting_Enter | frames 0-31 | verified-direct-preview | previews/b3-quat-Sitting_Enter.png
  - sit-exit => quat-sit-exit | Sitting_Exit | frames 0-24 | verified-direct-preview | previews/b3-quat-Sitting_Exit.png
  - talk => quat-talk | Idle_Talking_Loop | frames 0-70 | verified-direct-preview | previews/talk.png
  - intro => null (pending reason present, intro unwired — no segment invented); attack-kick => null.

## 5. Manifest + staging (firsthand)

- wiring-manifest.json md5: a0ae2efdfd3e18ffa7ce28066f7a1baf — UNCHANGED since 2541, as required. No manifest edit made.
- Manifest counts (counts block): files_pulled 58, total_bytes 115629453, clips_wired 127, previews_rendered 205 (verified: 205 files under previews/), pending_actions 4. No change. 127 clips with 0 missing staged_path.
- ATTACK-PUNCH family in the manifest: 10 clips (quat-attack-punch, cmu-attack-punch-14-01, cmu-attack-punch-144-20, cmu-attack-punch-144-13, fbx-attack-punch-144-20, fbx-attack-punch-144-13, cmu-attack-punch-17-10, cmu-attack-punch-143-23, cmu-attack-punch-135-09, quat-attack-punch-cross). No batch clip source pull this run: no new upstream file appeared in the 6 candidate dirs, so no new staging was needed; the ATTACK-PUNCH family sources are already staged from earlier batches (Quaternius glTF + UAL2 GLB + CMU fighting BVHs + oss/community FBX twins).
- Batch clip sources on disk (sizes match the inventory / prior cross-checks exactly):
  - staging/assets/free-pull-1/quaternius/gltf-animations/glTF/AnimationLibrary_Godot_Standard.gltf, 2,459,987 B, md5 4e8929db85366787e049f571ecb3f423 (matches 2612).
  - staging-ual2/public/motion/ual/UAL2_Standard.glb, 7,914,300 B, md5 f45bace11b1268608fcaea194a17c1ba (matches 2612).
  - staging/assets/free-pull-1/cmu-mocap/fighting/14_01.bvh, 4,227,101 B, md5 00a3f75c517923f6947a9bbcc3f8520e.
  - staging/assets/free-pull-1/cmu-mocap/fighting/144_20.bvh, 1,717,048 B, md5 c4aa2a4b680aef5c8d0458e3c44456b6.
  - staging/assets/free-pull-1/cmu-mocap/fighting/144_13.bvh, 1,480,910 B, md5 381be489dfce4a16fc2c43f198aa2d29.
  - staging/assets/free-pull-1/cmu-mocap/fighting/17_10.bvh, 2,106,429 B, md5 a5938d961eccf444fa2ee7a09aeee9b4.
  - staging/assets/free-pull-1/cmu-mocap/fighting/143_23.bvh, 621,290 B, md5 14929112a460d748c89f9fd5c44f9e83.
  - staging/assets/free-pull-1/cmu-mocap/fighting/135_09.bvh, 1,629,354 B, md5 5d8d458bf3d6fe73456c2b598c89cb87.
  - staging/game/assets/anim/oss/community/144_20.fbx, 348,540 B, md5 2a23d8c36557e717c08ae2a074f93e33.
  - staging/game/assets/anim/oss/community/144_13.fbx, 308,732 B, md5 5dd4ba7aa5fdc0e4519d947f6f19ea19.

## 6. Eye-check — ATTACK-PUNCH family, 10 preview files viewed firsthand

The manifest registers 10 ATTACK-PUNCH-family clips. All 10 previews viewed firsthand, all PASS:

1. previews/attack-punch-quaternius.png — md5 9060908c6e8981d004c52834b6462d5e, 378,725 B — PASS. Orange mannequin, fists up in boxing guard, one fist driven forward — reads as a jab.
2. previews/attack-punch.png — md5 538fcd1ef664e4c1f35312a810255c8a, 350,582 B — PASS. Grey FK stick figure, one arm fully extended horizontally, other tucked — reads as a punch.
3. previews/b4-cmu-14420-971-side.png — md5 5940f9111e42bafdb60eb8a361299db1, 332,976 B — PASS. Grey FK stick figure, side view frame 971 — one arm extended forward horizontally, other hand tucked at chest, fighting stance.
4. previews/b4-cmu-14413-855-side.png — md5 fe42a03084be2044ba770f89dfee41ca, 331,187 B — PASS. Grey FK stick figure, side view frame 855 — one arm extended forward, staggered legs, fighting stance.
5. previews/b3-fbxjoint-14420-308-side.png — md5 58ee16857217d31af833a87e89760cbc, 339,980 B — PASS. Grey joint-render stick figure, side view frame 308 — one arm extended forward horizontally, other hand near face, crouched fighting stance.
6. previews/b3-fbxjoint-144_13-311.png — md5 3a58db66ac3fd476ed8b8a464e521ece, 346,847 B — PASS. Grey joint-render stick figure — one arm extended forward, other bent near chest, crouched stance; a forward punch pose.
7. previews/b2-punch-1710-2160.png — md5 49b790606472de8de8c857fc2f4b6892, 343,133 B — PASS. Grey FK stick figure — one arm extended horizontally, other arm raised bent; open-stance extended-arm boxing frame (frame 2160 of 17_10 Boxing, as registered in batch 2).
8. previews/b2-punch-14323-227.png — md5 06d565c0c589de4ffe23ad5d87892904, 340,208 B — PASS. Grey FK stick figure — one arm extended forward horizontally, other hand near head.
9. previews/b2-punch-13509-984.png — md5 879f07c38b584e19d42a6b62fc1a56cd, 343,370 B — PASS. Grey FK stick figure — karate oi-zuki: one arm thrust forward horizontally at chest height, other pulled back.
10. previews/b3-quat-Punch_Cross.png — md5 d622a3cc78bf818cbfb046ac2beef7de, 381,002 B — PASS. Orange mannequin — one fist driven forward, other guarding at chin, torso rotated — reads as a cross.
- Eye-check: 10/10 viewed firsthand, all PASS.
- Contrast check (firsthand, via the loader spot-checks in §4): every punch frame shows one arm extended forward horizontally with the other hand tucked or guarding, clearly distinct from idle (standing upright, feet planted), walk (upright mid-stride), run (forward-leaning sprint stride, legs split wide), sit (hips low, knees bent ~90°), guard (both fists raised, staggered stance, no extension), dance (raised arm / stepping split), and attack-kick (unwired). Contrast confirmed.

## 7. Frame discrepancy (recorded, NOT resolved by this run)

- The parent's MEMORY frame lists owed 1 slot (2566 AP) and a next dispatch of "a 2571 AP-label land run → 2566 AP", while the firsthand land chain continues through 2613 ATTACK-PUNCH (… 2611 WALK -> 2612 RUN -> 2613 ATTACK-PUNCH, named as next by the 2612 summary's header). No slot was re-labelled, re-landed, or skipped by this run. The question stays with the parent to adjudicate.

## 8. Sprite-run record + live Pages (firsthand)

- Sprite-run record: grep -c "2613" in ~/workspace/mochiichao-work/sprite-art-lane-log.md returns 0 (grep exit 1) — no batch-2613 sprite-run record exists; absence inspected explicitly, not assumed.
- Live Pages: curl https://mhvnsnt.github.io/Mochiichao-Diamond-Version-2d-fresh-start/ firsthand — HTTP 404, 9,115 B ("Site not found", GitHub Pages). Expected standing blocker; no republish attempted — not this run's job.

## 9. Verification

- Gate probes: FULL-OK both paths (lane home + /tmp) + 5,500 B bulk md5 23350b3ee6f02028c2d68babc7aa78b9, verified on disk. Boot unchanged during this run (1795405363 — same boot as the 2611/2612 runs). No new collapse during this run.
- Upstream: ALL 6 candidate dirs IDENTICAL vs 2612 baseline (byte-identical, md5-confirmed); western-heart head fd055e8b unchanged; fresh-start head 9d97e909 unchanged.
- Loader: bun exit 0; attack-punch => quat-attack-punch | Punch_Jab | frames 0-20 | verified-direct-preview | previews/attack-punch-quaternius.png CONFIRMED; pendingReason null; all 10 spot-checks match 2606/2611/2612.
- Manifest: md5 a0ae2efdfd3e18ffa7ce28066f7a1baf unchanged; staging sources match inventory sizes; 10/10 attack-punch sources on disk.
- Eye-check: 10/10 viewed firsthand, all PASS, md5s/sizes recorded above.
- Live Pages: HTTP 404 (standing blocker, expected).

## 10. End probes + boot check + size/md5

- End probe appends (worker series animw-2613punch-land-2227, ~04:31 UTC): lane-home and /tmp appends rc=0, tails verified (see §2 for post-append md5s).
- Boot: btime 1795405363 — UNCHANGED during this run. No new collapse during this run.
- Disk: 76% used / 37G free at end. No EDQUOT during this run.
- Landed: BATCH-2613-ATTACK-PUNCH-LAND-SUMMARY.md in the lane home (this file). Size + md5 verified after writing by read-back (final values in the worker's report to the parent).
- Home BATCH-*-SUMMARY.md count: 2,476 -> 2,477.

## 11. Next batch

- Next batch: 2614 DANCE (settled rotation: 2613 ATTACK-PUNCH -> 2614 DANCE -> 2615 SIT). Fresh re-run from sources — never copy-backs from destroyed /tmp records.

## Files produced / touched this run (lane home, unless noted)

- fetch_upstream_2613_land.py (new, adapted from 2612 script; paths grep-verified, no sed bug)
- wh_batch2613_land_loader_check.mts (new, adapted from 2612 script; header-only diff)
- wh_batch2613_land_loader_check.log (new, bun exit 0)
- BATCH-2613-ATTACK-PUNCH-LAND-SUMMARY.md (this file — landed)
- Goal hidden_files/wh_batch2613_land_fresh_upstream.json (new, 9,200 B, md5 624099ffcbf609e540dd7239aad7c87d)
- Goal hidden_files/animw-bulk-2613punch-land-2227.txt (new, 5,500 B, md5 23350b3ee6f02028c2d68babc7aa78b9)
- Gate probe files: lane-home worker-probe-2613punch-land-2227a.txt, /tmp/worker-probe-2613punch-land-2227b.txt
- /tmp/2613-pages.html (curl output, 9,115 B, Pages 404 record)

## Hard limits honored

Local staging only. No GitHub push, no work-clone git changes, no src/assets/ changes, no clobbering other lanes. No manifest edit. Nothing Tekken-derived or of unclear commercial origin staged for a public-repo push. No payments, no Kaggle notebook/dataset creation, no paid tools. No other batch worked on.
