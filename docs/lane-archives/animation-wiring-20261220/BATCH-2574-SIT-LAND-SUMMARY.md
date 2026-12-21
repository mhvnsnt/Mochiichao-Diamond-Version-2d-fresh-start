# BATCH 2574 — SIT — LAND SUMMARY

- Batch: 2574 SIT (settled rotation: 2573 GUARD -> 2574 SIT -> 2575 WALK).
- Run start: 2026-11-21 23:17 CST / 05:17 UTC. Run end (land): 2026-11-21 ~23:24 CST / ~05:24 UTC.
- Verdict: LAND PASS.
- Collapse context: no new collapse during this run. Boot Nov 22 04:42 UTC (reboot #57, ending collapse event 58), unchanged at start and end. Clearance gate-verified firsthand by this run's own probes below (animw-2574a FULL-OK all four paths + 5,500 B bulk, verified on disk). Disk 76% used / 37G free at start and end.
- Slot-number note (firsthand evidence, stated plainly — the parent adjudicates the label): this run lands 2574 SIT per the settled 7-cycle rotation (2571 ATTACK-PUNCH, 2572 DANCE, 2573 GUARD landed immediately before this dispatch; chain 2483-2573 = 91/91 = 100% LANDED per the parent's handoff verification) and the 2573 land summary's "Next batch: 2574 SIT". No file was renamed by this run.
- Prior batch: 2573 GUARD LANDED immediately before this dispatch — BATCH-2573-GUARD-LAND-SUMMARY.md, 11,009 B, md5 ee237b3c3d9aeb976c5e6eca86ea1b73, verified firsthand by read-back this run. Home BATCH-*-SUMMARY.md count 2,437 before this land -> 2,438 after.

## 1. Gate probes (worker series animw-2574a, firsthand, ~05:17 UTC)
- /tmp create + append: /tmp/animw-2574a.txt — rc=0 / rc=0, tail verified ("animw-2574a gate /tmp append 2026-11-22T05:17Z").
- Home-root create + append: ~/animw-2574a.txt — rc=0 / rc=0, tail verified.
- Lane-home create + append: ~/workspace/mochiichao-work/western-heart-anims/animw-2574a.txt — rc=0 / rc=0, tail verified.
- Goal hidden_files create + append: ~/workspace/goals/mochiichao-fresh-start-repo/hidden_files/animw-2574a.txt — rc=0 / rc=0, tail verified.
- Bulk write: hidden_files/worker-bulk-2574.txt — exactly 5,500 B, rc=0, md5 4d7369bf5176fd1ae39bb78d2f56c7e7, verified ON DISK with `ls -l` + `md5sum` + `wc -c` (python exact-byte write). Real file on disk, not a memory-only value. (md5 matches the 2573 bulk because both runs wrote 'X' x 5500; the gate is exact 5,500 bytes verified on disk, which is met.)
- Boot at run start: `who -b` Nov 22 04:42 UTC — reboot #57, ending collapse event 58.
- No concurrent 2574 worker: no BATCH-2574* file existed on home, /tmp, or lane home at pre-land check; the 2573 worker finished 05:13 UTC.
- Result: FULL-OK. No EDQUOT (Errno 122) anywhere. Event-58 clearance holding.

## 2. Upstream re-verification (fresh, custom.github-api connector route, ~05:18 UTC)
- Fresh fetch script: wh_batch2574_check_run.py (adapted from wh_batch2573_check_run.py by sed 2573->2574 / 2572->2573; no path fix needed this run — PREV resolved to the real 2573 baseline on first run). The script is kept in the lane home — NOT /tmp, per the post-reboot lesson that /tmp staging is destroyed by reboots.
- Fresh upstream JSON saved to hidden_files/wh_batch2574_land_fresh_upstream.json — md5 624099ffcbf609e540dd7239aad7c87d — IDENTICAL md5 to the 2573 baseline file (same serialization, same live data). Entry-level comparison (name/sha/size/type, normalized): ALL 6 DIRS IDENTICAL vs 2573, 0 differences.
  - mhvnsnt/western-heart/anims/show/cape-jones — 13 entries, IDENTICAL.
  - mhvnsnt/western-heart/assets/free-pull-1/cmu-mocap/fighting — 16 entries, IDENTICAL.
  - mhvnsnt/western-heart/game/assets/anim/oss/community — 11 entries, IDENTICAL.
  - mhvnsnt/cape-jones/3d-assets/animation/mocap-cmu — 15 entries, IDENTICAL.
  - mhvnsnt/cape-jones/3d-assets/animation/mocap-sit — 2 entries, IDENTICAL.
  - mhvnsnt/AshLane-prototype/public/motion/ual — 5 entries, IDENTICAL.
- Western-heart main head: 9f65d26a70baacf54125f8509cb3e1031eef0d9c, 2026-11-22T04:49:01Z, "Merge pull request #1831 from mhvnsnt/lane-1d/doa6-ifp-bank — Lane 1D: DOA6 complete animation bank (GTAV06 .ifp packs -> wh-anim/1)". HEAD UNCHANGED vs the 2573 baseline (same sha, same date, same merge). The DOA6 bank is commercial-derived -> RESTRICTED, not a wiring candidate; the 6 candidate dirs are unchanged. No pull from wh-anim/1.
- Open PRs: 47, unchanged vs 2573 baseline (same 47 numbers as a set; the 2573 file stored them in descending API order, this run's file stores them sorted ascending — set comparison shows 0 added, 0 removed). Full list saved in hidden_files/wh_batch2574_head_prs.json.
- Note: the 2573 baseline's head/PR block is preserved in wh_batch2573_land_fresh_upstream.json + wh_batch2573_head_prs.json for the next run's comparison.

## 3. Manifest + staging (firsthand)
- wiring-manifest.json md5: a0ae2efdfd3e18ffa7ce28066f7a1baf — UNCHANGED since 2541, as required. No manifest edit made.
- Staging totals (staging + staging-cape-jones + staging-ual2): 58 files / 115,629,453 B — matches manifest counts exactly.
- Manifest counts: clips_wired 127, previews_rendered 205 (verified: 205 files under previews/), pending_actions 4. No change. 127 clips with 0 missing staged_path and 0 missing preview; all 127 previews present on disk.
- No batch clip source pull this run: no new upstream file appeared in the 6 candidate dirs, so no new staging was needed; the SIT family sources are already staged from earlier batches (Quaternius glTF library + cape-jones CMU BVHs 13_05 / 13_01 / 13_29 / 113_15).

## 4. Loader check (firsthand, bun, exit 0)
- Script: wh_batch2574_land_loader_check.mts (adapted from the 2573 script by sed 2573->2574 / GUARD->SIT in the header; the check list was explicitly verified after adapting — sit appears as REQUIRED and guard is still checked; no duplicate family-name entry). Log: wh_batch2574_land_loader_check.log. Exit code: 0.
- clips: 127, actions human-player: 87.
- sit => quat-sit | Sitting_Idle_Loop | frames 0-40 | verified-direct-preview | previews/sit.png | staging/assets/free-pull-1/quaternius/gltf-animations/glTF/AnimationLibrary_Godot_Standard.gltf — REQUIRED resolution, CONFIRMED.
- pendingReason sit => null — REQUIRED, CONFIRMED.
- Spot-checks (all match 2573 exactly):
  - run => quat-run | Sprint_Loop | frames 0-16 | verified-direct-preview | previews/run.png
  - walk => quat-walk | Walk_Loop | frames 0-32 | verified-direct-preview | previews/walk.png
  - idle => quat-idle | Idle_Loop | frames 0-60 | verified-direct-preview | previews/idle.png
  - guard => cmu-guard-13-17 | 13_17 (Boxing) TRIMMED guard hold | frames 3176-3296 TRIM (preview 3236) | verified-direct-preview | previews/b2-guard-1317-3236.png
  - dance => cmu-dance-lambada | cmu_55_02_lambada_loop | frames 1-72 | verified-direct-preview | previews/b2-dance-lambada-36.png
  - attack-punch => quat-attack-punch | Punch_Jab | frames 0-20 | verified-direct-preview | previews/attack-punch-quaternius.png
  - sit-enter => quat-sit-enter | Sitting_Enter | frames 0-31 | verified-direct-preview | previews/b3-quat-Sitting_Enter.png
  - sit-exit => quat-sit-exit | Sitting_Exit | frames 0-24 | verified-direct-preview | previews/b3-quat-Sitting_Exit.png
  - talk => quat-talk | Idle_Talking_Loop | frames 0-70 | verified-direct-preview | previews/talk.png
  - intro => null (pending reason present, intro unwired — no segment invented); attack-kick => null.

## 5. Eye-check (firsthand, looked at each image — no PASS claimed from md5 alone)
- SIT family in the manifest (actions sit / sit-enter / sit-exit / sit-couch): 7 clips, 7 distinct previews, all present on disk. All 7 viewed this run. All md5/size values verified on disk.
- previews/sit.png — md5 e2b5b39e92410ad78d3176a8ed98d044, 391,031 B — PASS. Orange mannequin seated, knees bent ~90°, hands resting on the knees, feet flat on the floor. Unmistakably a seated idle, not standing (hips low, knees bent) and not a transition (upright, hands settled).
- previews/b3-quat-Sitting_Enter.png — md5 41c1303f03d81eb2e35b836ad5e67603, 392,763 B — PASS. Orange mannequin bent forward, knees bent, lowering toward a seat, hands near the knees — a sit-down transition, distinct from the upright seated idle.
- previews/b3-quat-Sitting_Exit.png — md5 d871814d175dc0461d7ed4628c179c57, 391,050 B — PASS. Orange mannequin bent forward, knees bent, hands near the knees, rising from the seat — a stand-up transition. Honest note: enter and exit previews are visually near-identical at these single frames (both show the bent-forward mid-transition pose); they are distinct clips (Sitting_Enter frames 0-31 vs Sitting_Exit frames 0-24) and both read as transitions, not as the seated idle.
- previews/b5-sit-1305-2501-side.png — md5 0d80b1223d095039c203291bd270aa94, 332,815 B — PASS. Grey FK stick figure, side view: seated pose, hips low, knees bent, one leg extended forward/down, torso upright. Clearly seated.
- previews/b5-sitstand-1301-951-side.png — md5 d45fae451c07e3deb943f3d33e9ab249, 336,021 B — PASS. Grey FK stick figure, side view: torso leaning forward, knees deeply bent, hips low, arms hanging — a mid-rise from seated, i.e. a sit-stand transition.
- previews/b5-sitstand-1329-3951-side.png — md5 af57fe7f55ff8c25fc36d88d6de4acfd, 336,342 B — PASS with honest note. Grey FK stick figure: the pose reads as reclined/seated with legs extended forward horizontally and torso tilted back — a seated phase of the 13_29 sit-stand take, not a standing pose. The stick render is hard to parse at this frame, so this is the weakest read of the seven; it is still a seated/reclined posture, distinct from walk/run/idle/attack.
- previews/b6-sitcouch-11315-106-side.png — md5 3019183259b893c27bd6a7673acab420, 335,395 B — PASS. Grey FK stick figure, side view: unmistakably seated in a chair — torso upright, thighs horizontal, shins vertical, feet flat, hands together in the lap.
- SIT-family eye-check: 7/7 manifest previews PASS.
- Contrast check (firsthand): SIT previews show seated or sit-transition poses (hips low, knees bent, thighs near-horizontal), clearly distinct from walk (mid-stride, one foot off floor), idle (standing upright, arms down), run (airborne sprint lean), guard (fists raised, staggered stance, viewed in the 2573 run), and dance (raised-arm flourish/step, viewed in the 2572 run).

## 5A. Correction (appended ~05:28 UTC, same run — count fix, not a rewrite)
- The "7/7" count above was WRONG: this run's SIT-family query filtered on action/id containing "sit" and missed one clip filed under action "talk": `quat-talk-seated` | clip Sitting_Talking_Loop | preview previews/b3-quat-Sitting_Talking_Loop.png. The parent's dispatch (8 SIT-family previews, per the 2567 run) was correct; the manifest holds 8 SIT-family clips, not 7.
- 8th preview viewed firsthand this run: previews/b3-quat-Sitting_Talking_Loop.png — md5 da83037610ddfea160d4a25322257344, 390,408 B — PASS. Orange mannequin seated, knees bent ~90°, feet flat, hands raised in front in a talking gesture — unmistakably seated while talking, distinct from the standing talk loop (upright, arms down at sides) and from the seated idle (hands resting on knees).
- CORRECTED SIT-family eye-check: 8/8 manifest previews PASS. The 7 individual verdicts in section 5 stand unchanged; only the family total was undercounted.

## 6. Sprite-run record + live Pages (firsthand)
- Sprite-run record: grep for "2574" in ~/workspace/mochiichao-work/sprite-art-lane-log.md returns 0 matches (grep rc=1) — absence inspected explicitly, not assumed.
- Live Pages: curl https://mhvnsnt.github.io/Mochiichao-Diamond-Version-2d-fresh-start/ firsthand — HTTP 404, 9,115 B ("Site not found", GitHub Pages). Expected standing blocker; no republish attempted — not this run's job. Game repo main head 76adf22d (context only, not verified this run).

## 7. Landing
- Pre-land duplicate check (~05:17 UTC): no BATCH-2574* file on home, /tmp, or lane home — clear to land under the DISTINCT filename.
- Landed: BATCH-2574-SIT-LAND-SUMMARY.md in the lane home (this file). Size + md5 verified after writing (see section 8).
- Home BATCH-*-SUMMARY.md count: 2,437 -> 2,438.

## 8. End probes + boot check
- End probe appends (worker series animw-2574a, ~05:24 UTC): /tmp, home-root, lane-home, and goal hidden_files appends rc=0, tails verified.
- who -b: system boot Nov 22 04:42:37 UTC (reboot #57) — UNCHANGED. No new collapse.
- Disk: 76% used / 37G free at end. No EDQUOT during this run.

## 9. Next batch
- Next batch: 2575 WALK (settled rotation: 2574 SIT -> 2575 WALK -> 2576 RUN). Fresh re-run from sources — never copy-backs from destroyed /tmp records.
