# BATCH 2563 — RUN — LAND SUMMARY

- Batch: 2563 RUN (settled rotation: 2562 IDLE -> 2563 RUN -> 2564 ATTACK-PUNCH).
- Run start: 2026-11-21 16:47 CST / 22:47 UTC. Run end (land): 2026-11-21 16:52 CST / 22:52 UTC.
- Verdict: LAND PASS.
- Collapse context: disk-quota collapse event 55 ENDED via VM reboot #54. Boot Nov 21 22:43 UTC (reboot #54), unchanged at end of run. Clearance was gate-verified firsthand by the parent ~22:45-22:46 UTC (probes 2450a/b + 2451a/b FULL-OK + 5,500 B bulk write) and re-verified firsthand by this run's own probes below. No new collapse during this run. Disk 76% used / 37G free at start and end. Reboot #54 wiped /tmp: all event-55 check-only records (2563-2583 coverage) were destroyed; this run is a FRESH re-run from sources, not a copy-back.
- Prior batch: 2562 IDLE LANDED immediately before this dispatch — BATCH-2562-LAND-SUMMARY.md, 10,386 B, md5 2d5cfba6450db14935eb12aaea03f003, verified firsthand by read-back this run. Home BATCH-*-SUMMARY.md count 2,426 before this land -> 2,427 after.
- Queue note (firsthand enumeration this run): LAND summaries on home total 18 (range 2545-2562). Batches 2563-2567 have NEITHER a LAND nor a SUMMARY file on home — the re-land queue after 2562's landing was 2563-2567 (5 runs), and this run takes the first, 2563 RUN, oldest first. The lane-parent frame's "owed 3 slots (AP 2559, 2566; DANCE 2567)" is NOT adopted: BATCH-2559-LAND-SUMMARY.md exists on home (2559 GUARD, landed 05:37-05:38 CST Nov 21), and 2566/2567 have no home file at all — they are owed as ordinary re-land runs, not as slots distinct from 2563-2567. The main-parent frame's "2524 AP, 2531 AP, 2532 DANCE" queue is likewise NOT adopted (those slots are long-landed; see the lane-parent frame's own rejection).

## 1. Gate probes (worker series animw-1647a, firsthand, ~22:47 UTC)
- Home-root create + append: ~/probe-animw-1647a.txt — rc=0 / rc=0, tail verified ("probe animw-1647a home append 2026-11-21T22:47Z").
- Lane-home create + append: ~/workspace/mochiichao-work/western-heart-anims/.probe-animw-1647a — rc=0 / rc=0, tail verified.
- Goal hidden_files create + append: ~/workspace/goals/mochiichao-fresh-start-repo/hidden_files/.probe-animw-1647a — rc=0 / rc=0, tail verified.
- Bulk write: hidden_files/worker-bulk-2563.txt — exactly 5,500 B, rc=0, md5 46ca23d8870aa513ecfb698a1e467261, verified ON DISK with `ls -la` + `md5sum` AFTER the final write (first attempt wrote 5,280 B due to a line-length miscount; corrected to exactly 5,500 B and re-verified). Real file on disk, not a memory-only value.
- No concurrent 2563 worker: `ps` check at run start showed no batch/wh_batch/bun/python worker for 2563 (only an unrelated OS-intent replay system process).
- Result: FULL-OK. No EDQUOT (Errno 122) anywhere. Event-55 clearance confirmed firsthand post-reboot #54.

## 2. Upstream re-verification (fresh, custom.github-api connector route, ~22:50 UTC)
- Fresh fetch script: wh_batch2563_check_run.py (written fresh for this run, kept in the lane home — NOT /tmp, per the post-reboot-#54 lesson that /tmp staging is destroyed by reboots). Adapted from wh_batch1984_check_run.py (same 6 dirs, same helper `github_api.py read --path /repos/{owner}/{repo}/contents/{path}`).
- Fresh upstream JSON saved to hidden_files/wh_batch2563_land_fresh_upstream.json — 9,200 B, md5 624099ffcbf609e540dd7239aad7c87d. The fetch script itself exited 1 on its diff step because the 2562 baseline stores FULL raw Contents API entries under a `dirs` key (plus head/PR keys) while this script stores normalized 4-field entries — a record-format difference, not an upstream change. The comparison was re-run entry-level (name/sha/size/type, normalized) in a second pass: ALL 6 DIRS IDENTICAL vs 2562, 0 differences. The 624099ff md5 matches the 2568/2569/2570 serialization (indent=2, 4-field entries) from the same live data, same as the 2570 run's settled note.
  - mhvnsnt/western-heart/anims/show/cape-jones — 13 entries, IDENTICAL.
  - mhvnsnt/western-heart/assets/free-pull-1/cmu-mocap/fighting — 16 entries, IDENTICAL.
  - mhvnsnt/western-heart/game/assets/anim/oss/community — 11 entries, IDENTICAL.
  - mhvnsnt/cape-jones/3d-assets/animation/mocap-cmu — 15 entries, IDENTICAL.
  - mhvnsnt/cape-jones/3d-assets/animation/mocap-sit — 2 entries, IDENTICAL.
  - mhvnsnt/AshLane-prototype/public/motion/ual — 5 entries, IDENTICAL.
- Western-heart main head: 9c3461db41ff00decc216391ef35fcd8c7e57280, 2026-11-21T22:47:15Z, "Merge pull request #1819 from mhvnsnt/no-temp-storage-law-20261121 — Add NO-TEMP-STORAGE law to AGENTS.md (owner 2026-11-21)". HEAD MOVED since the 2562 baseline (cfaa3489, PR #1815 merge, 12:51:47Z) — a docs-only merge (AGENTS.md), no animation content touched (all 6 animation dirs identical above).
- Open PRs: 46, added vs baseline: 1817, 1818; closed: 1816. Full list saved in hidden_files/wh_batch2563_head_prs.json.
- Note: the 2562 baseline's head/PR block (head_sha cfaa3489, 45 open PRs) is preserved in wh_batch2562_land_fresh_upstream.json for the next run's comparison.

## 3. Manifest + staging (firsthand)
- wiring-manifest.json md5: a0ae2efdfd3e18ffa7ce28066f7a1baf — UNCHANGED since 2541, as required. No manifest edit made.
- Staging totals (staging + staging-cape-jones + staging-ual2): 58 files / 115,629,453 B — matches manifest counts exactly (staging 41 files / 69,784,272 B; staging-cape-jones 15 files / 37,930,757 B; staging-ual2 2 files / 7,914,424 B).
- Manifest counts: clips_wired 127, previews_rendered 205 (verified: 205 files under previews/), pending_actions 4, action vocabulary 83. No change.
- Batch clip source on disk: staging/assets/free-pull-1/quaternius/gltf-animations/glTF/AnimationLibrary_Godot_Standard.gltf, 2,459,987 B, md5 4e8929db85366787e049f571ecb3f423 — matches the 2562/2568/2569/2570 records exactly.

## 4. Loader check (firsthand, bun 1.4.4, exit 0)
- Script: wh_batch2563_land_loader_check.mts (written fresh for this run, kept in the lane home). Log: wh_batch2563_land_loader_check.log. Exit code: 0.
- clips: 127, actions human-player: 87.
- run => quat-run | Sprint_Loop | frames 0-16 | verified-direct-preview | previews/run.png | staging/assets/free-pull-1/quaternius/gltf-animations/glTF/AnimationLibrary_Godot_Standard.gltf — REQUIRED resolution, CONFIRMED.
- pendingReason run => null — REQUIRED, CONFIRMED.
- Spot-checks (all match 2562 exactly):
  - walk => quat-walk | Walk_Loop | frames 0-32 | verified-direct-preview | previews/walk.png
  - idle => quat-idle | Idle_Loop | frames 0-60 | verified-direct-preview | previews/idle.png
  - sit => quat-sit | Sitting_Idle_Loop | frames 0-40 | verified-direct-preview | previews/sit.png
  - guard => cmu-guard-13-17 | 13_17 (Boxing) TRIMMED guard hold | frames 3176-3296 TRIM (preview 3236) | verified-direct-preview | previews/b2-guard-1317-3236.png
  - dance => cmu-dance-lambada | cmu_55_02_lambada_loop | frames 1-72 (preview 36) | verified-direct-preview | previews/b2-dance-lambada-36.png
  - attack-punch => quat-attack-punch | Punch_Jab | frames 0-20 | verified-direct-preview | previews/attack-punch-quaternius.png
  - sit-enter => quat-sit-enter | Sitting_Enter | frames 0-31 | verified-direct-preview | previews/b3-quat-Sitting_Enter.png
  - sit-exit => quat-sit-exit | Sitting_Exit | frames 0-24 | verified-direct-preview | previews/b3-quat-Sitting_Exit.png
  - talk => quat-talk | Idle_Talking_Loop | frames 0-70 | verified-direct-preview | previews/talk.png
  - intro => null (pending reason present, 1687+ chars, intro unwired — no segment invented); attack-kick => null.

## 5. Eye-check (firsthand, looked at each image — no PASS claimed from md5 alone)
- previews/run.png — md5 448f38ba530accb837cbf80d920beece, 375,270 B — PASS. Orange mannequin mid-sprint: torso leaning well forward, head bowed forward, one leg extended forward with the foot off the floor, the other leg trailing behind with knee bent and foot raised, arms in a running pump (one fist forward at chest height, the other arm back). Both feet off the floor, airborne stride. Reproduces the RUN baseline exactly (md5 matches the parent-verified baseline and the 2570 RUN eye-check description).
- previews/b5-run-0203-88-side.png — md5 f181f997392b69949674b4c00ca00eec, 332,679 B — PASS. Grey FK stick figure, side view, mid-stride running pose: torso leaning forward, one leg extended forward, the other trailing back with foot off the ground, arms bent in running-pump positions. Consistent with cj-run-02-03 (CMU 02_03, frame 88 side).
- Contrast check (firsthand, from the 2562 baselines): walk.png shows the orange mannequin mid-stride with a foot on the floor — clearly distinct from run's airborne sprint lean; idle.png is standing still, distinct from run.
- RUN-family eye-check: 2/2 manifest run-clip previews PASS (1 Quaternius orange-mannequin + 1 cape-jones/CMU stick render).

## 6. Landing
- Pre-land duplicate check (~22:52 UTC): no BATCH-2563-LAND-SUMMARY.md and no BATCH-2563-SUMMARY.md on home — clear to land under the DISTINCT filename.
- Landed: BATCH-2563-LAND-SUMMARY.md on home (this file). Size + md5 + head verified after writing (see section 7).
- Home BATCH-*-SUMMARY.md count: 2,426 -> 2,427.

## 7. End probes + boot check
- End probe appends (worker series animw-1647a): home-root, lane-home, and goal hidden_files appends rc=0, tails verified.
- who -b: system boot Nov 21 22:43 UTC (reboot #54) — UNCHANGED. No new collapse.
- Disk: 76% used / 37G free at end. No EDQUOT during this run.

## 8. Next dispatch (settled)
- Next batch: 2564 ATTACK-PUNCH (settled rotation: 2563 RUN -> 2564 ATTACK-PUNCH). Re-land queue after this landing: 2564-2567 owed land runs (2564 AP, 2565 DANCE, 2566 GUARD, 2567 SIT), oldest first, fresh re-runs from sources — never copy-backs from destroyed /tmp records.
