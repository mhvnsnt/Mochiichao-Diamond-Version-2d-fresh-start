# BATCH 2509 — ATTACK-PUNCH — RE-RUN + LAND

- Batch: 2509 ATTACK-PUNCH
- Ordinal: 453rd home-landed / 482nd consecutive
- Anchor: BATCH-2508-SUMMARY.md on home, 5,556 B, md5 ee993f27bf698da2ac590118879f976a (verified firsthand this run)
- Rotation (settled): 2504 DANCE -> 2505 GUARD -> 2506 WALK -> 2507 IDLE -> 2508 RUN -> 2509 ATTACK-PUNCH
- Precedent: 2503 ATTACK-PUNCH landed earlier as 447th/476th; loader resolves `attack-punch` to the same quat clip — no contradiction, label confirmed
- Event-38 check-only /tmp record for 2509 (6,639 B, md5 8618f20f, per parent) was destroyed by the reboot #33 /tmp wipe and was NEVER landed. This is a FULL RE-RUN from upstream, not a copy-back.
- Run time: 2026-11-19 ~16:52-16:54 CST (22:52-22:54 UTC)
- Worker: autonomous-continue batch worker (wh_batch2509)

## 1. GATE PROBES — FULL-OK

- Probe A (home root): wh_batch2509_gate_a.txt — create rc=0, append rc=0, 43 B
- Probe B (goal hidden_files): wh_batch2509_gate_b.txt — create rc=0, append rc=0, 43 B
- Bulk write: wh_batch2509_bulk.txt — 5,500 B, md5 23350b3ee6f02028c2d68babc7aa78b9, rc=0
- Parent gate probes 1650a/b FULL-OK ~16:51 (per parent, firsthand)
- Boot: Nov 19 22:00 UTC (reboot #33, still current — `who -b` verified this run)
- /home: 38G free / 75% (per parent); overlay 6.4G avail / 13% used at 22:53 UTC
- No new collapse. Home writes working.

## 2. DUPLICATE CHECK + ANCHOR

- BATCH-2509-SUMMARY.md: ABSENT on home at start of run and re-checked immediately before landing — no parallel worker landed it first
- Anchor BATCH-2508-SUMMARY.md: present, 5,556 B, md5 ee993f27bf698da2ac590118879f976a (matches parent's firsthand anchor)

## 3. UPSTREAM RE-LIST (fresh fetch, wh_batch2509_check_run.py)

- Fresh upstream JSON: wh_batch2509_fresh_upstream.json (hidden_files)
- Upstream md5: 81dbbd3cfd32687a2368223b52f7932b
- PREV: wh_batch2508_fresh_upstream.json (452nd/481st)
- Diff vs prev: ALL 6 DIRS IDENTICAL (name/sha/size/type)
  - mhvnsnt/western-heart/anims/show/cape-jones: 13 entries
  - mhvnsnt/western-heart/assets/free-pull-1/cmu-mocap/fighting: 16 entries
  - mhvnsnt/western-heart/game/assets/anim/oss/community: 11 entries
  - mhvnsnt/cape-jones/3d-assets/animation/mocap-cmu: 15 entries
  - mhvnsnt/cape-jones/3d-assets/animation/mocap-sit: 2 entries
  - mhvnsnt/AshLane-prototype/public/motion/ual: 5 entries
- Manifest: wiring-manifest.json md5 a0ae2efdfd3e18ffa7ce28066f7a1baf
- Manifest counts: clips_wired 127; files_pulled 58; total_bytes 115,629,453; clips_verified_direct_preview 111; clips_verified_joint_render 10; clips_partial_direct_preview 5; clips_family_verified 0; clips_not_visually_verified 0; pending_actions 4; previews_rendered 205; clips_verified_fk_stick_render 1
- Staging totals: 58 files, 115,629,453 bytes (staging + staging-ual2 + staging-cape-jones)
- Clips checked: 127 — missing staged_path 0, missing preview 0
- Previews files: 205
- pending_not_wired: 4; batch4_not_wired: 1

## 4. LOADER CHECK (bun wh_batch2509_loader_check.mts, exit rc=0)

- `attack-punch` => clip id `quat-attack-punch`, clip_name `Punch_Jab`, frames `0-20`, verification `verified-direct-preview`
- Preview: `previews/attack-punch-quaternius.png`
- Source: mhvnsnt/western-heart `assets/free-pull-1/quaternius/gltf-animations/glTF/AnimationLibrary_Godot_Standard.gltf`, 2,459,987 B, glTF, CC0 1.0 (Quaternius Universal Animation Library, free standard set)
- Notes: "Fists up in boxing guard, one fist forward at frame 12 of 20."
- pendingReason `attack-punch` => null (wired, not pending)
- Vocab: action_vocabulary size 83 (human-player)
- Spot checks this run: idle => quat-idle (Idle_Loop, 0-60); walk => quat-walk (Walk_Loop, 0-32); run => quat-run (Sprint_Loop, 0-16); sit => quat-sit (Sitting_Idle_Loop, 0-40); sit-couch => cj-sit-couch-113-15 (113_15, 1-239, preview 106); guard => cmu-guard-13-17 (13_17 Boxing TRIMMED, 3176-3296, preview 3236); dance => cmu-dance-lambada (1-72, preview 36); intro => null; attack-kick => null

## 5. EYE-CHECK — PASS

- Preview file: previews/attack-punch-quaternius.png — 378,725 B, md5 9060908c6e8981d004c52834b6462d5e, 640x640 RGBA, dated Oct 25 21:15
- Read firsthand this run: orange Quaternius mannequin in a boxing guard — both fists up in front of face/chest, one fist extended forward, torso slightly turned, knees bent, one foot forward. Matches the manifest note (fists up, one fist forward at frame 12 of 20) and the ATTACK-PUNCH label. No contradiction with the label; no re-render, no hand edit.

## 6. GITHUB HEAD + OPEN PRS + LIVE PAGES

- Head (GitHub API, gh_check_2509.py): 76adf22d — "Merge pull request #427 from mhvnsnt/feature/regions3-5-npc-wiring-20261113", 2026-11-13T16:43:40Z
- Open PRs: 13 — [47, 48, 49, 51, 52, 53, 54, 55, 56, 57, 58, 312, 428]
- Pages API: 404 (not enabled, same as before)
- Live Pages site: https://mhvnsnt.github.io/Mochiichao-Diamond-Version-2d-fresh-start/ — HTTP 404 (curl firsthand this run, rc=0). Standing alert, not this batch's task to fix.

## 7. LANDING

- This summary landed on home: ~/workspace/mochiichao-work/western-heart-anims/BATCH-2509-SUMMARY.md
- Worker run log: ~/workspace/goals/mochiichao-fresh-start-repo/hidden_files/wh_batch2509_worker_run_log.md
- Scripts (hidden_files): wh_batch2509_check_run.py, wh_batch2509_loader_check.mts, gh_check_2509.py, wh_batch2509_fresh_upstream.json
- Gate/bulk files: ~/wh_batch2509_gate_a.txt, hidden_files/wh_batch2509_gate_b.txt, hidden_files/wh_batch2509_bulk.txt
- No push, no PR, no merge, no Pages rebuild, no force-push, no deletions, no hand edits to sheets. Check + re-run + land only.

## NEXT

- Next batch: 2510 DANCE (454th home-landed / 483rd consecutive if it lands)
- Rotation continues: 2510 DANCE -> 2511 GUARD -> 2512 SIT -> 2513 WALK -> 2514 WALK -> 2515 IDLE -> 2516 RUN -> 2517 DANCE -> 2518 GUARD (per event-38 queue; re-verify each label from upstream before landing)
