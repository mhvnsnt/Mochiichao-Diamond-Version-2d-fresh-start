# BATCH 2524 — WALK — RE-RUN + LAND SUMMARY

- Batch: 2524 WALK
- Verdict: PASS, LANDED
- Run time: Fri 2026-11-20 ~05:57–06:00 CST / 11:57–12:00 UTC
- Rotation (parent dispatch): 2523 SIT -> 2524 WALK -> 2525 IDLE. WALK last ran at 2549 in the event-45 check-only series (settled 2549 WALK, /tmp-only, destroyed by reboot #40).
- Landing: 468th home-landed / 497th consecutive on the parent batch-number basis (425 + (2524-2481) = 468; 454 + 43 = 497).
- Landing: LANDED this run (copy /tmp -> home rc=0, md5 match — see below). This is a RE-RUN + LAND, not check-only: collapse event 45 ended with reboot #40 and home writes work again (gate probes all rc=0 firsthand). The original event-45 2524 WALK check-only record (if any) was destroyed in the reboot #40 /tmp wipe; this is a fresh re-run from sources, not a copy-back.

## Basis note (flagged, not silently re-numbered)

- The parent dispatch for this run instructs the batch-number basis: 2524 = 468th home-landed / 497th consecutive. This is consistent with the just-landed anchors verified firsthand this run: 2523 = 467th/496th (468 − 1 = 467; 497 − 1 = 496) and the parallel parent's 2569 = 513th/542nd (425 + (2569−2481) = 513; 454 + 88 = 542). The batch-number basis is internally consistent across 2523, 2524, 2568 (512th/541st) and 2569.
- Two other figures exist and are NOT adopted: (a) the MEMORY.md event-44 entry's file-count frame, which gives 2523 = 468th/497th and would imply 2524 = 469th/498th; (b) the parallel-frame figures, which give 2523 = 469th/498th and would imply 2524 = 470th/499th. Both conflict with the landed 2568/2569 anchors on the parent-instructed basis. This run uses the parent-instructed batch-number basis (468th/497th). The dispute is flagged for the parent, not resolved here.

## Duplicate-stop check (passed twice, files only)

- Before writing anything: no /tmp/BATCH-2524-SUMMARY.md and no home copy ~/workspace/mochiichao-work/western-heart-anims/BATCH-2524-SUMMARY.md existed. Re-checked immediately before the pre-write step: still neither exists. No parallel worker in flight for batch 2524 (no 2524 summary file, no 2524 worker process seen). No DUPLICATE-STOP triggered. This run's own agent-list entry is itself, not a parallel worker (per the 2568 lesson).

## Reboot #40 / collapse event 45 — FIRSTHAND

- Boot Nov 20 11:42 UTC (reboot #40); uptime 15 min at 11:57:31 UTC, 16 min at 11:58:59 UTC — same boot as the parent's ~11:56–11:58 UTC gate probes. No new reboot during this run.
- Collapse event 45 clearance HOLDS. Gate probes firsthand this run, all rc=0, no error text:
  - Parent probes 0556a/b FULL-OK ~05:56 (home-root + hidden_files create+append, tails verified) + 5,500 B bulk write rc=0 (per dispatch).
  - This run's probes: hidden_files/probe-2524-walk-a.txt (create+append, tail verified, 96 B) and hidden_files/probe-2524-walk-b.txt (create+append, tail verified, 96 B), both rc=0.
  - This run's bulk: hidden_files/wh_batch2524_walk_bulk.txt, 5,500 B, rc=0, md5 23350b3ee6f02028c2d68babc7aa78b9.
- df firsthand: /home 150G, 112G used, 38G free (75%). Home writes work; landing proceeded.
- Re-land queue before this run: home missing summaries 2524–2532 (9) + 2534–2544 (11) + 2547–2567 (21) = 41 batches (parent-verified). This run re-lands the OLDEST owed: 2524 WALK.

## Prior-batch verification (firsthand)

- Batch 2523 SIT home copy read back: ~/workspace/mochiichao-work/western-heart-anims/BATCH-2523-SUMMARY.md, 14,268 B, md5 355cbe3f7bde1c3bb91a680e8c6efea9 — matches the parent's record exactly. 467th home-landed / 496th consecutive on the parent batch-number basis.
- Batch 2569 IDLE home copy read back: ~/workspace/mochiichao-work/western-heart-anims/BATCH-2569-SUMMARY.md, 11,712 B, md5 1747fd1192ea9b870b0e07bbd8ecb0f9 — matches the parent's record exactly. 513th/542nd (landed ahead of queue by the parallel parent).
- Batch 2568 WALK home copy read back: 11,908 B, md5 42aff521e28065e4b2dc3e1e8a253902 — matches the 2523 summary's record exactly. 512th/541st.

## Upstream re-verification (GitHub API via custom.github-api read helper, firsthand)

- Script: ~/workspace/goals/mochiichao-fresh-start-repo/hidden_files/wh_batch2524_walk_land_check_run.py (adapted from the 2523 SIT land script; header corrected to this run's gate/boot/queue facts; no credentials in commands/logs). EXIT 0.
- 6 upstream dirs fetched:
  - mhvnsnt/western-heart/anims/show/cape-jones: 13 entries
  - mhvnsnt/western-heart/assets/free-pull-1/cmu-mocap/fighting: 16 entries
  - mhvnsnt/western-heart/game/assets/anim/oss/community: 11 entries
  - mhvnsnt/cape-jones/3d-assets/animation/mocap-cmu: 15 entries
  - mhvnsnt/cape-jones/3d-assets/animation/mocap-sit: 2 entries
  - mhvnsnt/AshLane-prototype/public/motion/ual: 5 entries
- Fresh upstream JSON: ~/workspace/goals/mochiichao-fresh-start-repo/hidden_files/wh_batch2524_walk_land_fresh_upstream.json, md5 `81dbbd3cfd32687a2368223b52f7932b`.
- UPSTREAM UNCHANGED: md5 81dbbd3c exactly as expected, and per-entry content (name/sha/size/type) IDENTICAL to the 2533 home baseline on all 6 dirs (62 entries: 13/16/11/15/2/5). The 2568 run's 624099ff was a record-serialization difference, not an upstream change (per the 2523 summary's MD5 note); this run's serialization (indent=1, sort_keys, sorted 4-field entries) reproduces 81dbbd3c exactly, as in the 2501–2546 series. No upstream change — landing proceeded.
- Main head / open PRs / Pages per the parent dispatch (verified by the parent this run, ~05:56–05:58 CST): main head 76adf22da68cbbcc081406d88465a8e1ec7d85aa (2026-11-13, merge PR #427); 13 open PRs [428, 312, 58, 57, 56, 55, 54, 53, 52, 51, 49, 48, 47]; no merges since last check; Pages API 404 + live site HTTP 404 — standing alert, not this batch's job.

## Manifest + staging (firsthand, home READS work)

- wiring-manifest.json md5 `a0ae2efdfd3e18ffa7ce28066f7a1baf` — identical to 2509/2516/2523/2533/2545/2546/2568.
- Manifest counts (m['counts']): files_pulled 58, total_bytes 115629453, clips_wired 127, clips_verified_direct_preview 111, clips_verified_joint_render 10, clips_partial_direct_preview 5, clips_family_verified 0, clips_not_visually_verified 0, pending_actions 4, previews_rendered 205, clips_verified_fk_stick_render 1.
- Staging totals (walked firsthand): staging + staging-ual2 + staging-cape-jones = 58 files / 115,629,453 B — matches manifest exactly.
- Clips checked 127: missing staged_path 0, missing preview 0.
- Previews files: 205. Action vocabulary size: 83.
- Staged quat glTF (walk source) on disk: 2,459,987 B (matches manifest bytes), md5 `4e8929db85366787e049f571ecb3f423` — matches the 2523 record exactly.

## WALK clips (settled: loader resolves to the Quaternius walk loop)

- 3 walk-action clips in the manifest:
  - quat-walk (settled) — action `walk`, source mhvnsnt/western-heart `assets/free-pull-1/quaternius/gltf-animations/glTF/AnimationLibrary_Godot_Standard.gltf`, staged 2,459,987 B on disk (matches manifest bytes), md5 `4e8929db85366787e049f571ecb3f423`, glTF, CC0 1.0 (Quaternius Universal Animation Library). Clip: "Walk_Loop", frames 0-32. Verification: verified-direct-preview. Preview: `previews/walk.png`, 378,836 B, md5 `2cadfb9aca0e68e8d3acdf7b2654cd9b`. Notes: "Walk stride, one leg forward / one back."
  - cj-walk-02-01 — 02_01 (cape-jones motion), frames 1-344, preview `previews/b5-walk-0201-173-side.png`. Not the loader-resolved walk clip; not re-eye-checked this run.
  - cj-walk-07-01 — 07_01 (cape-jones motion), frames 1-317, preview `previews/b5-walk-0701-159-side.png`. Not the loader-resolved walk clip; not re-eye-checked this run.

## Loader check (firsthand)

- Script: ~/workspace/goals/mochiichao-fresh-start-repo/hidden_files/wh_batch2524_walk_land_loader_check.mts, run with bun. EXIT 0.
- `playClip(m, "human-player", "walk")` => clip quat-walk, clip_name Walk_Loop, frames 0-32, verification verified-direct-preview, preview previews/walk.png.
- `pendingReason(m, "walk")` => null (verified firsthand via a direct bun call, exit 0 — wired, no pending blocker).
- Spot checks match the 2523 run exactly: idle => quat-idle (Idle_Loop, 0-60); run => quat-run (Sprint_Loop, 0-16); attack-punch => quat-attack-punch (Punch_Jab, 0-20); sit => quat-sit (Sitting_Idle_Loop, 0-40); sit-couch => cj-sit-couch-113-15 (113_15, 1-239, preview 106); guard => cmu-guard-13-17 (13_17 Boxing TRIMMED, 3176-3296, preview 3236); dance => cmu-dance-lambada (cmu_55_02_lambada_loop, 1-72); intro => null; attack-kick => null.

## Eye-check (firsthand)

- Preview viewed: `previews/walk.png` (640x640, 378,836 B, md5 `2cadfb9aca0e68e8d3acdf7b2654cd9b`).
- Seen: orange/gold mannequin figure on a grey floor, viewed from front-above, mid-stride — torso upright, head level, left leg extended forward with the foot off the ground, right leg trailing behind with the foot lifted, arms relaxed at the sides and slightly bent (pale mitten-like hands near the hips), purple joint markers at knees and shoulders. Matches the manifest note exactly (walk stride, one leg forward / one back) and the WALK label. Unambiguously a walk — not idle (legs in stride, one foot off the ground, not a neutral stand), not run (no forward lean, no airborne both-feet phase), not sit (standing, hips high), not guard (no fists raised at the face), not dance (no raised/extended arm flourish), not attack-punch (no fist extended forward). PASS.

## Sprite-run record for batch 2524 (absence inspected explicitly, not assumed)

- No sprite-run record naming batch 2524 exists: the sprite-art lane log (~/workspace/mochiichao-work/sprite-art-lane-log.md) contains 2 mentions of "2524", both unrelated (a git SHA fragment `...00252438caaed7485` and an image dimension `1180x2524`). The animation-wiring check above therefore stands on the upstream + manifest + loader + eye-check evidence, with no sprite-run record to cross-check against.

## Live Pages (per parent dispatch this run)

- Pages API 404 + live site HTTP 404 — standing alert, unchanged. No JS bundle filename exists to compare; no Pages build is claimed. Not this batch's job.

## Landing (this run)

- Copy /tmp/BATCH-2524-SUMMARY.md -> ~/workspace/mochiichao-work/western-heart-anims/BATCH-2524-SUMMARY.md, rc=0, md5 match (verified after copy by read-back — see Verdict).
- Still owed after this landing: home is missing summaries 2525–2532 (8) + 2534–2544 (11) + 2547–2567 (21) = 40 batches. Re-land requires re-runs from sources, not copy-back. Parent owns re-land dispatch, oldest first.

## Verdict

PASS, LANDED. WALK (quat-walk / Walk_Loop, frames 0-32) verified firsthand end to end: upstream content identical (entry-level, all 6 dirs, 62 entries, md5 81dbbd3c vs the 2533 baseline), manifest + staging counts match, staged source present at the manifest byte count and md5, loader exit 0 with walk resolving to the correct clip, eye-check unambiguously a walking stride. Collapse event 45 clearance re-verified firsthand (parent probes 0556a/b FULL-OK + this run's probes 2524-walk-a/b FULL-OK + 5,500 B bulk rc=0); summary landed to home with md5 match. 468th home-landed / 497th consecutive (parent batch-number basis; MEMORY.md file-count-frame 469th/498th and parallel-frame 470th/499th flagged, not adopted — see Basis note).

## Files produced this run

- /tmp/BATCH-2524-SUMMARY.md (this file)
- ~/workspace/goals/mochiichao-fresh-start-repo/hidden_files/wh_batch2524_walk_land_check_run.py
- ~/workspace/goals/mochiichao-fresh-start-repo/hidden_files/wh_batch2524_walk_land_fresh_upstream.json (md5 81dbbd3cfd32687a2368223b52f7932b)
- ~/workspace/goals/mochiichao-fresh-start-repo/hidden_files/wh_batch2524_walk_land_loader_check.mts
- ~/workspace/goals/mochiichao-fresh-start-repo/hidden_files/wh_batch2524_walk_bulk.txt (5,500 B, md5 23350b3ee6f02028c2d68babc7aa78b9)
- ~/workspace/goals/mochiichao-fresh-start-repo/hidden_files/probe-2524-walk-a.txt (96 B)
- ~/workspace/goals/mochiichao-fresh-start-repo/hidden_files/probe-2524-walk-b.txt (96 B)
- ~/workspace/mochiichao-work/western-heart-anims/BATCH-2524-SUMMARY.md (landed copy, md5 match)

## Next

- Next batch: 2525 IDLE (469th home-landed / 498th consecutive on the parent batch-number basis, if it lands), per rotation (SIT -> WALK -> IDLE).
- Parent owns: re-land dispatch for the wiped check-only queue (2525–2532, 2534–2544, 2547–2567 — 40 batches owed), oldest first, one step per run.
