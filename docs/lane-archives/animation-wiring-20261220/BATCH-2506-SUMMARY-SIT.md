# BATCH 2506 — SIT — RE-RUN + LAND

- Batch: 2506 SIT (chain 2506)
- Ordinal: 450th home-landed / 479th consecutive (per parent adjudication ~18:05 CST this run)
- Anchor: BATCH-2509-SUMMARY.md on home, 5,928 B, md5 0e45248760b5823295d3a5d5cf4ac5ca — ATTACK-PUNCH check, adopted as chain 2510 ATTACK-PUNCH (454th/483rd), verified firsthand this run
- Rotation (anchor cycle, settled): 2500 WALK -> 2501 IDLE -> 2502 RUN -> 2503 ATTACK-PUNCH -> 2504 DANCE -> 2505 GUARD -> 2506 SIT
- Precedent: 2499 SIT landed earlier as 443rd/472nd; loader resolves `sit` to the same quat clip — no contradiction, label confirmed. Event-37 check-only record for 2506 SIT (6,172 B, md5 b78bffc4, sit.png e2b5b39e) was destroyed by the reboot #33 /tmp wipe and was NEVER landed.
- **Adjudication note (parent, ~18:05 CST 2026-11-19): this landing fills the chain-2506 SIT gap per the anchor-cycle frame. The file-2506 WALK check (BATCH-2506-SUMMARY.md, 5,338 B, md5 e524f27848ae457d3e2f1b5efa71150b) stands as chain 2507 WALK. Files 2507 IDLE / 2508 RUN / 2509 ATTACK-PUNCH likewise hold checks for chain positions +1 vs their labels (2508 IDLE / 2509 RUN / 2510 ATTACK-PUNCH). The 17:42 adjudication's NEXT list (2517 DANCE / 2518 GUARD) is SUPERSEDED — it contradicts its own cited rotation (RUN -> DANCE skips ATTACK-PUNCH). Do NOT dispatch or land 2510 DANCE; chain 2510 is already landed as the ATTACK-PUNCH file. The lane parent's 16:50 rejection of the +1 renumbering is a noted OPEN DISPUTE — not re-litigated in this run.**
- Event-39 check-only /tmp records were destroyed by the reboot #34 /tmp wipe. This is a FULL RE-RUN from upstream, not a copy-back.
- Run time: 2026-11-19 ~18:06-18:09 CST (00:06-00:09 UTC)
- Worker: autonomous-continue batch worker (wh_batch2506sit)

## 1. GATE PROBES — FULL-OK

- Probe A (home root): wh_batch2506sit_gate_a.txt — create rc=0, append rc=0, lines `batch2506sit gate a 2026-11-20T00:06:00Z` / `append a2`, verified by read-back
- Probe B (goal hidden_files): wh_batch2506sit_gate_b.txt — create rc=0, append rc=0, same probe lines verified
- Bulk write: wh_batch2506sit_bulk.txt — 5,500 B, md5 f617b18ba0c95212e52eae296ba2e3c3, rc=0
- Parent gate probes 1803a/b FULL-OK ~18:05 CST + 6,400 B bulk rc=0 (hidden_files/parent-bulk-1803.txt, md5 8ace8c9c) (per parent, firsthand)
- Boot: Nov 20 00:00 UTC (reboot #34, cleared collapse event 39 — `who -b` verified this run)
- Overlay: 6.5G avail / 12% used at 00:08 UTC
- No new collapse. Home writes working. Clearance gate met.

## 2. DUPLICATE CHECK + ANCHOR

- BATCH-2506-SUMMARY-SIT.md: ABSENT on home at start of run and re-checked immediately before landing — no parallel worker landed it first
- BATCH-2506-SUMMARY.md (WALK check, chain 2507 WALK): present, 5,338 B, md5 e524f27848ae457d3e2f1b5efa71150b — NOT overwritten, NOT touched (non-clobbering filename used for this SIT landing)
- Anchor BATCH-2509-SUMMARY.md: present, 5,928 B, md5 0e45248760b5823295d3a5d5cf4ac5ca (matches parent's firsthand anchor)
- Files 2507 IDLE (5,406 B, 17c58345) and 2508 RUN (5,556 B, ee993f27) re-verified present by parent this run; not touched

## 3. UPSTREAM RE-LIST (fresh fetch, wh_batch2506sit_check_run.py)

- Fresh upstream JSON: wh_batch2506sit_fresh_upstream.json (hidden_files)
- Upstream md5: 81dbbd3cfd32687a2368223b52f7932b (matches expected 81dbbd3c — verified, not assumed)
- PREV: wh_batch2509_fresh_upstream.json (anchor, chain 2510 ATTACK-PUNCH, 454th/483rd)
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

## 4. LOADER CHECK (bun wh_batch2506sit_loader_check.mts, exit rc=0)

- `sit` => clip id `quat-sit`, clip_name `Sitting_Idle_Loop`, frames `0-40`, verification `verified-direct-preview`
- Preview: `previews/sit.png`
- Source: mhvnsnt/western-heart `assets/free-pull-1/quaternius/gltf-animations/glTF/AnimationLibrary_Godot_Standard.gltf`, 2,459,987 B, glTF, CC0 1.0 (Quaternius Universal Animation Library, free standard set)
- Notes: "Seated, knees bent, hands on thighs."
- pendingReason `sit`: not pending (wired; only Pistol_Shoot / A_TPose carry pending reasons, unchanged)
- Vocab: action_vocabulary size 83 (human-player)
- Spot checks this run: idle => quat-idle (Idle_Loop, 0-60); walk => quat-walk (Walk_Loop, 0-32); run => quat-run (Sprint_Loop, 0-16); attack-punch => quat-attack-punch (Punch_Jab, 0-20); sit-couch => cj-sit-couch-113-15 (113_15, 1-239, preview 106); guard => cmu-guard-13-17 (13_17 Boxing TRIMMED, 3176-3296, preview 3236); dance => cmu-dance-lambada (1-72, preview 36); intro => null; attack-kick => null

## 5. EYE-CHECK — PASS

- Preview file: previews/sit.png — 391,031 B, md5 e2b5b39e92410ad78d3176a8ed98d044, 640x640 RGBA, dated Oct 25 21:15
- md5 matches the prior event-37 check-only record (e2b5b39e) exactly — verified firsthand, not assumed
- Read firsthand this run: orange Quaternius mannequin seated on the light grey floor plane — knees bent, feet flat on the floor, hands resting on thighs, torso upright, head slightly bowed. Matches the manifest note (seated, knees bent, hands on thighs) and the SIT label. Not idle, walk, run, guard, dance, or attack-punch. No contradiction with the label; no re-render, no hand edit.
- Cross-check: sit-couch preview previews/b6-sitcouch-11315-106-side.png md5 3019183259b893c27bd6a7673acab420 — matches the 2499 SIT record (30191832) exactly.

## 6. GITHUB HEAD + OPEN PRS + LIVE PAGES

- Head (GitHub API, gh_check_2506sit.py): 76adf22d — "Merge pull request #427 from mhvnsnt/feature/regions3-5-npc-wiring-20261113", 2026-11-13T16:43:40Z
- Open PRs: 13 — [47, 48, 49, 51, 52, 53, 54, 55, 56, 57, 58, 312, 428]
- Pages API: 404 (not enabled, same as before)
- Live Pages site: https://mhvnsnt.github.io/Mochiichao-Diamond-Version-2d-fresh-start/ — HTTP 404 (curl firsthand this run, rc=0). Standing alert, not this batch's task to fix.

## 7. LANDING

- This summary landed on home: ~/workspace/mochiichao-work/western-heart-anims/BATCH-2506-SUMMARY-SIT.md (non-clobbering filename; BATCH-2506-SUMMARY.md WALK check untouched)
- Worker run log: ~/workspace/goals/mochiichao-fresh-start-repo/hidden_files/wh_batch2506sit_worker_run_log.md
- Scripts (hidden_files): wh_batch2506sit_check_run.py, wh_batch2506sit_loader_check.mts, gh_check_2506sit.py, wh_batch2506sit_fresh_upstream.json
- Gate/bulk files: ~/wh_batch2506sit_gate_a.txt, hidden_files/wh_batch2506sit_gate_b.txt, hidden_files/wh_batch2506sit_bulk.txt
- No push, no PR, no merge, no Pages rebuild, no force-push, no deletions, no hand edits to sheets. Check + re-run + land only.

## NEXT

- Next OPEN chain position: 2511 DANCE (per parent adjudication anchor cycle: 2506 SIT -> 2507 WALK [landed as file-2506] -> 2508 IDLE [file-2507] -> 2509 RUN [file-2508] -> 2510 ATTACK-PUNCH [file-2509] -> 2511 DANCE). Re-verify each label from upstream before landing.
- Re-land queue after this batch: 2511–2530 chain positions (the 2507–2510 files already hold those checks; only genuinely open positions need new runs). 2531–2536 remain UNVERIFIED — do not adopt as passed without a summary.
- Open dispute (not re-litigated here): lane parent's 16:50 rejection of the +1 renumbering vs this run's parent adjudication.
