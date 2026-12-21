# BATCH 2601 — ATTACK-PUNCH — LAND SUMMARY

- Batch: 2601 ATTACK-PUNCH (settled rotation: 2600 RUN -> 2601 ATTACK-PUNCH -> 2602 DANCE).
- Run: LAND run. This file is the land record for batch 2601 ATTACK-PUNCH.
- Run start: 2026-11-22 15:17 CST / 21:17 UTC. Run end: 2026-11-22 ~15:19 CST / ~21:19 UTC.
- Verdict: **LAND PASS — batch 2601 ATTACK-PUNCH landed.**
- Next batch: 2602 DANCE (settled rotation).
- Collapse context: post-reboot run. The VM rebooted at btime 1795381262 (2026-11-22 21:01:02 UTC / 15:01:02 CST), ~16 minutes before this run started. Boot btime 1795381262 — UNCHANGED at start and end of this run. Writes FULL-OK throughout (gate probes below). Disk 76% used / 37G free at start and end. /tmp was wiped by the 15:01 CST reboot; this run's scripts and reports live in the lane home, not /tmp, per the HANDOFF.md no-temp-storage law.
- Prior batch: 2600 RUN LANDED immediately before this dispatch — BATCH-2600-RUN-LAND-SUMMARY.md, verified firsthand by read-back this run. Home BATCH-*-SUMMARY.md count 2,464 before this land, 2,465 after.
- ATTACK-PUNCH precedent: batch 2595 ATTACK-PUNCH landed 2026-11-22 19:15 UTC — BATCH-2595-ATTACK-PUNCH-LAND-SUMMARY.md; batch 2589 ATTACK-PUNCH landed 2026-11-22 10:26 UTC — BATCH-2589-ATTACK-PUNCH-LAND-SUMMARY.md, whose 10 eye-check md5s/sizes are the cross-check values used in §5 (all match exactly, 0 changes).
- Frame discrepancy (recorded, NOT resolved by this run): the parent's MEMORY frame lists owed 1 slot (2566 AP) and a next dispatch of "a 2571 AP-label land run → 2566 AP", while the firsthand land chain continues through 2601 ATTACK-PUNCH (… 2599 WALK -> 2600 RUN -> 2601 ATTACK-PUNCH, named as next by the 2600 summary's header). No slot was re-labelled, re-landed, or skipped by this run. The question stays with the parent to adjudicate.

## 1. Duplicate guard (first, before any other work; re-checked immediately before landing)

- No BATCH-2601-ATTACK-PUNCH-LAND-SUMMARY.md existed in the lane home, /tmp, home root, or goal hidden_files at the guard check (~21:17 UTC) or at the re-check immediately before writing this file (~21:19 UTC, 0 matches).
- No other 2601 land worker running: no 2601 land worker exists for this batch; the 2600 land worker is done. The only 2601-named files before this land were this run's own probe files and scripts, the parent's probe files (parent-probe-2601b.txt, parent-bulk-2601.txt, parent-bulk-animw-2598sit-2601.txt, animw-2598sit-2601a.txt — all 2598-sit parent probes, not land workers), and this run's own /tmp/2601-pages.html curl output.
- Result: CLEAR — first and only 2601 land worker; nothing overwritten.

## 2. Gate probes (worker series animw-2601attack-land-1517, firsthand, ~21:17 UTC)

- Lane-home create + append: ~/workspace/mochiichao-work/western-heart-anims/worker-probe-2601attack-land-1517a.txt — rc=0 / rc=0, md5 66c699576310c59e85cd8a3d6fc2ec4b at create+append (aa07417306b9dfd4ffd78321c76be825 after the end-append in §8), tails verified ("[WORKER PROBE animw-2601attack-land-1517a] create line 1 — lane-home create OK" / "append line 2 — lane-home append OK" / "end-append line 3 — lane-home end OK").
- /tmp create + append: /tmp/worker-probe-2601attack-land-1517b.txt — rc=0 / rc=0, md5 bade362d1e3b9b1507f2f5ec7e935fa6 at create+append (b6b8fce4a517c22853da5e96c7f25e7c after the end-append in §8), tails verified ("[WORKER PROBE animw-2601attack-land-1517b] create line 1 — /tmp create OK" / "append line 2 — /tmp append OK" / "end-append line 3 — /tmp end OK").
- Bulk write: hidden_files/animw-bulk-2601attack-land-1517.txt — exactly 5,500 B, rc=0, md5 23350b3ee6f02028c2d68babc7aa78b9 (same standing 'x' x 5500 bulk value as the 2589/2595/2599/2600 runs — same content, as expected), verified ON DISK with `stat` + `md5sum`.
- Boot at run start: btime 1795381262. Boot at gate probes: btime 1795381262 — no new reboot during the run.
- Result: FULL-OK. No EDQUOT (Errno 122) anywhere. Post-reboot clearance holding.

## 3. Upstream re-verification (fresh, custom.github-api connector route, ~21:17–21:18 UTC)

- Fresh fetch script: fetch_upstream_2601_land.py, kept in the lane home — NOT /tmp, per the post-reboot lesson that /tmp staging is destroyed by reboots. Adapted from fetch_upstream_2600_land.py by sed (2600->2601 / RUN->ATTACK-PUNCH / baseline 2599->2600).
- Sed-bug catch (firsthand, corrected this run): the first sed pass rewrote the BASELINE path to the 2601 OUT path, so the first fetch compared the fresh file against itself ("identical to 2599 baseline: True" — circular, NOT adopted). The bug was caught from the printed paths, BASELINE was fixed back to wh_batch2600_land_fresh_upstream.json, the label corrected to "identical to 2600 baseline", and the fetch was re-run. The numbers below are from the corrected re-run only.
- Fresh upstream JSON saved to hidden_files/wh_batch2601_land_fresh_upstream.json — 9,200 B, md5 624099ffcbf609e540dd7239aad7c87d — byte-identical to the 2600 land baseline (md5 624099ff). Entry-level comparison (name/sha/size/type, normalized): ALL 6 DIRS IDENTICAL vs the 2600 land baseline, 0 changed entries, 62/62 entries.
  - mhvnsnt/AshLane-prototype/public/motion/ual — 5 entries, IDENTICAL.
  - mhvnsnt/cape-jones/3d-assets/animation/mocap-cmu — 15 entries, IDENTICAL.
  - mhvnsnt/cape-jones/3d-assets/animation/mocap-sit — 2 entries, IDENTICAL.
  - mhvnsnt/western-heart/anims/show/cape-jones — 13 entries, IDENTICAL.
  - mhvnsnt/western-heart/assets/free-pull-1/cmu-mocap/fighting — 16 entries, IDENTICAL.
  - mhvnsnt/western-heart/game/assets/anim/oss/community — 11 entries, IDENTICAL.
- Western-heart main head: UNCHANGED vs the 2600 land run — b2a52a70f0db0dbfa05d852011da66f30ac20b5c, 2026-11-22T20:48:37Z, "Merge pull request #1844 from mhvnsnt/lane/scimitar-pose-safe-20261122". No candidate-dir file changed, so no pull from any new upstream content.
- Fresh-start main head (re-verified this run): UNCHANGED vs the 2600 land run — 9d97e90949c6fe49ffa09e1d58f1147c7fac8399, 2026-11-22T15:53:40Z, "Merge pull request #430 from mhvnsnt/handoff-20261122" (HANDOFF.md, 66 additions / 0 deletions).
- Pullable: YES. Upstream is identical to the 2600 baseline that landed cleanly; the ATTACK-PUNCH source set is unchanged since the 2595 ATTACK-PUNCH land.

## 4. Loader check (firsthand, bun, exit 0)

- Script: wh_batch2601_land_loader_check.mts (adapted from the 2600 script by sed on the header comment only — "Batch 2601 ATTACK-PUNCH land run", run as the REQUIRED resolution; the check list is the settled set, run already present exactly once, no blanket s/sit/walk/g applied, so no sed artifact). Log: wh_batch2601_land_loader_check.log, bun exit 0.
- clips: 127, actions human-player: 87.
- attack-punch => quat-attack-punch | Punch_Jab | frames 0-20 | verified-direct-preview | previews/attack-punch-quaternius.png — REQUIRED resolution, CONFIRMED.
- pendingReason attack-punch => null — REQUIRED, CONFIRMED.
- Spot-checks (all match 2600 exactly):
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
- ATTACK-PUNCH family in the manifest: 10 clips with action exactly "attack-punch" (quat-attack-punch, cmu-attack-punch-14-01, cmu-attack-punch-144-20, cmu-attack-punch-144-13, fbx-attack-punch-144-20, fbx-attack-punch-144-13, cmu-attack-punch-17-10, cmu-attack-punch-143-23, cmu-attack-punch-135-09, quat-attack-punch-cross). No batch clip source pull this run: no new upstream file appeared in the 6 candidate dirs, so no new staging was needed; the ATTACK-PUNCH family sources are already staged from earlier batches.
- Batch clip sources on disk (sizes match the manifest exactly):
  - staging/assets/free-pull-1/quaternius/gltf-animations/glTF/AnimationLibrary_Godot_Standard.gltf, 2,459,987 B.
  - staging/assets/free-pull-1/cmu-mocap/fighting/14_01.bvh, 4,227,101 B.
  - staging/assets/free-pull-1/cmu-mocap/fighting/144_20.bvh, 1,717,048 B.
  - staging/assets/free-pull-1/cmu-mocap/fighting/144_13.bvh, 1,480,910 B.
  - staging/assets/free-pull-1/cmu-mocap/fighting/17_10.bvh, 2,106,429 B.
  - staging/assets/free-pull-1/cmu-mocap/fighting/143_23.bvh, 621,290 B.
  - staging/assets/free-pull-1/cmu-mocap/fighting/135_09.bvh, 1,629,354 B.
  - staging/game/assets/anim/oss/community/144_20.fbx, 348,540 B.
  - staging/game/assets/anim/oss/community/144_13.fbx, 308,732 B.

## 6. Eye-check — ATTACK-PUNCH family, 10 clips / 10 distinct previews viewed firsthand

Each image looked at firsthand this run (no PASS from md5 alone). All 10 md5s/sizes match the 2589 cross-check values exactly (0 changes):
1. previews/attack-punch-quaternius.png — md5 9060908c6e8981d004c52834b6462d5e, 378,725 B — PASS. Orange mannequin, fists up in a boxing guard/punch-ready stance, one fist forward.
2. previews/attack-punch.png — md5 538fcd1ef664e4c1f35312a810255c8a, 350,582 B — PASS. Grey stick figure, one arm extended forward horizontally, other arm tucked: clear punch extension.
3. previews/b3-quat-Punch_Cross.png — md5 d622a3cc78bf818cbfb046ac2beef7de, 381,002 B — PASS. Orange mannequin, right arm extended in a cross, left fist at chin.
4. previews/b2-punch-1710-2160.png — md5 49b790606472de8de8c857fc2f4b6892, 343,133 B — HONEST NOTE (re-checked, confirms the 2589 note): boxing footwork/transition frame in CMU 17_10 — both arms out to the sides, one leg raised, NOT a punch extension. Family member (transition within the punch take), does not block the batch.
5. previews/b2-punch-14323-227.png — md5 06d565c0c589de4ffe23ad5d87892904, 340,208 B — PASS. Grey stick figure, one arm extended forward, other arm bent at the face (guard).
6. previews/b2-punch-13509-984.png — md5 879f07c38b584e19d42a6b62fc1a56cd, 343,370 B — PASS with note (confirms the 2589 note): chamber/transition frame — arms folded across the torso, mid-combination, not a full extension.
7. previews/b4-cmu-14420-971-side.png — md5 5940f9111e42bafdb60eb8a361299db1, 332,976 B — PASS. Side view, one arm extended forward horizontally, other arm up near the face: jab/cross.
8. previews/b4-cmu-14413-855-side.png — md5 fe42a03084be2044ba770f89dfee41ca, 331,187 B — PASS. Side view, clear punch extension, other arm bent up.
9. previews/b3-fbxjoint-14420-308-side.png — md5 58ee16857217d31af833a87e89760cbc, 339,980 B — PASS. Side view, crouched stance, one arm extended forward, other hand near the face.
10. previews/b3-fbxjoint-144_13-311.png — md5 3a58db66ac3fd476ed8b8a464e521ece, 346,847 B — PASS. Crouched punch frame, arm extended forward, other arm up at the face.
- Eye-check: 10/10 viewed firsthand, 8 clear PASS + 2 honest notes (1710 transition, 13509 chamber — both known family members, neither blocks).
- Contrast check (firsthand, via the loader spot-checks in §4): the punch frames show an extended arm and/or guard + punch, clearly distinct from idle (standing upright, feet planted, arms down), walk (upright mid-stride, no forward pitch), run (forward-leaning sprint stride), sit (hips low, knees bent ~90°, seated), guard (fists raised, staggered stance), and dance (raised-arm flourish/step). Contrast confirmed.

## 7. Sprite-run record + live Pages (firsthand)

- Sprite-run record: grep -c "2601" in ~/workspace/mochiichao-work/sprite-art-lane-log.md returns 0 (grep exit 1) — no batch-2601 sprite-run record exists; absence inspected explicitly, not assumed.
- Live Pages: curl https://mhvnsnt.github.io/Mochiichao-Diamond-Version-2d-fresh-start/ firsthand — HTTP 404, 9,115 B ("Site not found", GitHub Pages). Expected standing blocker; no republish attempted — not this run's job.

## 8. Verification

- Gate probes: FULL-OK both paths (lane home + /tmp) + 5,500 B bulk md5 23350b3ee6f02028c2d68babc7aa78b9, verified on disk. Boot unchanged (1795381262). No new collapse during this run.
- Upstream: ALL 6 candidate dirs IDENTICAL vs 2600 baseline; western-heart head b2a52a70 unchanged; fresh-start head 9d97e909 unchanged. (First-fetch sed bug caught and corrected; numbers above are from the corrected re-run.)
- Loader: bun exit 0; attack-punch => quat-attack-punch | Punch_Jab | frames 0-20 | verified-direct-preview | previews/attack-punch-quaternius.png CONFIRMED; pendingReason null; all 10 spot-checks match 2600.
- Manifest: md5 a0ae2efdfd3e18ffa7ce28066f7a1baf unchanged; staging sources match manifest sizes.
- Eye-check: 10/10 viewed firsthand, 8 clear PASS + 2 honest notes, md5s/sizes match the 2589 cross-check exactly.
- Live Pages: HTTP 404 (standing blocker, expected).

## 9. End probes + boot check + size/md5

- End probe appends (worker series animw-2601attack-land-1517, ~21:19 UTC): lane-home and /tmp appends rc=0, tails verified (see §2 for post-append md5s).
- Boot: btime 1795381262 — UNCHANGED during this run. No new collapse during this run.
- Disk: 76% used / 37G free at end. No EDQUOT during this run.
- Landed: BATCH-2601-ATTACK-PUNCH-LAND-SUMMARY.md in the lane home (this file). Size + md5 verified after writing by read-back (final values in the worker's report to the parent).
- Home BATCH-*-SUMMARY.md count: 2,464 -> 2,465.

## 10. Next batch

- Next batch: 2602 DANCE (settled rotation: 2601 ATTACK-PUNCH -> 2602 DANCE -> 2603 GUARD). Fresh re-run from sources — never copy-backs from destroyed /tmp records.

## Files produced / touched this run (lane home, unless noted)

- fetch_upstream_2601_land.py (new, adapted from fetch_upstream_2600_land.py; sed bug fixed + re-run)
- wh_batch2601_land_loader_check.mts (new, adapted from 2600 script)
- wh_batch2601_land_loader_check.log (new, bun exit 0)
- BATCH-2601-ATTACK-PUNCH-LAND-SUMMARY.md (this file — landed)
- Goal hidden_files/wh_batch2601_land_fresh_upstream.json (new, 9,200 B, md5 624099ffcbf609e540dd7239aad7c87d)
- Goal hidden_files/animw-bulk-2601attack-land-1517.txt (new, 5,500 B, md5 23350b3ee6f02028c2d68babc7aa78b9)
- Gate probe files: lane-home worker-probe-2601attack-land-1517a.txt, /tmp/worker-probe-2601attack-land-1517b.txt
- /tmp/2601-pages.html (curl output, 9,115 B, Pages 404 record)

## Hard limits honored

Local staging only. No GitHub push, no work-clone git changes, no src/assets/ changes, no clobbering other lanes. No manifest edit. Nothing Tekken-derived or of unclear commercial origin staged for a public-repo push. No payments, no Kaggle notebook/dataset creation, no paid tools. No other batch worked on.
