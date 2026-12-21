# BATCH 2545 — ATTACK-PUNCH — CHECK-ONLY SUMMARY

- Batch: 2545 ATTACK-PUNCH
- Verdict: CHECK-ONLY PASS
- Run time: Fri 2026-11-20 ~03:42–03:47 CST / 09:42–09:47 UTC
- Rotation (parent dispatch): 2540 GUARD -> 2541 SIT -> 2542 WALK -> 2543 IDLE -> 2544 RUN -> 2545 ATTACK-PUNCH
- Would-be landing if the queue lands in order, parent batch-number basis 425 + (2545-2481): 489th home-landed / 518th consecutive (2509 ATTACK-PUNCH landed 453rd/482nd; +36 batches = 489th/518th).
- Landing: NOT attempted this run (task: check-only, /tmp only). Slot 2545 ATTACK-PUNCH remains OWED. Nothing landed, merged, or deployed.

## Basis dispute (flagged, not silently re-numbered)

- The 2533-derived figures read 490th home-landed / 519th consecutive (+1 from the documented 2516 double-slot overlap: the parallel series' 2516 ATTACK-PUNCH shared the 489th chain position with the 2516 RUN check; see MEMORY.md event-36 notes (f)).
- This run uses the parent-instructed batch-number basis (489th/518th), consistent with 2509's 453rd/482nd + 36. The +1 drift between the 2509 basis and the 2522/2533 basis is the known 2516 overlap, not a new error.

## Prior-batch verification limit (firsthand)

- Parent-reported 2544 RUN CHECK-ONLY PASS (summary /tmp/BATCH-2544-SUMMARY.md) is NOT firsthand-verifiable from this session's filesystem: this session's /tmp contains NO BATCH-25xx summaries at all (only post-reboot ui-art-check-20261120-0338 files, 09:42 UTC), and no 2540-2544 summary exists on home either (latest home summary in western-heart-anims/ is BATCH-2533-SUMMARY.md; 2,383 BATCH-* files total). The 2544 PASS is accepted as parent-reported only, not re-verified here.

## Collapse / gate status — NEW DEVELOPMENT FIRSTHAND

- Collapse event 44 was STILL ACTIVE at dispatch: parent gate probes ~09:41 UTC — home-root create rc=1, home-root append rc=1, hidden_files create rc=1, hidden_files append rc=1, all "Disk quota exceeded". /tmp create rc=0. df: /home 111G/150G used (75%) — quota, not a full disk.
- NEW REBOOT between dispatch and this run, verified firsthand: `who -b` = system boot Nov 20 09:41 UTC; `uptime` 4 min at 09:45 UTC. /tmp was wiped by it (fresh tmpfs, 512M avail) — consistent with a reboot wipe, same pattern as reboot #38 clearing event 43.
- Event-44 clearance NOT verified by this run: the task forbids any home write beyond the parent's two gate probes already done, so no post-reboot home-write probe was attempted here. A reboot is NOT clearance evidence on its own — the parent owns the clearance call and any re-land dispatch. Do NOT treat this run as clearing event 44.
- No landing, push, merge, or deploy attempted (check-only task + event 44 + task ban).

## Duplicate check (DUPLICATE-STOP rule)

- Before start: no /tmp/BATCH-2545-SUMMARY.md, no home copy under ~/workspace/mochiichao-work/western-heart-anims/BATCH-2545-SUMMARY.md.
- Re-checked immediately before writing (~09:45 UTC): still absent on both paths.
- No parallel worker in flight for 2545 (parent dispatch). No DUPLICATE-STOP.

## Upstream re-verification (GitHub API via custom.github-api read helper, firsthand)

- Script: /tmp/wh_batch2545_attackpunch_check_run.py, rc=0. No credentials in commands/logs.
- Main head: SHA 76adf22da68cbbcc081406d88465a8e1ec7d85aa, 2026-11-13T16:43:40Z, "Merge pull request #427 from mhvnsnt/feature/regions3-5-npc-wiring-20261113 — Wire Mythar R5-047 — Regions 3-5 NPC wiring". No merge since the last check.
- Open PRs: 13 — [47, 48, 49, 51, 52, 53, 54, 55, 56, 57, 58, 312, 428]. Same as the last check.
- 6 upstream dirs fetched:
  - mhvnsnt/western-heart/anims/show/cape-jones: 13 entries
  - mhvnsnt/western-heart/assets/free-pull-1/cmu-mocap/fighting: 16 entries
  - mhvnsnt/western-heart/game/assets/anim/oss/community: 11 entries
  - mhvnsnt/cape-jones/3d-assets/animation/mocap-cmu: 15 entries
  - mhvnsnt/cape-jones/3d-assets/animation/mocap-sit: 2 entries
  - mhvnsnt/AshLane-prototype/public/motion/ual: 5 entries
- Fresh upstream JSON: /tmp/wh_batch2545_attackpunch_fresh_upstream.json, md5 `81dbbd3cfd32687a2368223b52f7932b` (first 8 `81dbbd3c` — unchanged since 2501).
- Diff vs PREV head wh_batch2522_fresh_upstream.json (home, survived the reboot): ALL 6 DIRS IDENTICAL (name/sha/size/type). No upstream change.

## Manifest + staging (firsthand, home READS work)

- wiring-manifest.json md5 `a0ae2efdfd3e18ffa7ce28066f7a1baf` — identical to 2509/2516/2533.
- Manifest counts: files_pulled 58, total_bytes 115629453, clips_wired 127, clips_verified_direct_preview 111, clips_verified_joint_render 10, clips_partial_direct_preview 5, clips_family_verified 0, clips_not_visually_verified 0, pending_actions 4, previews_rendered 205, clips_verified_fk_stick_render 1.
- Staging totals (walked firsthand): staging 41 files / 69,784,272 B + staging-ual2 2 files / 7,914,424 B + staging-cape-jones 15 files / 37,930,757 B = 58 files / 115,629,453 B — matches manifest exactly.
- Clips checked 127: missing staged_path 0, missing preview 0.
- Previews files: 205. pending_not_wired 4, batch4_not_wired 1 (unchanged).

## ATTACK-PUNCH clips (settled: loader resolves to the Quaternius Punch_Jab)

- 10 attack-punch clips in the manifest (quat-attack-punch, cmu-attack-punch-14-01, cmu-attack-punch-144-20, cmu-attack-punch-144-13, fbx-attack-punch-144-20, fbx-attack-punch-144-13, cmu-attack-punch-17-10, cmu-attack-punch-143-23, cmu-attack-punch-135-09, quat-attack-punch-cross).
- Settled clip quat-attack-punch — action `attack-punch`, source mhvnsnt/western-heart `assets/free-pull-1/quaternius/gltf-animations/glTF/AnimationLibrary_Godot_Standard.gltf`, staged 2,459,987 B on disk (matches manifest bytes), md5 `4e8929db85366787e049f571ecb3f423`, glTF, CC0 1.0 (Quaternius Universal Animation Library, free standard set). Clip: "Punch_Jab", frames 0-20. Verification: verified-direct-preview. Preview: `previews/attack-punch-quaternius.png`, 378,725 B, md5 `9060908c6e8981d004c52834b6462d5e` (identical to 2509). Notes: "Fists up in boxing guard, one fist forward at frame 12 of 20."

## Loader check (firsthand)

- Script: /tmp/wh_batch2545_attackpunch_loader_check.mts, run with bun, EXIT 0 (node v24.22.1 also present).
- `playClip(m, "human-player", "attack-punch")` => clip quat-attack-punch, clip_name Punch_Jab, frames 0-20, verification verified-direct-preview, preview previews/attack-punch-quaternius.png.
- `playClip(m, "human-player", "attack-punch-cross")` => null (the cross clip exists in the manifest but is not loader-resolved — same pattern as 2509, not a failure).
- `pendingReason(m, "attack-punch")` => null (wired, no pending blocker).
- Action vocabulary size: 83.
- Spot checks match 2509 exactly: idle => quat-idle (Idle_Loop, 0-60); walk => quat-walk (Walk_Loop, 0-32); run => quat-run (Sprint_Loop, 0-16); guard => cmu-guard-13-17 (13_17 Boxing TRIMMED, 3176-3296, preview 3236); dance => cmu-dance-lambada (1-72, preview 36); sit => quat-sit (Sitting_Idle_Loop, 0-40); intro => null; attack-kick => null.

## Eye-check (firsthand)

- Preview viewed: `previews/attack-punch-quaternius.png` (640x640 RGBA, frame 12 of 20).
- Seen: orange Quaternius mannequin, three-quarter front view, boxing guard — BOTH fists up in front of face/chest, one fist extended forward, torso slightly turned, knees bent, one foot forward. Matches the manifest note exactly (fists up, one fist forward at frame 12 of 20) and the ATTACK-PUNCH label. Unambiguously attack-punch — not idle (fists up and extended), not guard-hold (fist extended forward, torso turned), not walk/run (feet in a planted stance, no stride), not dance (no raised arm / hip step). One thin grey rod extends from the back foot (rig/bone visual in the render); it does not change the read. PASS.

## Sprite-run record for batch 2545 (absence inspected explicitly, not assumed)

- No sprite-run record naming batch 2545 exists anywhere checked: the sprite-art lane log (~/workspace/mochiichao-work/sprite-art-lane-log.md) contains no "2545" mention; no file named *2545* exists under sprite-art/ or western-heart-anims/ (one coincidental UUID filename `...-f254529452ab.webp` in a gorokappa media-generation file — not a batch record); a full-tree grep of hidden_files/ + mochiichao-work/ found no 2545 batch record; /tmp holds no 2545 records. The animation-wiring check above therefore stands on the upstream + manifest + loader + eye-check evidence, with no sprite-run record to cross-check against.

## Live Pages (parent check, not re-run here)

- Parent curl ~09:41 UTC: HTTP 404, 9,115 bytes, "Site not found · GitHub Pages" — confirms browser live checks at 02:32, 03:16, 03:31 CST. No JS bundle filename exists to compare; no Pages build is claimed. This run did not re-curl (parent's check stands; no browser work in this lane run).

## Verdict

CHECK-ONLY PASS. ATTACK-PUNCH (quat-attack-punch / Punch_Jab, frames 0-20) verified firsthand end to end: upstream identical, manifest + staging counts match, staged source present at the manifest byte count, loader exit 0 with attack-punch resolving to the correct clip, pendingReason null, eye-check unambiguously an attack punch. Summary staged on /tmp only; home landing NOT attempted (check-only task; collapse event 44 still active at dispatch and its post-reboot clearance is unverified by this run — parent owns clearance + re-land dispatch).

## Files produced this run (/tmp only)

- /tmp/BATCH-2545-SUMMARY.md (this file)
- /tmp/wh_batch2545_attackpunch_check_run.py
- /tmp/wh_batch2545_attackpunch_fresh_upstream.json (md5 81dbbd3cfd32687a2368223b52f7932b)
- /tmp/wh_batch2545_attackpunch_loader_check.mts

## Next

- Next batch: 2546 DANCE (490th home-landed / 519th consecutive on the parent batch-number basis, if it lands), per rotation.
- Parent owns: event-44 clearance call (post-reboot home-write probes), and re-land dispatch for the check-only queue (2543-2545 and earlier /tmp-only batches destroyed by the 09:41 UTC reboot wipe — re-land requires re-runs from sources, not copy-back).
