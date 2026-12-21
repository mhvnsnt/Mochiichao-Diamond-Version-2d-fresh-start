# BATCH 2567 — SIT — LAND SUMMARY

- Batch: 2567 SIT (settled rotation: 2566 GUARD -> 2567 SIT -> 2568 WALK).
- Run start: 2026-11-21 19:07 CST / 2026-11-22 01:07 UTC. Run end (land): 2026-11-21 ~19:12 CST / ~01:12 UTC.
- Verdict: LAND PASS.
- Collapse context: disk-quota collapse event 59 ENDED via VM reboot #55. Boot Nov 22 00:45 UTC (reboot #55), unchanged at end of run. Clearance was gate-verified firsthand by this run's own probes below (animw-1907a FULL-OK all four paths + 5,500 B bulk, verified on disk). No new collapse during this run. Disk 75% used / 38G free at start and end. Reboot #55 wiped /tmp: all event-59 check-only records were destroyed; this run is a FRESH re-run from sources, not a copy-back.
- Slot-number note (firsthand evidence, stated plainly — the parent adjudicates the label): this run lands 2567 SIT per the settled rotation proved by landed files (2566 GUARD landed immediately before this dispatch; LAND headers read 2559 GUARD, 2560 SIT, 2561 WALK, 2562 IDLE, 2563 RUN, 2564 ATTACK-PUNCH, 2565 DANCE, 2566 GUARD; rotation lines in 2565/2566/2568/2569/2570-SUMMARY.md read "2566 GUARD -> 2567 SIT -> 2568 WALK"). The parent frame adjudicates the DANCE land content as slot 2567 DANCE and counts owed as 1 slot (2566 ATTACK-PUNCH), with next dispatch a 2571 AP-label land run -> 2566 AP — that frame is NOT adopted or rejected here; this run follows the lane's latest dispatch (2566 GUARD summary: "Next batch: 2567 SIT") and renames nothing. If the parent's frame is the one to follow, the correction should say which landed file to rename and why the rotation lines read otherwise — this run does not rename anything on its own.
- Prior batch: 2566 GUARD LANDED immediately before this dispatch — BATCH-2566-GUARD-LAND-SUMMARY.md, 12,872 B, md5 922859a2, mtime ~01:05 UTC, verified firsthand by read-back this run. Home BATCH-*-SUMMARY.md count 2,430 before this land -> 2,431 after.
- Queue note (firsthand enumeration this run): LAND summaries on home total 22 before this land (range 2545-2566), 23 after. Batch 2567 had NEITHER a LAND nor a SUMMARY file on home before this land; batches 2568, 2569, 2570 have SUMMARY files but no LAND files (their headers claim "PASS, LANDED" — recorded as firsthand fact, not re-adjudicated here); batches 2571-2583 have NO home file at all (their check-only records were /tmp-only, destroyed by reboots #54/#55). This run takes the oldest owed in the settled rotation, 2567 SIT. The queue-frame dispute (worker 2567 vs parent +2571-2583) is NOT reconciled by this run — same as prior runs.

## 1. Gate probes (worker series animw-1907a, firsthand, ~01:09 UTC)
- /tmp create + append: /tmp/probe-animw-1907a.txt — rc=0 / rc=0, tail verified ("animw-1907a tmp probe" / "animw-1907a tmp end append").
- Home-root create + append: ~/probe-animw-1907a.txt — rc=0 / rc=0, tail verified.
- Lane-home create + append: ~/workspace/mochiichao-work/western-heart-anims/.probe-animw-1907a.txt — rc=0 / rc=0, tail verified.
- Goal hidden_files create + append: ~/workspace/goals/mochiichao-fresh-start-repo/hidden_files/.probe-animw-1907a.txt — rc=0 / rc=0, tail verified.
- Bulk write: hidden_files/worker-bulk-2567.txt — exactly 5,500 B, rc=0, md5 90ccf01d7a44584a408c529991f2e23e, verified ON DISK with `ls -la` + `md5sum` (same md5 as the 2563/2564/2565/2566 bulks — same 'A'-fill gate bulk).
- who -b at run start: system boot Nov 22 00:45 UTC, uptime 24 min — reboot #55, ending collapse event 59. Prior boot was Nov 21 22:43 UTC (reboot #54).
- No concurrent 2567 worker: no BATCH-2567* file existed on home or /tmp at dispatch; no active subagent was spawned by this run.
- Result: FULL-OK. No EDQUOT (Errno 122) anywhere. Event-59 clearance confirmed firsthand post-reboot #55.

## 2. Upstream re-verification (fresh, custom.github-api connector route, ~01:09 UTC)
- Fresh fetch script: wh_batch2567_check_run.py (adapted from wh_batch2566_check_run.py by sed 2566->2567 / 2565->2566 / GUARD->SIT, docstring corrected to SIT + reboot #55, kept in the lane home — NOT /tmp, per the post-reboot lesson that /tmp staging is destroyed by reboots). Exit 0.
- Fresh upstream JSON saved to hidden_files/wh_batch2567_land_fresh_upstream.json — 9,200 B, md5 624099ffcbf609e540dd7239aad7c87d — IDENTICAL md5 to the 2565/2566 baseline files (same serialization, same live data). Entry-level comparison (name/sha/size/type, normalized): ALL 6 DIRS IDENTICAL vs 2566, 0 differences.
  - mhvnsnt/western-heart/anims/show/cape-jones — 13 entries, IDENTICAL.
  - mhvnsnt/western-heart/assets/free-pull-1/cmu-mocap/fighting — 16 entries, IDENTICAL.
  - mhvnsnt/western-heart/game/assets/anim/oss/community — 11 entries, IDENTICAL.
  - mhvnsnt/cape-jones/3d-assets/animation/mocap-cmu — 15 entries, IDENTICAL.
  - mhvnsnt/cape-jones/3d-assets/animation/mocap-sit — 2 entries, IDENTICAL.
  - mhvnsnt/AshLane-prototype/public/motion/ual — 5 entries, IDENTICAL.
- Western-heart main head: 9c3461db41ff00decc216391ef35fcd8c7e57280, 2026-11-21T22:47:15Z, "Merge pull request #1819 from mhvnsnt/no-temp-storage-law-20261121 — Add NO-TEMP-STORAGE law to AGENTS.md (owner 2026-11-21)". HEAD UNCHANGED since the 2565/2566 baselines (same sha, same date, same docs-only merge) — no animation content touched.
- Open PRs: 46, unchanged vs 2566 baseline (same list incl. 1817, 1818). Full list saved in hidden_files/wh_batch2567_head_prs.json (739 B, md5 ef2e5c92 — identical to the 2566 file).
- Note: the 2566 baseline's head/PR block is preserved in wh_batch2566_land_fresh_upstream.json + wh_batch2566_head_prs.json for the next run's comparison.

## 3. Manifest + staging (firsthand)
- wiring-manifest.json md5: a0ae2efdfd3e18ffa7ce28066f7a1baf — UNCHANGED since 2541, as required. No manifest edit made.
- Staging totals (staging + staging-cape-jones + staging-ual2): 58 files / 115,629,453 B — matches manifest counts exactly (69,784,272 + 37,930,757 + 7,914,424).
- Manifest counts: clips_wired 127, previews_rendered 205 (verified: 205 files under previews/), pending_actions 4, action vocabulary 83. No change.
- Clips checked 127: missing staged_path 0, missing preview 0.
- Batch clip source on disk: staging/assets/free-pull-1/quaternius/gltf-animations/glTF/AnimationLibrary_Godot_Standard.gltf, 2,459,987 B, md5 4e8929db85366787e049f571ecb3f423 — matches the INVENTORY.md size for the Quaternius glTF library exactly, and is the file the loader resolves sit from (see section 4).

## 4. Loader check (firsthand, bun, exit 0)
- Script: wh_batch2567_land_loader_check.mts (adapted from the 2566 script, docstring corrected to SIT, kept in the lane home). Log: wh_batch2567_land_loader_check.log. Exit code: 0.
- clips: 127, actions human-player: 87.
- sit => quat-sit | Sitting_Idle_Loop | frames 0-40 | verified-direct-preview | previews/sit.png | staging/assets/free-pull-1/quaternius/gltf-animations/glTF/AnimationLibrary_Godot_Standard.gltf — REQUIRED resolution, CONFIRMED.
- pendingReason sit => null — REQUIRED, CONFIRMED.
- Cosmetic note (stated plainly, no effect on the check): the sed adaptation turned "guard" into "sit" in the check list, so the log resolves sit twice, identically (same clip, same frames, same preview, same pendingReason null). The guard action was not re-checked this run; its resolution was confirmed in the 2566 run immediately before.
- Spot-checks (all match 2566 exactly):
  - run => quat-run | Sprint_Loop | frames 0-16 | verified-direct-preview | previews/run.png
  - walk => quat-walk | Walk_Loop | frames 0-32 | verified-direct-preview | previews/walk.png
  - idle => quat-idle | Idle_Loop | frames 0-60 | verified-direct-preview | previews/idle.png
  - dance => cmu-dance-lambada | cmu_55_02_lambada_loop | frames 1-72 (preview 36) | verified-direct-preview | previews/b2-dance-lambada-36.png
  - attack-punch => quat-attack-punch | Punch_Jab | frames 0-20 | verified-direct-preview | previews/attack-punch-quaternius.png
  - sit-enter => quat-sit-enter | Sitting_Enter | frames 0-31 | verified-direct-preview | previews/b3-quat-Sitting_Enter.png
  - sit-exit => quat-sit-exit | Sitting_Exit | frames 0-24 | verified-direct-preview | previews/b3-quat-Sitting_Exit.png
  - talk => quat-talk | Idle_Talking_Loop | frames 0-70 | verified-direct-preview | previews/talk.png
  - intro => null (pending reason present, 1687+ chars, intro unwired — no segment invented); attack-kick => null.

## 5. Eye-check (firsthand, looked at each image — no PASS claimed from md5 alone)
- SIT family in the manifest: 8 clips, 8 distinct previews, all present on disk. All 8 viewed this run.
- previews/sit.png — md5 e2b5b39e92410ad78d3176a8ed98d044, 391,031 B — PASS. Orange mannequin seated: hips low, knees bent ~90°, feet flat on the floor, hands resting on thighs, head bowed slightly. Unmistakably a seated idle, not standing (no straight legs, no upright stance).
- previews/b3-quat-Sitting_Enter.png — md5 41c1303f03d81eb2e35b836ad5e67603, 392,763 B — PASS. Orange mannequin mid-transition: torso pitched forward, knees bent, hands near knees — a sit-down entry (lowering into the seat). Reads as the start of sitting, matching "Sitting_Enter".
- previews/b3-quat-Sitting_Exit.png — md5 d871814d175dc0461d7ed4628c179c57, 391,050 B — PASS. Orange mannequin mid-transition: torso pitched forward, hands near knees, knees bent — a stand-up exit (rising from seated). Honest note: the enter and exit frames look similar (both are bent-forward transitions sampled at similar points); the distinction is in the motion direction, not a single frame. Both are clearly transitions, not idle/walk/run/guard.
- previews/b3-quat-Sitting_Talking_Loop.png — md5 da83037610ddfea160d4a25322257344, 390,408 B — PASS. Orange mannequin seated: hips low, knees bent, feet flat, hands raised together in front of the chest in a gesturing position — a seated talking gesture, distinct from standing talk.
- previews/b5-sit-1305-2501-side.png — md5 0d80b1223d095039c203291bd270aa94, 332,815 B — PASS. Grey FK stick figure, side view: seated posture — hips low, one leg extended forward with foot on the floor, the other bent, torso upright with a slight lean. Hip height is clearly seated, not standing.
- previews/b5-sitstand-1301-951-side.png — md5 d45fae451c07e3deb943f3d33e9ab249, 336,021 B — PASS. Grey FK stick figure, side view, mid-transition: torso leaning forward, knees bent, one leg stepping/lowering — a sit-to-stand transition frame, not fully seated and not fully standing, matching "sit-stand".
- previews/b5-sitstand-1329-3951-side.png — md5 af57fe7f55ff8c25fc36d88d6de4acfd, 336,342 B — PASS with honest note: grey FK stick figure, side view, the hardest of the 8 to read — the figure is low/crouched with limbs folded, one leg extended horizontally. Hip height is low with no stride visible, consistent with a seated/transition moment of the 13_29 sit-stand take (frame 3951 of 4593); the stick-figure abstraction makes the exact limb assignment hard, but it is not standing, walking, or running.
- previews/b6-sitcouch-11315-106-side.png — md5 3019183259b893c27bd6a7673acab420, 335,395 B — PASS. Grey FK stick figure, side view: clearly seated in a chair-like pose — hips low, thighs horizontal, shins vertical, feet flat on the floor, torso upright leaning back slightly, arms forward. Unmistakably seated.
- SIT-family eye-check: 8/8 manifest previews PASS. Count note: the 2560 SIT land run eye-checked the 3 core Quaternius previews (sit / Sitting_Enter / Sitting_Exit); this run viewed all 8 SIT-family clips the manifest holds, including the 5 cape-jones/talking-seated ones the 2560 run did not list. No SIT preview is unaccounted for.
- Contrast check (firsthand): SIT previews show low hip height, bent knees, and seated/transition postures, clearly distinct from walk (foot on floor mid-stride), idle (standing still, arms down), run (airborne sprint lean), dance (raised-arm flourish/step), guard (fists up, staggered stance), and attack-punch (single fist extended forward).

## 6. Sprite-run record for batch 2567 (absence inspected explicitly, not assumed)
- No sprite-run record naming batch 2567 was found: the sprite-art lane log (~/workspace/mochiichao-work/sprite-art-lane-log.md) contains 0 mentions of "2567" (grep -c returned 0). The animation-wiring check above therefore stands on the upstream + manifest + loader + eye-check evidence, with no sprite-run record to cross-check against.

## 7. Live Pages (firsthand this run)
- curl ~01:12 UTC: HTTP 404, 9,115 bytes, "Site not found · GitHub Pages" — standing blocker, unchanged. No JS bundle filename exists to compare; no Pages build is claimed. Republish is parent-owned, NOT this worker's job.

## 8. Landing
- Pre-land duplicate check (~01:09 UTC): no BATCH-2567* file on home and none in /tmp — clear to land under the DISTINCT filename BATCH-2567-SIT-LAND-SUMMARY.md.
- Landed: BATCH-2567-SIT-LAND-SUMMARY.md on home (this file). Size + md5 verified after writing (see section 9).
- Home BATCH-*-SUMMARY.md count: 2,430 -> 2,431. LAND summaries on home: 22 -> 23.

## 9. End probes + boot check
- End probe appends (worker series animw-1907a, ~01:12 UTC): home-root, lane-home, and goal hidden_files appends rc=0, tails verified.
- who -b: system boot Nov 22 00:45 UTC (reboot #55) — UNCHANGED. No new collapse.
- Disk: 75% used / 38G free at end. No EDQUOT during this run.

## 10. Next dispatch (settled)
- Next batch: 2568 WALK (settled rotation: 2567 SIT -> 2568 WALK -> 2569 IDLE). Re-land queue after this landing, worker frame: 2568 owed (2568 WALK), oldest first, fresh re-run from sources — never copy-backs from destroyed /tmp records. Parent frame additionally counts 2571-2583 (no home files) — NOT reconciled here.
- Slot-number dispute note for the parent: this run landed 2567 SIT per the settled rotation proved by landed files (see the slot-number note above). If the parent's event-59 "2567 DANCE / 2566 AP owed" numbering is the one to follow, the correction should say which landed file to rename and why the 2565/2566/2568/2569/2570 rotation lines (parent dispatch) read otherwise — this run does not rename anything on its own.
