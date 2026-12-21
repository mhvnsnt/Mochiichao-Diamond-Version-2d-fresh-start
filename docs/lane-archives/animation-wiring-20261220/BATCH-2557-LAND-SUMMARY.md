# BATCH 2557 — ATTACK-PUNCH — LAND SUMMARY

- Batch: 2557 ATTACK-PUNCH
- Verdict: LAND PASS
- Run time: Sat 2026-11-21 05:30–05:32 CST / 11:30–11:32 UTC
- Rotation (parent dispatch): 2553 DANCE -> 2554 GUARD -> 2555 SIT -> 2556 RUN -> 2557 ATTACK-PUNCH -> 2558 DANCE (settled labels)
- Label: ATTACK-PUNCH under the SETTLED labels. The workers' offset-cycle label IDLE for 2557 is WRONG (adjudicated 2026-11-20 ~23:49 CST: the offset cycle predicts 2568 GUARD, contradicted by the landed BATCH-2568-SUMMARY.md WALK; rotation-frame records under the wrong numbers are NOT passes for slots 2556/2557/2558). This run lands 2557 ATTACK-PUNCH only — no IDLE clip verified as the batch clip, no IDLE landing claimed.
- Landing: LANDED this run (fresh re-run from sources, /tmp -> home copy rc=0, md5 match — see below). 501st home-landed / 530th consecutive on the parent batch-number basis (2556 RUN landed 500th/529th; +1 batch = 501st/530th). Known +1 basis dispute (2533-derived 502nd/531st, from the documented 2516 double-slot overlap) flagged, not silently re-numbered. A parallel parent frame counts this run differently — frames preserved, not merged.
- Landing filename: BATCH-2557-LAND-SUMMARY.md (DISTINCT filename; no check-only BATCH-2557-SUMMARY.md exists on home — the event-54/event-55 check-only records for 2557 were /tmp-only and were destroyed by reboots #49/#50. Nothing overwritten, nothing renamed over).

## Collapse / gate status — FIRSTHAND

- Collapse event 55 CLEARED via VM reboot #50 (boot Nov 21 11:08 UTC; prior boot Nov 21 05:47 UTC, reboot #49). No new collapse. /tmp was wiped by reboot #50 — all event-54/event-55 check-only records destroyed, so this is a FRESH RE-RUN from sources, NOT a copy-back.
- This run's gate probes 2557a FULL-OK ~05:30 CST: home-root create rc=0, home-root append rc=0 (probe file ~/probe-2557a.txt, tail verified); lane-home create rc=0, lane-home append rc=0 (probe file western-heart-anims/probe-2557a.txt, tail verified); goal hidden_files create rc=0, hidden_files append rc=0 (probe file hidden_files/probe-2557a.txt, tail verified); 5,500 B bulk write hidden_files/worker-bulk-2557.txt rc=0, 5,500 B exact, md5 `aea4136523edd9484b1cd6bf5f95a022` — measured AFTER the final write (content is 5,500 'B' bytes; re-measured at end of run, same value). Parent's own gate probes 0527a/b FULL-OK ~05:29 CST + parent 5,500 B bulk write hidden_files/parent-bulk-0527.txt rc=0, md5 `23350b3e` — verified present on disk by this worker's parent dispatch. Disk 76% / 37G free.
- NOTE on the 2556 worker's gate evidence (flagged by parent, not a blocker): it reported its bulk file hidden_files/worker-bulk-2556.txt md5 `73ecdebb`, but the file on disk at parent verification md5s to `4d7369bf` (still exactly 5,500 B). This run records its own bulk md5 from a fresh measurement, not from memory.
- No EDQUOT anywhere; boot unchanged at run start (Nov 21 11:08 UTC, reboot #50).
- Prior 2556 RUN landed before this run started (BATCH-2556-LAND-SUMMARY.md present, 11,699 B, md5 `4794857e8e6d02767dd20d80153f4263` per parent dispatch); no parallel worker in flight for 2557.

## Duplicate check

- Before start: BATCH-2557-LAND-SUMMARY.md absent; BATCH-2557-SUMMARY.md absent (no check-only file on home for 2557 at all).
- Re-checked immediately before landing (~11:31 UTC): LAND file still absent, home BATCH-*-SUMMARY.md count still 2420. No parallel worker in flight for 2557. No DUPLICATE-STOP.

## Upstream re-verification (GitHub API via custom.github-api route, firsthand)

- Script: /tmp/gh2557.py, rc=0 (exit 0). Uses the connector helper's `read` subcommand (authenticated GitHub API, surrogate credential mechanism). No credentials in commands/logs.
- Western-heart main head UNCHANGED since the 2556 run: e82d76bfec7a771407daa7ad07bbe6b971ed9ad1 (2026-11-21T11:23:46Z, "Merge pull request #1812 from mhvnsnt/lane-3-usfiv-docs — Record USFIV teardown hunt (docs-only findings record)"). (This is the WESTERN-HEART repo; the fresh-start game repo head is a different repo, 76adf22d, and is not reported here.)
- Open PRs (western-heart): 43 — [182, 377, 706, 713, 714, 826, 875, 908, 911, 970, 1057, 1072, 1073, 1090, 1525, 1526, 1527, 1569, 1600, 1678, 1696, 1701, 1702, 1714, 1762, 1769, 1770, 1772, 1773, 1774, 1775, 1777, 1778, 1779, 1783, 1784, 1785, 1792, 1795, 1796, 1797, 1798, 1803] — same SET as 2556 (this run lists ascending; 2556 listed descending; set comparison True). No PR merged since 2556.
- 6 upstream dirs fetched:
  - mhvnsnt/western-heart/anims/show/cape-jones: 13 entries
  - mhvnsnt/western-heart/assets/free-pull-1/cmu-mocap/fighting: 16 entries
  - mhvnsnt/western-heart/game/assets/anim/oss/community: 11 entries
  - mhvnsnt/cape-jones/3d-assets/animation/mocap-cmu: 15 entries
  - mhvnsnt/cape-jones/3d-assets/animation/mocap-sit: 2 entries
  - mhvnsnt/AshLane-prototype/public/motion/ual: 5 entries
- Fresh upstream JSON: hidden_files/wh_batch2557_land_fresh_upstream.json, 65,644 B, md5 `b8a5590b8c2d8615159de01c1221df50`. Normalized comparison (name/sha/size/type per entry) vs the 2556 baseline: ALL 6 DIRS IDENTICAL. No upstream animation change.
- Pages: not re-curled this run (parent's 404 check stands; no browser work in this lane run).

## Manifest + staging (firsthand)

- wiring-manifest.json md5 `a0ae2efdfd3e18ffa7ce28066f7a1baf` — identical to 2541/2545/2546/2547/2548/2555/2556. NO manifest edit made (no value provably wrong).
- Manifest counts: files_pulled 58, total_bytes 115629453, clips_wired 127, clips_verified_direct_preview 111, clips_verified_joint_render 10, clips_partial_direct_preview 5, clips_family_verified 0, clips_not_visually_verified 0, pending_actions 4, previews_rendered 205, clips_verified_fk_stick_render 1.
- Staging totals (walked firsthand): staging 41 files / 69,784,272 B + staging-ual2 2 files / 7,914,424 B + staging-cape-jones 15 files / 37,930,757 B = 58 files / 115,629,453 B — matches manifest exactly.
- Clips checked 127: missing staged_path 0, missing preview 0, missing on disk 0.
- Previews files: 205. pending_not_wired 4 (intro, attack-kick (from 143_24), Pistol_Shoot, A_TPose), unchanged.

## ATTACK-PUNCH clips (settled: loader resolves to the Quaternius Punch_Jab)

- 10 attack-punch clips in the manifest; all 10 staged files present at the manifest byte counts (verified firsthand):
  - quat-attack-punch — action `attack-punch`, source mhvnsnt/western-heart `assets/free-pull-1/quaternius/gltf-animations/glTF/AnimationLibrary_Godot_Standard.gltf`, staged 2,459,987 B on disk (matches manifest bytes), glTF, Quaternius CC0 1.0. Clip: "Punch_Jab", frames 0-20. Verification: verified-direct-preview. Preview: `previews/attack-punch-quaternius.png`, 378,725 B, md5 `9060908c6e8981d004c52834b6462d5e`.
  - cmu-attack-punch-14-01 — 14_01 (Boxing), frames 1-5595, staged 4,227,101 B, preview `previews/attack-punch.png`, 350,582 B, md5 `538fcd1ef664e4c1f35312a810255c8a`.
  - cmu-attack-punch-144-20 — 144_20 (Punch sequence), frames 1-2271, staged 1,717,048 B, preview `previews/b4-cmu-14420-971-side.png`, 332,976 B, md5 `5940f9111e42bafdb60eb8a361299db1`.
  - cmu-attack-punch-144-13 — 144_13 (Punch sequence), frames 1-1947, staged 1,480,910 B, preview `previews/b4-cmu-14413-855-side.png`, 331,187 B, md5 `fe42a03084be2044ba770f89dfee41ca`.
  - fbx-attack-punch-144-20 — 144_20.fbx, staged 348,540 B, preview `previews/b3-fbxjoint-14420-308-side.png`, 339,980 B, md5 `58ee16857217d31af833a87e89760cbc`.
  - fbx-attack-punch-144-13 — 144_13.fbx, staged 308,732 B, preview `previews/b3-fbxjoint-144_13-311.png`, 346,847 B, md5 `3a58db66ac3fd476ed8b8a464e521ece`.
  - cmu-attack-punch-17-10 — 17_10 (Boxing), frames 1-2784 (preview 2160), staged 2,106,429 B, preview `previews/b2-punch-1710-2160.png`, 343,133 B, md5 `49b790606472de8de8c857fc2f4b6892`.
  - cmu-attack-punch-143-23 — 143_23 (Punching / kicking), frames 1-815 (preview 227), staged 621,290 B, preview `previews/b2-punch-14323-227.png`, 340,208 B, md5 `06d565c0c589de4ffe23ad5d87892904`.
  - cmu-attack-punch-135-09 — 135_09 (Karate, oi-zuki), frames 1-2151 (preview 984), staged 1,629,354 B, preview `previews/b2-punch-13509-984.png`, 343,370 B, md5 `879f07c38b584e19d42a6b62fc1a56cd`.
  - quat-attack-punch-cross — "Punch_Cross", frames 0-24, staged 2,459,987 B (same glTF library file as Punch_Jab), preview `previews/b3-quat-Punch_Cross.png`, 381,002 B, md5 `d622a3cc78bf818cbfb046ac2beef7de`.
- Both primary previews reproduce the 2552 ATTACK-PUNCH landed record's values exactly (full preview md5s match).

## Loader check (firsthand)

- Script: /tmp/wh_batch2557_land_loader_check.mts (2556 script recreated from its pattern — /tmp was wiped by reboot #50 — plus pendingReason attack-punch), run with bun 1.4.4, EXIT 0. Log: /tmp/wh_batch2557_land_loader_check.log.
- `playClip(m, "human-player", "attack-punch")` => clip quat-attack-punch, clip_name Punch_Jab, frames 0-20, verification verified-direct-preview, preview previews/attack-punch-quaternius.png, path staging/assets/free-pull-1/quaternius/gltf-animations/glTF/AnimationLibrary_Godot_Standard.gltf.
- `pendingReason(m, "attack-punch")` => null (wired, no pending blocker).
- Action vocabulary size: 87 (listActions, human-player) — matches the wiring-loader.ts header and the 2556 run.
- `pendingReason(m, "attack-kick")` => null — lookup-string artifact, not a wiring change: the pending entry is named "attack-kick (from 143_24)", so the exact-match lookup finds nothing; playClip(m, "human-player", "attack-kick") still correctly returns null, as in 2545/2546/2547/2548/2555/2556.
- Spot checks match 2556 exactly: idle => quat-idle (Idle_Loop, 0-60); walk => quat-walk (Walk_Loop, 0-32); run => quat-run (Sprint_Loop, 0-16); guard => cmu-guard-13-17 (13_17 Boxing TRIMMED, 3176-3296, preview 3236); dance => cmu-dance-lambada (cmu_55_02_lambada_loop, 1-72); sit => quat-sit (Sitting_Idle_Loop, 0-40); attack-punch => quat-attack-punch (Punch_Jab, 0-20); intro => null; attack-kick => null.

## Eye-check (firsthand, all 10 ATTACK-PUNCH previews viewed)

- `previews/attack-punch-quaternius.png` (378,725 B, md5 `9060908c6e8981d004c52834b6462d5e`) — REPRODUCED exactly from the 2552 ATTACK-PUNCH landed record (eye `9060908c`, not copied). Seen: orange Quaternius mannequin (purple joint accents), frame 12 of 20: boxing guard, both fists raised at face/chest, elbows tucked, torso turned, feet in a staggered fighting stance, one fist extended forward ahead of the body. Unambiguously a punch mid-extension: not idle (arms would hang/relax), not guard (both fists would stay at the face, no forward extension), not walk/run (legs would be mid-stride, arms swinging), not sit (seated), not kick (no leg raised/extended), not dance (no posed gesture). PASS.
- `previews/attack-punch.png` (350,582 B, md5 `538fcd1ef664e4c1f35312a810255c8a`) — REPRODUCED exactly from the 2552 record. Seen: grey FK stick figure in a staggered boxing stance: one arm fully extended horizontally forward at shoulder height, the other arm bent with hand tucked at chest/face, legs wide in a fighting stance. Unambiguously a punch: not idle, guard, walk, run, sit, or kick. PASS.
- `previews/b4-cmu-14420-971-side.png` (332,976 B, md5 `5940f9111e42bafdb60eb8a361299db1`) — Seen: grey FK stick figure, side view: one arm fully extended forward horizontally, other hand tucked at chest, fighting stance, legs in a wide stride. Unambiguously a punch. PASS.
- `previews/b4-cmu-14413-855-side.png` (331,187 B, md5 `fe42a03084be2044ba770f89dfee41ca`) — Seen: grey FK stick figure, side view: one arm fully extended forward horizontally, other arm bent up, fighting stance with a wide leg split. Unambiguously a punch. PASS.
- `previews/b3-fbxjoint-14420-308-side.png` (339,980 B, md5 `58ee16857217d31af833a87e89760cbc`) — Seen: grey joint-render stick figure, side view: one arm fully extended forward horizontally, other hand tucked at chest/face, wide fighting stance. Unambiguously a punch. PASS.
- `previews/b3-fbxjoint-144_13-311.png` (346,847 B, md5 `3a58db66ac3fd476ed8b8a464e521ece`) — Seen: grey joint-render stick figure, diag view: one arm extended forward horizontally in a punch, other arm bent, wide fighting stance. Unambiguously a punch (matches the manifest note that 311 is the verification frame). PASS.
- `previews/b2-punch-1710-2160.png` (343,133 B, md5 `49b790606472de8de8c857fc2f4b6892`) — Seen: grey FK stick figure: one arm fully extended horizontally, other arm bent up, feet in a fighting stance. Unambiguously a punch. PASS.
- `previews/b2-punch-14323-227.png` (340,208 B, md5 `06d565c0c589de4ffe23ad5d87892904`) — Seen: grey FK stick figure: one arm fully extended forward horizontally at shoulder height, other arm bent with hand near the face, upright fighting stance. Unambiguously a punch. PASS.
- `previews/b2-punch-13509-984.png` (343,370 B, md5 `879f07c38b584e19d42a6b62fc1a56cd`) — Seen: grey FK stick figure in a lunge: one arm extended forward horizontally (oi-zuki lunge punch), other arm bent, front leg forward in a lunge stance. Unambiguously a punch. PASS.
- `previews/b3-quat-Punch_Cross.png` (381,002 B, md5 `d622a3cc78bf818cbfb046ac2beef7de`) — Seen: orange Quaternius mannequin: one arm fully extended forward, other fist held at the chin, torso turned, staggered fighting stance. A cross punch, distinct from the Punch_Jab (both fists forward in guard vs one arm driven through). Unambiguously a punch. PASS.

## Landing (this run)

- Copy /tmp/BATCH-2557-LAND-SUMMARY.md -> ~/workspace/mochiichao-work/western-heart-anims/BATCH-2557-LAND-SUMMARY.md, rc=0, md5 match (verified after copy).
- Landed file: ~/workspace/mochiichao-work/western-heart-anims/BATCH-2557-LAND-SUMMARY.md (bytes + md5 verified after copy — see copy verification in the landing step; a file cannot record its own md5).
- Home BATCH count (BATCH-*-SUMMARY.md glob, which also matches LAND files): BEFORE 2420 -> AFTER 2421. Net +1 = this landing only; no concurrent landing during the run.
- No check-only BATCH-2557-SUMMARY.md exists on home (event-54/event-55 records were /tmp-only, destroyed by reboots #49/#50) — nothing left untouched to verify.
- Still owed (wiped check-only queue, NOT re-run by this run): home is missing summaries 2558-2567 (10 batches) plus the older wiped queue (2523-2532, 2534-2544). Re-land requires re-runs from sources, not copy-back. Parent owns re-land dispatch, oldest first.

## Verdict

LAND PASS. ATTACK-PUNCH (quat-attack-punch / Punch_Jab, frames 0-20) verified firsthand end to end: upstream animation dirs identical (normalized vs 2556 baseline) with the western-heart head unchanged at e82d76bf (no PR merged since the 2556 run; open PRs 43, same set), manifest + staging counts match, staged sources present at the manifest byte counts, loader exit 0 with attack-punch resolving to the correct clip, pendingReason null, all 10 ATTACK-PUNCH previews eye-checked PASS with the two primary md5s reproduced exactly from the 2552 ATTACK-PUNCH landed record. Event-55 clearance verified firsthand (this run's probes 2557 FULL-OK, 5,500 B bulk rc=0, md5 re-measured after final write); summary landed to home with md5 match.

## Files produced this run

- /tmp/BATCH-2557-LAND-SUMMARY.md (this file, staging copy)
- /tmp/gh2557.py
- /tmp/wh_batch2557_land_loader_check.mts + /tmp/wh_batch2557_land_loader_check.log
- ~/workspace/goals/mochiichao-fresh-start-repo/hidden_files/wh_batch2557_land_fresh_upstream.json (65,644 B, md5 b8a5590b8c2d8615159de01c1221df50)
- ~/workspace/mochiichao-work/western-heart-anims/BATCH-2557-LAND-SUMMARY.md (landed copy, md5 match)
- Probe files: ~/probe-2557a.txt, western-heart-anims/probe-2557a.txt, hidden_files/probe-2557a.txt, hidden_files/worker-bulk-2557.txt

## Next

- Next batch: 2558 DANCE (502nd home-landed / 531st consecutive on the parent batch-number basis, if it lands), per rotation.
- Parent owns: re-land dispatch for the wiped check-only queue (2558-2567 next, then the older 2523-2532 / 2534-2544), oldest first, one step per run.
