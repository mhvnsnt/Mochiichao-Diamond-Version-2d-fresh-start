# BATCH 2589 — ATTACK-PUNCH — LAND SUMMARY

- Batch: 2589 ATTACK-PUNCH (settled rotation: 2588 RUN -> 2589 ATTACK-PUNCH -> 2590 DANCE).
- Run start: 2026-11-22 04:24 CST / 10:24 UTC. Run end (land): 2026-11-22 ~04:26 CST / ~10:26 UTC.
- Verdict: LAND PASS.
- Collapse context: no new collapse during this run. Boot btime 1795341058 (Nov 22 09:50:58 UTC, reboot #60, the boot the 2588 run recorded) — UNCHANGED at start and end of this run. Writes FULL-OK throughout (gate probes below). Disk 76% used / 37G free at start and end.
- Slot-number note (firsthand evidence, stated plainly — the parent adjudicates the label): this run lands 2589 ATTACK-PUNCH per the settled rotation (2588 RUN -> 2589 ATTACK-PUNCH -> 2590 DANCE; 2588 land summary §9 names 2589 ATTACK-PUNCH as next). No file was renamed by this run. Frame discrepancy, recorded honestly and NOT resolved by this run: the parent's MEMORY frame lists owed 1 slot (2566 AP) and a next dispatch of "a 2571 AP-label land run → 2566 AP", while the firsthand run chain continues 2578 DANCE -> 2579 GUARD -> 2580 SIT -> 2581 WALK -> 2582 RUN -> 2583 ATTACK-PUNCH -> 2584 DANCE -> 2585 GUARD -> 2586 SIT -> 2587 WALK -> 2588 RUN -> 2589 ATTACK-PUNCH. Per the parent's dispatch this run, the MEMORY-frame owed dispatch is NOT followed — the consecutive firsthand land chain is the settled rotation, verified by the land files themselves. The 2566 AP question is left for the parent to adjudicate — no slot was re-labelled, re-landed, or skipped by this run.
- Prior batch: 2588 RUN LANDED immediately before this dispatch — BATCH-2588-RUN-LAND-SUMMARY.md, verified firsthand by read-back this run (13,965 B, md5 9c78dbac54d09863c41d095cc5d228da). Home BATCH-*-SUMMARY.md count 2,452 before this land -> 2,453 after.
- Duplicate guard: pre-land collision check found NO BATCH-2589* file in the lane home, /tmp, home root, or goal hidden_files (checked at ~10:24 UTC and re-checked immediately before landing, ~10:26 UTC — still clear; the only "2589" hits were this run's own probe/script/bulk files). This run is the first and only 2589 land.

## 1. Gate probes (worker series animw-2589a, firsthand, ~10:24 UTC)
- /tmp create + append: /tmp/animw-2589a.txt — rc=0 / rc=0, tail verified ("animw-2589a gate create 2026-11-22 10:2x UTC worker batch 2589 ATTACK-PUNCH" / "animw-2589a gate append 2026-11-22 10:2x UTC worker batch 2589 ATTACK-PUNCH end").
- Home-root create + append: ~/animw-2589a.txt — rc=0 / rc=0, tail verified.
- Lane-home create + append: ~/workspace/mochiichao-work/western-heart-anims/animw-2589a.txt — rc=0 / rc=0, tail verified.
- Goal hidden_files create + append: ~/workspace/goals/mochiichao-fresh-start-repo/hidden_files/animw-2589a.txt — rc=0 / rc=0, tail verified.
- Bulk write: hidden_files/worker-bulk-2589.txt — exactly 5,500 B, rc=0, md5 23350b3ee6f02028c2d68babc7aa78b9, verified ON DISK with `stat` + `md5sum` (python exact-byte write of 'x' x 5500). Real file on disk, not a memory-only value. (Same md5 as the parent bulk this run — same content, as expected.)
- Parent bulk cross-check (firsthand): hidden_files/parent-bulk-0420.txt — 5,500 B, md5 23350b3ee6f02028c2d68babc7aa78b9 — matches the dispatch value exactly.
- Note: this run's worker probe files are new files (no pre-existing animw-2589a probe file existed on any path before the create — the duplicate guard covered BATCH-2589* and the probe creates found no prior file). Nothing was overwritten. Plain filenames used (animw-2589a.txt, no dotfile/hidden variants), per dispatch.
- Boot at run start: btime 1795341058 — reboot #60, ending the write collapse (same boot the 2588 run recorded). No new reboot.
- No concurrent 2589 worker: no BATCH-2589* file existed on home, /tmp, lane home, or goal hidden_files at the pre-land check (re-checked immediately before landing — still clear).
- Result: FULL-OK. No EDQUOT (Errno 122) anywhere. Post-reboot clearance holding.

## 2. Upstream re-verification (fresh, custom.github-api connector route, ~10:24 UTC)
- Fresh fetch script: wh_batch2589_check_run.py (adapted from wh_batch2588_check_run.py by sed 2588->2589 / 2587->2588 / RUN->ATTACK-PUNCH; the script is kept in the lane home — NOT /tmp, per the post-reboot lesson that /tmp staging is destroyed by reboots). No sed miss in the script (docstring, OUT/PREV/HEAD_OUT paths, and DIFF labels all adapted; verified by grep after adapting — the 5 remaining "2588" strings are legitimate baseline references: docstring, PREV path, DIFF print labels, and the head/PRs comment).
- Fresh upstream JSON saved to hidden_files/wh_batch2589_land_fresh_upstream.json — 9,200 B, md5 624099ffcbf609e540dd7239aad7c87d — entry-level comparison (name/sha/size/type, normalized): ALL 6 DIRS IDENTICAL vs 2588 baseline (upstream JSON md5 624099ff), 0 differences. Fresh JSON md5 is byte-identical to the 2588 baseline file.
  - mhvnsnt/western-heart/anims/show/cape-jones — 13 entries, IDENTICAL.
  - mhvnsnt/western-heart/assets/free-pull-1/cmu-mocap/fighting — 16 entries, IDENTICAL.
  - mhvnsnt/western-heart/game/assets/anim/oss/community — 11 entries, IDENTICAL.
  - mhvnsnt/cape-jones/3d-assets/animation/mocap-cmu — 15 entries, IDENTICAL.
  - mhvnsnt/cape-jones/3d-assets/animation/mocap-sit — 2 entries, IDENTICAL.
  - mhvnsnt/AshLane-prototype/public/motion/ual — 5 entries, IDENTICAL.
- Western-heart main head: 9f65d26a70baacf54125f8509cb3e1031eef0d9c, 2026-11-22T04:49:01Z, "Merge pull request #1831 from mhvnsnt/lane-1d/doa6-ifp-bank — Lane 1D: DOA6 complete animation bank (GTAV06 .ifp packs -> wh-anim/1)". HEAD UNCHANGED vs the 2588 baseline (same sha, same date, same merge). The DOA6 bank is commercial-derived -> RESTRICTED, not a wiring candidate; the 6 candidate dirs are unchanged. No pull from wh-anim/1.
- Open PRs: 47, unchanged vs 2588 baseline (same 47 numbers as a set). Full list saved in hidden_files/wh_batch2589_head_prs.json (761 B, md5 fee4767573c0749e31d92d3654ca1981 — identical bytes to the 2588 baseline file).
- Note: no new upstream file appeared in the 6 candidate dirs, so no new staging pull was needed this run.

## 3. Manifest + staging (firsthand)
- wiring-manifest.json md5: a0ae2efdfd3e18ffa7ce28066f7a1baf — UNCHANGED since 2541, as required. No manifest edit made.
- Staging totals (staging + staging-cape-jones + staging-ual2): 58 files / 115,629,453 B — matches manifest counts exactly (41 + 15 + 2 files; 69,784,272 + 37,930,757 + 7,914,424 bytes).
- Manifest counts (counts block): files_pulled 58, total_bytes 115629453, clips_wired 127, previews_rendered 205 (verified: 205 files under previews/), pending_actions 4. No change. 127 clips with 0 missing staged_path and 0 missing preview; all 127 previews present on disk.
- ATTACK-PUNCH family in the manifest: 10 clips with action == "attack-punch", 10 distinct previews (listed in §5). No batch clip source pull this run: no new upstream file appeared in the 6 candidate dirs, so no new staging was needed; the ATTACK-PUNCH family sources are already staged from earlier batches (Quaternius glTF library + CMU BVH 14_01/143_23/135_09/144_13/144_20/17_10 + UAL FBX joint renders).
- Reference cross-check: BATCH-2583-ATTACK-PUNCH-LAND-SUMMARY.md (the prior ATTACK-PUNCH batch) agrees with this run's own fresh loader run below — not trusted on the reference alone. All 10 preview md5s/sizes in §5 match the 2583 values exactly (0 changes).

## 4. Loader check (firsthand, bun, exit 0)
- Script: wh_batch2589_land_loader_check.mts (adapted from the 2588 script by sed 2588->2589 / 2587->2588 / RUN->ATTACK-PUNCH; the header comment was corrected by direct edit to "Resolves attack-punch + ..." before running — the stale "run" header inherited from 2588 was fixed this run, not carried forward; the check list itself was verified after adapting — attack-punch is the REQUIRED resolution and run is still checked as a spot-check; no duplicate family-name entry). Log: wh_batch2589_land_loader_check.log (4,055 B). Exit code: 0.
- clips: 127, actions human-player: 87.
- attack-punch => quat-attack-punch | Punch_Jab | frames 0-20 | verified-direct-preview | previews/attack-punch-quaternius.png | staging/assets/free-pull-1/quaternius/gltf-animations/glTF/AnimationLibrary_Godot_Standard.gltf — REQUIRED resolution, CONFIRMED.
- pendingReason attack-punch => null — REQUIRED, CONFIRMED.
- Spot-checks (all match 2588 exactly):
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

## 5. Eye-check — ATTACK-PUNCH family, 10 clips / 10 distinct previews viewed firsthand
Each image looked at firsthand this run (no PASS from md5 alone). All 10 md5s/sizes match the 2583 cross-check values exactly (0 changes):
1. previews/attack-punch-quaternius.png — md5 9060908c6e8981d004c52834b6462d5e, 378,725 B — PASS. Orange mannequin, fists up in a boxing guard/punch-ready stance, one fist forward.
2. previews/attack-punch.png — md5 538fcd1ef664e4c1f35312a810255c8a, 350,582 B — PASS. Grey stick figure, one arm extended forward horizontally, other arm tucked: clear punch extension.
3. previews/b3-quat-Punch_Cross.png — md5 d622a3cc78bf818cbfb046ac2beef7de, 381,002 B — PASS. Orange mannequin, right arm extended in a cross, left fist at chin.
4. previews/b2-punch-1710-2160.png — md5 49b790606472de8de8c857fc2f4b6892, 343,133 B — HONEST NOTE (re-checked, confirms the 2571/2577/2583 note): boxing footwork/transition frame in CMU 17_10 — both arms out to the sides, one leg raised, NOT a punch extension. Family member (transition within the punch take), does not block the batch.
5. previews/b2-punch-14323-227.png — md5 06d565c0c589de4ffe23ad5d87892904, 340,208 B — PASS. Grey stick figure, one arm extended forward, other arm bent at the face (guard).
6. previews/b2-punch-13509-984.png — md5 879f07c38b584e19d42a6b62fc1a56cd, 343,370 B — PASS with note (confirms the 2583 note): chamber/transition frame — arms folded across the torso, mid-combination, not a full extension.
7. previews/b4-cmu-14420-971-side.png — md5 5940f9111e42bafdb60eb8a361299db1, 332,976 B — PASS. Side view, one arm extended forward horizontally, other arm up near the face: jab/cross.
8. previews/b4-cmu-14413-855-side.png — md5 fe42a03084be2044ba770f89dfee41ca, 331,187 B — PASS. Side view, clear punch extension, other arm bent up.
9. previews/b3-fbxjoint-14420-308-side.png — md5 58ee16857217d31af833a87e89760cbc, 339,980 B — PASS. Side view, crouched stance, one arm extended forward, other hand near the face.
10. previews/b3-fbxjoint-144_13-311.png — md5 3a58db66ac3fd476ed8b8a464e521ece, 346,847 B — PASS. Crouched punch frame, arm extended forward, other arm up at the face.
- Eye-check: 10/10 viewed firsthand, 8 clear PASS + 2 honest notes (1710 transition, 13509 chamber — both known family members, neither blocks).
- Contrast check (firsthand): the punch frames show an extended arm and/or guard + punch, clearly distinct from idle (standing upright, feet planted, arms down), walk (upright mid-stride, no forward pitch), run (forward-leaning sprint stride), sit (hips low, knees bent ~90°, seated), guard (fists raised, staggered stance), and dance (raised-arm flourish/step). Contrast previews md5-checked this run against known values: walk 2cadfb9a, idle 7805f8f2, run 448f38ba (all match 2583); sit e2b5b39e, guard 572dbcce, dance 8605a798 (dance matches the 2567 DANCE eyes value). Contrast confirmed.

## 6. Sprite-run record + live Pages (firsthand)
- Sprite-run record: grep -c "2589" in ~/workspace/mochiichao-work/sprite-art-lane-log.md returns 0 (grep exit 1) — no batch-2589 sprite-run record exists; absence inspected explicitly, not assumed.
- Live Pages: curl https://mhvnsnt.github.io/Mochiichao-Diamond-Version-2d-fresh-start/ firsthand — HTTP 404, 9,115 B ("Site not found", GitHub Pages). Expected standing blocker; no republish attempted — not this run's job.

## 7. Verification
- Gate probes: FULL-OK all four paths + 5,500 B bulk md5 23350b3ee6f02028c2d68babc7aa78b9, verified on disk. Parent bulk cross-check md5 23350b3ee6f02028c2d68babc7aa78b9 matches dispatch. Boot unchanged (1795341058). No new collapse during this run.
- Upstream: ALL 6 candidate dirs IDENTICAL vs 2588 baseline; western-heart head 9f65d26a70baacf54125f8509cb3e1031eef0d9c unchanged; open PRs 47 unchanged.
- Manifest: md5 a0ae2efdfd3e18ffa7ce28066f7a1baf unchanged; staging 58 files / 115,629,453 B matches.
- Loader: bun exit 0; attack-punch => quat-attack-punch | Punch_Jab | frames 0-20 | verified-direct-preview | previews/attack-punch-quaternius.png CONFIRMED; all 10 spot-checks match 2588.
- Eye-check: 10/10 viewed firsthand, 8 clear PASS + 2 honest notes (1710 transition, 13509 chamber), md5s/sizes match the 2583 cross-check exactly.
- Live Pages: HTTP 404 (standing blocker, expected).

## 8. End probes + boot check + size/md5
- End probe appends (worker series animw-2589a, ~10:26 UTC): /tmp, home-root, lane-home, and goal hidden_files appends rc=0, tails verified.
- Boot: btime 1795341058 — UNCHANGED during this run. No new collapse during this run.
- Disk: 76% used / 37G free at end. No EDQUOT during this run.
- Landed: BATCH-2589-ATTACK-PUNCH-LAND-SUMMARY.md in the lane home (this file). Size + md5 verified after writing by read-back (final values in the worker's report to the parent).
- Home BATCH-*-SUMMARY.md count: 2,452 -> 2,453.

## 9. Next batch
- Next batch: 2590 DANCE (settled rotation: 2589 ATTACK-PUNCH -> 2590 DANCE -> 2591 GUARD). Fresh re-run from sources — never copy-backs from destroyed /tmp records.

## Files produced / touched this run (lane home, unless noted)
- wh_batch2589_check_run.py (new, adapted from 2588 script)
- wh_batch2589_land_loader_check.mts (new, adapted from 2588 script; header comment fixed)
- wh_batch2589_land_loader_check.log (new, bun exit 0, 4,055 B)
- BATCH-2589-ATTACK-PUNCH-LAND-SUMMARY.md (this file — landed)
- Goal hidden_files/wh_batch2589_land_fresh_upstream.json (new, 9,200 B, md5 624099ffcbf609e540dd7239aad7c87d)
- Goal hidden_files/wh_batch2589_head_prs.json (new, 761 B, md5 fee4767573c0749e31d92d3654ca1981)
- Goal hidden_files/worker-bulk-2589.txt (new, 5,500 B, md5 23350b3ee6f02028c2d68babc7aa78b9)
- Gate probe files: /tmp/animw-2589a.txt, ~/animw-2589a.txt, lane-home animw-2589a.txt, hidden_files/animw-2589a.txt

## Hard limits honored
Local staging only. No GitHub push, no work-clone git changes, no src/assets/ changes, no clobbering other lanes. No manifest edit. No wh-anim/1 pull (DOA6 restricted). Nothing Tekken-derived or of unclear commercial origin staged for a public-repo push. No payments, no Kaggle notebook/dataset creation, no paid tools. No other batch worked on.
