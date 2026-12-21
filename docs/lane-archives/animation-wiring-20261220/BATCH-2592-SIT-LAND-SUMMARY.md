# BATCH 2592 — SIT — LAND SUMMARY

- Batch: 2592 SIT (settled rotation: 2591 GUARD -> 2592 SIT -> 2593 WALK).
- Run start: 2026-11-22 06:02 CST / 12:02 UTC. Run end (land): 2026-11-22 ~06:04 CST / ~12:04 UTC.
- Verdict: LAND PASS.
- Collapse context: post-clearance run. The VM rebooted at btime 1795348314 (2026-11-22 11:51:54 UTC, reboot #61), clearing the EDQUOT collapse (event 58). Boot btime 1795348314 — UNCHANGED at start and end of this run. Writes FULL-OK throughout (gate probes below). Disk 76% used / 37G free at start and end.
- Slot-number note (firsthand evidence, stated plainly — the parent adjudicates the label): this run lands 2592 SIT per the settled rotation (2590 DANCE -> 2591 GUARD -> 2592 SIT; 2591 land summary §9 names 2592 SIT as next). No file was renamed by this run. Frame discrepancy, recorded honestly and NOT resolved by this run: the parent's MEMORY frame lists owed 1 slot (2566 AP) and a next dispatch of "a 2571 AP-label land run → 2566 AP", while the firsthand run chain continues 2578 DANCE -> 2579 GUARD -> 2580 SIT -> 2581 WALK -> 2582 RUN -> 2583 ATTACK-PUNCH -> 2584 DANCE -> 2585 GUARD -> 2586 SIT -> 2587 WALK -> 2588 RUN -> 2589 ATTACK-PUNCH -> 2590 DANCE -> 2591 GUARD -> 2592 SIT. Per the parent's dispatch this run, the MEMORY-frame owed dispatch is NOT followed — the consecutive firsthand land chain is the settled rotation, verified by the land files themselves. The 2566 AP question is left for the parent to adjudicate — no slot was re-labelled, re-landed, or skipped by this run.
- Prior batch: 2591 GUARD LANDED immediately before this dispatch — BATCH-2591-GUARD-LAND-SUMMARY.md, verified firsthand by read-back this run (16,589 B, md5 a1ae8debe1ba82636b63654d358ae4a3). Home BATCH-*-SUMMARY.md count 2,455 before this land -> 2,456 after.
- Duplicate guard: pre-land collision check found NO BATCH-2592* file in the lane home, /tmp, home root, or goal hidden_files (checked at ~12:02 UTC and re-checked immediately before landing, ~12:04 UTC — still clear; the only 2592-named files present were this run's own probe files and the parent's probe/bulk files). This run is the first and only 2592 land.

## 1. Gate probes (worker series animw-2592sit-0600, firsthand, ~12:02 UTC)
- Lane-home create + append: ~/workspace/mochiichao-work/western-heart-anims/animw-2592sit-0600a.txt — rc=0 / rc=0, tail verified ("PROBE animw-2592sit-0600a create" / "PROBE animw-2592sit-0600a append"), md5 b88fe1ec941c6f44e239c51d6c2af73a.
- /tmp create + append: /tmp/animw-2592sit-0600b.txt — rc=0 / rc=0, tail verified ("PROBE animw-2592sit-0600b create" / "PROBE animw-2592sit-0600b append"), md5 bbdc9a50ede94cfd48582396e3b69fa9.
- Bulk write: hidden_files/worker-bulk-2592.txt — exactly 5,500 B, rc=0, md5 23350b3ee6f02028c2d68babc7aa78b9, verified ON DISK with `stat` + `md5sum` (python exact-byte write of 'x' x 5500). Real file on disk, not a memory-only value. (Same md5 as the parent bulk this run — same content, as expected.)
- Parent bulk cross-check (firsthand): hidden_files/parent-bulk-2592.txt — 5,500 B, md5 23350b3ee6f02028c2d68babc7aa78b9 — matches the dispatch value exactly.
- Parent probes cross-check (firsthand): hidden_files/parent-probe-2592a.txt (54 B, tails "probe-2592a run 06:00 CST parent gate" / "append-2592a ok") and parent-probe-2592b.txt (80 B, tails "probe-2592b create 2026-11-22T11:56:14Z" / "probe-2592b append 2026-11-22T11:56:14Z") — both present, consistent with the dispatch gate values (md5s 6af6f682d6df47c53f17583da6e36d5d / 62f7e503fd0ae8f330739ab824668d82 as dispatched).
- Note: this run's worker probe files are new files (no pre-existing animw-2592sit-0600 probe file existed on either path before the create). Nothing was overwritten. Plain filenames used (animw-2592sit-0600a.txt / animw-2592sit-0600b.txt, no dotfile/hidden variants), per dispatch.
- Boot at run start: btime 1795348314 — the post-collapse reboot #61 (2026-11-22 11:51:54 UTC). No new reboot.
- No concurrent 2592 worker: no BATCH-2592* file existed on home, /tmp, lane home, or goal hidden_files at the pre-land check (re-checked immediately before landing — still clear).
- Result: FULL-OK. No EDQUOT (Errno 122) anywhere. Post-reboot clearance holding.

## 2. Upstream re-verification (fresh, custom.github-api connector route, ~12:03 UTC)
- Fresh fetch script: wh_batch2592_check_run.py (adapted from wh_batch2591_check_run.py by sed 2591->2592 / 2590->2591 / GUARD->SIT in the docstring / reboot #60->#61; the script is kept in the lane home — NOT /tmp, per the post-reboot lesson that /tmp staging is destroyed by reboots). No sed miss in the script (docstring, OUT/PREV/HEAD_OUT paths, and DIFF labels all adapted; verified by grep after adapting).
- Fresh upstream JSON saved to hidden_files/wh_batch2592_land_fresh_upstream.json — 9,200 B, md5 624099ffcbf609e540dd7239aad7c87d — entry-level comparison (name/sha/size/type, normalized): ALL 6 DIRS IDENTICAL vs 2591 baseline (upstream JSON md5 624099ff), 0 differences. Fresh JSON md5 is byte-identical to the 2591 baseline file.
  - mhvnsnt/western-heart/anims/show/cape-jones — 13 entries, IDENTICAL.
  - mhvnsnt/western-heart/assets/free-pull-1/cmu-mocap/fighting — 16 entries, IDENTICAL.
  - mhvnsnt/western-heart/game/assets/anim/oss/community — 11 entries, IDENTICAL.
  - mhvnsnt/cape-jones/3d-assets/animation/mocap-cmu — 15 entries, IDENTICAL.
  - mhvnsnt/cape-jones/3d-assets/animation/mocap-sit — 2 entries, IDENTICAL.
  - mhvnsnt/AshLane-prototype/public/motion/ual — 5 entries, IDENTICAL.
- Western-heart main head: 9f65d26a70baacf54125f8509cb3e1031eef0d9c, 2026-11-22T04:49:01Z, "Merge pull request #1831 from mhvnsnt/lane-1d/doa6-ifp-bank — Lane 1D: DOA6 complete animation bank (GTAV06 .ifp packs -> wh-anim/1)". HEAD UNCHANGED vs the 2591 baseline (same sha, same date, same merge). The DOA6 bank is commercial-derived -> RESTRICTED, not a wiring candidate; the 6 candidate dirs are unchanged. No pull from wh-anim/1.
- Open PRs: 47, unchanged vs 2591 baseline (same 47 numbers as a set). Full list saved in hidden_files/wh_batch2592_head_prs.json (761 B, md5 fee4767573c0749e31d92d3654ca1981 — identical bytes to the 2591 baseline file).
- Note: no new upstream file appeared in the 6 candidate dirs, so no new staging pull was needed this run.

## 3. Manifest + staging (firsthand)
- wiring-manifest.json md5: a0ae2efdfd3e18ffa7ce28066f7a1baf — UNCHANGED since 2541, as required. No manifest edit made.
- Staging totals (staging + staging-cape-jones + staging-ual2): 58 files / 115,629,453 B — matches manifest counts exactly (41 + 15 + 2 files; 69,784,272 + 37,930,757 + 7,914,424 bytes).
- Manifest counts (counts block): files_pulled 58, total_bytes 115629453, clips_wired 127, previews_rendered 205 (verified: 205 files under previews/), pending_actions 4. No change. 127 clips with 0 missing staged_path and 0 missing preview; all 127 previews present on disk.
- SIT family in the manifest: 8 clips (quat-sit, quat-sit-enter, quat-sit-exit, quat-talk-seated, cj-sit-13-05, cj-sit-stand-13-01, cj-sit-stand-13-29, cj-sit-couch-113-15). No batch clip source pull this run: no new upstream file appeared in the 6 candidate dirs, so no new staging was needed; the SIT family sources are already staged from earlier batches (Quaternius glTF + CMU 13_05 / 13_01 / 13_29 BVHs + 113_15 FBX).
- Batch clip sources on disk (sizes match the 2580/2586 runs exactly):
  - staging/assets/free-pull-1/quaternius/gltf-animations/glTF/AnimationLibrary_Godot_Standard.gltf, 2,459,987 B.
  - staging-cape-jones/3d-assets/animation/mocap-cmu/13_05.bvh, 3,335,785 B.
  - staging-cape-jones/3d-assets/animation/mocap-cmu/13_01.bvh, 1,747,390 B.
  - staging-cape-jones/3d-assets/animation/mocap-cmu/13_29.bvh, 3,450,144 B.
  - staging-cape-jones/3d-assets/animation/mocap-sit/113_15.fbx, 190,492 B.
- Reference cross-check: BATCH-2586-SIT-LAND-SUMMARY.md (loader sit => quat-sit, frames 0-40, preview sit.png; eye-check 8/8) agrees with this run's own fresh loader run below — not trusted on the reference alone. All 8 manifest-clip preview md5s/sizes in §5 match the 2586 values exactly (0 changes).

## 4. Loader check (firsthand, bun, exit 0)
- Script: wh_batch2592_land_loader_check.mts (adapted from the 2591 script by sed 2591->2592; the check list was explicitly verified after adapting — sit appears exactly once as the REQUIRED resolution and guard is still checked as a spot-check; no duplicate family-name entry). Sed artifact found and fixed by hand: the header comment still read "Batch 2592 GUARD land run" after the sed (the loader script's header had no 2591 token to catch GUARD); fixed to "Batch 2592 SIT land run" before running, and the "Resolves dance" header line was corrected to "Resolves sit". Log: wh_batch2592_land_loader_check.log (4,055 B). Exit code: 0.
- clips: 127, actions human-player: 87.
- sit => quat-sit | Sitting_Idle_Loop | frames 0-40 | verified-direct-preview | previews/sit.png | staging/assets/free-pull-1/quaternius/gltf-animations/glTF/AnimationLibrary_Godot_Standard.gltf — REQUIRED resolution, CONFIRMED.
- pendingReason sit => null — REQUIRED, CONFIRMED.
- Spot-checks (all match 2591 exactly):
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

## 5. Eye-check — SIT family, 8 preview files viewed firsthand
The manifest registers 8 SIT-family clips (actions sit / sit-enter / sit-exit / sit-couch, plus quat-talk-seated filed under action "talk" — the 2574 correction, applied here from the start). All 8 md5s/sizes match the 2574/2580/2586 cross-check values exactly (0 changes):
1. previews/sit.png — md5 e2b5b39e92410ad78d3176a8ed98d044, 391,031 B — PASS. Orange mannequin seated, knees bent ~90°, hands resting on the knees, feet flat on the floor. Unmistakably a seated idle, not standing (hips low, knees bent) and not a transition (upright, hands settled).
2. previews/b3-quat-Sitting_Enter.png — md5 41c1303f03d81eb2e35b836ad5e67603, 392,763 B — PASS. Orange mannequin bent forward, knees bent, lowering toward a seat, hands near the knees — a sit-down transition, distinct from the upright seated idle.
3. previews/b3-quat-Sitting_Exit.png — md5 d871814d175dc0461d7ed4628c179c57, 391,050 B — PASS. Orange mannequin bent forward, knees bent, hands near the knees, rising from the seat — a stand-up transition. Honest note (same as 2574/2580/2586): enter and exit previews are visually near-identical at these single frames (both show the bent-forward mid-transition pose); they are distinct clips (Sitting_Enter frames 0-31 vs Sitting_Exit frames 0-24) and both read as transitions, not as the seated idle.
4. previews/b3-quat-Sitting_Talking_Loop.png — md5 da83037610ddfea160d4a25322257344, 390,408 B — PASS. Orange mannequin seated, knees bent ~90°, feet flat, hands raised in front in a talking gesture — unmistakably seated while talking, distinct from the standing talk loop (upright, arms down at sides) and from the seated idle (hands resting on knees).
5. previews/b5-sit-1305-2501-side.png — md5 0d80b1223d095039c203291bd270aa94, 332,815 B — PASS. Grey FK stick figure, side view: seated pose, hips low, knees bent, one leg extended forward/down, torso upright. Clearly seated.
6. previews/b5-sitstand-1301-951-side.png — md5 d45fae451c07e3deb943f3d33e9ab249, 336,021 B — PASS. Grey FK stick figure, side view: torso leaning forward, knees deeply bent, hips low, arms hanging — a mid-rise from seated, i.e. a sit-stand transition.
7. previews/b5-sitstand-1329-3951-side.png — md5 af57fe7f55ff8c25fc36d88d6de4acfd, 336,342 B — PASS with honest note (same as 2574/2580/2586). Grey FK stick figure: the pose reads as reclined/seated with legs extended forward horizontally and torso tilted back — a seated phase of the 13_29 sit-stand take, not a standing pose. The stick render is hard to parse at this frame, so this is the weakest read of the eight; it is still a seated/reclined posture, distinct from walk/run/idle/attack.
8. previews/b6-sitcouch-11315-106-side.png — md5 3019183259b893c27bd6a7673acab420, 335,395 B — PASS. Grey FK stick figure, side view: unmistakably seated in a chair — torso upright, thighs horizontal, shins vertical, feet flat, hands together in the lap.
- Contrast check (firsthand): SIT previews show seated or sit-transition poses (hips low, knees bent, thighs near-horizontal), clearly distinct from walk (mid-stride, one foot off floor), idle (standing upright, arms down), run (airborne sprint lean), guard (fists raised, staggered stance, viewed in the 2591 run), and dance (raised-arm flourish/step, viewed in the 2590 run). Contrast previews md5-checked this run against known values: walk 2cadfb9a, idle 7805f8f2, run 448f38ba, dance 8605a798, attack-punch 9060908c (all match 2591).
- Eye-check: 8/8 viewed firsthand, all PASS.

## 6. Sprite-run record + live Pages (firsthand)
- Sprite-run record: grep -c "2592" in ~/workspace/mochiichao-work/sprite-art-lane-log.md returns 0 (grep exit 1) — no batch-2592 sprite-run record exists; absence inspected explicitly, not assumed.
- Live Pages: curl https://mhvnsnt.github.io/Mochiichao-Diamond-Version-2d-fresh-start/ firsthand — HTTP 404, 9,115 B ("Site not found", GitHub Pages). Expected standing blocker; no republish attempted — not this run's job.

## 7. Verification
- Gate probes: FULL-OK both paths (lane home + /tmp) + 5,500 B bulk md5 23350b3ee6f02028c2d68babc7aa78b9, verified on disk. Parent bulk cross-check md5 23350b3ee6f02028c2d68babc7aa78b9 matches dispatch. Boot unchanged (1795348314). No new collapse during this run.
- Upstream: ALL 6 candidate dirs IDENTICAL vs 2591 baseline; western-heart head 9f65d26a70baacf54125f8509cb3e1031eef0d9c unchanged; open PRs 47 unchanged.
- Manifest: md5 a0ae2efdfd3e18ffa7ce28066f7a1baf unchanged; staging 58 files / 115,629,453 B matches.
- Loader: bun exit 0; sit => quat-sit | Sitting_Idle_Loop | frames 0-40 | verified-direct-preview | previews/sit.png CONFIRMED; pendingReason null; all 10 spot-checks match 2591.
- Eye-check: 8/8 viewed firsthand, all PASS, md5s/sizes match the 2574/2580/2586 cross-check exactly.
- Live Pages: HTTP 404 (standing blocker, expected).

## 8. End probes + boot check + size/md5
- End probe appends (worker series animw-2592sit-0600, ~12:04 UTC): lane-home and /tmp appends rc=0, tails verified (see worker report for md5s).
- Boot: btime 1795348314 — UNCHANGED during this run. No new collapse during this run.
- Disk: 76% used / 37G free at end. No EDQUOT during this run.
- Landed: BATCH-2592-SIT-LAND-SUMMARY.md in the lane home (this file). Size + md5 verified after writing by read-back (final values in the worker's report to the parent).
- Home BATCH-*-SUMMARY.md count: 2,455 -> 2,456.

## 9. Next batch
- Next batch: 2593 WALK (settled rotation: 2592 SIT -> 2593 WALK -> 2594 RUN). Fresh re-run from sources — never copy-backs from destroyed /tmp records.

## Files produced / touched this run (lane home, unless noted)
- wh_batch2592_check_run.py (new, adapted from 2591 script)
- wh_batch2592_land_loader_check.mts (new, adapted from 2591 script; GUARD header sed artifact fixed by hand)
- wh_batch2592_land_loader_check.log (new, bun exit 0, 4,055 B)
- BATCH-2592-SIT-LAND-SUMMARY.md (this file — landed)
- Goal hidden_files/wh_batch2592_land_fresh_upstream.json (new, 9,200 B, md5 624099ffcbf609e540dd7239aad7c87d)
- Goal hidden_files/wh_batch2592_head_prs.json (new, 761 B, md5 fee4767573c0749e31d92d3654ca1981)
- Goal hidden_files/worker-bulk-2592.txt (new, 5,500 B, md5 23350b3ee6f02028c2d68babc7aa78b9)
- Gate probe files: lane-home animw-2592sit-0600a.txt, /tmp/animw-2592sit-0600b.txt

## Hard limits honored
Local staging only. No GitHub push, no work-clone git changes, no src/assets/ changes, no clobbering other lanes. No manifest edit. No wh-anim/1 pull (DOA6 restricted). Nothing Tekken-derived or of unclear commercial origin staged for a public-repo push. No payments, no Kaggle notebook/dataset creation, no paid tools. No other batch worked on.
