# BATCH 2594 — RUN — LAND SUMMARY

- Batch: 2594 RUN (settled rotation: 2593 WALK -> 2594 RUN -> 2595 ATTACK-PUNCH).
- Run start: 2026-11-22 13:05 CST / 19:05 UTC. Run end (land): 2026-11-22 ~13:08 CST / ~19:08 UTC.
- Verdict: LAND PASS.
- Collapse context: post-reboot run. The VM rebooted at btime 1795374045 (2026-11-22 19:00:45 UTC / 13:00:45 CST, reboot #62), ~5 min before this run started. Boot btime 1795374045 — UNCHANGED at start and end of this run. Writes FULL-OK throughout (gate probes below). Disk 76% used / 37G free at start and end. /tmp was wiped by the reboot (no 2593 /tmp probe files survived), consistent with the post-reboot lesson that /tmp staging is destroyed by reboots; this run's scripts live in the lane home, not /tmp.
- Slot-number note (firsthand evidence, stated plainly — the parent adjudicates the label): this run lands 2594 RUN per the settled rotation (2593 WALK -> 2594 RUN; the 2593 land summary §9 names 2594 RUN as next by the rotation, and its header states the rotation explicitly). No file was renamed by this run. Frame discrepancy, recorded honestly and NOT resolved by this run: the parent's MEMORY frame lists owed 1 slot (2566 AP) and a next dispatch of "a 2571 AP-label land run → 2566 AP", while the firsthand run chain continues 2578 DANCE -> 2579 GUARD -> 2580 SIT -> 2581 WALK -> 2582 RUN -> 2583 ATTACK-PUNCH -> 2584 DANCE -> 2585 GUARD -> 2586 SIT -> 2587 WALK -> 2588 RUN -> 2589 ATTACK-PUNCH -> 2590 DANCE -> 2591 GUARD -> 2592 SIT -> 2593 WALK -> 2594 RUN. Per the parent's dispatch this run, the MEMORY-frame owed dispatch is NOT followed — the consecutive firsthand land chain is the settled rotation, verified by the land files themselves. The 2566 AP question is left for the parent to adjudicate — no slot was re-labelled, re-landed, or skipped by this run.
- Prior batch: 2593 WALK LANDED immediately before this dispatch — BATCH-2593-WALK-LAND-SUMMARY.md, verified firsthand by read-back this run (16,682 B, md5 050198b2731421f3fd0c3b40376fc79f). Home BATCH-*-SUMMARY.md count 2,457 before this land -> 2,458 after.
- Duplicate guard: pre-land collision check found NO BATCH-2594* file in the lane home, /tmp, home root, or goal hidden_files (checked at ~19:05 UTC and re-checked immediately before landing, ~19:08 UTC — still clear; the only 2594-named files present were this run's own probe files and scripts). This run is the first and only 2594 land.

## 1. Gate probes (worker series animw-2594run-1305, firsthand, ~19:05 UTC)
- Lane-home create + append: ~/workspace/mochiichao-work/western-heart-anims/animw-2594run-1305a.txt — rc=0 / rc=0, tail verified ("PROBE animw-2594run-1305a create" / "PROBE animw-2594run-1305a append"), md5 682a03ac178a861064f310493a9f2907 at create+append (924f5b14ddc7fb4c0440842e6c891f7a after the end-append in §8).
- /tmp create + append: /tmp/animw-2594run-1305b.txt — rc=0 / rc=0, tail verified ("PROBE animw-2594run-1305b create" / "PROBE animw-2594run-1305b append"), md5 3de2f2a9d94ec00ca5846d8b8e5d7579 at create+append (afc109c626b87f0586c87fe0b518f764 after the end-append in §8).
- Bulk write: hidden_files/worker-bulk-2594.txt — exactly 5,500 B, rc=0, md5 23350b3ee6f02028c2d68babc7aa78b9, verified ON DISK with `stat` + `md5sum` (python exact-byte write of 'x' x 5500). Real file on disk, not a memory-only value. (Same md5 as the standing 'x' x 5500 bulk value from the 2592/2593 runs — same content, as expected.)
- Parent probes cross-check: no parent probe files were dispatched for this run (dispatch gave no parent probe md5s); none were expected or checked.
- Note: this run's worker probe files are new files (no pre-existing animw-2594run-1305 probe file existed on either path before the create). Nothing was overwritten. Plain filenames used (animw-2594run-1305a.txt / animw-2594run-1305b.txt, no dotfile/hidden variants), per dispatch.
- Boot at run start: btime 1795374045 — the reboot #62 (2026-11-22 19:00:45 UTC). No new reboot during the run.
- No concurrent 2594 worker: no BATCH-2594* file existed on home, /tmp, lane home, or goal hidden_files at the pre-land check (re-checked immediately before landing — still clear).
- Result: FULL-OK. No EDQUOT (Errno 122) anywhere. Post-reboot clearance holding.

## 2. Upstream re-verification (fresh, custom.github-api connector route, ~19:06 UTC)
- Fresh fetch script: wh_batch2594_check_run.py (adapted from wh_batch2593_check_run.py by sed 2593->2594 / 2592->2593 / WALK->RUN in the docstring; the script is kept in the lane home — NOT /tmp, per the post-reboot lesson that /tmp staging is destroyed by reboots). No sed miss in the script (docstring, OUT/PREV/HEAD_OUT paths, and DIFF labels all adapted; verified by grep after adapting).
- Fresh upstream JSON saved to hidden_files/wh_batch2594_land_fresh_upstream.json — md5 624099ffcbf609e540dd7239aad7c87d — entry-level comparison (name/sha/size/type, normalized): ALL 6 DIRS IDENTICAL vs 2593 baseline (upstream JSON md5 624099ff — byte-identical to the 2593 baseline file), 0 differences.
  - mhvnsnt/western-heart/anims/show/cape-jones — 13 entries, IDENTICAL.
  - mhvnsnt/western-heart/assets/free-pull-1/cmu-mocap/fighting — 16 entries, IDENTICAL.
  - mhvnsnt/western-heart/game/assets/anim/oss/community — 11 entries, IDENTICAL.
  - mhvnsnt/cape-jones/3d-assets/animation/mocap-cmu — 15 entries, IDENTICAL.
  - mhvnsnt/cape-jones/3d-assets/animation/mocap-sit — 2 entries, IDENTICAL.
  - mhvnsnt/AshLane-prototype/public/motion/ual — 5 entries, IDENTICAL.
- Western-heart main head: CHANGED vs the 2593 baseline — 6f1726a3b1f059b4b370df935271d10ac8cbdcb5, 2026-11-22T17:56:06Z, "Merge pull request #911 from mhvnsnt/fix/select-card-defaults-20261023 — Select-card audit: Tripo-first defaults + texture-elimination guard" (was 9f65d26a70baacf54125f8509cb3e1031eef0d9c, 2026-11-22T04:49:01Z, PR #1831 DOA6 bank). The head change is OUTSIDE the 6 candidate dirs (all 6 identical, verified above): PR #911 is a select-card/texture-elimination audit, not animation, and no candidate-dir file changed. No pull from any new upstream content.
- Open PRs: 46, down from 47 vs the 2593 baseline. Closed since 2593: 911, 1769, 1774, 1783, 1784, 1785, 1792, 1795, 1803 (9 closed, incl. #911 merged as the new head and #1831 merged before the 2593 baseline head). Opened since 2593: 1834, 1835, 1836, 1837, 1838, 1839, 1840, 1841 (8 new). Full list saved in hidden_files/wh_batch2594_head_prs.json (md5 18d3f96ff7ac8f5a677338059b5c488b).
- Note: no new upstream file appeared in the 6 candidate dirs, so no new staging pull was needed this run.

## 3. Manifest + staging (firsthand)
- wiring-manifest.json md5: a0ae2efdfd3e18ffa7ce28066f7a1baf — UNCHANGED since 2541, as required. No manifest edit made.
- Staging totals (staging + staging-cape-jones + staging-ual2): 58 files / 115,629,453 B — matches manifest counts exactly (41 + 15 + 2 files; 69,784,272 + 37,930,757 + 7,914,424 bytes).
- Manifest counts (counts block): files_pulled 58, total_bytes 115629453, clips_wired 127, previews_rendered 205 (verified: 205 files under previews/), pending_actions 4. No change. 127 clips with 0 missing staged_path and 0 missing preview; all 127 previews present on disk.
- RUN family in the manifest: 2 clips (quat-run, cj-run-02-03). No batch clip source pull this run: no new upstream file appeared in the 6 candidate dirs, so no new staging was needed; the RUN family sources are already staged from earlier batches (Quaternius glTF + cape-jones CMU BVH 02_03).
- Batch clip sources on disk (sizes match the 2582/2588 runs exactly):
  - staging/assets/free-pull-1/quaternius/gltf-animations/glTF/AnimationLibrary_Godot_Standard.gltf, 2,459,987 B, md5 4e8929db85366787e049f571ecb3f423.
  - staging-ual2/public/motion/ual/UAL2_Standard.glb, 7,914,300 B, md5 f45bace11b1268608fcaea194a17c1ba.
  - staging-cape-jones/3d-assets/animation/mocap-cmu/02_03.bvh, 135,012 B, md5 9b8f22e855e652df5a05779329c6cb96.
- Reference cross-check: BATCH-2588-RUN-LAND-SUMMARY.md (loader run => quat-run, frames 0-16, preview run.png; eye-check 2/2) agrees with this run's own fresh loader run below — not trusted on the reference alone. Both manifest-clip preview md5s/sizes in §5 match the 2582/2588 values exactly (0 changes).

## 4. Loader check (firsthand, bun, exit 0)
- Script: wh_batch2594_land_loader_check.mts (adapted from the 2593 script by sed 2593->2594; header comment adapted cleanly — "Batch 2594 RUN land run", "Resolves run". The check list already had run first in 2593, so no sed artifact: run appears exactly once as the REQUIRED resolution, walk/idle/sit/guard/dance/attack-punch/sit-enter/sit-exit/talk as spot-checks, intro + attack-kick as pending checks). Log: wh_batch2594_land_loader_check.log (4,055 B). Exit code: 0.
- clips: 127, actions human-player: 87.
- run => quat-run | Sprint_Loop | frames 0-16 | verified-direct-preview | previews/run.png | staging/assets/free-pull-1/quaternius/gltf-animations/glTF/AnimationLibrary_Godot_Standard.gltf — REQUIRED resolution, CONFIRMED.
- pendingReason run => null — REQUIRED, CONFIRMED.
- Spot-checks (all match 2593 exactly; loader log byte-identical to 2593 modulo the batch number, verified by diff):
  - walk => quat-walk | Walk_Loop | frames 0-32 | verified-direct-preview | previews/walk.png
  - idle => quat-idle | Idle_Loop | frames 0-60 | verified-direct-preview | previews/idle.png
  - sit => quat-sit | Sitting_Idle_Loop | frames 0-40 | verified-direct-preview | previews/sit.png
  - guard => cmu-guard-13-17 | 13_17 (Boxing) TRIMMED guard hold | frames 3176-3296 TRIM (preview 3236) | verified-direct-preview | previews/b2-guard-1317-3236.png
  - dance => cmu-dance-lambada | cmu_55_02_lambada_loop | frames 1-72 (preview 36) | verified-direct-preview | previews/b2-dance-lambada-36.png
  - attack-punch => quat-attack-punch | Punch_Jab | frames 0-20 | verified-direct-preview | previews/attack-punch-quaternius.png
  - sit-enter => quat-sit-enter | Sitting_Enter | frames 0-31 | verified-direct-preview | previews/b3-quat-Sitting_Enter.png
  - sit-exit => quat-sit-exit | Sitting_Exit | frames 0-24 | verified-direct-preview | previews/b3-quat-Sitting_Exit.png
  - talk => quat-talk | Idle_Talking_Loop | frames 0-70 | verified-direct-preview | previews/talk.png
  - intro => null | pendingReason: (full batch-3/4/5/8 no-intro-segment reason, unchanged) — CONFIRMED still unwired, no segment invented.
  - attack-kick => null | pendingReason: null — same as 2593 (pre-existing loader behaviour: the pending entry is keyed "attack-kick (from 143_24)", so the bare "attack-kick" lookup returns no reason; verified identical in the 2593 log, not a change by this run).

## 5. Eye-check — RUN family (firsthand, this run)
- quat-run (Sprint_Loop, previews/run.png, 375,270 B, md5 448f38ba530accb837cbf80d920beece): forward-leaning sprint stride — torso pitched forward, one leg driving forward with knee up, the other trailing back, arms pumping in opposition. Reads as a run, distinct from the walk stride. PASS.
- cj-run-02-03 (02_03 CMU BVH, previews/b5-run-0203-88-side.png, 332,679 B, md5 f181f997392b69949674b4c00ca00eec): stick-figure side render at frame 88 — long split stride, one leg forward / one back, arms bent and pumping, torso leaning forward. Reads as a run stride with longer stride than the walk takes, matching the batch-5 note (FK mean speed 0.44 vs ~0.2 for walks). PASS.
- RUN family eye-check: 2/2 PASS. No new render was needed: both verification frames are the staged previews, re-read firsthand this run (not trusted on the 2582/2588 reference alone).

## 6. Guardrails (firsthand)
- No GitHub push, no work-clone git changes, no src/assets changes, no sprites-bake/rigged changes. Staging only; manifest untouched (md5 a0ae2efd, unchanged since 2541).
- No Tekken-derived or unclear-origin file pulled or staged: the RUN family sources are Quaternius CC0 (glTF) and CMU motion-only BVH (02_03); the baked cape-jones run.glb was never pulled (RESTRICTED, T7-Alisa-derived rig).
- No payments, no Kaggle notebook/dataset creation, no paid tools. No new upstream pull (candidate dirs identical).
- No file was renamed, re-labelled, or overwritten by this run except this run's own probe files (created new) and the new 2594 scripts/summary.

## 7. What remains
- Stage 2 is closed except the retarget pass (STAGE-2-SUMMARY.md): 127 clips wired, all retarget_status pending, 4 pending actions (intro, attack-kick from 143_24, Pistol_Shoot, A_TPose) stay unwired until a genuine segment is found — no segment invented. The retarget pass itself is blocked on the coordinator items in STAGE-2-SUMMARY.md §"What remains" (spine ruling + canonical target rig files + bone names first).
- Next in the settled rotation: 2595 ATTACK-PUNCH.

## 8. End-of-run probes (firsthand, ~19:08 UTC)
- Lane-home end-append: animw-2594run-1305a.txt tail verified ("PROBE animw-2594run-1305a end-append"), md5 924f5b14ddc7fb4c0440842e6c891f7a.
- /tmp end-append: /tmp/animw-2594run-1305b.txt tail verified ("PROBE animw-2594run-1305b end-append"), md5 afc109c626b87f0586c87fe0b518f764.
- Boot at end: btime 1795374045 — UNCHANGED (reboot #62, 2026-11-22 19:00:45 UTC). Disk 76% used / 37G free at end. No EDQUOT anywhere in this run.

## 9. Land record
- This file: BATCH-2594-RUN-LAND-SUMMARY.md (lane home). Home BATCH-*-SUMMARY.md count 2,457 -> 2,458 after this land.
- Scripts kept in lane home: wh_batch2594_check_run.py, wh_batch2594_land_loader_check.mts, wh_batch2594_land_loader_check.log (4,055 B).
- Fresh upstream record: hidden_files/wh_batch2594_land_fresh_upstream.json (md5 624099ff — byte-identical to the 2593 baseline). Head/PRs record: hidden_files/wh_batch2594_head_prs.json (md5 18d3f96ff7ac8f5a677338059b5c488b).
- Worker probes: animw-2594run-1305a.txt (lane home), /tmp/animw-2594run-1305b.txt. Worker bulk: hidden_files/worker-bulk-2594.txt (5,500 B, md5 23350b3e).
