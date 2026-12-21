# BATCH 2624 — ATTACK-PUNCH — LAND SUMMARY

- Batch: 2624 ATTACK-PUNCH (settled rotation: 2622 WALK -> 2623 RUN -> 2624 ATTACK-PUNCH).
- Run: LAND run. This file is the land record for batch 2624 ATTACK-PUNCH.
- Run start: 2026-11-23 04:12 CST / 10:12 UTC. Run end: 2026-11-23 ~04:13 CST / ~10:13 UTC.
- Verdict: **LAND PASS — batch 2624 ATTACK-PUNCH landed.**
- Next batch: 2625 DANCE (settled rotation).
- Collapse context: post-reboot run. The VM booted at btime 1795425796 (2026-11-23 03:23:16 CST / 09:23:16 UTC), ~49 minutes before this run started — the SAME boot as the 2616, 2617, 2618, 2619, 2620, 2621, 2622, and 2623 runs (no new reboot since 2616). Boot btime 1795425796 — UNCHANGED at start and end of this run. Writes FULL-OK throughout (gate probes below). Disk 76% used / 37G free at start and end. /tmp was wiped by the 03:23 CST reboot — this run's scripts and reports live in the lane home, not /tmp, per the HANDOFF.md no-temp-storage law. Whether this reboot ended a collapse event is not determinable from this run alone; the boot change is recorded plainly, no event number claimed, no reboot count claimed.
- Prior batch: 2623 RUN LANDED immediately before this dispatch — BATCH-2623-RUN-LAND-SUMMARY.md, md5 2c9221e4273b4cd3e7d35b1e2b0d7215, 14,943 B, verified firsthand by read-back this run. Home BATCH-*-SUMMARY.md count 2,487 before this land, 2,488 after (lane-home maxdepth-1 find).
- ATTACK-PUNCH precedent: batch 2619 ATTACK-PUNCH landed 2026-11-23 03:44 CST; batch 2613 ATTACK-PUNCH landed 2026-11-22; batch 2607 ATTACK-PUNCH landed 2026-11-22 — all 10 preview md5s/sizes in §6 match the 2619 values (which match the 2601/2607/2613 values) exactly (0 changes).
- Frame discrepancy (recorded, NOT resolved by this run): the parent's MEMORY frame lists owed 1 slot (2566 AP) and a next dispatch of "a 2571 AP-label land run → 2566 AP", while the firsthand land chain continues through 2624 ATTACK-PUNCH (… 2622 WALK -> 2623 RUN -> 2624 ATTACK-PUNCH, named as next by the 2623 summary's header). No slot was re-labelled, re-landed, or skipped by this run. The question stays with the parent to adjudicate. (Carried forward from the 2616/2617/2618/2619/2620/2621/2622/2623 summaries, unchanged.)

## 1. Duplicate guard (first, before any other work; re-checked immediately before landing)

- No BATCH-2624-ATTACK-PUNCH-LAND-SUMMARY.md existed in the lane home, /tmp, home root, or goal hidden_files at the guard check (~10:12 UTC) or at the re-check immediately before writing this file (~10:13 UTC, `ls BATCH-2624*` = No such file or directory in all four locations). No 2624-named files existed at all in any of the four locations before this run; the only 2624-named files at the re-check are this run's own working files (fetch_upstream_2624_land.py, wh_batch2624_land_loader_check.mts/.log, worker-probe-2624attackpunch-land-0410a.txt, /tmp/worker-probe-2624attackpunch-land-0410b.txt, /tmp/2624-pages-animw-0410.html, goal hidden_files wh_batch2624_land_fresh_upstream.json + animw-bulk-2624attackpunch-land-0410.txt), not a land attempt.
- No other 2624 land worker running: the 2623 land worker is done.
- Result: CLEAR — first and only 2624 land worker to land; nothing overwritten.

## 2. Gate probes (worker series animw-2624attackpunch-land-0410, firsthand, ~10:12 UTC)

- Lane-home create + append: ~/workspace/mochiichao-work/western-heart-anims/worker-probe-2624attackpunch-land-0410a.txt — rc=0 / rc=0, md5 821467a91895a3fd35fd4b3b2a2fd976 at create+append, md5 961b47bb42d86e1d94a5e3078da5f4fa after the end append; tails verified ("animw-2624attackpunch-land-0410 probe a create" / "animw-2624attackpunch-land-0410 probe a append" / "animw-2624attackpunch-land-0410 probe a end append").
- /tmp create + append: /tmp/worker-probe-2624attackpunch-land-0410b.txt — rc=0 / rc=0, md5 3ada824132b3783c28d8acb037632551 at create+append, md5 85d375595fc8a3344752f348d24b41ab after the end append; tails verified ("animw-2624attackpunch-land-0410 probe b create" / "animw-2624attackpunch-land-0410 probe b append" / "animw-2624attackpunch-land-0410 probe b end append").
- Bulk write: hidden_files/animw-bulk-2624attackpunch-land-0410.txt — exactly 5,500 B, rc=0, md5 23350b3ee6f02028c2d68babc7aa78b9 (same standing 'x' x 5500 bulk value as the 2617/2621/2622/2623 runs — same content, as expected), verified ON DISK with `stat` + `md5sum`.
- Boot at run start: btime 1795425796. Boot at gate probes and end probes: btime 1795425796 — no new reboot during this run.
- Result: FULL-OK. No EDQUOT (Errno 122) anywhere. Post-reboot clearance holding.

## 3. Upstream re-verification (fresh, custom.github-api connector route, ~10:12 UTC)

- Fresh fetch script: fetch_upstream_2624_land.py, kept in the lane home — NOT /tmp, per the post-reboot lesson that /tmp staging is destroyed by reboots. Adapted from fetch_upstream_2623_land.py by sed (2623->2624 / 2622->2623 / RUN->ATTACK-PUNCH); OUT/BASELINE paths grep-verified after adapting (BASELINE wh_batch2623_land_fresh_upstream.json, OUT wh_batch2624_land_fresh_upstream.json, label "identical to 2623 baseline") — no sed bug this run, no stale 2622/RUN refs (grep -c 2622 = 0; no standalone RUN).
- Fresh upstream JSON saved to hidden_files/wh_batch2624_land_fresh_upstream.json — 9,200 B, md5 624099ffcbf609e540dd7239aad7c87d — byte-identical to the 2623 land baseline (md5 624099ff), confirmed by md5 match. Entry-level comparison (name/sha/size/type, normalized): ALL 6 DIRS IDENTICAL vs the 2623 land baseline, 0 changed entries, 62/62 entries.
  - mhvnsnt/AshLane-prototype/public/motion/ual — 5 entries, IDENTICAL.
  - mhvnsnt/cape-jones/3d-assets/animation/mocap-cmu — 15 entries, IDENTICAL.
  - mhvnsnt/cape-jones/3d-assets/animation/mocap-sit — 2 entries, IDENTICAL.
  - mhvnsnt/western-heart/anims/show/cape-jones — 13 entries, IDENTICAL.
  - mhvnsnt/western-heart/assets/free-pull-1/cmu-mocap/fighting — 16 entries, IDENTICAL.
  - mhvnsnt/western-heart/game/assets/anim/oss/community — 11 entries, IDENTICAL.
- Western-heart main head: UNCHANGED vs the 2623 land run — 416e3e32f8dc3ccf30f74ab1bd2c85ac82d966aa, 2026-11-23T07:07:02Z, "Merge pull request #1848 from mhvnsnt/canon-sync-20261123-0644-wh — Canon sync 20". No candidate-dir file changed, so no pull from any new upstream content.
- Fresh-start main head (re-verified this run): UNCHANGED vs the 2623 land run — 9d97e90949c6fe49ffa09e1d58f1147c7fac8399, 2026-11-22T15:53:40Z, "Merge pull request #430 from mhvnsnt/handoff-20261122" (HANDOFF.md, 66 additions / 0 deletions).
- Pullable: YES. Upstream candidate dirs are identical to the 2623 baseline that landed cleanly; the ATTACK-PUNCH source set is unchanged since the 2601/2607/2613/2619 ATTACK-PUNCH lands.

## 4. Loader check (firsthand, bun, exit 0)

- Script: wh_batch2624_land_loader_check.mts (adapted from the 2623 script by sed on the header comment only — "Batch 2624 ATTACK-PUNCH land run" + script filename in the run comment; the check list is the settled set, attack-punch present exactly once, no blanket sed, so no sed artifact — diff shows only the 2 header lines changed). Log: wh_batch2624_land_loader_check.log, bun exit 0. Direct redirect used from the start (per the 2609 transient tee quirk); no transient failure this run.
- Cross-check vs the 2623 run: `diff` of the first 11 lines of the 2623 log (wh_batch2623_land_loader_check.log) vs this run's log — IDENTICAL.
- clips: 127, actions human-player: 87.
- attack-punch => quat-attack-punch | Punch_Jab | frames 0-20 | verified-direct-preview | previews/attack-punch-quaternius.png — REQUIRED resolution, CONFIRMED.
- pendingReason attack-punch => null — REQUIRED, CONFIRMED.
- Spot-checks (all match 2601/2607/2613/2619/2623 exactly):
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
- ATTACK-PUNCH family in the manifest: 10 clips, all staged, all with previews on disk:
  - quat-attack-punch — Quaternius Punch_Jab, frames 0-20, verified-direct-preview.
  - cmu-attack-punch-14-01, cmu-attack-punch-144-20, cmu-attack-punch-144-13, fbx-attack-punch-144-20, fbx-attack-punch-144-13, cmu-attack-punch-17-10, cmu-attack-punch-143-23, cmu-attack-punch-135-09, quat-attack-punch-cross.
- ATTACK-PUNCH family source sizes/md5s match the 2619 precedent exactly:
  - staging/assets/free-pull-1/quaternius/gltf-animations/glTF/AnimationLibrary_Godot_Standard.gltf, 2,459,987 B, md5 4e8929db85366787e049f571ecb3f423.
  - staging-ual2/public/motion/ual/UAL2_Standard.glb, 7,914,300 B, md5 f45bace11b1268608fcaea194a17c1ba.
  - staging/assets/free-pull-1/cmu-mocap/fighting/14_01.bvh, 4,227,101 B, md5 00a3f75c517923f6947a9bbcc3f8520e.
  - staging/assets/free-pull-1/cmu-mocap/fighting/144_20.bvh, 1,717,048 B, md5 c4aa2a4b680aef5c8d0458e3c44456b6.
  - staging/assets/free-pull-1/cmu-mocap/fighting/144_13.bvh, 1,480,910 B, md5 381be489dfce4a16fc2c43f198aa2d29.
  - staging/assets/free-pull-1/cmu-mocap/fighting/17_10.bvh, 2,106,429 B, md5 a5938d961eccf444fa2ee7a09aeee9b4.
  - staging/assets/free-pull-1/cmu-mocap/fighting/143_23.bvh, 621,290 B, md5 14929112a460d748c89f9fd5c44f9e83.
  - staging/assets/free-pull-1/cmu-mocap/fighting/135_09.bvh, 1,629,354 B, md5 5d8d458bf3d6fe73456c2b598c89cb87.
- No batch clip source pull this run: no new upstream file appeared in the 6 candidate dirs, so no new staging was needed; the ATTACK-PUNCH family sources are already staged from earlier batches.

## 6. Eye-check — ATTACK-PUNCH family, 10 preview files viewed firsthand

Each image looked at firsthand this run (no PASS from md5 alone). All 10 md5s/sizes match the 2619 cross-check values exactly (0 changes):
1. previews/attack-punch-quaternius.png — md5 9060908c6e8981d004c52834b6462d5e, 378,725 B — PASS. Orange mannequin, fists up in boxing guard, one fist forward — reads as a jab.
2. previews/attack-punch.png — md5 538fcd1ef664e4c1f35312a810255c8a, 350,582 B — PASS. Grey FK stick figure, one arm fully extended horizontally, other tucked — reads as a punch.
3. previews/b4-cmu-14420-971-side.png — md5 5940f9111e42bafdb60eb8a361299db1, 332,976 B — PASS. Grey FK stick figure, side view frame 971 — one arm extended forward horizontally, other hand tucked at chest, fighting stance.
4. previews/b4-cmu-14413-855-side.png — md5 fe42a03084be2044ba770f89dfee41ca, 331,187 B — PASS. Grey FK stick figure, side view frame 855 — one arm extended forward, staggered legs, fighting stance.
5. previews/b3-fbxjoint-14420-308-side.png — md5 58ee16857217d31af833a87e89760cbc, 339,980 B — PASS. Grey joint-render stick figure, side view frame 308 — one arm extended forward horizontally, other hand near face, crouched fighting stance.
6. previews/b3-fbxjoint-144_13-311.png — md5 3a58db66ac3fd476ed8b8a464e521ece, 346,847 B — PASS. Grey joint-render stick figure — one arm extended forward, other bent near chest, crouched stance; a forward punch pose.
7. previews/b2-punch-1710-2160.png — md5 49b790606472de8de8c857fc2f4b6892, 343,133 B — PASS. Grey FK stick figure — one arm extended horizontally, other arm raised bent; open-stance extended-arm boxing frame (frame 2160 of 17_10 Boxing, as registered in batch 2).
8. previews/b2-punch-14323-227.png — md5 06d565c0c589de4ffe23ad5d87892904, 340,208 B — PASS. Grey FK stick figure — one arm extended forward horizontally, other hand near head.
9. previews/b2-punch-13509-984.png — md5 879f07c38b584e19d42a6b62fc1a56cd, 343,370 B — PASS. Grey FK stick figure — karate oi-zuki: one arm thrust forward horizontally at chest height, other pulled back.
10. previews/b3-quat-Punch_Cross.png — md5 d622a3cc78bf818cbfb046ac2beef7de, 381,002 B — PASS. Orange mannequin — one fist driven forward, other guarding at chin, torso rotated — reads as a cross.
- Eye-check: 10/10 PASS. No new render was needed: all verification frames are the staged previews, re-read firsthand this run.
- Contrast check (firsthand, via the loader spot-checks in §4): every punch frame shows one arm extended forward horizontally with the other hand tucked or guarding, clearly distinct from idle (standing upright, feet planted), walk (upright mid-stride), run (forward-leaning sprint stride, legs split wide), sit (hips low, knees bent ~90°), guard (both fists raised, staggered stance, no extension), dance (raised arm / stepping split), and attack-kick (unwired). Contrast confirmed.

## 7. Sprite-run record + live Pages (firsthand)

- Sprite-run record: grep -c "2624" in ~/workspace/mochiichao-work/sprite-art-lane-log.md returns 0 (grep exit 1). No batch-2624 sprite-run record exists; absence inspected explicitly, not assumed.
- Live Pages: curl https://mhvnsnt.github.io/Mochiichao-Diamond-Version-2d-fresh-start/ firsthand — HTTP 404, 9,115 B ("Site not found", GitHub Pages), 0.46s. Expected standing blocker; no republish attempted — not this run's job. Record: /tmp/2624-pages-animw-0410.html (this run's own curl output).

## 8. Verification

- Gate probes: FULL-OK both paths (lane home + /tmp) + 5,500 B bulk md5 23350b3ee6f02028c2d68babc7aa78b9, verified on disk. Boot unchanged during this run (1795425796 — same boot as the 2616, 2617, 2618, 2619, 2620, 2621, 2622, and 2623 runs, 03:23:16 CST). No new collapse during this run.
- Upstream: ALL 6 candidate dirs IDENTICAL vs 2623 baseline (byte-identical, md5-confirmed); western-heart head 416e3e32 unchanged; fresh-start head 9d97e909 unchanged.
- Loader: bun exit 0; attack-punch => quat-attack-punch | Punch_Jab | frames 0-20 | verified-direct-preview | previews/attack-punch-quaternius.png CONFIRMED; pendingReason null; all 10 spot-checks match 2601/2607/2613/2619/2623; log head identical to 2623.
- Manifest: md5 a0ae2efdfd3e18ffa7ce28066f7a1baf unchanged; staging sources match 2619 sizes/md5s.
- Eye-check: 10/10 viewed firsthand, all PASS, md5s/sizes match the 2619 cross-check exactly.
- Live Pages: HTTP 404 (standing blocker, expected).
- Count-frame note (firsthand, this run): lane-home BATCH-*-SUMMARY.md count was 2,487 before this land — matching the 2623 summary's "2,487 after" — and is 2,488 after this land. The count frame is consistent in the lane home.

## 9. End probes + boot check + size/md5

- End probe appends (worker series animw-2624attackpunch-land-0410, ~10:13 UTC): lane-home and /tmp appends rc=0, tails verified (post-append md5s: lane-home 961b47bb42d86e1d94a5e3078da5f4fa, /tmp 85d375595fc8a3344752f348d24b41ab).
- Boot: btime 1795425796 — UNCHANGED during this run. No new collapse during this run.
- Disk: 76% used / 37G free at end. No EDQUOT during this run.
- Landed: BATCH-2624-ATTACK-PUNCH-LAND-SUMMARY.md in the lane home (this file). Size + md5 verified after writing by read-back (final values in the worker's report to the parent).
- Home BATCH-*-SUMMARY.md count: 2,487 -> 2,488 (lane home).

## 10. Next batch

- Next batch: 2625 DANCE (settled rotation: 2624 ATTACK-PUNCH -> 2625 DANCE -> 2626 GUARD, per the 2623 summary §10 and the 2619 precedent ATTACK-PUNCH -> DANCE). Fresh re-run from sources — never copy-backs from destroyed /tmp records.

## Files produced / touched this run (lane home, unless noted)

- BATCH-2624-ATTACK-PUNCH-LAND-SUMMARY.md (this file — landed)
- fetch_upstream_2624_land.py (new, adapted from 2623 script; paths grep-verified, no sed bug)
- wh_batch2624_land_loader_check.mts (new, adapted from 2623 script; header-only diff)
- wh_batch2624_land_loader_check.log (new, bun exit 0)
- Goal hidden_files/wh_batch2624_land_fresh_upstream.json (new, 9,200 B, md5 624099ffcbf609e540dd7239aad7c87d)
- Goal hidden_files/animw-bulk-2624attackpunch-land-0410.txt (new, 5,500 B, md5 23350b3ee6f02028c2d68babc7aa78b9)
- Gate probe files: lane-home worker-probe-2624attackpunch-land-0410a.txt, /tmp/worker-probe-2624attackpunch-land-0410b.txt
- /tmp/2624-pages-animw-0410.html (curl output, 9,115 B, Pages 404 record)

## Hard limits honored

Local staging only. No GitHub push, no work-clone git changes, no src/assets/ changes, no clobbering other lanes. No manifest edit. Nothing Tekken-derived or of unclear commercial origin staged for a public-repo push. No payments, no Kaggle notebook/dataset creation, no paid tools. No other batch worked on.
