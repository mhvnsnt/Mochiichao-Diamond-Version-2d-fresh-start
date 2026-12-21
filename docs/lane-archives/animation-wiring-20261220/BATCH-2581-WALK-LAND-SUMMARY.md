# BATCH 2581 — WALK — LAND SUMMARY

- Batch: 2581 WALK (settled rotation: 2580 SIT -> 2581 WALK -> 2582 RUN).
- Run start: 2026-11-22 02:05 CST / 08:05 UTC. Run end (land): 2026-11-22 ~02:07 CST / ~08:07 UTC.
- Verdict: LAND PASS.
- Collapse context: no new collapse during this run. Boot btime 1795333823 (reboot #59 worker-frame / #57 parent-frame, ending the write collapse) — unchanged at start and end. Clearance gate-verified firsthand by this run's own probes below (animw-2581a FULL-OK all four paths + 5,500 B bulk, verified on disk). Disk 76% used / 37G free at start and end.
- Slot-number note (firsthand evidence, stated plainly — the parent adjudicates the label): this run lands 2581 WALK per the settled 7-cycle rotation (2577 ATTACK-PUNCH -> 2578 DANCE -> 2579 GUARD -> 2580 SIT landed immediately before this dispatch; 2580 land summary §9 "Next batch: 2581 WALK"). No file was renamed by this run. Frame discrepancy, recorded honestly and NOT resolved by this run: the parent's MEMORY frame lists owed 1 slot (2566 AP) and a next dispatch of "a 2571 AP-label land run → 2566 AP", while the firsthand run chain continues 2577 ATTACK-PUNCH -> 2578 DANCE -> 2579 GUARD -> 2580 SIT -> 2581 WALK. This run follows the most recent firsthand run (2580 §9) and the settled rotation; the 2566 AP question is left for the parent to adjudicate — no slot was re-labelled, re-landed, or skipped by this run.
- Prior batch: 2580 SIT LANDED immediately before this dispatch — BATCH-2580-SIT-LAND-SUMMARY.md, 14,960 B, md5 b00adb38107260d4f9803a38afd0467b, verified firsthand by the parent. Its §9 names 2581 WALK as next. Home BATCH-*-SUMMARY.md count 2,444 before this land -> 2,445 after.
- Duplicate guard: pre-land collision check found NO BATCH-2581* file in the lane home, /tmp, home root, or goal hidden_files (checked at ~08:05 UTC and re-checked immediately before landing, ~08:07 UTC — still clear). This run is the first and only 2581 land.

## 0. Slot note
- This run lands 2581 WALK per the settled 7-cycle rotation (ATTACK-PUNCH -> DANCE -> GUARD -> SIT -> WALK -> RUN -> repeat; 2575 WALK -> 2576 RUN -> 2577 ATTACK-PUNCH -> 2578 DANCE -> 2579 GUARD -> 2580 SIT -> 2581 WALK -> 2582 RUN).
- Frame discrepancy, recorded honestly and NOT resolved: the parent's MEMORY frame lists owed 1 slot (2566 AP) and a next dispatch of "a 2571 AP-label land run → 2566 AP", while the firsthand run chain continues 2577 ATTACK-PUNCH -> 2578 DANCE -> 2579 GUARD -> 2580 SIT -> 2581 WALK. This run follows the most recent firsthand run (2580 §9) and the settled rotation. No slot was re-labelled, re-landed, or skipped by this run.

## 1. Gate probes (worker series animw-2581a, firsthand, ~08:05 UTC)
- /tmp create + append: /tmp/animw-2581a.txt — rc=0 / rc=0, tail verified ("animw-2581a gate probe append 2026-11-22T08:05:08Z").
- Home-root create + append: ~/animw-2581a.txt — rc=0 / rc=0, tail verified.
- Lane-home create + append: ~/workspace/mochiichao-work/western-heart-anims/animw-2581a.txt — rc=0 / rc=0, tail verified.
- Goal hidden_files create + append: ~/workspace/goals/mochiichao-fresh-start-repo/hidden_files/animw-2581a.txt — rc=0 / rc=0, tail verified.
- Bulk write: hidden_files/worker-bulk-2581.txt — exactly 5,500 B, rc=0, md5 aea4136523edd9484b1cd6bf5f95a022, verified ON DISK with `stat` + `md5sum` (python exact-byte write of 'B' x 5500). Real file on disk, not a memory-only value. (Same md5 as the 2578/2579/2580 bulks — same content, as expected.)
- Boot at run start: btime 1795333823 — reboot #59 (worker frame) / #57 (parent frame), ending the write collapse.
- No concurrent 2581 worker: no BATCH-2581* file existed on home, /tmp, lane home, or goal hidden_files at the pre-land check (re-checked immediately before landing — still clear).
- Result: FULL-OK. No EDQUOT (Errno 122) anywhere. Post-reboot clearance holding.

## 2. Upstream re-verification (fresh, custom.github-api connector route, ~08:05 UTC)
- Fresh fetch script: wh_batch2581_check_run.py (adapted from wh_batch2580_check_run.py by sed 2580->2581 / 2579->2580 / SIT->WALK in the docstring; the script is kept in the lane home — NOT /tmp, per the post-reboot lesson that /tmp staging is destroyed by reboots). Docstring reads "2581 WALK", reboot #59. No sed miss in the script (docstring, OUT/PREV/HEAD_OUT paths, and DIFF labels all adapted; verified by grep after adapting).
- Fresh upstream JSON saved to hidden_files/wh_batch2581_land_fresh_upstream.json — 9,200 B, md5 624099ffcbf609e540dd7239aad7c87d — entry-level comparison (name/sha/size/type, normalized): ALL 6 DIRS IDENTICAL vs 2580 baseline (upstream JSON md5 624099ff), 0 differences. Fresh JSON md5 is byte-identical to the 2580 baseline file.
  - mhvnsnt/western-heart/anims/show/cape-jones — 13 entries, IDENTICAL.
  - mhvnsnt/western-heart/assets/free-pull-1/cmu-mocap/fighting — 16 entries, IDENTICAL.
  - mhvnsnt/western-heart/game/assets/anim/oss/community — 11 entries, IDENTICAL.
  - mhvnsnt/cape-jones/3d-assets/animation/mocap-cmu — 15 entries, IDENTICAL.
  - mhvnsnt/cape-jones/3d-assets/animation/mocap-sit — 2 entries, IDENTICAL.
  - mhvnsnt/AshLane-prototype/public/motion/ual — 5 entries, IDENTICAL.
- Western-heart main head: 9f65d26a70baacf54125f8509cb3e1031eef0d9c, 2026-11-22T04:49:01Z, "Merge pull request #1831 from mhvnsnt/lane-1d/doa6-ifp-bank — Lane 1D: DOA6 complete animation bank (GTAV06 .ifp packs -> wh-anim/1)". HEAD UNCHANGED vs the 2580 baseline (same sha, same date, same merge). The DOA6 bank is commercial-derived -> RESTRICTED, not a wiring candidate; the 6 candidate dirs are unchanged. No pull from wh-anim/1.
- Open PRs: 47, unchanged vs 2580 baseline (same 47 numbers as a set). Full list saved in hidden_files/wh_batch2581_head_prs.json (761 B).
- Note: no new upstream file appeared in the 6 candidate dirs, so no new staging pull was needed this run.

## 3. Manifest + staging (firsthand)
- wiring-manifest.json md5: a0ae2efdfd3e18ffa7ce28066f7a1baf — UNCHANGED since 2541, as required. No manifest edit made.
- Staging totals (staging + staging-cape-jones + staging-ual2): 58 files / 115,629,453 B — matches manifest counts exactly (41 + 15 + 2 files; 69,784,272 + 37,930,757 + 7,914,424 bytes).
- Manifest counts (counts block): files_pulled 58, total_bytes 115629453, clips_wired 127, previews_rendered 205 (verified: 205 files under previews/), pending_actions 4. No change. 127 clips with 0 missing staged_path and 0 missing preview; all 127 previews present on disk.
- WALK family in the manifest: 7 clips (walk / crouch-walk / walk-formal / walk-carry / walk-zombie, incl. both CMU walk sources 02_01 / 07_01), 7 distinct previews, all present on disk. No batch clip source pull this run: no new upstream file appeared in the 6 candidate dirs, so no new staging was needed; the WALK family sources are already staged from earlier batches (Quaternius glTF library + UAL2 GLB + cape-jones CMU BVHs 02_01 / 07_01).
- Batch clip sources on disk (sizes match the manifest / 2580 records):
  - staging/assets/free-pull-1/quaternius/gltf-animations/glTF/AnimationLibrary_Godot_Standard.gltf, 2,459,987 B.
  - staging-ual2/public/motion/ual/UAL2_Standard.glb, 7,914,300 B.
  - staging-cape-jones/3d-assets/animation/mocap-cmu/02_01.bvh, 260,091 B.
  - staging-cape-jones/3d-assets/animation/mocap-cmu/07_01.bvh, 241,649 B.
- Reference cross-check: BATCH-2575-WALK-LAND-SUMMARY.md (loader walk => quat-walk, frames 0-32, preview walk.png; eye-check 7/7) agrees with this run's own fresh loader run below — not trusted on the reference alone.

## 4. Loader check (firsthand, bun, exit 0)
- Script: wh_batch2581_land_loader_check.mts (adapted from the 2580 script by sed 2580->2581 / SIT->WALK; the check list was explicitly verified after adapting — walk is the REQUIRED resolution for this run and sit is still checked; no duplicate family-name entry). Honest blemish, fixed this run: the sed missed lowercase "guard" in the header comment again (line 2 still read "Resolves guard + ...", same miss as 2580); the header was corrected by direct edit to "Resolves walk + ..." before running — the check list itself was correct throughout. Log: wh_batch2581_land_loader_check.log (4,055 B). Exit code: 0.
- clips: 127, actions human-player: 87.
- walk => quat-walk | Walk_Loop | frames 0-32 | verified-direct-preview | previews/walk.png | staging/assets/free-pull-1/quaternius/gltf-animations/glTF/AnimationLibrary_Godot_Standard.gltf — REQUIRED resolution, CONFIRMED.
- pendingReason walk => null — REQUIRED, CONFIRMED.
- Spot-checks (all match 2580 exactly):
  - run => quat-run | Sprint_Loop | frames 0-16 | verified-direct-preview | previews/run.png
  - idle => quat-idle | Idle_Loop | frames 0-60 | verified-direct-preview | previews/idle.png
  - sit => quat-sit | Sitting_Idle_Loop | frames 0-40 | verified-direct-preview | previews/sit.png
  - guard => cmu-guard-13-17 | 13_17 (Boxing) TRIMMED guard hold | frames 3176-3296 TRIM (preview 3236) | verified-direct-preview | previews/b2-guard-1317-3236.png
  - dance => cmu-dance-lambada | cmu_55_02_lambada_loop | frames 1-72 (preview 36) | verified-direct-preview | previews/b2-dance-lambada-36.png
  - attack-punch => quat-attack-punch | Punch_Jab | frames 0-20 | verified-direct-preview | previews/attack-punch-quaternius.png
  - sit-enter => quat-sit-enter | Sitting_Enter | frames 0-31 | verified-direct-preview | previews/b3-quat-Sitting_Enter.png
  - sit-exit => quat-sit-exit | Sitting_Exit | frames 0-24 | verified-direct-preview | previews/b3-quat-Sitting_Exit.png
  - talk => quat-talk | Idle_Talking_Loop | frames 0-70 | verified-direct-preview | previews/talk.png
  - intro => null (pending reason present, intro unwired — no segment invented); attack-kick => null.

## 5. Eye-check — WALK family, 7 preview files viewed firsthand
The manifest registers 7 WALK-family clips (actions walk / crouch-walk / walk-formal / walk-carry / walk-zombie, incl. both CMU walk sources). All 7 md5s/sizes match the 2575 cross-check values exactly (0 changes):
1. previews/walk.png — md5 2cadfb9aca0e68e8d3acdf7b2654cd9b, 378,836 B — PASS. Orange mannequin mid-stride, one leg forward / one back, arms swinging at sides, upright torso. Unmistakably a walk.
2. previews/b3-quat-Crouch_Fwd_Loop.png — md5 0c72d1fcbe4d7c3cfc0c79ab23a69d3b, 384,484 B — PASS. Orange mannequin deeply crouched, torso leaning forward, knees bent, one foot forward — a crouched forward-moving pose, distinct from the upright walk and from a static crouch idle.
3. previews/b3-quat-Walk_Formal_Loop.png — md5 6ef02cea0e88d9dbce2b36c493a040b8, 381,257 B — PASS with honest note (same as 2575). Orange mannequin upright, stiff, arms at sides, one leg forward — a walk. At this single frame it is near-identical to the plain Walk_Loop; the formal-vs-relaxed distinction is in the clip (Walk_Formal_Loop vs Walk_Loop, both frames 0-32), not obvious in the still. Still a walk read.
4. previews/b4-ual2-Walk_Carry_Loop.png — md5 f0ca0b02c11f4e3743f06c76c4654768, 386,824 B — PASS. Orange mannequin mid-stride, both hands forward cupped as if carrying — a distinct carry walk.
5. previews/b4-ual2-Zombie_Walk_Fwd_Loop.png — md5 977278482c69bf3f4994bac3624c2cf7, 388,059 B — PASS. Orange mannequin hunched, head bowed forward/down, arms forward-down, one leg forward — a shambling zombie walk, distinct from the upright walk.
6. previews/b5-walk-0201-173-side.png — md5 c467137825e49f00278b72c3183fd784, 319,455 B — PASS. Grey FK stick figure, side view: mid-stride, one leg forward, one leg back trailing, torso upright. Clearly a walk stride.
7. previews/b5-walk-0701-159-side.png — md5 1f582443b0547a2d1665bd8c46e70c28, 325,027 B — PASS with honest note (same as 2575). Grey FK stick figure, side view: mid-stride, one leg forward / one back, arms swinging — a walk. The two CMU stick renders (02_01 and 07_01) are visually near-identical at these frames; the clip distinction is in the source take (02_01 frames 1-344 vs 07_01 frames 1-317), not obvious in the still.
- Contrast check (firsthand): WALK previews show mid-stride locomotion (one foot forward, one back, upright or forward-leaning torso), clearly distinct from idle (standing upright, feet planted, arms down), run (airborne sprint lean), sit (hips low, knees bent ~90°, seated), guard (fists raised, staggered stance), and dance (raised-arm flourish/step).
- Eye-check: 7/7 viewed firsthand.

## 6. Verification
- Gate probes: FULL-OK all four paths + 5,500 B bulk md5 aea4136523edd9484b1cd6bf5f95a022, verified on disk.
- Upstream: ALL 6 candidate dirs IDENTICAL vs 2580 baseline; western-heart head 9f65d26a70baacf54125f8509cb3e1031eef0d9c unchanged; open PRs 47 unchanged.
- Manifest: md5 a0ae2efdfd3e18ffa7ce28066f7a1baf unchanged; staging 58 files / 115,629,453 B matches.
- Loader: bun exit 0; walk => quat-walk | Walk_Loop | frames 0-32 | verified-direct-preview | previews/walk.png CONFIRMED; all 9 spot-checks match 2580.
- Eye-check: 7/7 viewed firsthand, all PASS (2 with honest near-identical-still notes, distinction in the clip).
- Live Pages: curl https://mhvnsnt.github.io/Mochiichao-Diamond-Version-2d-fresh-start/ firsthand — HTTP 404, 9,115 B ("Site not found", GitHub Pages). Expected standing blocker; no republish attempted — not this run's job.

## 7. Sprite-run record
- Sprite-run record: grep -c "2581" in ~/workspace/mochiichao-work/sprite-art-lane-log.md returns 0 (grep exit 1) — no batch-2581 sprite-run record exists; absence inspected explicitly, not assumed.

## 8. End probes + boot check + size/md5
- End probe appends (worker series animw-2581a, ~08:06 UTC): /tmp, home-root, lane-home, and goal hidden_files appends rc=0, tails verified ("animw-2581a end probe append 2026-11-22T08:06:20Z" on all four paths).
- Boot: btime 1795333823 — reboot #59 (worker frame) / #57 (parent frame) — UNCHANGED. No new collapse.
- Disk: 76% used / 37G free at end. No EDQUOT during this run.
- Landed: BATCH-2581-WALK-LAND-SUMMARY.md in the lane home (this file). Size + md5 verified after writing (see below).
- Home BATCH-*-SUMMARY.md count: 2,444 -> 2,445.

## 9. Next batch
- Next batch: 2582 RUN (settled rotation: 2581 WALK -> 2582 RUN). Fresh re-run from sources — never copy-backs from destroyed /tmp records.

## Files produced / touched this run (lane home, unless noted)
- wh_batch2581_check_run.py (new, adapted from 2580 script)
- wh_batch2581_land_loader_check.mts (new, adapted from 2580 script; header "guard" staleness fixed by direct edit before running)
- wh_batch2581_land_loader_check.log (new, bun exit 0, 4,055 B)
- BATCH-2581-WALK-LAND-SUMMARY.md (this file — landed)
- Goal hidden_files/wh_batch2581_land_fresh_upstream.json (new, 9,200 B, md5 624099ffcbf609e540dd7239aad7c87d)
- Goal hidden_files/wh_batch2581_head_prs.json (new, 761 B)
- Goal hidden_files/worker-bulk-2581.txt (new, 5,500 B)
- Gate probe files: /tmp/animw-2581a.txt, ~/animw-2581a.txt, lane-home animw-2581a.txt, hidden_files/animw-2581a.txt

## Hard limits honored
Local staging only. No GitHub push, no work-clone git changes, no src/assets/ changes, no clobbering other lanes. No manifest edit. No wh-anim/1 pull (DOA6 restricted). Nothing Tekken-derived or of unclear commercial origin staged for a public-repo push. No payments, no Kaggle notebook/dataset creation, no paid tools. No other batch worked on.
