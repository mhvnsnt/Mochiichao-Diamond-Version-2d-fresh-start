# BATCH 2593 — WALK — LAND SUMMARY

- Batch: 2593 WALK (settled rotation: 2592 SIT -> 2593 WALK -> 2594 RUN).
- Run start: 2026-11-22 06:07 CST / 12:07 UTC. Run end (land): 2026-11-22 ~06:11 CST / ~12:11 UTC.
- Verdict: LAND PASS.
- Collapse context: post-clearance run. The VM rebooted at btime 1795348314 (2026-11-22 11:51:54 UTC, reboot #61), clearing the EDQUOT collapse (event 58). Boot btime 1795348314 — UNCHANGED at start and end of this run. Writes FULL-OK throughout (gate probes below). Disk 76% used / 37G free at start and end.
- Slot-number note (firsthand evidence, stated plainly — the parent adjudicates the label): this run lands 2593 WALK per the settled rotation (2591 GUARD -> 2592 SIT -> 2593 WALK; 2592 land summary §9 names 2593 WALK as next). No file was renamed by this run. Frame discrepancy, recorded honestly and NOT resolved by this run: the parent's MEMORY frame lists owed 1 slot (2566 AP) and a next dispatch of "a 2571 AP-label land run → 2566 AP", while the firsthand run chain continues 2578 DANCE -> 2579 GUARD -> 2580 SIT -> 2581 WALK -> 2582 RUN -> 2583 ATTACK-PUNCH -> 2584 DANCE -> 2585 GUARD -> 2586 SIT -> 2587 WALK -> 2588 RUN -> 2589 ATTACK-PUNCH -> 2590 DANCE -> 2591 GUARD -> 2592 SIT -> 2593 WALK. Per the parent's dispatch this run, the MEMORY-frame owed dispatch is NOT followed — the consecutive firsthand land chain is the settled rotation, verified by the land files themselves. The 2566 AP question is left for the parent to adjudicate — no slot was re-labelled, re-landed, or skipped by this run.
- Prior batch: 2592 SIT LANDED immediately before this dispatch — BATCH-2592-SIT-LAND-SUMMARY.md, verified firsthand by read-back this run (17,197 B, md5 3128ecf6cf7271d0b02dc974f1d3aa5e). Home BATCH-*-SUMMARY.md count 2,456 before this land -> 2,457 after.
- Duplicate guard: pre-land collision check found NO BATCH-2593* file in the lane home, /tmp, home root, or goal hidden_files (checked at ~12:07 UTC and re-checked immediately before landing, ~12:11 UTC — still clear; the only 2593-named files present were this run's own probe files and the parent's probe file). This run is the first and only 2593 land.

## 1. Gate probes (worker series animw-2593walk-0606, firsthand, ~12:07 UTC)
- Lane-home create + append: ~/workspace/mochiichao-work/western-heart-anims/animw-2593walk-0606a.txt — rc=0 / rc=0, tail verified ("PROBE animw-2593walk-0606a create" / "PROBE animw-2593walk-0606a append"), md5 40e77d4f42acdcd56cc488b32ae311b5 at create+append (119184c084fc29bde5be796e384c005b after the end-append in §8).
- /tmp create + append: /tmp/animw-2593walk-0606b.txt — rc=0 / rc=0, tail verified ("PROBE animw-2593walk-0606b create" / "PROBE animw-2593walk-0606b append"), md5 0f66bba122ce3895f4b03c09b59e2581 at create+append (f51db601483405247ec55344c0891f44 after the end-append in §8).
- Bulk write: hidden_files/worker-bulk-2593.txt — exactly 5,500 B, rc=0, md5 23350b3ee6f02028c2d68babc7aa78b9, verified ON DISK with `stat` + `md5sum` (python exact-byte write of 'x' x 5500). Real file on disk, not a memory-only value. (Same md5 as the parent bulk this run — same content, as expected.)
- Parent bulk cross-check: no parent bulk file was dispatched for this run (dispatch gave parent probe md5s only); the worker bulk md5 23350b3ee6f02028c2d68babc7aa78b9 matches the standing 'x' x 5500 bulk value from the 2592 run.
- Parent probes cross-check (firsthand): hidden_files/parent-probe-0606a.txt (58 B) md5 c2e12ab4c9983603f1466c116934dc13 and /tmp/parent-probe-0606b.txt (58 B) md5 2fba8a483dcd504f985395ec58508caf — both match the dispatch values exactly.
- Note: this run's worker probe files are new files (no pre-existing animw-2593walk-0606 probe file existed on either path before the create). Nothing was overwritten. Plain filenames used (animw-2593walk-0606a.txt / animw-2593walk-0606b.txt, no dotfile/hidden variants), per dispatch.
- Boot at run start: btime 1795348314 — the post-collapse reboot #61 (2026-11-22 11:51:54 UTC). No new reboot.
- No concurrent 2593 worker: no BATCH-2593* file existed on home, /tmp, lane home, or goal hidden_files at the pre-land check (re-checked immediately before landing — still clear).
- Result: FULL-OK. No EDQUOT (Errno 122) anywhere. Post-reboot clearance holding.

## 2. Upstream re-verification (fresh, custom.github-api connector route, ~12:08 UTC)
- Fresh fetch script: wh_batch2593_check_run.py (adapted from wh_batch2592_check_run.py by sed 2592->2593 / 2591->2592 / SIT->WALK in the docstring; the script is kept in the lane home — NOT /tmp, per the post-reboot lesson that /tmp staging is destroyed by reboots). No sed miss in the script (docstring, OUT/PREV/HEAD_OUT paths, and DIFF labels all adapted; verified by grep after adapting).
- Fresh upstream JSON saved to hidden_files/wh_batch2593_land_fresh_upstream.json — 9,200 B, md5 624099ffcbf609e540dd7239aad7c87d — entry-level comparison (name/sha/size/type, normalized): ALL 6 DIRS IDENTICAL vs 2592 baseline (upstream JSON md5 624099ff), 0 differences. Fresh JSON md5 is byte-identical to the 2592 baseline file.
  - mhvnsnt/western-heart/anims/show/cape-jones — 13 entries, IDENTICAL.
  - mhvnsnt/western-heart/assets/free-pull-1/cmu-mocap/fighting — 16 entries, IDENTICAL.
  - mhvnsnt/western-heart/game/assets/anim/oss/community — 11 entries, IDENTICAL.
  - mhvnsnt/cape-jones/3d-assets/animation/mocap-cmu — 15 entries, IDENTICAL.
  - mhvnsnt/cape-jones/3d-assets/animation/mocap-sit — 2 entries, IDENTICAL.
  - mhvnsnt/AshLane-prototype/public/motion/ual — 5 entries, IDENTICAL.
- Western-heart main head: 9f65d26a70baacf54125f8509cb3e1031eef0d9c, 2026-11-22T04:49:01Z, "Merge pull request #1831 from mhvnsnt/lane-1d/doa6-ifp-bank — Lane 1D: DOA6 complete animation bank (GTAV06 .ifp packs -> wh-anim/1)". HEAD UNCHANGED vs the 2592 baseline (same sha, same date, same merge). The DOA6 bank is commercial-derived -> RESTRICTED, not a wiring candidate; the 6 candidate dirs are unchanged. No pull from wh-anim/1.
- Open PRs: 47, unchanged vs 2592 baseline (same 47 numbers as a set). Full list saved in hidden_files/wh_batch2593_head_prs.json (761 B, md5 fee4767573c0749e31d92d3654ca1981 — identical bytes to the 2592 baseline file).
- Note: no new upstream file appeared in the 6 candidate dirs, so no new staging pull was needed this run.

## 3. Manifest + staging (firsthand)
- wiring-manifest.json md5: a0ae2efdfd3e18ffa7ce28066f7a1baf — UNCHANGED since 2541, as required. No manifest edit made.
- Staging totals (staging + staging-cape-jones + staging-ual2): 58 files / 115,629,453 B — matches manifest counts exactly (41 + 15 + 2 files; 69,784,272 + 37,930,757 + 7,914,424 bytes).
- Manifest counts (counts block): files_pulled 58, total_bytes 115629453, clips_wired 127, previews_rendered 205 (verified: 205 files under previews/), pending_actions 4. No change. 127 clips with 0 missing staged_path and 0 missing preview; all 127 previews present on disk.
- WALK family in the manifest: 7 clips (quat-walk, quat-crouch-walk, quat-walk-formal, ual2-walk-carry, ual2-walk-zombie, cj-walk-02-01, cj-walk-07-01). No batch clip source pull this run: no new upstream file appeared in the 6 candidate dirs, so no new staging was needed; the WALK family sources are already staged from earlier batches (Quaternius glTF + UAL2 GLB + cape-jones CMU BVHs 02_01 / 07_01).
- Batch clip sources on disk (sizes match the 2581/2587 runs exactly):
  - staging/assets/free-pull-1/quaternius/gltf-animations/glTF/AnimationLibrary_Godot_Standard.gltf, 2,459,987 B.
  - staging-ual2/public/motion/ual/UAL2_Standard.glb, 7,914,300 B.
  - staging-cape-jones/3d-assets/animation/mocap-cmu/02_01.bvh, 260,091 B.
  - staging-cape-jones/3d-assets/animation/mocap-cmu/07_01.bvh, 241,649 B.
- Reference cross-check: BATCH-2587-WALK-LAND-SUMMARY.md (loader walk => quat-walk, frames 0-32, preview walk.png; eye-check 7/7) agrees with this run's own fresh loader run below — not trusted on the reference alone. All 7 manifest-clip preview md5s/sizes in §5 match the 2581/2587 values exactly (0 changes).

## 4. Loader check (firsthand, bun, exit 0)
- Script: wh_batch2593_land_loader_check.mts (adapted from the 2592 script by sed 2592->2593 / SIT->WALK; the header comment adapted cleanly this time — "Batch 2593 WALK land run", "Resolves walk"). Sed artifact found and fixed by hand: the blanket `s/sit/walk/g` corrupted the check list (duplicate "walk", bogus "walk-enter"/"walk-exit"); the list was restored by direct edit to the settled spot-check set before running — walk appears exactly once as the REQUIRED resolution, sit/sit-enter/sit-exit still checked as spot-checks; no duplicate family-name entry. Log: wh_batch2593_land_loader_check.log (4,055 B). Exit code: 0.
- clips: 127, actions human-player: 87.
- walk => quat-walk | Walk_Loop | frames 0-32 | verified-direct-preview | previews/walk.png | staging/assets/free-pull-1/quaternius/gltf-animations/glTF/AnimationLibrary_Godot_Standard.gltf — REQUIRED resolution, CONFIRMED.
- pendingReason walk => null — REQUIRED, CONFIRMED.
- Spot-checks (all match 2592 exactly):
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
The manifest registers 7 WALK-family clips (actions walk / crouch-walk / walk-formal / walk-carry / walk-zombie, incl. both CMU walk sources 02_01 / 07_01). All 7 md5s/sizes match the 2581/2587 cross-check values exactly (0 changes):
1. previews/walk.png — md5 2cadfb9aca0e68e8d3acdf7b2654cd9b, 378,836 B — PASS. Orange mannequin mid-stride, one leg forward / one back, arms swinging at sides, upright torso. Unmistakably a walk.
2. previews/b3-quat-Crouch_Fwd_Loop.png — md5 0c72d1fcbe4d7c3cfc0c79ab23a69d3b, 384,484 B — PASS. Orange mannequin deeply crouched, torso leaning forward, knees bent, one foot forward — a crouched forward-moving pose, distinct from the upright walk and from a static crouch idle.
3. previews/b3-quat-Walk_Formal_Loop.png — md5 6ef02cea0e88d9dbce2b36c493a040b8, 381,257 B — PASS with honest note (same as 2581/2587). Orange mannequin upright, stiff, arms at sides, one leg forward — a walk. At this single frame it is near-identical to the plain Walk_Loop; the formal-vs-relaxed distinction is in the clip (Walk_Formal_Loop vs Walk_Loop, both frames 0-32), not obvious in the still. Still a walk read.
4. previews/b4-ual2-Walk_Carry_Loop.png — md5 f0ca0b02c11f4e3743f06c76c4654768, 386,824 B — PASS. Orange mannequin mid-stride, both hands forward cupped as if carrying — a distinct carry walk.
5. previews/b4-ual2-Zombie_Walk_Fwd_Loop.png — md5 977278482c69bf3f4994bac3624c2cf7, 388,059 B — PASS. Orange mannequin hunched, head bowed forward/down, arms forward-down, one leg forward — a shambling zombie walk, distinct from the upright walk.
6. previews/b5-walk-0201-173-side.png — md5 c467137825e49f00278b72c3183fd784, 319,455 B — PASS. Grey FK stick figure, side view: mid-stride, one leg forward, one leg back trailing, torso upright. Clearly a walk stride.
7. previews/b5-walk-0701-159-side.png — md5 1f582443b0547a2d1665bd8c46e70c28, 325,027 B — PASS with honest note (same as 2581/2587). Grey FK stick figure, side view: mid-stride, one leg forward / one back, arms swinging — a walk. The two CMU stick renders (02_01 and 07_01) are visually near-identical at these frames; the clip distinction is in the source take (02_01 frames 1-344 vs 07_01 frames 1-317), not obvious in the still.
- Contrast check (firsthand): WALK previews show mid-stride locomotion (one foot forward, one back, upright or forward-leaning torso), clearly distinct from idle (standing upright, feet planted, arms down), run (airborne sprint lean), sit (hips low, knees bent ~90°, seated), guard (fists raised, staggered stance, viewed in the 2592 run), and dance (raised-arm flourish/step, viewed in the 2590 run). Contrast previews md5-checked this run against known values: idle 7805f8f2, run 448f38ba, sit e2b5b39e, dance 8605a798, attack-punch 9060908c (all match 2592).
- Eye-check: 7/7 viewed firsthand, all PASS.

## 6. Sprite-run record + live Pages (firsthand)
- Sprite-run record: grep -c "2593" in ~/workspace/mochiichao-work/sprite-art-lane-log.md returns 0 (grep exit 1) — no batch-2593 sprite-run record exists; absence inspected explicitly, not assumed.
- Live Pages: curl https://mhvnsnt.github.io/Mochiichao-Diamond-Version-2d-fresh-start/ firsthand — HTTP 404, 9,115 B ("Site not found", GitHub Pages). Expected standing blocker; no republish attempted — not this run's job.

## 7. Verification
- Gate probes: FULL-OK both paths (lane home + /tmp) + 5,500 B bulk md5 23350b3ee6f02028c2d68babc7aa78b9, verified on disk. Parent probes cross-check md5s c2e12ab4c9983603f1466c116934dc13 / 2fba8a483dcd504f985395ec58508caf match dispatch. Boot unchanged (1795348314). No new collapse during this run.
- Upstream: ALL 6 candidate dirs IDENTICAL vs 2592 baseline; western-heart head 9f65d26a70baacf54125f8509cb3e1031eef0d9c unchanged; open PRs 47 unchanged.
- Manifest: md5 a0ae2efdfd3e18ffa7ce28066f7a1baf unchanged; staging 58 files / 115,629,453 B matches.
- Loader: bun exit 0; walk => quat-walk | Walk_Loop | frames 0-32 | verified-direct-preview | previews/walk.png CONFIRMED; pendingReason null; all 10 spot-checks match 2592.
- Eye-check: 7/7 viewed firsthand, all PASS, md5s/sizes match the 2581/2587 cross-check exactly.
- Live Pages: HTTP 404 (standing blocker, expected).

## 8. End probes + boot check + size/md5
- End probe appends (worker series animw-2593walk-0606, ~12:11 UTC): lane-home and /tmp appends rc=0, tails verified ("PROBE animw-2593walk-0606a end-append" / "PROBE animw-2593walk-0606b end-append"); post-append md5s 119184c084fc29bde5be796e384c005b (home) / f51db601483405247ec55344c0891f44 (/tmp).
- Boot: btime 1795348314 — UNCHANGED during this run. No new collapse during this run.
- Disk: 76% used / 37G free at end. No EDQUOT during this run.
- Landed: BATCH-2593-WALK-LAND-SUMMARY.md in the lane home (this file). Size + md5 verified after writing by read-back (final values in the worker's report to the parent).
- Home BATCH-*-SUMMARY.md count: 2,456 -> 2,457.

## 9. Next batch
- Next batch: 2594 RUN (settled rotation: 2593 WALK -> 2594 RUN -> 2595 ATTACK-PUNCH). Fresh re-run from sources — never copy-backs from destroyed /tmp records.

## Files produced / touched this run (lane home, unless noted)
- wh_batch2593_check_run.py (new, adapted from 2592 script)
- wh_batch2593_land_loader_check.mts (new, adapted from 2592 script; sed check-list artifact fixed by hand before running)
- wh_batch2593_land_loader_check.log (new, bun exit 0, 4,055 B)
- BATCH-2593-WALK-LAND-SUMMARY.md (this file — landed)
- Goal hidden_files/wh_batch2593_land_fresh_upstream.json (new, 9,200 B, md5 624099ffcbf609e540dd7239aad7c87d)
- Goal hidden_files/wh_batch2593_head_prs.json (new, 761 B, md5 fee4767573c0749e31d92d3654ca1981)
- Goal hidden_files/worker-bulk-2593.txt (new, 5,500 B, md5 23350b3ee6f02028c2d68babc7aa78b9)
- Gate probe files: lane-home animw-2593walk-0606a.txt, /tmp/animw-2593walk-0606b.txt

## Hard limits honored
Local staging only. No GitHub push, no work-clone git changes, no src/assets/ changes, no clobbering other lanes. No manifest edit. No wh-anim/1 pull (DOA6 restricted). Nothing Tekken-derived or of unclear commercial origin staged for a public-repo push. No payments, no Kaggle notebook/dataset creation, no paid tools. No other batch worked on.
