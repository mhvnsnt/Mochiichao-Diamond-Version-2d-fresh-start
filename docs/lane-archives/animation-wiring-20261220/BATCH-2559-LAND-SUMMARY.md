# BATCH 2559 — GUARD — LAND SUMMARY

- Batch: 2559 GUARD (SETTLED label; rotation ... 2554 GUARD -> 2555 SIT -> 2556 RUN -> 2557 ATTACK-PUNCH -> 2558 DANCE -> 2559 GUARD, confirmed by landed home files BATCH-2568-SUMMARY.md WALK, BATCH-2569-SUMMARY.md IDLE, BATCH-2570-SUMMARY.md RUN).
- LABEL REJECTION (recorded): the 2558 worker's "Next dispatch (settled): 2559 SIT" is REJECTED. SIT is 2560 in this stream, not 2559, and no frame the parent can find gives 2559 SIT. This run lands 2559 GUARD only; it does not verify SIT clips as the batch clip and does not claim a SIT landing. The known parallel frame (pure 7-cycle, 2559 ATTACK-PUNCH) is preserved, not merged; no ordinals were re-numbered to fit it.
- Run start: 2026-11-21 05:37 CST / 11:37 UTC. Run end (land): 2026-11-21 05:38 CST / 11:38 UTC.
- Verdict: LAND PASS.
- Collapse context: disk-quota collapse event 55 ENDED via VM reboot #50. Boot Nov 21 11:08 UTC (reboot #50), unchanged at end of run. Disk 76% used / 37G free at start and end. No new collapse during this run.
- Prior batch: 2558 DANCE LANDED immediately before this dispatch — BATCH-2558-LAND-SUMMARY.md, 8,557 B, md5 3ddb0db5a9c3af76baa8c5ea26fd0b5e, head "# BATCH 2558 — DANCE — LAND SUMMARY". Home BATCH-*-SUMMARY.md count 2,422 before this land -> 2,423 after.
- Note on the 2558 file: its own section 7 self-reports 8,186 B / md5 70c1ad77, but the on-disk file is 8,557 B / md5 3ddb0db5 (matches the parent's firsthand verification this run). The in-file self-report is stale relative to the final bytes; the on-disk values above are the verified ones. Not this batch's file to fix; recorded here only.

## 1. Gate probes (worker series 2559a/b, firsthand, ~11:37 UTC)
- Home-root create + append: ~/probe-2559a.txt — rc=0 / rc=0, tail verified ("append-2559a 2026-11-21T11:37:07Z").
- Lane-home create + append: ~/workspace/mochiichao-work/western-heart-anims/probe-2559b.txt — rc=0 / rc=0, tail verified.
- Goal hidden_files create + append: ~/workspace/goals/mochiichao-fresh-start-repo/hidden_files/probe-2559c.txt — rc=0 / rc=0, tail verified.
- Bulk write: hidden_files/worker-bulk-2559.txt — exactly 5,500 B, rc=0, md5 aea4136523edd9484b1cd6bf5f95a022 (measured AFTER the final write).
- Result: FULL-OK. No EDQUOT (Errno 122) anywhere. Parent probes 0527a/b FULL-OK + 5,500 B bulk md5 23350b3e corroborate the clearance.

## 2. Upstream re-verification (fresh, custom.github-api connector route, ~11:37 UTC)
- Fresh fetch script: /tmp/gh2559.py (written fresh for this run; /tmp/gh2558.py read only as the pattern). Fresh upstream JSON saved to hidden_files/wh_batch2559_land_fresh_upstream.json — 65,644 B, md5 b8a5590b8c2d8615159de01c1221df50 (byte-identical to the 2558 baseline file).
- Western-heart main head: e82d76bfec7a771407daa7ad07bbe6b971ed9ad1, 2026-11-21T11:23:46Z, "Merge pull request #1812 from mhvnsnt/lane-3-usfiv-docs — Record USFIV teardown hunt (docs-only findings record)". CONFIRMED identical to the 2558 baseline (no correction needed).
- Open PRs: 43, identical list to baseline: 182, 377, 706, 713, 714, 826, 875, 908, 911, 970, 1057, 1072, 1073, 1090, 1525, 1526, 1527, 1569, 1600, 1678, 1696, 1701, 1702, 1714, 1762, 1769, 1770, 1772, 1773, 1774, 1775, 1777, 1778, 1779, 1783, 1784, 1785, 1792, 1795, 1796, 1797, 1798, 1803.
- 6 animation dirs, normalized comparison (name/sha/size/type per entry) vs 2558 baseline hidden_files/wh_batch2558_land_fresh_upstream.json: ALL 6 IDENTICAL, 0 differences.
  - mhvnsnt/western-heart/anims/show/cape-jones — 13 entries, IDENTICAL.
  - mhvnsnt/western-heart/assets/free-pull-1/cmu-mocap/fighting — 16 entries, IDENTICAL.
  - mhvnsnt/western-heart/game/assets/anim/oss/community — 11 entries, IDENTICAL.
  - mhvnsnt/cape-jones/3d-assets/animation/mocap-cmu — 15 entries, IDENTICAL.
  - mhvnsnt/cape-jones/3d-assets/animation/mocap-sit — 2 entries, IDENTICAL.
  - mhvnsnt/AshLane-prototype/public/motion/ual — 5 entries, IDENTICAL.

## 3. Manifest + staging (firsthand)
- wiring-manifest.json md5: a0ae2efdfd3e18ffa7ce28066f7a1baf — UNCHANGED since 2541, as required. No manifest edit made.
- Staging totals (staging + staging-cape-jones + staging-ual2): 58 files / 115,629,453 B — matches manifest counts exactly (staging 41 files / 69,784,272 B; staging-cape-jones 15 files / 37,930,757 B; staging-ual2 2 files / 7,914,424 B).
- Manifest counts: clips_wired 127, previews_rendered 205 (verified: 205 files under previews/), pending_actions 4. No change.
- Batch clip source on disk: staging/assets/free-pull-1/cmu-mocap/fighting/13_17.bvh (CMU 13_17 Boxing, the guard trim source per the manifest entry for cmu-guard-13-17).

## 4. Loader check (firsthand, bun, exit 0)
- Script: /tmp/wh_batch2559_land_loader_check.mts (written fresh for this run). Log: /tmp/wh_batch2559_land_loader_check.log. Exit code: 0.
- clips: 127, actions human-player: 87.
- guard => cmu-guard-13-17 | 13_17 (Boxing) TRIMMED guard hold | frames 3176-3296 TRIM (preview 3236) | verified-direct-preview | previews/b2-guard-1317-3236.png | staging/assets/free-pull-1/cmu-mocap/fighting/13_17.bvh — REQUIRED resolution, CONFIRMED.
- pendingReason guard => null — REQUIRED, CONFIRMED.
- Spot-checks (all match 2558 exactly):
  - attack-punch => quat-attack-punch | Punch_Jab | frames 0-20 | verified-direct-preview | previews/attack-punch-quaternius.png
  - idle => quat-idle | Idle_Loop | frames 0-60 | verified-direct-preview | previews/idle.png
  - walk => quat-walk | Walk_Loop | frames 0-32 | verified-direct-preview | previews/walk.png
  - run => quat-run | Sprint_Loop | frames 0-16 | verified-direct-preview | previews/run.png
  - sit => quat-sit | Sitting_Idle_Loop | frames 0-40 | verified-direct-preview | previews/sit.png
  - dance => cmu-dance-lambada | cmu_55_02_lambada_loop | frames 1-72 (preview 36) | verified-direct-preview | previews/b2-dance-lambada-36.png
  - intro => null; attack-kick => null.
  - pendingReason attack-punch => null; pendingReason attack-kick => null.

## 5. Eye-check (firsthand, looked at each image — no PASS claimed from md5 alone)
- previews/b2-guard-1317-3236.png — md5 572dbcce1e9e95ced921fd38a9800822, 343,278 B — PASS. Grey stick figure, both forearms raised vertically in front of the face/chest, fists up in a tight defensive guard, knees slightly bent, feet planted in a fighting stance. Reproduces the GUARD baseline. Distinct from attack-punch (see contrast below): no fist extended as a strike.
- previews/b3-quat-Punch_Enter.png — md5 6300c69db666290eca34df1d2aceaf60, 380,967 B — PASS. Orange humanoid, both fists raised tight to the face, elbows in, one foot lifted mid-step: a guard entry (fists up, stepping in), consistent with the quat-guard-enter clip.
- previews/b4-ual2-Sword_Block.png — md5 808c2ceb8b5c385dcfcf5b7d5c44119b, 390,012 B — PASS. Orange humanoid in a wide defensive stance, both arms out to the sides with fists clenched, knees bent, torso slightly crouched: a block/defensive stance, consistent with the ual2-guard-sword clip.
- previews/guard.png — md5 ab7673031fbbbc7f8fc3bc7414975662, 352,000 B — NOT-PASS (auxiliary render, not a manifest clip preview). Grey stick figure leaning forward with one arm extended horizontally forward: it reads as a strike/extension frame, not a tucked guard hold. It is an earlier render (Oct 25 21:16, before the batch-2 guard trim render at 21:33) and is NOT the manifest preview for the guard clip, so it does not block this landing — but it is recorded here as non-baseline rather than claimed as a pass.
- Contrast check (firsthand): previews/attack-punch-quaternius.png shows the orange figure with one fist extended forward at chest height as a jab and the other fist up near the face — an extended strike, clearly distinct from the guard preview's both-fists-tucked-up defensive hold.
- GUARD-family eye-check: 3/3 manifest clip previews PASS (plus the auxiliary guard.png flagged non-baseline, above).

## 6. Landing
- Pre-land duplicate check (~11:38 UTC): no BATCH-2559-LAND-SUMMARY.md and no BATCH-2559-SUMMARY.md on home — clear to land under the DISTINCT filename.
- Landed file: ~/workspace/mochiichao-work/western-heart-anims/BATCH-2559-LAND-SUMMARY.md (this file).
- Home BATCH-*-SUMMARY.md count: 2,422 -> 2,423 (verified after write; see section 7).

## 7. End probes + boot check
- End probe appends (worker series 2559b) re-run ~11:38 UTC: home-root rc=0, lane-home rc=0, goal hidden_files rc=0; tails verified.
- `who -b`: system boot Nov 21 11:08 UTC — UNCHANGED (reboot #50). Disk 76% / 37G free at end. Bulk file re-measured: md5 aea4136523edd9484b1cd6bf5f95a022, unchanged.
- Landing verified after write: BATCH-2559-LAND-SUMMARY.md, size + md5 + head recorded in the worker report. Home count 2,422 -> 2,423.

## Notes / blockers
- None blocking. No step failed. No manifest edit, no GitHub push, no work-clone git change, no src/assets/ change, no clobbering. Tekken-derived / unclear-origin material stayed local-only per hard limits. No payments, no Kaggle, no paid tools.
- /tmp note: reboot #50 did NOT fully wipe /tmp — /tmp/gh2557.py, /tmp/gh2558.py and the 2552–2558 loader scripts survived. The 2559 fetch and loader scripts were still written fresh for this run (not copied records); the upstream JSON and loader log for 2559 are fresh re-runs from sources, not copy-backs. The event-54/55 check-only /tmp records remain destroyed and were not used.
- Next dispatch (settled rotation): 2560 SIT.
