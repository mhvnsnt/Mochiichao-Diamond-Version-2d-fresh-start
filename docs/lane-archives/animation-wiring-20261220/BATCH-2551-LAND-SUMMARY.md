# BATCH 2551 — RUN — LAND SUMMARY

- Batch: 2551 RUN
- Verdict: LAND PASS
- Run time: Sat 2026-11-21 00:27–00:31 CST / 06:27–06:31 UTC
- Rotation (parent dispatch): 2546 DANCE -> 2547 GUARD -> 2548 SIT -> 2549 WALK -> 2550 IDLE -> 2551 RUN -> 2552 ATTACK-PUNCH (settled rotation DANCE→GUARD→SIT→WALK→IDLE→RUN→ATTACK-PUNCH, repeating)
- Landing: LANDED this run (fresh re-run from sources, /tmp -> home copy rc=0, md5 match — see below). 495th home-landed / 524th consecutive on the parent batch-number basis (2550 IDLE landed 494th/523rd; +1 batch = 495th/524th). Known +1 basis dispute (2533-derived 496th/525th, from the documented 2516 double-slot overlap) flagged, not silently re-numbered. A parallel parent frame counts this run differently (its 2550 figure was 505th/534th in its settled-label frame) — frames preserved, not merged.
- Landing filename: BATCH-2551-LAND-SUMMARY.md (DISTINCT filename; no check-only BATCH-2551-SUMMARY.md exists on home — the event-54 check-only record for 2551 was /tmp-only and was destroyed by reboot #49. Nothing overwritten, nothing renamed over).

## Collapse / gate status — FIRSTHAND

- Collapse event 54 CLEARED via VM reboot #49 (boot Nov 21 05:47 UTC; prior boot Nov 21 03:41 UTC, reboot #48). Boot still ~05:47 UTC at gate time and at landing time (who -b, uptime 40 min at 06:27 UTC — no new reboot, no collapse onset in this run). /tmp held only the 2546–2550 land-run scripts and summaries at run start — reboot destroyed all event-54 check-only records, so this is a FRESH RE-RUN from sources, NOT a copy-back.
- This run's gate probes 2551 FULL-OK ~00:27 CST: /tmp create rc=0, /tmp append rc=0, lane-home create rc=0, lane-home append rc=0, goal hidden_files create rc=0, hidden_files append rc=0 (probe files /tmp/gate-2551a.txt, lane-home gate-2551b-probe.txt, hidden_files/gate-2551c-probe.txt; tails verified on all three paths; probe files removed after verification). 5,500 B bulk write OK (hidden_files/parent-bulk-2551.txt, 5,500 B, md5 `aea41365`, rc=0). Disk 75% / 38G free.
- Prior 2550 IDLE landed 00:24–00:26 CST (BATCH-2550-LAND-SUMMARY.md) before this run started; no parallel worker in flight for 2551 (active agent list empty at dispatch check; the 2550 worker bc65d4e5 is done).

## Duplicate check

- Before start: BATCH-2551-LAND-SUMMARY.md absent; BATCH-2551-SUMMARY.md absent (no check-only file on home for 2551 at all).
- Re-checked immediately before landing (~06:30 UTC): LAND file still absent, home BATCH-*-SUMMARY.md count still 2414. No parallel worker in flight for 2551. No DUPLICATE-STOP.

## Upstream re-verification (GitHub API via custom.github-api route, firsthand)

- Script: /tmp/wh_batch2551_land_check_run.py (2550 script with batch numbers substituted; baselines 2550 + 2549), rc=0 (exit 0). No credentials in commands/logs (auth via the connector helper's surrogate mechanism).
- Western-heart main head CHANGED since the 2550 run: a9840f02dc3b3694900548923c87c5fa6156ecba -> bcafff1ac891780b6ec92574de1996a80a22902c (2026-11-21T06:25:11Z, "Merge pull request #1808 from mhvnsnt/lane-2-doa6-teardown-pull"). (This is the WESTERN-HEART repo; the fresh-start game repo head is a different repo, 76adf22d, and is not reported here.)
- Open PRs (western-heart): 47 — [1809, 1807, 1806, 1803, 1802, 1798, 1797, 1796, 1795, 1792, 1785, 1784, 1783, 1779, 1778, 1777, 1775, 1774, 1773, 1772, 1770, 1769, 1762, 1714, 1702, 1701, 1696, 1678, 1600, 1569, 1527, 1526, 1525, 1090, 1073, 1072, 1057, 970, 911, 908, 875, 826, 714, 713, 706, 377, 182] — 48 -> 47: #1808 merged, nothing else changed. No other merges.
- 6 upstream dirs fetched:
  - mhvnsnt/western-heart/anims/show/cape-jones: 13 entries
  - mhvnsnt/western-heart/assets/free-pull-1/cmu-mocap/fighting: 16 entries
  - mhvnsnt/western-heart/game/assets/anim/oss/community: 11 entries
  - mhvnsnt/cape-jones/3d-assets/animation/mocap-cmu: 15 entries
  - mhvnsnt/cape-jones/3d-assets/animation/mocap-sit: 2 entries
  - mhvnsnt/AshLane-prototype/public/motion/ual: 5 entries
- Fresh upstream JSON: hidden_files/wh_batch2551_land_fresh_upstream.json, md5 `ba3cce6f70b9f6b8b99c2d37e81ff586`, 9,179 B. Normalized comparison (name/sha/size/type per entry) vs BOTH baselines: ALL 6 DIRS IDENTICAL vs 2550 and vs 2549. The #1808 merge (DOA6 teardown pull) has NO animation-dir impact.
- Pages: not re-curled this run (parent's 404 check stands; no browser work in this lane run).

## Manifest + staging (firsthand)

- wiring-manifest.json md5 `a0ae2efdfd3e18ffa7ce28066f7a1baf` — identical to 2541/2545/2546/2547/2548/2549/2550. NO manifest edit made (no value provably wrong).
- Manifest counts: files_pulled 58, total_bytes 115629453, clips_wired 127, clips_verified_direct_preview 111, clips_verified_joint_render 10, clips_partial_direct_preview 5, clips_family_verified 0, clips_not_visually_verified 0, pending_actions 4, previews_rendered 205, clips_verified_fk_stick_render 1.
- Staging totals (walked firsthand): staging 41 files / 69,784,272 B + staging-ual2 2 files / 7,914,424 B + staging-cape-jones 15 files / 37,930,757 B = 58 files / 115,629,453 B — matches manifest exactly.
- Clips checked 127: missing staged_path 0, missing preview 0, missing on disk 0, byte mismatches 0.
- Previews files: 205. pending_not_wired 4 (intro, attack-kick (from 143_24), Pistol_Shoot, A_TPose), unchanged.

## RUN clips (settled: loader resolves to the Quaternius Sprint_Loop)

- 2 run clips in the manifest:
  - quat-run (settled, loader-resolved) — action `run`, source mhvnsnt/western-heart `assets/free-pull-1/quaternius/gltf-animations/glTF/AnimationLibrary_Godot_Standard.gltf`, staged 2,459,987 B on disk (matches manifest bytes), md5 `4e8929db` (first 8), glTF, Quaternius CC0 1.0. Clip: "Sprint_Loop", frames 0-16. Verification: verified-direct-preview. Preview: `previews/run.png`, 375,270 B, md5 `448f38ba530accb837cbf80d920beece`.
  - cj-run-02-03 — 02_03 (cape-jones motion), frames 1-174, staged 135,012 B, md5 `9b8f22e8` (first 8), preview `previews/b5-run-0203-88-side.png` (332,679 B, md5 `f181f997392b69949674b4c00ca00eec`), verified-direct-preview. CMU motion only; baked run.glb never pulled (RESTRICTED). Running stride at Blender frame 88 (side view).
- The settled run preview md5 `448f38ba` reproduces the event-54 check-only record's eye value for 2551 RUN exactly (first 8 md5; full md5 verified this run) — reproduced from sources, not copied back.

## Loader check (firsthand)

- Script: /tmp/wh_batch2551_land_loader_check.mts (2550 script + pendingReason run), run with bun, EXIT 0.
- `playClip(m, "human-player", "run")` => clip quat-run, clip_name Sprint_Loop, frames 0-16, verification verified-direct-preview, preview previews/run.png, path staging/assets/free-pull-1/quaternius/gltf-animations/glTF/AnimationLibrary_Godot_Standard.gltf.
- `pendingReason(m, "run")` => null (wired, no pending blocker).
- Action vocabulary size: 87 (listActions, human-player) — matches the wiring-loader.ts header ("Total after batch 1073: 127 clips, 87 actions") and the 2550 run.
- `pendingReason(m, "attack-kick")` => null — lookup-string artifact, not a wiring change: the pending entry is named "attack-kick (from 143_24)", so the exact-match lookup finds nothing; playClip(m, "human-player", "attack-kick") still correctly returns null, as in 2545/2546/2547/2548/2549/2550.
- Spot checks match 2545/2546/2547/2548/2549/2550 exactly: idle => quat-idle (Idle_Loop, 0-60); walk => quat-walk (Walk_Loop, 0-32); run => quat-run (Sprint_Loop, 0-16); guard => cmu-guard-13-17 (13_17 Boxing TRIMMED, 3176-3296, preview 3236); dance => cmu-dance-lambada (cmu_55_02_lambada_loop, 1-72); sit => quat-sit (Sitting_Idle_Loop, 0-40); attack-punch => quat-attack-punch (Punch_Jab, 0-20); intro => null; attack-kick => null.

## Eye-check (firsthand, both RUN previews viewed)

- `previews/run.png` (375,270 B, md5 `448f38ba`) — REPRODUCED exactly from the event-54 check-only record's eye value (md5 `448f38ba`, not copied). Seen: orange mannequin in a full sprint — body leaned forward, one leg extended back off the ground, arms pumping in running position, airborne phase visible. Unambiguously a run — not walk (airborne, no foot planted, forward lean of travel), not idle (dynamic stride), not sit (standing, airborne), not attack-punch (no arm extended as a strike), not guard (no fists raised defensively), not dance (no posed gesture). PASS.
- `previews/b5-run-0203-88-side.png` (332,679 B, md5 `f181f997`) — REPRODUCED exactly. Seen: grey FK stick figure mid-stride at frame 88 of CMU 02_03 — legs in a running stride (one forward, one back), arms bent in a running pump, side view. Unambiguously a run. PASS.

## Landing (this run)

- Copy /tmp/BATCH-2551-LAND-SUMMARY.md -> ~/workspace/mochiichao-work/western-heart-anims/BATCH-2551-LAND-SUMMARY.md, rc=0, md5 match (verified after copy).
- Landed file: ~/workspace/mochiichao-work/western-heart-anims/BATCH-2551-LAND-SUMMARY.md (bytes + md5 verified after copy — see copy verification in the landing step; a file cannot record its own md5).
- Home BATCH count (BATCH-*-SUMMARY.md glob, which also matches LAND files): BEFORE 2414 -> AFTER 2415. Net +1 = this landing only; no concurrent landing during the run (mtime scan: only BATCH-2551-LAND-SUMMARY.md is newer than 06:27 UTC).
- No check-only BATCH-2551-SUMMARY.md exists on home (event-54 record was /tmp-only, destroyed by reboot #49) — nothing left untouched to verify.
- Still owed (re-land queue, NOT re-run by this run): home is missing summaries 2552-2567 (16 batches). The older-queue claim in prior worker summaries (2523-2532, 2534-2544 missing) is NOT repeated here — the parent verified firsthand those files exist on home as landed summaries; only their /tmp check-only records were wiped. Re-land requires re-runs from sources, not copy-back. Parent owns re-land dispatch, oldest first.

## Verdict

LAND PASS. RUN (quat-run / Sprint_Loop, frames 0-16) verified firsthand end to end: upstream animation dirs identical (normalized vs 2550 + 2549 baselines) despite the western-heart head moving to bcafff1a (PR #1808 merged, no animation-dir impact; open PRs 48 -> 47), manifest + staging counts match, staged sources present at the manifest byte counts, loader exit 0 with run resolving to the correct clip, pendingReason null, both RUN previews eye-checked PASS with md5s reproduced exactly (settled run.png md5 `448f38ba` matches the event-54 check-only eye value). Event-54 clearance verified firsthand (this run's probes 2551 FULL-OK); summary landed to home with md5 match.

## Files produced this run

- /tmp/BATCH-2551-LAND-SUMMARY.md (this file, staging copy)
- /tmp/wh_batch2551_land_check_run.py
- /tmp/wh_batch2551_land_loader_check.mts + /tmp/wh_batch2551_land_loader_check.log
- ~/workspace/goals/mochiichao-fresh-start-repo/hidden_files/wh_batch2551_land_fresh_upstream.json (md5 ba3cce6f70b9f6b8b99c2d37e81ff586)
- ~/workspace/goals/mochiichao-fresh-start-repo/hidden_files/parent-bulk-2551.txt (5,500 B, md5 aea41365)
- ~/workspace/mochiichao-work/western-heart-anims/BATCH-2551-LAND-SUMMARY.md (landed copy, md5 match)
- Probe files: /tmp/gate-2551a.txt, lane-home gate-2551b-probe.txt, hidden_files/gate-2551c-probe.txt (all removed after verification)

## Next

- Next batch: 2552 ATTACK-PUNCH (496th home-landed / 525th consecutive on the parent batch-number basis, if it lands), per rotation.
- Parent owns: re-land dispatch for the wiped check-only queue (2552-2567 next), oldest first, one step per run.
