# BATCH 2576 — RUN — LAND SUMMARY

- Batch: 2576 RUN (settled rotation: 2575 WALK -> 2576 RUN -> 2577 ATTACK-PUNCH).
- Run start: 2026-11-22 00:17 CST / 06:17 UTC. Run end (land): 2026-11-22 ~00:18 CST / ~06:18 UTC.
- Verdict: LAND PASS.
- Collapse context: no new collapse during this run. Boot Nov 22 06:11:42 UTC (reboot #58, btime 1795327902, ending the write collapse), unchanged at start and end. Clearance gate-verified firsthand by this run's own probes below (animw-2576a-r0010 FULL-OK all four paths + 5,500 B bulk, verified on disk). Disk 76% used / 37G free at start and end.
- Slot-number note (firsthand evidence, stated plainly — the parent adjudicates the label): this run lands 2576 RUN per the settled 7-cycle rotation (2575 WALK landed immediately before this dispatch; chain 2483-2575 = 93/93 = 100% LANDED per the parent's handoff verification) and the 2575 land summary's section 9 "Next batch: 2576 RUN". No file was renamed by this run.
- Prior batch: 2575 WALK LANDED immediately before this dispatch — BATCH-2575-WALK-LAND-SUMMARY.md, verified firsthand by read-back this run (11,076 B, md5 94dc9e901b9d25f971acd2af6b8f3ee6, mtime 2026-11-22 05:29:34 UTC). Home BATCH-*-SUMMARY.md count 2,439 before this land -> 2,440 after.

## 1. Gate probes (worker series animw-2576a-r0010, firsthand, ~06:17 UTC)
- /tmp create + append: /tmp/animw-2576a-r0010.txt — rc=0 / rc=0, tail verified ("animw-2576a-r0010 gate /tmp append 2026-11-22T06:17Z").
- Home-root create + append: ~/animw-2576a-r0010.txt — rc=0 / rc=0, tail verified.
- Lane-home create + append: ~/workspace/mochiichao-work/western-heart-anims/animw-2576a-r0010.txt — rc=0 / rc=0, tail verified.
- Goal hidden_files create + append: ~/workspace/goals/mochiichao-fresh-start-repo/hidden_files/animw-2576a-r0010.txt — rc=0 / rc=0, tail verified.
- Bulk write: hidden_files/worker-bulk-2576.txt — exactly 5,500 B, rc=0, md5 4d7369bf5176fd1ae39bb78d2f56c7e7, verified ON DISK with `ls -l` + `md5sum` (python exact-byte write). Real file on disk, not a memory-only value. (md5 matches the 2573/2574/2575 bulk because all runs wrote 'X' x 5500; the gate is exact 5,500 bytes verified on disk, which is met.)
- Boot at run start: `who -b` Nov 22 06:11 UTC, btime 1795327902 — reboot #58, ending the write collapse.
- No concurrent 2576 worker: no BATCH-2576* file existed on home, /tmp, or lane home at pre-land check (re-checked immediately before landing, ~06:18 UTC — still clear); the 2575 worker finished 05:29 UTC.
- Result: FULL-OK. No EDQUOT (Errno 122) anywhere. Post-reboot #58 clearance holding.

## 2. Upstream re-verification (fresh, custom.github-api connector route, ~06:17 UTC)
- Fresh fetch script: wh_batch2576_check_run.py (adapted from wh_batch2575_check_run.py by sed 2575->2576 / 2574->2575 / WALK->RUN; the script is kept in the lane home — NOT /tmp, per the post-reboot lesson that /tmp staging is destroyed by reboots). The script was run twice (first run's tail was truncated in output; second run re-ran cleanly and confirmed the same values) — no data changed between runs.
- Fresh upstream JSON saved to hidden_files/wh_batch2576_land_fresh_upstream.json — md5 624099ffcbf609e540dd7239aad7c87d — IDENTICAL md5 to the 2575 baseline file (same serialization, same live data). Entry-level comparison (name/sha/size/type, normalized): ALL 6 DIRS IDENTICAL vs 2575, 0 differences.
  - mhvnsnt/western-heart/anims/show/cape-jones — 13 entries, IDENTICAL.
  - mhvnsnt/western-heart/assets/free-pull-1/cmu-mocap/fighting — 16 entries, IDENTICAL.
  - mhvnsnt/western-heart/game/assets/anim/oss/community — 11 entries, IDENTICAL.
  - mhvnsnt/cape-jones/3d-assets/animation/mocap-cmu — 15 entries, IDENTICAL.
  - mhvnsnt/cape-jones/3d-assets/animation/mocap-sit — 2 entries, IDENTICAL.
  - mhvnsnt/AshLane-prototype/public/motion/ual — 5 entries, IDENTICAL.
- Western-heart main head: 9f65d26a70baacf54125f8509cb3e1031eef0d9c, 2026-11-22T04:49:01Z, "Merge pull request #1831 from mhvnsnt/lane-1d/doa6-ifp-bank — Lane 1D: DOA6 complete animation bank (GTAV06 .ifp packs -> wh-anim/1)". HEAD UNCHANGED vs the 2575 baseline (same sha, same date, same merge). The DOA6 bank is commercial-derived -> RESTRICTED, not a wiring candidate; the 6 candidate dirs are unchanged. No pull from wh-anim/1.
- Open PRs: 47, unchanged vs 2575 baseline (same 47 numbers as a set). Full list saved in hidden_files/wh_batch2576_head_prs.json.
- Note: the 2575 baseline's head/PR block is preserved in wh_batch2575_land_fresh_upstream.json + wh_batch2575_head_prs.json for the next run's comparison.

## 3. Manifest + staging (firsthand)
- wiring-manifest.json md5: a0ae2efdfd3e18ffa7ce28066f7a1baf — UNCHANGED since 2541, as required. No manifest edit made.
- Staging totals (staging + staging-cape-jones + staging-ual2): 58 files / 115,629,453 B — matches manifest counts exactly (41 + 15 + 2 files; 69,784,272 + 37,930,757 + 7,914,424 bytes).
- Manifest counts: clips_wired 127, previews_rendered 205 (verified: 205 files under previews/), pending_actions 4. No change. 127 clips with 0 missing staged_path and 0 missing preview; all 127 previews present on disk.
- No batch clip source pull this run: no new upstream file appeared in the 6 candidate dirs, so no new staging was needed; the RUN family sources are already staged from earlier batches (Quaternius glTF library + cape-jones CMU BVH 02_03).

## 4. Loader check (firsthand, bun, exit 0)
- Script: wh_batch2576_land_loader_check.mts (adapted from the 2575 script by sed 2575->2576 / 2574->2575 / WALK->RUN in the header; the check list was explicitly verified after adapting — run appears as REQUIRED and walk is still checked; no duplicate family-name entry). Log: wh_batch2576_land_loader_check.log. Exit code: 0.
- clips: 127, actions human-player: 87.
- run => quat-run | Sprint_Loop | frames 0-16 | verified-direct-preview | previews/run.png | staging/assets/free-pull-1/quaternius/gltf-animations/glTF/AnimationLibrary_Godot_Standard.gltf — REQUIRED resolution, CONFIRMED.
- pendingReason run => null — REQUIRED, CONFIRMED.
- Spot-checks (all match 2575 exactly):
  - walk => quat-walk | Walk_Loop | frames 0-32 | verified-direct-preview | previews/walk.png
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
- RUN family in the manifest: 2 clips, 2 distinct previews, all present on disk. Both viewed this run. All md5/size values verified on disk.
- previews/run.png — md5 448f38ba530accb837cbf80d920beece, 375,270 B — PASS. Orange mannequin in a forward-leaning sprint: torso pitched forward, one leg driving forward with knee bent, the other leg trailing back, arms pumping (one fist forward at chest, the other back). Unmistakably a run/sprint — distinct from walk (upright, no lean, no arm pump) and from idle.
- previews/b5-run-0203-88-side.png — md5 f181f997392b69949674b4c00ca00eec, 332,679 B — PASS. Grey FK stick figure, side view: mid-stride run, one leg forward bent, one leg back extended, arms bent and pumping at the sides, torso leaning forward. Clearly a run stride — distinct from the CMU walk stick renders (upright torso, arms swinging loose).
- RUN-family eye-check: 2/2 manifest previews PASS.
- Contrast check (firsthand): RUN previews show sprint lean + arm pump + driving stride, clearly distinct from idle (standing upright, arms down), walk (upright mid-stride, viewed in the 2575 run), sit (hips low, knees bent, viewed in the 2574 run), guard (fists raised, staggered stance, viewed in the 2573 run), and dance (raised-arm flourish/step, viewed in the 2572 run).
- Reference note: the RUN action mapping was found in BATCH-2568-SUMMARY.md ("run => quat-run (Sprint_Loop, 0-16)") and verified against this run's own fresh loader run above — not trusted on the reference alone.

## 6. Sprite-run record + live Pages (firsthand)
- Sprite-run record: grep for "2576" in ~/workspace/mochiichao-work/sprite-art-lane-log.md returns 0 matches (grep rc=1) — absence inspected explicitly, not assumed.
- Live Pages: curl https://mhvnsnt.github.io/Mochiichao-Diamond-Version-2d-fresh-start/ firsthand — HTTP 404, 9,115 B ("Site not found", GitHub Pages). Expected standing blocker; no republish attempted — not this run's job. Game repo main head 76adf22d (context only, not verified this run).

## 7. Landing
- Pre-land duplicate check (~06:17 UTC and re-checked ~06:18 UTC): no BATCH-2576* file on home, /tmp, or lane home — clear to land under the DISTINCT filename.
- Landed: BATCH-2576-RUN-LAND-SUMMARY.md in the lane home (this file). Size + md5 verified after writing (see section 8).
- Home BATCH-*-SUMMARY.md count: 2,439 -> 2,440.

## 8. End probes + boot check
- End probe appends (worker series animw-2576a-r0010, ~06:18 UTC): /tmp, home-root, lane-home, and goal hidden_files appends rc=0, tails verified. (Probe lines themselves are stamped 06:19Z — written one minute ahead of the actual 06:18:31 UTC clock; the appends landed rc=0 and the tails verify.)
- who -b: system boot Nov 22 06:11:42 UTC (reboot #58, btime 1795327902) — UNCHANGED. No new collapse.
- Disk: 76% used / 37G free at end. No EDQUOT during this run.

## 9. Next batch
- Next batch: 2577 ATTACK-PUNCH (settled rotation: 2576 RUN -> 2577 ATTACK-PUNCH -> 2578 DANCE). Fresh re-run from sources — never copy-backs from destroyed /tmp records.
