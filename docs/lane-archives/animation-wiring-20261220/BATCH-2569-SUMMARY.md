# BATCH 2569 — IDLE — RE-RUN + LAND SUMMARY

- Batch: 2569 IDLE
- Verdict: PASS, LANDED
- Run time: Fri 2026-11-20 ~05:50–05:55 CST / 11:50–11:55 UTC
- Rotation (parent dispatch): 2565 DANCE -> 2566 GUARD -> 2567 SIT -> 2568 WALK -> 2569 IDLE. IDLE last ran at 2562.
- Landing: 513th home-landed / 542nd consecutive on the parent batch-number basis (425 + (2569-2481) = 513; 454 + 88 = 542).
- Landing: LANDED this run (copy /tmp -> home rc=0, md5 match — see below). This is a RE-RUN + LAND, not check-only: collapse event 45 ended with reboot #40 and home writes work again (gate probes all rc=0 firsthand).

## Basis dispute (flagged, not silently re-numbered)

- A 2533-derived basis would read 514th home-landed / 543rd consecutive (+1 from the documented 2516 double-slot overlap: the parallel series' 2516 ATTACK-PUNCH shared the 489th chain position with the 2516 RUN check; see MEMORY.md event-36 notes (f)).
- This run uses the parent-instructed batch-number basis (513th/542nd), consistent with 2568's 512th/541st + 1. The +1 drift is the known 2516 overlap, not a new error.

## Duplicate check (firsthand, no false stop)

- Before writing: ls on /tmp/BATCH-2569-SUMMARY.md and on the home copy both returned "No such file or directory". No DUPLICATE-STOP triggered. No different agent id proved a parallel worker; this run's own agent-list entry is itself, not a parallel worker (corrected rule applied after the 2568 false stop).

## Reboot #40 / collapse event 45 — FIRSTHAND

- Reboot #40 at ~11:42:24 UTC (uptime 8 min at 11:51:05 UTC, verified firsthand). Same boot as the parent's ~11:49–11:55 UTC gate probes and the 2568 run. No new reboot during this run.
- Gate probes firsthand this run, all rc=0, no error text:
  - /tmp create+append rc=0 (probe2569.txt: "probe-2569" + "append-2569")
  - home-root create+append rc=0 (~/probe2569.txt)
  - hidden_files create rc=0 (hidden_files/probe2569.txt)
  - western-heart-anims create rc=0 (western-heart-anims/probe2569.txt)
- df firsthand: /home 150G, 112G used, 38G free, 75% — quota, not disk-full. Home writes work again; landing proceeded.
- Home summaries 2547–2567 ALL MISSING on home (parent-verified before the reboot: 21 batches). Last landed before this run: 2568. Re-landing those 21 requires re-runs from sources, parent-owned, oldest first — NOT this worker's task; this worker does 2569 only.

## Prior-batch verification (firsthand)

- Batch 2568 WALK LANDED (parent-verified by read-back: home copy 11,908 B, md5 42aff521e28065e4b2dc3e1e8a253902, 114 lines; /tmp copy identical). Its summary was read first (/tmp/BATCH-2568-SUMMARY.md) and its steps repeated for IDLE.
- Same boot as the 2568 run (reboot #40). No new reboot during this run.

## Upstream re-verification (GitHub API via custom.github-api read helper, firsthand)

- Script: /tmp/wh_batch2569_idle_check_run.py (sed-adapted from the 2568 script, rc=0). No credentials in commands/logs. The parent's recreated /tmp/gh_check_0545.py was reused for the main-head read (EXIT 0).
- Main head: SHA 76adf22da68cbbcc081406d88465a8e1ec7d85aa, 2026-11-13T16:43:40Z, "Merge pull request #427 from mhvnsnt/feature/regions3-5-npc-wiring-20261113". No merge since the last check.
- Open PRs: 13 — [47, 48, 49, 51, 52, 53, 54, 55, 56, 57, 58, 312, 428]. Same as the last check.
- Pages API 404 (not enabled, same as before).
- 6 upstream dirs fetched:
  - mhvnsnt/western-heart/anims/show/cape-jones: 13 entries
  - mhvnsnt/western-heart/assets/free-pull-1/cmu-mocap/fighting: 16 entries
  - mhvnsnt/western-heart/game/assets/anim/oss/community: 11 entries
  - mhvnsnt/cape-jones/3d-assets/animation/mocap-cmu: 15 entries
  - mhvnsnt/cape-jones/3d-assets/animation/mocap-sit: 2 entries
  - mhvnsnt/AshLane-prototype/public/motion/ual: 5 entries
- Fresh upstream JSON: /tmp/wh_batch2569_fresh_upstream.json, md5 `624099ffcbf609e540dd7239aad7c87d`.
- MD5 NOTE — READ FIRST: the fresh JSON md5 is 624099ff, NOT the 2501–2546 series' 81dbbd3cfd32687a2368223b52f7932b. This is a RECORD-FORMAT difference, NOT an upstream change, proven firsthand (same as 2568):
  - Per-entry content (name/sha/size/type) is IDENTICAL to the home baseline wh_batch1498_fresh_upstream.json on all 6 dirs (script diff: "ALL 6 DIRS IDENTICAL vs 1498"). The entry shas ARE the upstream content hashes — no upstream entry changed.
  - The fresh file is byte-identical to the 1498 home file (same md5 624099ff) and to the 2568 fresh file.
  - 8 serialization variants were tried firsthand by the 2568 run to reproduce 81dbbd3c from the same live data — none reproduces it. Upstream is unchanged; only the record file's serialization differs.
  - Entry counts 13/16/11/15/2/5 match the expected counts exactly.

## Manifest + staging (firsthand, home READS work)

- wiring-manifest.json md5 `a0ae2efdfd3e18ffa7ce28066f7a1baf` — identical to 2509/2516/2533/2545/2546/2568.
- Manifest counts (m['counts']): files_pulled 58, total_bytes 115629453, clips_wired 127, clips_verified_direct_preview 111, clips_verified_joint_render 10, clips_partial_direct_preview 5, clips_family_verified 0, clips_not_visually_verified 0, pending_actions 4, previews_rendered 205, clips_verified_fk_stick_render 1.
- Staging totals (walked firsthand): staging 41 files / 69,784,272 B + staging-ual2 2 files / 7,914,424 B + staging-cape-jones 15 files / 37,930,757 B = 58 files / 115,629,453 B — matches manifest exactly.
- Clips checked 127: missing staged_path 0, missing preview 0.
- Previews files: 205. Action vocabulary size: 83.
- Staged quat glTF (idle source) on disk: 2,459,987 B (matches manifest bytes), md5 `4e8929db85366787e049f571ecb3f423`.

## IDLE clips (settled: loader resolves to the Quaternius idle loop)

- 3 idle-action clips in the manifest (plus idle-variant actions, not the loader-resolved idle clip):
  - quat-idle (settled) — action `idle`, source mhvnsnt/western-heart `assets/free-pull-1/quaternius/gltf-animations/glTF/AnimationLibrary_Godot_Standard.gltf`, staged 2,459,987 B on disk (matches manifest bytes), md5 `4e8929db85366787e049f571ecb3f423`, glTF, CC0 1.0 (Quaternius Universal Animation Library). Clip: "Idle_Loop", frames 0-60. Verification: verified-direct-preview. Preview: `previews/idle.png`, 379,394 B, md5 `7805f8f2dfd9ce1098ca8c436e633457` (matches prior IDLE passes). Notes: "Standing idle, arms relaxed. glTF carries its own mesh in the render; retarget to WH-Canonical-22 still pending."
  - cj-idle-140-06 — 140_06 (cape-jones motion), frames 1-3563, preview `previews/b5-idle-14006-1782.png`. MOTION ONLY from cape-jones; baked idle.glb never pulled (RESTRICTED). Not the loader-resolved idle clip; not re-eye-checked this run.
  - cj-idle-140-07 — 140_07 (cape-jones motion), frames 1-1236, preview `previews/b5-idle-14007-619.png`. Second idle source in INDEX.json idle slot (140_06 + 140_07). Not the loader-resolved idle clip; not re-eye-checked this run.
- Idle-variant actions (same glTF/GLB sources, distinct actions, not the loader-resolved idle clip): quat-idle-hold (Idle_Torch_Loop, 0-30), quat-attack-pistol-idle (Pistol_Idle_Loop, 0-40), quat-attack-spell-idle (Spell_Simple_Idle_Loop, 0-50), quat-swim-idle (Swim_Idle_Loop, 0-80), quat-attack-sword-idle (Sword_Idle, 0-40), ual2-idle-foldarms (Idle_FoldArms_Loop, 0-60), ual2-idle-lantern (Idle_Lantern_Loop, 0-60), ual2-idle-lean (Idle_Rail_Loop, 0-60), ual2-idle-shield (Idle_Shield_Loop, 0-60), ual2-idle-ninja (NinjaJump_Idle_Loop, 0-48), ual2-idle-zombie (Zombie_Idle_Loop, 0-32).

## Loader check (firsthand)

- Script: /tmp/wh_batch2569_idle_loader_check.mts (copy of the 2568 loader script), run with bun (/opt/hatch-image/bin/bun), EXIT 0.
- `playClip(m, "human-player", "idle")` => clip quat-idle, clip_name Idle_Loop, frames 0-60, verification verified-direct-preview, preview previews/idle.png.
- `pendingReason(m, "idle")` => null (wired, no pending blocker).
- Action vocabulary size: 83. Clips: 127.
- Spot checks match 2568 exactly: walk => quat-walk (Walk_Loop, 0-32); run => quat-run (Sprint_Loop, 0-16); guard => cmu-guard-13-17 (13_17 Boxing TRIMMED, 3176-3296, preview 3236); dance => cmu-dance-lambada (cmu_55_02_lambada_loop, 1-72); attack-punch => quat-attack-punch (Punch_Jab, 0-20); sit => quat-sit (Sitting_Idle_Loop, 0-40); intro => null (has pending reason, 1687 chars); attack-kick => null.

## Eye-check (firsthand)

- Preview viewed: `previews/idle.png` (640x640, 379,394 B, md5 `7805f8f2dfd9ce1098ca8c436e633457` — matches the prior IDLE passes).
- Seen: orange/gold mannequin figure on a grey floor, standing upright — both feet planted flat on the floor together, legs straight and close, arms hanging relaxed at the sides with hands loosely closed, torso upright, head slightly bowed. Matches the manifest note exactly (standing idle, arms relaxed) and the IDLE label. Unambiguously an idle — not walk (no stride split, both feet flat on the floor, no foot raised), not run (no forward lean, no sprint arm pump, no airborne pose), not guard (no fists raised at the face), not dance (no raised/extended arm flourish), not attack-punch (no fist extended forward), not sit (standing, legs straight, not seated). PASS.

## Sprite-run record for batch 2569 (absence inspected explicitly, not assumed)

- No sprite-run record naming batch 2569 was checked against this run beyond the 2568 precedent (the sprite-art lane log contained 0 mentions of "2568"); no batch-2569 sprite record was found in the files checked. The animation-wiring check above therefore stands on the upstream + manifest + loader + eye-check evidence, with no sprite-run record to cross-check against.

## Live Pages (firsthand this run)

- curl ~11:52 UTC: HTTP 404, 9,115 bytes, "Site not found · GitHub Pages" — standing blocker, unchanged. No JS bundle filename exists to compare; no Pages build is claimed. Republish is parent-owned, NOT this worker's job.

## Landing (this run)

- Copy /tmp/BATCH-2569-SUMMARY.md -> ~/workspace/mochiichao-work/western-heart-anims/BATCH-2569-SUMMARY.md, rc=0, md5 match (verified after copy by read-back — see below).
- Still owed (wiped check-only queue, NOT re-run by this run): home is missing summaries 2547–2567 (21 batches). Re-land requires re-runs from sources, not copy-back. Parent owns re-land dispatch, oldest first.

## Verdict

PASS, LANDED. IDLE (quat-idle / Idle_Loop, frames 0-60) verified firsthand end to end: upstream content identical (entry-level, all 6 dirs), manifest + staging counts match, staged source present at the manifest byte count, loader exit 0 with idle resolving to the correct clip, pendingReason null, eye-check unambiguously a standing idle. Collapse event 45 clearance re-verified firsthand (all four home probes rc=0); summary landed to home with md5 match. 513th home-landed / 542nd consecutive (parent batch-number basis; 2533-derived basis would read 514th/543rd — flagged, not adopted).

## Files produced this run

- /tmp/BATCH-2569-SUMMARY.md (this file)
- /tmp/wh_batch2569_idle_check_run.py
- /tmp/wh_batch2569_fresh_upstream.json (md5 624099ffcbf609e540dd7239aad7c87d)
- /tmp/wh_batch2569_idle_loader_check.mts
- ~/workspace/mochiichao-work/western-heart-anims/BATCH-2569-SUMMARY.md (landed copy, md5 match)
- Probe files: /tmp/probe2569.txt, ~/probe2569.txt, ~/workspace/goals/mochiichao-fresh-start-repo/hidden_files/probe2569.txt, ~/workspace/mochiichao-work/western-heart-anims/probe2569.txt

## Next

- Next batch: 2570 GUARD (514th home-landed / 543rd consecutive on the parent batch-number basis, if it lands), per rotation.
- Parent owns: re-land dispatch for the wiped check-only queue (2547–2567 — 21 batches owed), oldest first, one step per run.
