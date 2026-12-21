# BATCH 2575 — WALK — LAND SUMMARY

- Batch: 2575 WALK (settled rotation: 2574 SIT -> 2575 WALK -> 2576 RUN).
- Run start: 2026-11-21 23:27 CST / 05:27 UTC. Run end (land): 2026-11-21 ~23:29 CST / ~05:29 UTC.
- Verdict: LAND PASS.
- Collapse context: no new collapse during this run. Boot Nov 22 04:42 UTC (reboot #57, ending collapse event 58), unchanged at start and end. Clearance gate-verified firsthand by this run's own probes below (animw-2575a FULL-OK all four paths + 5,500 B bulk, verified on disk). Disk 76% used / 37G free at start and end.
- Slot-number note (firsthand evidence, stated plainly — the parent adjudicates the label): this run lands 2575 WALK per the settled 7-cycle rotation (2571 ATTACK-PUNCH, 2572 DANCE, 2573 GUARD, 2574 SIT landed immediately before this dispatch; chain 2483-2574 = 92/92 = 100% LANDED per the parent's handoff verification) and the 2574 land summary's "Next batch: 2575 WALK". No file was renamed by this run.
- Prior batch: 2574 SIT LANDED immediately before this dispatch — BATCH-2574-SIT-LAND-SUMMARY.md, verified firsthand by read-back this run. Home BATCH-*-SUMMARY.md count 2,438 before this land -> 2,439 after.

## 1. Gate probes (worker series animw-2575a, firsthand, ~05:27 UTC)
- /tmp create + append: /tmp/animw-2575a.txt — rc=0 / rc=0, tail verified ("animw-2575a gate /tmp append 2026-11-22T05:27Z").
- Home-root create + append: ~/animw-2575a.txt — rc=0 / rc=0, tail verified.
- Lane-home create + append: ~/workspace/mochiichao-work/western-heart-anims/animw-2575a.txt — rc=0 / rc=0, tail verified.
- Goal hidden_files create + append: ~/workspace/goals/mochiichao-fresh-start-repo/hidden_files/animw-2575a.txt — rc=0 / rc=0, tail verified.
- Bulk write: hidden_files/worker-bulk-2575.txt — exactly 5,500 B, rc=0, md5 4d7369bf5176fd1ae39bb78d2f56c7e7, verified ON DISK with `ls -l` + `md5sum` (python exact-byte write). Real file on disk, not a memory-only value. (md5 matches the 2573/2574 bulk because all runs wrote 'X' x 5500; the gate is exact 5,500 bytes verified on disk, which is met.)
- Boot at run start: `who -b` Nov 22 04:42 UTC — reboot #57, ending collapse event 58.
- No concurrent 2575 worker: no BATCH-2575* file existed on home, /tmp, or lane home at pre-land check; the 2574 worker finished 05:24 UTC.
- Result: FULL-OK. No EDQUOT (Errno 122) anywhere. Event-58 clearance holding.

## 2. Upstream re-verification (fresh, custom.github-api connector route, ~05:28 UTC)
- Fresh fetch script: wh_batch2575_check_run.py (adapted from wh_batch2574_check_run.py by sed 2574->2575 / 2573->2574 / GUARD->WALK; no path fix needed this run — PREV resolved to the real 2574 baseline on first run). The script is kept in the lane home — NOT /tmp, per the post-reboot lesson that /tmp staging is destroyed by reboots.
- Fresh upstream JSON saved to hidden_files/wh_batch2575_land_fresh_upstream.json — md5 624099ffcbf609e540dd7239aad7c87d — IDENTICAL md5 to the 2574 baseline file (same serialization, same live data). Entry-level comparison (name/sha/size/type, normalized): ALL 6 DIRS IDENTICAL vs 2574, 0 differences.
  - mhvnsnt/western-heart/anims/show/cape-jones — 13 entries, IDENTICAL.
  - mhvnsnt/western-heart/assets/free-pull-1/cmu-mocap/fighting — 16 entries, IDENTICAL.
  - mhvnsnt/western-heart/game/assets/anim/oss/community — 11 entries, IDENTICAL.
  - mhvnsnt/cape-jones/3d-assets/animation/mocap-cmu — 15 entries, IDENTICAL.
  - mhvnsnt/cape-jones/3d-assets/animation/mocap-sit — 2 entries, IDENTICAL.
  - mhvnsnt/AshLane-prototype/public/motion/ual — 5 entries, IDENTICAL.
- Western-heart main head: 9f65d26a70baacf54125f8509cb3e1031eef0d9c, 2026-11-22T04:49:01Z, "Merge pull request #1831 from mhvnsnt/lane-1d/doa6-ifp-bank — Lane 1D: DOA6 complete animation bank (GTAV06 .ifp packs -> wh-anim/1)". HEAD UNCHANGED vs the 2574 baseline (same sha, same date, same merge). The DOA6 bank is commercial-derived -> RESTRICTED, not a wiring candidate; the 6 candidate dirs are unchanged. No pull from wh-anim/1.
- Open PRs: 47, unchanged vs 2574 baseline (same 47 numbers as a set). Full list saved in hidden_files/wh_batch2575_head_prs.json.
- Note: the 2574 baseline's head/PR block is preserved in wh_batch2574_land_fresh_upstream.json + wh_batch2574_head_prs.json for the next run's comparison.

## 3. Manifest + staging (firsthand)
- wiring-manifest.json md5: a0ae2efdfd3e18ffa7ce28066f7a1baf — UNCHANGED since 2541, as required. No manifest edit made.
- Staging totals (staging + staging-cape-jones + staging-ual2): 58 files / 115,629,453 B — matches manifest counts exactly.
- Manifest counts: clips_wired 127, previews_rendered 205 (verified: 205 files under previews/), pending_actions 4. No change. 127 clips with 0 missing staged_path and 0 missing preview; all 127 previews present on disk.
- No batch clip source pull this run: no new upstream file appeared in the 6 candidate dirs, so no new staging was needed; the WALK family sources are already staged from earlier batches (Quaternius glTF library + UAL2 GLB + cape-jones CMU BVHs 02_01 / 07_01).

## 4. Loader check (firsthand, bun, exit 0)
- Script: wh_batch2575_land_loader_check.mts (adapted from the 2574 script by sed 2574->2575 / SIT->WALK in the header; the check list was explicitly verified after adapting — walk appears as REQUIRED and sit is still checked; no duplicate family-name entry). Log: wh_batch2575_land_loader_check.log. Exit code: 0.
- clips: 127, actions human-player: 87.
- walk => quat-walk | Walk_Loop | frames 0-32 | verified-direct-preview | previews/walk.png | staging/assets/free-pull-1/quaternius/gltf-animations/glTF/AnimationLibrary_Godot_Standard.gltf — REQUIRED resolution, CONFIRMED.
- pendingReason walk => null — REQUIRED, CONFIRMED.
- Spot-checks (all match 2574 exactly):
  - run => quat-run | Sprint_Loop | frames 0-16 | verified-direct-preview | previews/run.png
  - idle => quat-idle | Idle_Loop | frames 0-60 | verified-direct-preview | previews/idle.png
  - sit => quat-sit | Sitting_Idle_Loop | frames 0-40 | verified-direct-preview | previews/sit.png
  - guard => cmu-guard-13-17 | 13_17 (Boxing) TRIMMED guard hold | frames 3176-3296 TRIM (preview 3236) | verified-direct-preview | previews/b2-guard-1317-3236.png
  - dance => cmu-dance-lambada | cmu_55_02_lambada_loop | frames 1-72 | verified-direct-preview | previews/b2-dance-lambada-36.png
  - attack-punch => quat-attack-punch | Punch_Jab | frames 0-20 | verified-direct-preview | previews/attack-punch-quaternius.png
  - sit-enter => quat-sit-enter | Sitting_Enter | frames 0-31 | verified-direct-preview | previews/b3-quat-Sitting_Enter.png
  - sit-exit => quat-sit-exit | Sitting_Exit | frames 0-24 | verified-direct-preview | previews/b3-quat-Sitting_Exit.png
  - talk => quat-talk | Idle_Talking_Loop | frames 0-70 | verified-direct-preview | previews/talk.png
  - intro => null (pending reason present, intro unwired — no segment invented); attack-kick => null.

## 5. Eye-check (firsthand, looked at each image — no PASS claimed from md5 alone)
- WALK family in the manifest (actions walk / crouch-walk / walk-formal / walk-carry / walk-zombie, incl. both CMU walk sources): 7 clips, 7 distinct previews, all present on disk. All 7 viewed this run. All md5/size values verified on disk.
- previews/walk.png — md5 2cadfb9aca0e68e8d3acdf7b2654cd9b, 378,836 B — PASS. Orange mannequin mid-stride, one leg forward / one back, arms swinging at sides, upright torso. Unmistakably a walk.
- previews/b3-quat-Crouch_Fwd_Loop.png — md5 0c72d1fcbe4d7c3cfc0c79ab23a69d3b, 384,484 B — PASS. Orange mannequin deeply crouched, torso leaning forward, knees bent, one foot forward — a crouched forward-moving pose, distinct from the upright walk and from a static crouch idle.
- previews/b3-quat-Walk_Formal_Loop.png — md5 6ef02cea0e88d9dbce2b36c493a040b8, 381,257 B — PASS with honest note. Orange mannequin upright, stiff, arms at sides, one leg forward — a walk. At this single frame it is near-identical to the plain Walk_Loop; the formal-vs-relaxed distinction is in the clip (Walk_Formal_Loop frames 0-32 vs Walk_Loop frames 0-32), not obvious in the still. Still a walk read.
- previews/b4-ual2-Walk_Carry_Loop.png — md5 f0ca0b02c11f4e3743f06c76c4654768, 386,824 B — PASS. Orange mannequin mid-stride, both hands forward cupped as if carrying — a distinct carry walk.
- previews/b4-ual2-Zombie_Walk_Fwd_Loop.png — md5 977278482c69bf3f4994bac3624c2cf7, 388,059 B — PASS. Orange mannequin hunched, head bowed forward/down, arms forward-down, one leg forward — a shambling zombie walk, distinct from the upright walk.
- previews/b5-walk-0201-173-side.png — md5 c467137825e49f00278b72c3183fd784, 319,455 B — PASS. Grey FK stick figure, side view: mid-stride, one leg forward, one leg back trailing, torso upright. Clearly a walk stride.
- previews/b5-walk-0701-159-side.png — md5 1f582443b0547a2d1665bd8c46e70c28, 325,027 B — PASS with honest note. Grey FK stick figure, side view: mid-stride, one leg forward / one back, arms swinging — a walk. The two CMU stick renders (02_01 and 07_01) are visually near-identical at these frames; the clip distinction is in the source take (02_01 frames 1-344 vs 07_01 frames 1-317), not obvious in the still.
- WALK-family eye-check: 7/7 manifest previews PASS.
- Contrast check (firsthand): WALK previews show mid-stride locomotion (one leg forward, one back, upright or hunched torso), clearly distinct from idle (standing upright, arms down), run (airborne sprint lean), sit (hips low, knees bent, viewed in the 2574 run), guard (fists raised, staggered stance, viewed in the 2573 run), and dance (raised-arm flourish/step, viewed in the 2572 run).

## 6. Sprite-run record + live Pages (firsthand)
- Sprite-run record: grep for "2575" in ~/workspace/mochiichao-work/sprite-art-lane-log.md returns 0 matches (grep rc=1) — absence inspected explicitly, not assumed.
- Live Pages: curl https://mhvnsnt.github.io/Mochiichao-Diamond-Version-2d-fresh-start/ firsthand — HTTP 404, 9,115 B ("Site not found", GitHub Pages). Expected standing blocker; no republish attempted — not this run's job. Game repo main head 76adf22d (context only, not verified this run).

## 7. Landing
- Pre-land duplicate check (~05:27 UTC): no BATCH-2575* file on home, /tmp, or lane home — clear to land under the DISTINCT filename.
- Landed: BATCH-2575-WALK-LAND-SUMMARY.md in the lane home (this file). Size + md5 verified after writing (see section 8).
- Home BATCH-*-SUMMARY.md count: 2,438 -> 2,439.

## 8. End probes + boot check
- End probe appends (worker series animw-2575a, ~05:29 UTC): /tmp, home-root, lane-home, and goal hidden_files appends rc=0, tails verified.
- who -b: system boot Nov 22 04:42:37 UTC (reboot #57) — UNCHANGED. No new collapse.
- Disk: 76% used / 37G free at end. No EDQUOT during this run.

## 9. Next batch
- Next batch: 2576 RUN (settled rotation: 2575 WALK -> 2576 RUN -> 2577 ATTACK-PUNCH). Fresh re-run from sources — never copy-backs from destroyed /tmp records.
