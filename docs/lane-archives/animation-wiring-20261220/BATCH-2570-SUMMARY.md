# BATCH 2570 — RUN — RE-RUN + LAND SUMMARY

- Batch: 2570 RUN
- Verdict: PASS, LANDED
- Run time: Fri 2026-11-20 ~05:57–06:01 CST / 11:57–12:01 UTC
- Rotation (parent dispatch): 2565 DANCE -> 2566 GUARD -> 2567 SIT -> 2568 WALK -> 2569 IDLE -> 2570 RUN. RUN last ran at 2563 (event-45 check-only).
- Landing: 514th home-landed / 543rd consecutive on the parent batch-number basis (425 + (2570-2481) = 514; 454 + 89 = 543).
- Landing: LANDED this run (copy /tmp -> home rc=0, md5 match — see below). This is a RE-RUN + LAND, not check-only: collapse event 45 ended with reboot #40 and home writes work again (gate probes all rc=0 firsthand).

## Basis dispute (flagged, not silently re-numbered)

- This run follows the animation-wiring parent's frame: 2570 RUN, per the settled 7-cycle DANCE -> GUARD -> SIT -> WALK -> IDLE -> RUN -> ATTACK-PUNCH -> DANCE, and per the parent handoff in ~/memory/2026-11-20.md ("rotation next 2570 RUN").
- Two other labels exist and are NOT adopted: (a) the 2569 worker's "Next batch: 2570 GUARD" — the parent handoff corrects this as wrong per rotation; (b) the main/HF parent frame's "2568 = GUARD, 2569 = SIT, 2570 = WALK" (note [2179]) — a different frame, unresolved with this lane's. The ordinal (514th/543rd) is the same under all three labels; only the action label differs.
- A 2533-derived basis would read 515th/544th (+1 from the documented 2516 double-slot overlap); not adopted — this run uses the parent-instructed batch-number basis, consistent with 2568 (512th/541st) and 2569 (513th/542nd) + 1.

## Duplicate check (firsthand, no false stop)

- Before writing: ls on /tmp/BATCH-2570-SUMMARY.md and on the home copy both returned "No such file or directory". No DUPLICATE-STOP triggered.
- The only running batch worker at dispatch check is the 2524 WALK re-run + land worker (agent 2e7da5e4, autonomous-continue schedule, running, last activity 2s at check) — a different batch, no conflict. The HF-notes reconstruction agent (chat-owned, 84 notes) is also running — different work, no conflict. No 2570 worker was in flight. This run's own agent-list entry is itself, not a parallel worker (corrected rule applied after the 2568 false stop).

## Reboot #40 / collapse event 45 — FIRSTHAND

- Reboot #40 at ~11:42:24 UTC (boot Nov 20 11:42, uptime 15 min at 11:58 UTC, verified firsthand via `who -b` + uptime). Same boot as the parent's ~11:49–11:58 UTC gate probes and the 2568/2569/2523 runs. No new reboot during this run.
- Gate probes firsthand this run, all rc=0, no error text:
  - /tmp create+append rc=0 (/tmp/probe2570.txt: "probe-2570-tmp" + "append-2570-tmp")
  - home-root create+append rc=0 (~/probe2570.txt)
  - hidden_files create rc=0 (hidden_files/probe2570.txt)
  - western-heart-anims create rc=0 (western-heart-anims/probe2570.txt)
- df firsthand: /home 150G, 112G used, 38G free, 75% — quota, not disk-full. Home writes work again; landing proceeded.
- Home summaries 2547–2567 still missing on home (21 batches, parent-verified). Re-land queue after this run: 2524–2532 (9) + 2534–2544 (11) + 2547–2567 (21) = 41 batches owed; 2524 is IN FLIGHT (not landed at this writing — not counted as landed here). Re-landing requires re-runs from sources, parent-owned, oldest first — NOT this worker's task; this worker does 2570 only.

## Prior-batch verification (firsthand)

- Batch 2569 IDLE LANDED (home copy 11,712 B, md5 1747fd11, parent-verified by read-back; /tmp copy identical). Batch 2523 SIT LANDED (home copy 14,268 B, md5 355cbe3f). Batch 2568 WALK LANDED (home copy 11,908 B, md5 42aff521). All three verified by read-back in this conversation's records; this run did not re-verify their bytes beyond the parent's read-backs cited.
- Same boot as the 2568/2569/2523 runs (reboot #40). No new reboot during this run.

## Upstream re-verification (GitHub API via custom.github-api read helper, firsthand)

- Scripts: /tmp/gh_check_0545.py (parent's recreated main-head read, EXIT 0) + /tmp/wh_batch2570_run_check_run.py (sed-adapted from the 2569 script: 2569->2570, idle->run; rc=0). No credentials in commands/logs.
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
- Fresh upstream JSON: /tmp/wh_batch2570_fresh_upstream.json, 9,200 B, md5 `624099ffcbf609e540dd7239aad7c87d` — byte-identical to the 2568 and 2569 fresh files (md5 match verified firsthand).
- MD5 NOTE — READ FIRST: the fresh JSON md5 is 624099ff, NOT the 2501–2546 series' 81dbbd3cfd32687a2368223b52f7932b. This is a RECORD-FORMAT difference, NOT an upstream change, proven firsthand (same as 2568/2569, and settled by the 2523 run):
  - Per-entry content (name/sha/size/type) is IDENTICAL to the home baseline wh_batch1498_fresh_upstream.json on all 6 dirs (script output: "ALL 6 DIRS IDENTICAL vs 1498"). The entry shas ARE the upstream content hashes — no upstream entry changed.
  - The 2523 run proved the 81dbbd3c serialization (indent=1, sort_keys, 4-field entries) reproduces exactly from the same live data; this run's script uses the 2568/2569 serialization (indent=2), which yields 624099ff from the same data.
  - Entry counts 13/16/11/15/2/5 match the expected counts exactly.

## Manifest + staging (firsthand, home READS work)

- wiring-manifest.json md5 `a0ae2efdfd3e18ffa7ce28066f7a1baf` — identical to 2509/2516/2533/2545/2546/2568/2569/2523.
- Manifest counts (m['counts']): files_pulled 58, total_bytes 115629453, clips_wired 127, clips_verified_direct_preview 111, clips_verified_joint_render 10, clips_partial_direct_preview 5, clips_family_verified 0, clips_not_visually_verified 0, pending_actions 4, previews_rendered 205, clips_verified_fk_stick_render 1.
- Staging totals (walked firsthand): staging 41 files / 69,784,272 B + staging-ual2 2 files / 7,914,424 B + staging-cape-jones 15 files / 37,930,757 B = 58 files / 115,629,453 B — matches manifest exactly.
- Clips checked 127: missing staged_path 0, missing preview 0.
- Previews files: 205. Action vocabulary size: 83.
- Staged quat glTF (run source) on disk: 2,459,987 B (matches manifest bytes), md5 `4e8929db85366787e049f571ecb3f423` — matches the 2568/2569/2523 records exactly.

## RUN clips (settled: loader resolves to the Quaternius sprint loop)

- 2 run-action clips in the manifest:
  - quat-run (settled) — action `run`, source mhvnsnt/western-heart `assets/free-pull-1/quaternius/gltf-animations/glTF/AnimationLibrary_Godot_Standard.gltf`, staged 2,459,987 B on disk (matches manifest bytes), md5 `4e8929db85366787e049f571ecb3f423`, glTF, CC0 1.0 (Quaternius Universal Animation Library). Clip: "Sprint_Loop", frames 0-16. Verification: verified-direct-preview. Preview: `previews/run.png`, 375,270 B, md5 `448f38ba530accb837cbf80d920beece`.
  - cj-run-02-03 — 02_03 (cape-jones motion), BVH staged 135,012 B, preview `previews/b5-run-0203-88-side.png`. MOTION ONLY from cape-jones; baked run.glb never pulled (RESTRICTED). Not the loader-resolved run clip; not re-eye-checked this run.

## Loader check (firsthand)

- Script: /tmp/wh_batch2570_run_loader_check.mts (copy of the 2569 loader script), run with bun (/opt/hatch-image/bin/bun), EXIT 0.
- `playClip(m, "human-player", "run")` => clip quat-run, clip_name Sprint_Loop, frames 0-16, verification verified-direct-preview, preview previews/run.png.
- `pendingReason(m, "run")` => null (wired, no pending blocker).
- Action vocabulary size: 83. Clips: 127.
- Spot checks match 2568/2569 exactly: walk => quat-walk (Walk_Loop, 0-32); idle => quat-idle (Idle_Loop, 0-60); guard => cmu-guard-13-17 (13_17 Boxing TRIMMED, 3176-3296, preview 3236); dance => cmu-dance-lambada (cmu_55_02_lambada_loop, 1-72); attack-punch => quat-attack-punch (Punch_Jab, 0-20); sit => quat-sit (Sitting_Idle_Loop, 0-40); intro => null (has pending reason, 1687 chars); attack-kick => null.

## Eye-check (firsthand)

- Preview viewed: `previews/run.png` (640x640, 375,270 B, md5 `448f38ba530accb837cbf80d920beece`).
- Seen: orange/gold mannequin figure on a grey floor, mid-sprint — torso leaning well forward, head bowed forward, one leg extended forward with the foot off the floor (toe pointed down/back), the other leg trailing behind with knee bent and foot raised off the floor, arms in a running pump (one fist forward at chest height, the other arm back), no foot flat on the floor. Matches the RUN label and the Sprint_Loop clip name. Unambiguously a run — not walk (no foot flat on the floor, airborne stride, strong forward lean, arm pump), not idle (dynamic lean, both feet off the floor), not guard (no fists raised at the face in a guard stance), not dance (no raised/extended arm flourish), not attack-punch (no single fist extended forward; both arms in pump positions, legs in stride), not sit (standing/airborne, legs in stride, not seated). A thin grey bar near the trailing foot is a rig/render artifact, not part of the pose. PASS.

## Sprite-run record for batch 2570 (absence inspected explicitly, not assumed)

- No sprite-run record naming batch 2570 was found: the sprite-art lane log (~/workspace/mochiichao-work/sprite-art-lane-log.md) contains 0 mentions of "2570" (grep -c returned 0). The animation-wiring check above therefore stands on the upstream + manifest + loader + eye-check evidence, with no sprite-run record to cross-check against.

## Live Pages (firsthand this run)

- curl ~12:00 UTC: HTTP 404, 9,115 bytes, "Site not found · GitHub Pages" — standing blocker, unchanged (flapped from the 2523 run's 503 usage_exceeded back to 404). No JS bundle filename exists to compare; no Pages build is claimed. Republish is parent-owned, NOT this worker's job.

## Landing (this run)

- Copy /tmp/BATCH-2570-SUMMARY.md -> ~/workspace/mochiichao-work/western-heart-anims/BATCH-2570-SUMMARY.md, rc=0, md5 match (verified after copy by read-back — see below).
- Still owed (wiped check-only queue, NOT re-run by this run): home is missing summaries 2524–2532 (9) + 2534–2544 (11) + 2547–2567 (21) = 41 batches; 2524 WALK is in flight in a parallel worker (not landed at this writing). Re-land requires re-runs from sources, not copy-back. Parent owns re-land dispatch, oldest first.

## Verdict

PASS, LANDED. RUN (quat-run / Sprint_Loop, frames 0-16) verified firsthand end to end: upstream content identical (entry-level, all 6 dirs), manifest + staging counts match, staged source present at the manifest byte count and md5, loader exit 0 with run resolving to the correct clip, pendingReason null, eye-check unambiguously a mid-sprint pose. Collapse event 45 clearance re-verified firsthand (all four home probes rc=0); summary landed to home with md5 match. 514th home-landed / 543rd consecutive (parent batch-number basis; 2533-derived basis would read 515th/544th — flagged, not adopted).

## Files produced this run

- /tmp/BATCH-2570-SUMMARY.md (this file)
- /tmp/wh_batch2570_run_check_run.py
- /tmp/wh_batch2570_fresh_upstream.json (md5 624099ffcbf609e540dd7239aad7c87d)
- /tmp/wh_batch2570_run_loader_check.mts
- ~/workspace/mochiichao-work/western-heart-anims/BATCH-2570-SUMMARY.md (landed copy, md5 match)
- Probe files: /tmp/probe2570.txt, ~/probe2570.txt, ~/workspace/goals/mochiichao-fresh-start-repo/hidden_files/probe2570.txt, ~/workspace/mochiichao-work/western-heart-anims/probe2570.txt

## Next

- Next batch: 2571 ATTACK-PUNCH (515th home-landed / 544th consecutive on the parent batch-number basis, if it lands), per rotation.
- Parent owns: re-land dispatch for the wiped check-only queue (2524–2532, 2534–2544, 2547–2567 — 41 batches owed, 2524 in flight), oldest first, one step per run.
