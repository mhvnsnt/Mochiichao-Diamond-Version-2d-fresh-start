# BATCH 2550 — IDLE — LAND SUMMARY

- Batch: 2550 IDLE
- Verdict: LAND PASS
- Run time: Sat 2026-11-21 00:24–00:26 CST / 06:24–06:26 UTC
- Rotation (parent dispatch): 2546 DANCE -> 2547 GUARD -> 2548 SIT -> 2549 WALK -> 2550 IDLE -> 2551 RUN (settled rotation DANCE→GUARD→SIT→WALK→IDLE→RUN→ATTACK-PUNCH, repeating)
- Landing: LANDED this run (fresh re-run from sources, /tmp -> home copy rc=0, md5 match — see below). 494th home-landed / 523rd consecutive on the parent batch-number basis (2549 WALK landed 493rd/522nd; +1 batch = 494th/523rd). Known +1 basis dispute (2533-derived 495th/524th, from the documented 2516 double-slot overlap) flagged, not silently re-numbered. A parallel parent frame counts this run differently (505th/534th in its settled-label frame) — frames preserved, not merged.
- Landing filename: BATCH-2550-LAND-SUMMARY.md (DISTINCT filename; no check-only BATCH-2550-SUMMARY.md exists on home — the event-54 check-only record for 2550 was /tmp-only and was destroyed by reboot #49. Nothing overwritten, nothing renamed over).

## Collapse / gate status — FIRSTHAND

- Collapse event 54 CLEARED via VM reboot #49 (boot Nov 21 05:47 UTC; prior boot Nov 21 03:41 UTC, reboot #48). Boot still ~05:47 UTC at gate time and at landing time (uptime-derived 05:47:20 UTC, within seconds of the 2549 record's 05:47:35 — no new reboot, no collapse onset in this run). /tmp held only the 2546–2549 land-run scripts and summaries at run start — reboot destroyed all event-54 check-only records, so this is a FRESH RE-RUN from sources, NOT a copy-back.
- This run's gate probes 2550 FULL-OK ~00:24 CST: /tmp create rc=0, /tmp append rc=0, lane-home create rc=0, lane-home append rc=0 (probe files /tmp/gate-2550a.txt and lane-home gate-2550b-probe.txt; tails verified on both paths; probe files removed after verification). Parent gate probes this run ~00:23 CST: 2550a (/tmp) + 2550b (lane home) FULL-OK plus a 5,500 B bulk write OK (adopted from parent dispatch). Disk 75% / 38G free.
- Prior 2549 WALK landed 00:17–00:19 CST (BATCH-2549-LAND-SUMMARY.md) before this run started; no parallel worker in flight for 2550.

## Duplicate check

- Before start: BATCH-2550-LAND-SUMMARY.md absent; BATCH-2550-SUMMARY.md absent (no check-only file on home for 2550 at all).
- Re-checked immediately before landing (~06:25 UTC): LAND file still absent, home BATCH-*-SUMMARY.md count still 2413. No parallel worker in flight for 2550. No DUPLICATE-STOP.

## Upstream re-verification (GitHub API via custom.github-api route, firsthand)

- Script: /tmp/wh_batch2550_land_check_run.py, rc=0 (exit 0). No credentials in commands/logs (auth via the connector helper's surrogate mechanism).
- Western-heart main head UNCHANGED since the 2549 run: a9840f02dc3b3694900548923c87c5fa6156ecba (2026-11-21T06:05:43Z, "Merge pull request #1800 from mhvnsnt/wh-library-fill/generate-index-20261120"). (This is the WESTERN-HEART repo; the fresh-start game repo head is a different repo, 76adf22d, and is not reported here.)
- Open PRs (western-heart): 48 — [1809, 1808, 1807, 1806, 1803, 1802, 1798, 1797, 1796, 1795, 1792, 1785, 1784, 1783, 1779, 1778, 1777, 1775, 1774, 1773, 1772, 1770, 1769, 1762, 1714, 1702, 1701, 1696, 1678, 1600, 1569, 1527, 1526, 1525, 1090, 1073, 1072, 1057, 970, 911, 908, 875, 826, 714, 713, 706, 377, 182] — identical list and count to 2549. No merges.
- 6 upstream dirs fetched:
  - mhvnsnt/western-heart/anims/show/cape-jones: 13 entries
  - mhvnsnt/western-heart/assets/free-pull-1/cmu-mocap/fighting: 16 entries
  - mhvnsnt/western-heart/game/assets/anim/oss/community: 11 entries
  - mhvnsnt/cape-jones/3d-assets/animation/mocap-cmu: 15 entries
  - mhvnsnt/cape-jones/3d-assets/animation/mocap-sit: 2 entries
  - mhvnsnt/AshLane-prototype/public/motion/ual: 5 entries
- Fresh upstream JSON: hidden_files/wh_batch2550_land_fresh_upstream.json, md5 `785853b36d3a9b7d4c705198e35bd3fc`, 9,201 B — byte-identical md5 to the 2549 and 2548 files. Normalized comparison (name/sha/size/type per entry) vs BOTH baselines: ALL 6 DIRS IDENTICAL vs 2549 and vs 2548. No upstream animation change.
- Pages: not re-curled this run (parent's 404 check stands; no browser work in this lane run).

## Manifest + staging (firsthand)

- wiring-manifest.json md5 `a0ae2efdfd3e18ffa7ce28066f7a1baf` — identical to 2541/2545/2546/2547/2548/2549. NO manifest edit made (no value provably wrong).
- Manifest counts: files_pulled 58, total_bytes 115629453, clips_wired 127, clips_verified_direct_preview 111, clips_verified_joint_render 10, clips_partial_direct_preview 5, clips_family_verified 0, clips_not_visually_verified 0, pending_actions 4, previews_rendered 205, clips_verified_fk_stick_render 1.
- Staging totals (walked firsthand): staging 41 files / 69,784,272 B + staging-ual2 2 files / 7,914,424 B + staging-cape-jones 15 files / 37,930,757 B = 58 files / 115,629,453 B — matches manifest exactly.
- Clips checked 127: missing staged_path 0, missing preview 0, missing on disk 0.
- Previews files: 205. pending_not_wired 4 (intro, attack-kick (from 143_24), Pistol_Shoot, A_TPose), unchanged.

## IDLE clips (settled: loader resolves to the Quaternius Idle_Loop)

- 3 idle clips in the manifest:
  - quat-idle (settled, loader-resolved) — action `idle`, source mhvnsnt/western-heart `assets/free-pull-1/quaternius/gltf-animations/glTF/AnimationLibrary_Godot_Standard.gltf`, staged 2,459,987 B on disk (matches manifest bytes), md5 `4e8929db` (first 8), glTF, Quaternius CC0 1.0. Clip: "Idle_Loop", frames 0-60. Verification: verified-direct-preview. Preview: `previews/idle.png`, 379,394 B, md5 `7805f8f2dfd9ce1098ca8c436e633457`.
  - cj-idle-140-06 — 140_06 (cape-jones motion), frames 1-3563, staged 2,692,800 B, md5 `9d368cc6` (first 8), preview `previews/b5-idle-14006-1782.png` (343,531 B, md5 `9fd49e42b13fec488e5972404fbf8b12`), verified-direct-preview. CMU motion only; baked idle.glb never pulled (RESTRICTED). Standing idle at Blender frame 1782: feet planted, arms relaxed at sides. Long mostly-still take (FK speed ~0.02 in most windows).
  - cj-idle-140-07 — 140_07 (cape-jones motion), frames 1-1236, staged 933,574 B, md5 `475fea6a` (first 8), preview `previews/b5-idle-14007-619.png` (346,865 B, md5 `c47c9f5c33c5d64b7933f84848fc8762`), verified-direct-preview. CMU motion only; baked idle.glb never pulled (RESTRICTED). Standing idle at Blender frame 619: feet planted, arms relaxed. Near-motionless take (FK speed 0.01-0.02). Second INDEX.json idle source.
- The settled idle preview md5 `7805f8f2` reproduces the event-54 check-only record's eye value for 2550 IDLE exactly (first 8 md5; full md5 verified this run) — reproduced from sources, not copied back.

## Loader check (firsthand)

- Script: /tmp/wh_batch2550_land_loader_check.mts (2549 script + pendingReason idle), run with bun, EXIT 0.
- `playClip(m, "human-player", "idle")` => clip quat-idle, clip_name Idle_Loop, frames 0-60, verification verified-direct-preview, preview previews/idle.png, path staging/assets/free-pull-1/quaternius/gltf-animations/glTF/AnimationLibrary_Godot_Standard.gltf.
- `pendingReason(m, "idle")` => null (wired, no pending blocker).
- Action vocabulary size: 87 (listActions, human-player) — matches the wiring-loader.ts header ("Total after batch 1073: 127 clips, 87 actions") and the 2549 run.
- `pendingReason(m, "attack-kick")` => null — lookup-string artifact, not a wiring change: the pending entry is named "attack-kick (from 143_24)", so the exact-match lookup finds nothing; playClip(m, "human-player", "attack-kick") still correctly returns null, as in 2545/2546/2547/2548/2549.
- Spot checks match 2545/2546/2547/2548/2549 exactly: idle => quat-idle (Idle_Loop, 0-60); walk => quat-walk (Walk_Loop, 0-32); run => quat-run (Sprint_Loop, 0-16); guard => cmu-guard-13-17 (13_17 Boxing TRIMMED, 3176-3296, preview 3236); dance => cmu-dance-lambada (cmu_55_02_lambada_loop, 1-72); sit => quat-sit (Sitting_Idle_Loop, 0-40); attack-punch => quat-attack-punch (Punch_Jab, 0-20); intro => null; attack-kick => null.

## Eye-check (firsthand, all three IDLE previews viewed)

- `previews/idle.png` (379,394 B, md5 `7805f8f2`) — REPRODUCED exactly from the event-54 check-only record's eye value (md5 `7805f8f2`, not copied). Seen: orange mannequin standing upright, feet planted, arms relaxed at sides, head slightly bowed — a standing idle. Matches the manifest note exactly and the IDLE label. Unambiguously an idle — not walk (no stride, feet planted together), not run (no airborne phase / forward lean of travel), not sit (standing), not attack-punch (no arm extended as a strike), not guard (no fists raised defensively), not dance (no posed gesture). PASS.
- `previews/b5-idle-14006-1782.png` (343,531 B, md5 `9fd49e42`) — REPRODUCED exactly. Seen: grey FK stick figure, standing, feet planted, arms relaxed at sides, slight forward lean — a standing idle at frame 1782 of a long mostly-still take. PASS.
- `previews/b5-idle-14007-619.png` (346,865 B, md5 `c47c9f5c`) — REPRODUCED exactly. Seen: grey FK stick figure, standing, feet planted, arms relaxed at sides — a standing idle at frame 619 of a near-motionless take. PASS.

## Landing (this run)

- Copy /tmp/BATCH-2550-LAND-SUMMARY.md -> ~/workspace/mochiichao-work/western-heart-anims/BATCH-2550-LAND-SUMMARY.md, rc=0, md5 match (verified after copy).
- Landed file: ~/workspace/mochiichao-work/western-heart-anims/BATCH-2550-LAND-SUMMARY.md (bytes + md5 verified after copy — see copy verification in the landing step; a file cannot record its own md5).
- Home BATCH count (BATCH-*-SUMMARY.md glob, which also matches LAND files): BEFORE 2413 (2408 plain SUMMARY + 5 LAND) -> AFTER 2414 (2408 plain SUMMARY + 6 LAND). Net +1 = this landing only; no concurrent landing during the run (mtime scan: only BATCH-2550-LAND-SUMMARY.md is newer than 06:24 UTC).
- No check-only BATCH-2550-SUMMARY.md exists on home (event-54 record was /tmp-only, destroyed by reboot #49) — nothing left untouched to verify.
- Still owed (wiped check-only queue, NOT re-run by this run): home is missing summaries 2551-2567 (17 batches) plus the older wiped queue (2523-2532, 2534-2544). Re-land requires re-runs from sources, not copy-back. Parent owns re-land dispatch, oldest first.

## Verdict

LAND PASS. IDLE (quat-idle / Idle_Loop, frames 0-60) verified firsthand end to end: upstream animation dirs identical (normalized vs 2549 + 2548 baselines) with the western-heart head unchanged at a9840f02 (open PRs 48, no merges), manifest + staging counts match, staged sources present at the manifest byte counts, loader exit 0 with idle resolving to the correct clip, pendingReason null, all three IDLE previews eye-checked PASS with md5s reproduced exactly (settled idle.png md5 `7805f8f2` matches the event-54 check-only eye value). Event-54 clearance verified firsthand (this run's probes 2550 FULL-OK); summary landed to home with md5 match.

## Files produced this run

- /tmp/BATCH-2550-LAND-SUMMARY.md (this file, staging copy)
- /tmp/wh_batch2550_land_check_run.py
- /tmp/wh_batch2550_land_loader_check.mts + /tmp/wh_batch2550_land_loader_check.log
- ~/workspace/goals/mochiichao-fresh-start-repo/hidden_files/wh_batch2550_land_fresh_upstream.json (md5 785853b36d3a9b7d4c705198e35bd3fc)
- ~/workspace/mochiichao-work/western-heart-anims/BATCH-2550-LAND-SUMMARY.md (landed copy, md5 match)
- Probe files: /tmp/gate-2550a.txt, lane-home gate-2550b-probe.txt (both removed after verification)

## Next

- Next batch: 2551 RUN (495th home-landed / 524th consecutive on the parent batch-number basis, if it lands), per rotation.
- Parent owns: re-land dispatch for the wiped check-only queue (2551-2567 next, then the older 2523-2532 / 2534-2544), oldest first, one step per run.
