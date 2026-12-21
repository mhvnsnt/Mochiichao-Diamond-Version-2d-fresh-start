# BATCH 2588 — RUN — LAND SUMMARY

- Batch: 2588 RUN (settled rotation: 2587 WALK -> 2588 RUN -> 2589 ATTACK-PUNCH).
- Run start: 2026-11-22 04:21 CST / 10:21 UTC. Run end (land): 2026-11-22 ~04:23 CST / ~10:23 UTC.
- Verdict: LAND PASS.
- Collapse context: no new collapse during this run. Boot btime 1795341058 (Nov 22 09:50:58 UTC, reboot #60, the boot the 2587 run recorded) — UNCHANGED at start and end of this run. Writes FULL-OK throughout (gate probes below). Disk 76% used / 37G free at start and end.
- Slot-number note (firsthand evidence, stated plainly — the parent adjudicates the label): this run lands 2588 RUN per the settled rotation (2587 WALK -> 2588 RUN -> 2589 ATTACK-PUNCH; 2587 land summary §9 names 2588 RUN as next). No file was renamed by this run. Frame discrepancy, recorded honestly and NOT resolved by this run: the parent's MEMORY frame lists owed 1 slot (2566 AP) and a next dispatch of "a 2571 AP-label land run → 2566 AP", while the firsthand run chain continues 2578 DANCE -> 2579 GUARD -> 2580 SIT -> 2581 WALK -> 2582 RUN -> 2583 ATTACK-PUNCH -> 2584 DANCE -> 2585 GUARD -> 2586 SIT -> 2587 WALK -> 2588 RUN. Per the parent's dispatch this run, the MEMORY-frame owed dispatch is NOT followed — the consecutive firsthand land chain is the settled rotation, verified by the land files themselves. The 2566 AP question is left for the parent to adjudicate — no slot was re-labelled, re-landed, or skipped by this run.
- Prior batch: 2587 WALK LANDED immediately before this dispatch — BATCH-2587-WALK-LAND-SUMMARY.md, verified firsthand by read-back this run (15,575 B, md5 001cadc670615bf1add257b7cfb1a56a). Home BATCH-*-SUMMARY.md count 2,451 before this land -> 2,452 after.
- Duplicate guard: pre-land collision check found NO BATCH-2588* file in the lane home, /tmp, home root, or goal hidden_files (checked at ~10:21 UTC and re-checked immediately before landing, ~10:23 UTC — still clear). This run is the first and only 2588 land.

## 1. Gate probes (worker series animw-2588a, firsthand, ~10:21 UTC)
- /tmp create + append: /tmp/.probe-animw-2588a — rc=0 / rc=0, tail verified ("animw-2588a gate 2026-11-22T10:21:59Z" / "animw-2588a append 2026-11-22T10:21:59Z").
- Home-root create + append: ~/parent-probe-animw-2588a.txt — rc=0 / rc=0, tail verified.
- Lane-home create + append: ~/workspace/mochiichao-work/western-heart-anims/.probe-animw-2588a — rc=0 / rc=0, tail verified.
- Goal hidden_files create + append: ~/workspace/goals/mochiichao-fresh-start-repo/hidden_files/parent-probe-animw-2588a.txt — rc=0 / rc=0, tail verified.
- Bulk write: hidden_files/worker-bulk-2588.txt — exactly 5,500 B, rc=0, md5 23350b3ee6f02028c2d68babc7aa78b9, verified ON DISK with `stat` + `md5sum` (python exact-byte write of 'x' x 5500). Real file on disk, not a memory-only value. (Same md5 as the parent bulk this run — same content, as expected.)
- Parent bulk cross-check (firsthand): hidden_files/parent-bulk-0420.txt — 5,500 B, md5 23350b3ee6f02028c2d68babc7aa78b9 — matches the dispatch value exactly.
- Note: this run's worker probe files are new files (no pre-existing animw-2588a probe file existed on any path before the create — the duplicate guard covered BATCH-2588* and the probe creates found no prior file). Nothing was overwritten.
- Boot at run start: btime 1795341058 — reboot #60, ending the write collapse (same boot the 2587 run recorded). No new reboot.
- No concurrent 2588 worker: no BATCH-2588* file existed on home, /tmp, lane home, or goal hidden_files at the pre-land check (re-checked immediately before landing — still clear).
- Result: FULL-OK. No EDQUOT (Errno 122) anywhere. Post-reboot clearance holding.

## 2. Upstream re-verification (fresh, custom.github-api connector route, ~10:22 UTC)
- Fresh fetch script: wh_batch2588_check_run.py (adapted from wh_batch2587_check_run.py by sed 2587->2588 / 2586->2587 / WALK->RUN; the script is kept in the lane home — NOT /tmp, per the post-reboot lesson that /tmp staging is destroyed by reboots). No sed miss in the script (docstring, OUT/PREV/HEAD_OUT paths, and DIFF labels all adapted; verified by grep after adapting — the 6 remaining "2587" strings are legitimate baseline references).
- Fresh upstream JSON saved to hidden_files/wh_batch2588_land_fresh_upstream.json — 9,200 B, md5 624099ffcbf609e540dd7239aad7c87d — entry-level comparison (name/sha/size/type, normalized): ALL 6 DIRS IDENTICAL vs 2587 baseline (upstream JSON md5 624099ff), 0 differences. Fresh JSON md5 is byte-identical to the 2587 baseline file.
  - mhvnsnt/western-heart/anims/show/cape-jones — 13 entries, IDENTICAL.
  - mhvnsnt/western-heart/assets/free-pull-1/cmu-mocap/fighting — 16 entries, IDENTICAL.
  - mhvnsnt/western-heart/game/assets/anim/oss/community — 11 entries, IDENTICAL.
  - mhvnsnt/cape-jones/3d-assets/animation/mocap-cmu — 15 entries, IDENTICAL.
  - mhvnsnt/cape-jones/3d-assets/animation/mocap-sit — 2 entries, IDENTICAL.
  - mhvnsnt/AshLane-prototype/public/motion/ual — 5 entries, IDENTICAL.
- Western-heart main head: 9f65d26a70baacf54125f8509cb3e1031eef0d9c, 2026-11-22T04:49:01Z, "Merge pull request #1831 from mhvnsnt/lane-1d/doa6-ifp-bank — Lane 1D: DOA6 complete animation bank (GTAV06 .ifp packs -> wh-anim/1)". HEAD UNCHANGED vs the 2587 baseline (same sha, same date, same merge). The DOA6 bank is commercial-derived -> RESTRICTED, not a wiring candidate; the 6 candidate dirs are unchanged. No pull from wh-anim/1.
- Open PRs: 47, unchanged vs 2587 baseline (same 47 numbers as a set). Full list saved in hidden_files/wh_batch2588_head_prs.json (761 B, md5 fee4767573c0749e31d92d3654ca1981 — identical bytes to the 2587 baseline file).
- Note: no new upstream file appeared in the 6 candidate dirs, so no new staging pull was needed this run.

## 3. Manifest + staging (firsthand)
- wiring-manifest.json md5: a0ae2efdfd3e18ffa7ce28066f7a1baf — UNCHANGED since 2541, as required. No manifest edit made.
- Staging totals (staging + staging-cape-jones + staging-ual2): 58 files / 115,629,453 B — matches manifest counts exactly (41 + 15 + 2 files; 69,784,272 + 37,930,757 + 7,914,424 bytes).
- Manifest counts (counts block): files_pulled 58, total_bytes 115629453, clips_wired 127, previews_rendered 205 (verified: 205 files under previews/), pending_actions 4. No change. 127 clips with 0 missing staged_path and 0 missing preview; all 127 previews present on disk.
- RUN family in the manifest: 2 clips (quat-run, cj-run-02-03). No batch clip source pull this run: no new upstream file appeared in the 6 candidate dirs, so no new staging was needed; the RUN family sources are already staged from earlier batches (Quaternius glTF + cape-jones CMU BVH 02_03).
- Batch clip sources on disk (sizes match the 2582 run exactly):
  - staging/assets/free-pull-1/quaternius/gltf-animations/glTF/AnimationLibrary_Godot_Standard.gltf, 2,459,987 B.
  - staging-cape-jones/3d-assets/animation/mocap-cmu/02_03.bvh, 135,012 B (verified on disk this run; matches the 2582 run exactly).
- Reference cross-check: BATCH-2582-RUN-LAND-SUMMARY.md (loader run => quat-run, frames 0-16, preview run.png; eye-check 2/2) agrees with this run's own fresh loader run below — not trusted on the reference alone.

## 4. Loader check (firsthand, bun, exit 0)
- Script: wh_batch2588_land_loader_check.mts (adapted from the 2587 script by sed 2587->2588 / 2586->2587 / WALK->RUN; the header comment was corrected by direct edit to "Resolves run + ..." before running — the stale "walk" header inherited from 2587 was fixed this run, not carried forward; the check list itself was verified after adapting — run is the REQUIRED resolution and walk is still checked as a spot-check; no duplicate family-name entry). Log: wh_batch2588_land_loader_check.log (4,055 B). Exit code: 0.
- clips: 127, actions human-player: 87.
- run => quat-run | Sprint_Loop | frames 0-16 | verified-direct-preview | previews/run.png | staging/assets/free-pull-1/quaternius/gltf-animations/glTF/AnimationLibrary_Godot_Standard.gltf — REQUIRED resolution, CONFIRMED.
- pendingReason run => null — REQUIRED, CONFIRMED.
- Spot-checks (all match 2587 exactly):
  - walk => quat-walk | Walk_Loop | frames 0-32 | verified-direct-preview | previews/walk.png
  - idle => quat-idle | Idle_Loop | frames 0-60 | verified-direct-preview | previews/idle.png
  - sit => quat-sit | Sitting_Idle_Loop | frames 0-40 | verified-direct-preview | previews/sit.png
  - guard => cmu-guard-13-17 | 13_17 (Boxing) TRIMMED guard hold | frames 3176-3296 TRIM (preview 3236) | verified-direct-preview | previews/b2-guard-1317-3236.png
  - dance => cmu-dance-lambada | cmu_55_02_lambada_loop | frames 1-72 (preview 36) | verified-direct-preview | previews/b2-dance-lambada-36.png
  - attack-punch => quat-attack-punch | Punch_Jab | frames 0-20 | verified-direct-preview | previews/attack-punch-quaternius.png
  - sit-enter => quat-sit-enter | Sitting_Enter | frames 0-31 | verified-direct-preview | previews/b3-quat-Sitting_Enter.png
  - sit-exit => quat-sit-exit | Sitting_Exit | frames 0-24 | verified-direct-preview | previews/b3-quat-Sitting_Exit.png
  - talk => quat-talk | Idle_Talking_Loop | frames 0-70 | verified-direct-preview | previews/talk.png
  - intro => null (pending reason present, intro unwired — no segment invented); attack-kick => null.

## 5. Eye-check — RUN family, 2 preview files viewed firsthand
The manifest registers 2 RUN-family clips (actions run, incl. the CMU run source 02_03). Both md5s/sizes match the 2582 cross-check values exactly (0 changes):
1. previews/run.png — md5 448f38ba530accb837cbf80d920beece, 375,270 B — PASS. Orange mannequin in a forward-leaning sprint: torso pitched forward, one leg driving forward with knee bent, the other leg trailing back, arms pumping (one fist forward at chest, the other back). Unmistakably a run/sprint.
2. previews/b5-run-0203-88-side.png — md5 f181f997392b69949674b4c00ca00eec, 332,679 B — PASS. Grey FK stick figure, side view: mid-stride run, one leg forward bent, one leg back extended, arms bent and pumping at the sides, torso leaning forward. Clearly a run stride.
- Contrast check (firsthand): RUN previews show an airborne sprint lean with pumping arms and a driving knee, clearly distinct from idle (standing upright, feet planted, arms down), walk (upright mid-stride, no forward pitch), sit (hips low, knees bent ~90°, seated), guard (fists raised, staggered stance, viewed in the 2586 run), and dance (raised-arm flourish/step, viewed in the 2584 run).
- Eye-check: 2/2 viewed firsthand.

## 6. Sprite-run record + live Pages (firsthand)
- Sprite-run record: grep -c "2588" in ~/workspace/mochiichao-work/sprite-art-lane-log.md returns 1 — inspected explicitly: the single hit is a coincidental substring inside a media-file UUID (line 355: "...c76a322588c8.webp"), NOT a batch-2588 sprite-run record. Zero batch-2588 sprite-run records exist; absence inspected explicitly, not assumed. (For comparison, grep -c "2587" returns 0.)
- Live Pages: curl https://mhvnsnt.github.io/Mochiichao-Diamond-Version-2d-fresh-start/ firsthand — HTTP 404, 9,115 B ("Site not found", GitHub Pages). Expected standing blocker; no republish attempted — not this run's job.

## 7. Verification
- Gate probes: FULL-OK all four paths + 5,500 B bulk md5 23350b3ee6f02028c2d68babc7aa78b9, verified on disk. Parent bulk cross-check md5 23350b3ee6f02028c2d68babc7aa78b9 matches dispatch. Boot unchanged (1795341058). No new collapse during this run.
- Upstream: ALL 6 candidate dirs IDENTICAL vs 2587 baseline; western-heart head 9f65d26a70baacf54125f8509cb3e1031eef0d9c unchanged; open PRs 47 unchanged.
- Manifest: md5 a0ae2efdfd3e18ffa7ce28066f7a1baf unchanged; staging 58 files / 115,629,453 B matches.
- Loader: bun exit 0; run => quat-run | Sprint_Loop | frames 0-16 | verified-direct-preview | previews/run.png CONFIRMED; all 10 spot-checks match 2587.
- Eye-check: 2/2 viewed firsthand, all PASS, md5s/sizes match the 2582 cross-check exactly.
- Live Pages: HTTP 404 (standing blocker, expected).

## 8. End probes + boot check + size/md5
- End probe appends (worker series animw-2588a, ~10:23 UTC): /tmp, home-root, lane-home, and goal hidden_files appends rc=0, tails verified.
- Boot: btime 1795341058 — UNCHANGED during this run. No new collapse during this run.
- Disk: 76% used / 37G free at end. No EDQUOT during this run.
- Landed: BATCH-2588-RUN-LAND-SUMMARY.md in the lane home (this file). Size + md5 verified after writing (see below).
- Home BATCH-*-SUMMARY.md count: 2,451 -> 2,452.

## 9. Next batch
- Next batch: 2589 ATTACK-PUNCH (settled rotation: 2588 RUN -> 2589 ATTACK-PUNCH -> 2590 DANCE). Fresh re-run from sources — never copy-backs from destroyed /tmp records.

## Files produced / touched this run (lane home, unless noted)
- wh_batch2588_check_run.py (new, adapted from 2587 script)
- wh_batch2588_land_loader_check.mts (new, adapted from 2587 script; header comment fixed)
- wh_batch2588_land_loader_check.log (new, bun exit 0, 4,055 B)
- BATCH-2588-RUN-LAND-SUMMARY.md (this file — landed)
- Goal hidden_files/wh_batch2588_land_fresh_upstream.json (new, 9,200 B, md5 624099ffcbf609e540dd7239aad7c87d)
- Goal hidden_files/wh_batch2588_head_prs.json (new, 761 B, md5 fee4767573c0749e31d92d3654ca1981)
- Goal hidden_files/worker-bulk-2588.txt (new, 5,500 B, md5 23350b3ee6f02028c2d68babc7aa78b9)
- Gate probe files: /tmp/.probe-animw-2588a, ~/parent-probe-animw-2588a.txt, lane-home .probe-animw-2588a, hidden_files/parent-probe-animw-2588a.txt

## Hard limits honored
Local staging only. No GitHub push, no work-clone git changes, no src/assets/ changes, no clobbering other lanes. No manifest edit. No wh-anim/1 pull (DOA6 restricted). Nothing Tekken-derived or of unclear commercial origin staged for a public-repo push. No payments, no Kaggle notebook/dataset creation, no paid tools. No other batch worked on.
