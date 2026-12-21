# BATCH 2568 — WALK — RE-RUN + LAND SUMMARY

- Batch: 2568 WALK
- Verdict: PASS, LANDED
- Run time: Fri 2026-11-20 ~05:45–05:50 CST / 11:45–11:50 UTC
- Rotation (parent dispatch): 2564 ATTACK-PUNCH -> 2565 DANCE -> 2566 GUARD -> 2567 SIT -> 2568 WALK. WALK last ran at 2561.
- Landing: 512th home-landed / 541st consecutive on the parent batch-number basis (425 + (2568-2481) = 512; 454 + 87 = 541).
- Landing: LANDED this run (copy /tmp -> home rc=0, md5 match — see below). This is a RE-RUN + LAND, not check-only: collapse event 45 ended with reboot #40 and home writes work again (gate probes all rc=0 firsthand).

## Basis dispute (flagged, not silently re-numbered)

- The 2533-derived figures read 513th home-landed / 542nd consecutive (+1 from the documented 2516 double-slot overlap: the parallel series' 2516 ATTACK-PUNCH shared the 489th chain position with the 2516 RUN check; see MEMORY.md event-36 notes (f)).
- This run uses the parent-instructed batch-number basis (512th/541st), consistent with 2509's 453rd/482nd + 59. The +1 drift is the known 2516 overlap, not a new error.

## False duplicate-stop correction (parent-verified, applied this run)

- The previous 2568 worker (agent 1ea21f24-85f4-4408-83b3-435e348bedb8, run a3b2d000-328a-4648-8f15-f2d8c785b881) duplicate-stopped by mistake: it saw ITS OWN entry in the agent list and mistook itself for a parallel worker. The parent verified firsthand there was NO parallel 2568 worker in flight — the only 2568 worker was that one, now completed.
- This run checked correctly: no /tmp/BATCH-2568-SUMMARY.md and no home copy existed before writing (ls on both paths: No such file or directory), and no file named *2568* exists anywhere under mochiichao-work/ except this run's own probe file. No DUPLICATE-STOP triggered. No different agent id proved a parallel worker; this run's own agent-list entry is itself, not a parallel worker.

## Reboot #40 / collapse event 45 — FIRSTHAND

- Reboot #40 at ~11:42:24 UTC (uptime 3 min at 11:45:52 UTC, 5 min at 11:47:35 UTC, verified firsthand). /tmp was WIPED: zero /tmp/BATCH-25* files remain, all wh_batch2567_* check scripts destroyed, gh_check scripts destroyed (parent recreated /tmp/gh_check_0545.py post-reboot). Second /tmp wipe today (first: reboot #39 at 09:41 UTC).
- Collapse event 45 ENDED with reboot #40. Gate probes firsthand this run, all rc=0, no error text:
  - /tmp create+append rc=0 (probe2568.txt: "probe-2568" + "append-2568")
  - home-root create+append rc=0 (~/probe2568.txt)
  - hidden_files create rc=0 (hidden_files/probe2568.txt)
  - western-heart-anims create rc=0 (western-heart-anims/probe2568.txt)
- df firsthand: overlay 7.5G, 63M used (1%); /tmp tmpfs 512M, 56K used (1%). Home writes work again; landing proceeded.
- Home summaries 2547–2567 ALL MISSING on home (parent-verified before the reboot: 21 batches). Last landed on home: 2546. Re-landing those 21 requires re-runs from sources, parent-owned, oldest first — NOT this worker's task; this worker does 2568 only.

## Prior-batch verification (firsthand)

- Batch 2567 SIT was CHECK-ONLY PASS, but its /tmp summary is now destroyed (reboot #40 wipe) and no home copy exists (2547–2567 all missing on home). Its contents could not be re-verified this run; the expected values below are from the destroyed 2567 summary as relayed by the parent, and EACH was re-verified firsthand below — none was trusted on relay alone.
- Same boot as the parent's ~11:44–11:47 UTC gate probes (reboot #40). No new reboot during this run.

## Upstream re-verification (GitHub API via custom.github-api read helper, firsthand)

- Scripts rebuilt fresh in /tmp after the wipe: /tmp/wh_batch2568_walk_check_run.py, rc=0. No credentials in commands/logs. The parent's recreated /tmp/gh_check_0545.py was read and reused for the main-head read (EXIT 0).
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
- Fresh upstream JSON: /tmp/wh_batch2568_fresh_upstream.json, md5 `624099ffcbf609e540dd7239aad7c87d`.
- MD5 NOTE — READ FIRST: the fresh JSON md5 is 624099ff, NOT the 2501–2546 series' 81dbbd3cfd32687a2368223b52f7932b. This is a RECORD-FORMAT difference, NOT an upstream change, proven firsthand:
  - Per-entry content (name/sha/size/type) is IDENTICAL to the home baseline wh_batch1498_fresh_upstream.json on all 6 dirs (script diff: "ALL 6 DIRS IDENTICAL vs 1498"). The entry shas ARE the upstream content hashes — no upstream entry changed.
  - The fresh file is byte-identical to the 1498 home file (same md5 624099ff).
  - 8 serialization variants were tried firsthand to reproduce 81dbbd3c from the same live data (trimmed 4-field vs full raw API entries; sorted vs API order; indent=2 vs compact; sorted vs DIRS key order) — none reproduces it. The script that produced the 81dbbd3c record was a /tmp variant wiped in reboot #40 and cannot be re-derived from current records. Upstream is unchanged; only the record file's serialization differs.
  - Entry counts 13/16/11/15/2/5 match the expected counts exactly.

## Manifest + staging (firsthand, home READS work)

- wiring-manifest.json md5 `a0ae2efdfd3e18ffa7ce28066f7a1baf` — identical to 2509/2516/2533/2545/2546.
- Manifest counts (m['counts']): files_pulled 58, total_bytes 115629453, clips_wired 127, clips_verified_direct_preview 111, clips_verified_joint_render 10, clips_partial_direct_preview 5, clips_family_verified 0, clips_not_visually_verified 0, pending_actions 4, previews_rendered 205, clips_verified_fk_stick_render 1.
- Staging totals (walked firsthand): staging 41 files / 69,784,272 B + staging-ual2 2 files / 7,914,424 B + staging-cape-jones 15 files / 37,930,757 B = 58 files / 115,629,453 B — matches manifest exactly.
- Clips checked 127: missing staged_path 0, missing preview 0.
- Previews files: 205. Action vocabulary size: 83.
- Staged quat glTF (walk source) on disk: 2,459,987 B (matches manifest bytes), md5 `4e8929db85366787e049f571ecb3f423`.

## WALK clips (settled: loader resolves to the Quaternius walk loop)

- 3 walk clips in the manifest:
  - quat-walk (settled) — action `walk`, source mhvnsnt/western-heart `assets/free-pull-1/quaternius/gltf-animations/glTF/AnimationLibrary_Godot_Standard.gltf`, staged 2,459,987 B on disk (matches manifest bytes), md5 `4e8929db85366787e049f571ecb3f423`, glTF, CC0 1.0 (Quaternius Universal Animation Library). Clip: "Walk_Loop", frames 0-32. Verification: verified-direct-preview. Preview: `previews/walk.png`, 378,836 B, md5 `2cadfb9aca0e68e8d3acdf7b2654cd9b`. Notes: "Walk stride, one leg forward / one back."
  - cj-walk-02-01 — 02_01 (cape-jones motion), frames 1-344, preview `previews/b5-walk-0201-173-side.png`. MOTION ONLY from cape-jones; baked walk.glb never pulled (RESTRICTED). Not the loader-resolved walk clip; not re-eye-checked this run.
  - cj-walk-07-01 — 07_01 (cape-jones motion), frames 1-317, preview `previews/b5-walk-0701-159-side.png`. Second walk source in INDEX.json walk slot (02_01 + 07_01). Not the loader-resolved walk clip; not re-eye-checked this run.

## Loader check (firsthand)

- Script: /tmp/wh_batch2568_walk_loader_check.mts, run with bun (/opt/hatch-image/bin/bun; node v24 also present), EXIT 0.
- `playClip(m, "human-player", "walk")` => clip quat-walk, clip_name Walk_Loop, frames 0-32, verification verified-direct-preview, preview previews/walk.png.
- `pendingReason(m, "walk")` => null (wired, no pending blocker).
- Action vocabulary size: 83. Clips: 127.
- Spot checks match 2567 exactly: idle => quat-idle (Idle_Loop, 0-60); run => quat-run (Sprint_Loop, 0-16); guard => cmu-guard-13-17 (13_17 Boxing TRIMMED, 3176-3296, preview 3236); dance => cmu-dance-lambada (cmu_55_02_lambada_loop, 1-72); attack-punch => quat-attack-punch (Punch_Jab, 0-20); sit => quat-sit (Sitting_Idle_Loop, 0-40); intro => null (has pending reason, 1687 chars); attack-kick => null.

## Eye-check (firsthand)

- Preview viewed: `previews/walk.png` (640x640, 378,836 B, md5 `2cadfb9aca0e68e8d3acdf7b2654cd9b` — matches the 2513/2514 records).
- Seen: orange/gold mannequin figure on a grey floor, mid-stride — one leg extended forward with the foot off the ground, the other leg trailing back and bent with its foot lifted behind, arms hanging/swinging at the sides, torso upright, head slightly bowed. Matches the manifest note exactly (one leg forward / one back) and the WALK label. Unambiguously a walk — not idle (legs split in stride, foot raised off the floor), not run (no forward lean, no sprint arm pump, no airborne sprint pose), not guard (no fists raised at the face), not dance (no raised/extended arm flourish), not attack-punch (no fist extended forward), not sit (standing, legs in stride). PASS.

## Sprite-run record for batch 2568 (absence inspected explicitly, not assumed)

- No sprite-run record naming batch 2568 exists anywhere checked: the sprite-art lane log (~/workspace/mochiichao-work/sprite-art-lane-log.md) contains 0 mentions of "2568"; the only file named *2568* under mochiichao-work/ is this run's own probe file. The animation-wiring check above therefore stands on the upstream + manifest + loader + eye-check evidence, with no sprite-run record to cross-check against.

## Live Pages (firsthand this run)

- curl ~11:47 UTC: HTTP 404, 9,115 bytes, "Site not found · GitHub Pages" — standing blocker, unchanged. No JS bundle filename exists to compare; no Pages build is claimed.

## Landing (this run)

- Copy /tmp/BATCH-2568-SUMMARY.md -> ~/workspace/mochiichao-work/western-heart-anims/BATCH-2568-SUMMARY.md, rc=0, md5 match (verified after copy by read-back).
- Still owed (wiped check-only queue, NOT re-run by this run): home is missing summaries 2547–2567 (21 batches). Re-land requires re-runs from sources, not copy-back. Parent owns re-land dispatch, oldest first.

## Verdict

PASS, LANDED. WALK (quat-walk / Walk_Loop, frames 0-32) verified firsthand end to end: upstream content identical (entry-level, all 6 dirs), manifest + staging counts match, staged source present at the manifest byte count, loader exit 0 with walk resolving to the correct clip, pendingReason null, eye-check unambiguously a walk step. Collapse event 45 clearance re-verified firsthand (all four home probes rc=0); summary landed to home with md5 match. 512th home-landed / 541st consecutive (parent batch-number basis; 2533-derived basis would read 513th/542nd — flagged, not adopted).

## Files produced this run

- /tmp/BATCH-2568-SUMMARY.md (this file)
- /tmp/wh_batch2568_walk_check_run.py
- /tmp/wh_batch2568_fresh_upstream.json (md5 624099ffcbf609e540dd7239aad7c87d)
- /tmp/wh_batch2568_walk_loader_check.mts
- ~/workspace/mochiichao-work/western-heart-anims/BATCH-2568-SUMMARY.md (landed copy, md5 match)
- Probe files: /tmp/probe2568.txt, ~/probe2568.txt, ~/workspace/goals/mochiichao-fresh-start-repo/hidden_files/probe2568.txt, ~/workspace/mochiichao-work/western-heart-anims/probe2568.txt

## Next

- Next batch: 2569 IDLE (513th home-landed / 542nd consecutive on the parent batch-number basis, if it lands), per rotation.
- Parent owns: re-land dispatch for the wiped check-only queue (2547–2567 — 21 batches owed), oldest first, one step per run.
