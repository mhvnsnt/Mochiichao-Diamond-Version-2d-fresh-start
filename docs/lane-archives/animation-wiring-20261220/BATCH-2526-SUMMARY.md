# BATCH 2526 — RUN — RE-RUN + LAND SUMMARY

- Batch: 2526 RUN
- Verdict: PASS, LANDED
- Run time: Fri 2026-11-20 ~06:06–06:08 CST / 12:06–12:08 UTC
- Rotation (parent dispatch): 2523 SIT -> 2524 WALK -> 2525 IDLE -> 2526 RUN. RUN last ran at 2551 in the event-45 check-only series (settled 2551 RUN, /tmp-only, destroyed by reboot #40).
- Landing: 471st home-landed / 500th consecutive on the parent file-count basis (2525 = 470th/499th, verified firsthand by the parent this run; each +1 in sequence).
- Landing: LANDED this run (copy /tmp -> home rc=0, md5 match — see below). This is a RE-RUN + LAND, not check-only: collapse event 45 ended with reboot #40 and home writes work again (gate probes all rc=0 firsthand). The original event-45 2526 RUN check-only record (if any) was destroyed in the reboot #40 /tmp wipe; this is a fresh re-run from sources, not a copy-back.

## Basis note (flagged, not silently re-numbered)

- This run uses the parent-instructed file-count basis: 2526 = 471st home-landed / 500th consecutive, following the just-landed anchor 2525 = 470th/499th verified firsthand by the parent this run (home + /tmp both 12,237 B, md5 5142b731a33d6f58b920efb1b268db4e).
- FLAG 1 — plain directory count does NOT reproduce the frame: a firsthand count this run of home BATCH-*-SUMMARY.md files gives 2,389 files / 2,388 distinct batch numbers (range 7–2570, sole duplicate 2522 with 2 files; chain 2482–2525 fully present, 44/44). That total does not equal 470, so the "file-count basis" counting rule (which subset counts as "home-landed") is parent-defined and is NOT independently reproducible from a directory listing by this worker. Adopted per dispatch; flagged for the parent, not resolved here.
- FLAG 2 — ordinal collision with a parallel parent: during this run the injected MEMORY.md changed externally to a parallel parent's event-45 entry claiming 2527 SIT = 471st home / 500th (its own frame: "2523-file SIT -> 2527 SIT (7th, 471st home / 500th)"). That assigns the SAME ordinal 471st/500th to 2527 SIT that this run's dispatch assigns to 2526 RUN. The two frames cannot both hold. This run follows its own dispatch (2526 RUN = 471st/500th); the collision is flagged for the parent, not resolved here.

## Duplicate-stop check (passed twice, files only)

- Before writing anything: no /tmp/BATCH-2526-SUMMARY.md and no home copy ~/workspace/mochiichao-work/western-heart-anims/BATCH-2526-SUMMARY.md existed. Re-checked immediately before the pre-write step (after the loader check): still neither exists. No parallel worker in flight for batch 2526 (no 2526 summary file, no 2526 worker process seen). No DUPLICATE-STOP triggered.

## Reboot #40 / collapse event 45 — FIRSTHAND

- Boot Nov 20 11:42:24 UTC (reboot #40); same boot as the parent's ~12:05–12:07 UTC gate probes. No new reboot during this run.
- Collapse event 45 clearance HOLDS. Gate probes firsthand this run, all rc=0, no error text:
  - Parent probes 0605a/b FULL-OK ~06:05 (home-root + hidden_files create+append, tails verified).
  - This run's probes: ~/probe-2526-root.txt (create+append, tail verified) and hidden_files/probe-2526.txt (create+append, tail verified), both rc=0.
  - This run's bulk: hidden_files/wh_batch2526_run_bulk.txt, 5,500 B, rc=0, md5 716f84e9dd05129f5fea62312272b56b.
- df firsthand: /home 150G, 112G used, 38G free (76%). Home writes work; landing proceeded.
- Re-land queue before this run: home missing summaries 2526–2532 (7) + 2534–2544 (11) + 2547–2567 (21) = 39 batches (parent-verified). This run re-lands the OLDEST owed: 2526 RUN.

## Prior-batch verification (firsthand)

- Batch 2525 IDLE home copy read back: ~/workspace/mochiichao-work/western-heart-anims/BATCH-2525-SUMMARY.md, 12,237 B, md5 5142b731a33d6f58b920efb1b268db4e — matches the parent's record exactly. 470th home-landed / 499th consecutive on the parent file-count basis.

## Upstream re-verification (GitHub API via custom.github-api read helper, firsthand)

- Script: ~/workspace/goals/mochiichao-fresh-start-repo/hidden_files/wh_batch2526_run_land_check_run.py (adapted from the 2525 IDLE land script; header corrected to this run's gate/boot/queue facts; no credentials in commands/logs). EXIT 0.
- 6 upstream dirs fetched:
  - mhvnsnt/western-heart/anims/show/cape-jones: 13 entries
  - mhvnsnt/western-heart/assets/free-pull-1/cmu-mocap/fighting: 16 entries
  - mhvnsnt/western-heart/game/assets/anim/oss/community: 11 entries
  - mhvnsnt/cape-jones/3d-assets/animation/mocap-cmu: 15 entries
  - mhvnsnt/cape-jones/3d-assets/animation/mocap-sit: 2 entries
  - mhvnsnt/AshLane-prototype/public/motion/ual: 5 entries
- Fresh upstream JSON: ~/workspace/goals/mochiichao-fresh-start-repo/hidden_files/wh_batch2526_run_land_fresh_upstream.json, md5 `81dbbd3cfd32687a2368223b52f7932b`.
- UPSTREAM UNCHANGED: md5 81dbbd3c exactly as in the 2523/2524/2525 runs, and per-entry content (name/sha/size/type) IDENTICAL to the 2533 home baseline on all 6 dirs (62 entries: 13/16/11/15/2/5). The dispatch note that the md5 may read 624099ff is a known record-serialization difference, not an upstream change — this run's serialization reproduces 81dbbd3c exactly, as in the 2501–2546 series and the 2523/2524/2525 land runs. Per-entry identity is the check, and it passes — no upstream change. Landing proceeded.
- Main head / open PRs / Pages per the parent dispatch (verified by the parent this run, ~06:05–06:07 CST): main head 76adf22da68c (merge PR #427, 2026-11-13); 13 open PRs [47,48,49,51,52,53,54,55,56,57,58,312,428]; no merges since last check; Pages live site HTTP 404, 9,115 B — standing alert, not this batch's job.

## Manifest + staging (firsthand, home READS work)

- wiring-manifest.json md5 `a0ae2efdfd3e18ffa7ce28066f7a1baf` — identical to 2509/2516/2523/2524/2525/2533/2545/2546/2568.
- Manifest counts (m['counts']): files_pulled 58, total_bytes 115629453, clips_wired 127, clips_verified_direct_preview 111, clips_verified_joint_render 10, clips_partial_direct_preview 5, clips_family_verified 0, clips_not_visually_verified 0, pending_actions 4, previews_rendered 205, clips_verified_fk_stick_render 1.
- Staging totals (walked firsthand): staging + staging-ual2 + staging-cape-jones = 58 files / 115,629,453 B — matches manifest exactly.
- Clips checked 127: missing staged_path 0, missing preview 0.
- Previews files: 205. Action vocabulary size: 83.
- Staged quat glTF (run source) on disk: 2,459,987 B (matches manifest bytes), md5 `4e8929db85366787e049f571ecb3f423` — matches the 2523/2524/2525 record exactly.

## RUN clips (settled: loader resolves to the Quaternius sprint loop)

- 2 run-action clips in the manifest; the loader resolves to the settled one:
  - quat-run (settled) — action `run`, source mhvnsnt/western-heart `assets/free-pull-1/quaternius/gltf-animations/glTF/AnimationLibrary_Godot_Standard.gltf`, staged 2,459,987 B on disk (matches manifest bytes), md5 `4e8929db85366787e049f571ecb3f423`, glTF, CC0 1.0 (Quaternius Universal Animation Library). Clip: "Sprint_Loop", frames 0-16. Verification: verified-direct-preview. Preview: `previews/run.png`, 375,270 B, md5 `448f38ba530accb837cbf80d920beece`. Notes: "Forward-leaning sprint stride. Jog_Fwd_Loop not wired (not previewed)."
  - cj-run-02-03 (not loader-resolved) — action `run`, BVH 02_03 from mhvnsnt/cape-jones mocap-cmu, clip "02_03 (cape-jones motion)", frames 1-174, preview `previews/b5-run-0203-88-side.png`. Notes: "MOTION ONLY from cape-jones; baked run.glb never pulled (RESTRICTED)."

## Loader check (firsthand)

- Script: ~/workspace/goals/mochiichao-fresh-start-repo/hidden_files/wh_batch2526_run_land_loader_check.mts, run with bun. EXIT 0.
- `playClip(m, "human-player", "run")` => clip quat-run, clip_name Sprint_Loop, frames 0-16, verification verified-direct-preview, preview previews/run.png.
- `pendingReason(m, "run")` => null (verified firsthand via a direct bun call, exit 0 — wired, no pending blocker). Also verified this run: pendingReason idle => null.
- Spot checks match the 2523/2524/2525 runs exactly: idle => quat-idle (Idle_Loop, 0-60); walk => quat-walk (Walk_Loop, 0-32); attack-punch => quat-attack-punch (Punch_Jab, 0-20); sit => quat-sit (Sitting_Idle_Loop, 0-40); sit-couch => cj-sit-couch-113-15 (113_15, 1-239, preview 106); guard => cmu-guard-13-17 (13_17 Boxing TRIMMED, 3176-3296, preview 3236); dance => cmu-dance-lambada (cmu_55_02_lambada_loop, 1-72); intro => null; attack-kick => null.

## Eye-check (firsthand)

- Preview viewed: `previews/run.png` (640x640, 375,270 B, md5 `448f38ba530accb837cbf80d920beece` — matches the dispatch's prior RUN eye-check exactly).
- Seen: orange/gold mannequin figure on a grey floor, viewed from front-above, torso leaning sharply forward with head bowed down, one leg extended forward with the foot off the floor plane, trailing leg bent with its foot raised behind, arms bent and pumping (one fist near the chest, one arm forward), purple joint markers at knees/shoulders. Matches the manifest note exactly (forward-leaning sprint stride) and the RUN label. Unambiguously run — not idle (torso not vertical, feet not planted), not walk (forward lean + airborne phase, no flat-footed stride), not sit (standing, hips high), not guard (no fists raised at the face), not dance (no raised/extended arm flourish), not attack-punch (no fist extended forward at face height). PASS.

## Sprite-run record for batch 2526 (absence inspected explicitly, not assumed)

- No sprite-run record naming batch 2526 exists: the sprite-art lane log (~/workspace/mochiichao-work/sprite-art-lane-log.md) contains 0 mentions of "2526". The animation-wiring check above therefore stands on the upstream + manifest + loader + eye-check evidence, with no sprite-run record to cross-check against.

## Live Pages (per parent dispatch this run)

- Live site HTTP 404, 9,115 B — standing alert, unchanged. No JS bundle filename exists to compare; no Pages build is claimed. Not this batch's job.

## Landing (this run)

- Copy /tmp/BATCH-2526-SUMMARY.md -> ~/workspace/mochiichao-work/western-heart-anims/BATCH-2526-SUMMARY.md, rc=0, md5 match (verified after copy by read-back — see Verdict).
- Still owed after this landing: home is missing summaries 2527–2532 (6) + 2534–2544 (11) + 2547–2567 (21) = 38 batches. Re-land requires re-runs from sources, not copy-back. Parent owns re-land dispatch, oldest first.

## Verdict

PASS, LANDED. RUN (quat-run / Sprint_Loop, frames 0-16) verified firsthand end to end: upstream content identical (entry-level, all 6 dirs, 62 entries, md5 81dbbd3c vs the 2533 baseline), manifest + staging counts match, staged source present at the manifest byte count and md5, loader exit 0 with run resolving to the correct clip and pendingReason null, eye-check unambiguously a mid-sprint run. Collapse event 45 clearance re-verified firsthand (parent probes 0605a/b FULL-OK + this run's probes 2526-root/hidden FULL-OK + 5,500 B bulk rc=0); summary landed to home with md5 match. 471st home-landed / 500th consecutive (parent file-count basis; FLAG 1: plain directory count 2,389 files does not reproduce the frame's counting rule; FLAG 2: parallel parent's MEMORY.md entry assigns the same 471st/500th ordinal to 2527 SIT — collision flagged, not resolved — see Basis note).

## Files produced this run

- /tmp/BATCH-2526-SUMMARY.md (this file)
- ~/workspace/goals/mochiichao-fresh-start-repo/hidden_files/wh_batch2526_run_land_check_run.py
- ~/workspace/goals/mochiichao-fresh-start-repo/hidden_files/wh_batch2526_run_land_fresh_upstream.json (md5 81dbbd3cfd32687a2368223b52f7932b)
- ~/workspace/goals/mochiichao-fresh-start-repo/hidden_files/wh_batch2526_run_land_loader_check.mts
- ~/workspace/goals/mochiichao-fresh-start-repo/hidden_files/wh_batch2526_run_bulk.txt (5,500 B, md5 716f84e9dd05129f5fea62312272b56b)
- ~/probe-2526-root.txt (home-root probe)
- ~/workspace/goals/mochiichao-fresh-start-repo/hidden_files/probe-2526.txt (hidden_files probe)
- ~/workspace/mochiichao-work/western-heart-anims/BATCH-2526-SUMMARY.md (landed copy, md5 match)

## Next

- Next batch: 2527 SIT (472nd home-landed / 501st consecutive on the parent file-count basis, if it lands), per rotation (SIT -> WALK -> IDLE -> RUN -> SIT).
- Parent owns: re-land dispatch for the wiped check-only queue (2527–2532, 2534–2544, 2547–2567 — 38 batches owed), oldest first, one step per run; plus adjudication of the 471st/500th ordinal collision (this run's 2526 RUN vs the parallel parent's 2527 SIT) and of the file-count basis counting rule.
