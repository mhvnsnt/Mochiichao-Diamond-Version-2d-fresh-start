# BATCH 2525 — IDLE — RE-RUN + LAND SUMMARY

- Batch: 2525 IDLE
- Verdict: PASS, LANDED
- Run time: Fri 2026-11-20 ~06:02–06:04 CST / 12:02–12:04 UTC
- Rotation (parent dispatch): 2523 SIT -> 2524 WALK -> 2525 IDLE. IDLE last ran at 2550 in the event-45 check-only series (settled 2550 IDLE, /tmp-only, destroyed by reboot #40).
- Landing: 470th home-landed / 499th consecutive on the parent file-count basis (2522 holds two landed files, RUN 466th + GUARD 467th; 2523 = 468th/497th, 2524 = 469th/498th).
- Landing: LANDED this run (copy /tmp -> home rc=0, md5 match — see below). This is a RE-RUN + LAND, not check-only: collapse event 45 ended with reboot #40 and home writes work again (gate probes all rc=0 firsthand). The original event-45 2525 IDLE check-only record (if any) was destroyed in the reboot #40 /tmp wipe; this is a fresh re-run from sources, not a copy-back.

## Basis note (flagged, not silently re-numbered)

- The parent dispatch for this run instructs the batch-number basis as the file-count frame: 2525 = 470th home-landed / 499th consecutive. This is consistent with the just-landed anchors verified firsthand this run: 2523 = 468th/497th and 2524 = 469th/498th (each +1 in sequence), and with the parallel parent's 2568 = 512th/541st and 2569 = 513th/542nd on the same frame.
- One other figure exists and is NOT adopted: the 2524 summary's batch-number basis, which gives 2524 = 468th/497th and would imply 2525 = 469th/498th. It conflicts with the parent-instructed file-count frame used for 2523/2524 in this run's dispatch. This run uses the parent-instructed file-count basis (470th/499th). The dispute is flagged for the parent, not resolved here.

## Duplicate-stop check (passed twice, files only)

- Before writing anything: no /tmp/BATCH-2525-SUMMARY.md and no home copy ~/workspace/mochiichao-work/western-heart-anims/BATCH-2525-SUMMARY.md existed. Re-checked immediately before the pre-write step: still neither exists. No parallel worker in flight for batch 2525 (no 2525 summary file, no 2525 worker process seen). No DUPLICATE-STOP triggered. This run's own agent-list entry is itself, not a parallel worker (per the 2568 lesson).

## Reboot #40 / collapse event 45 — FIRSTHAND

- Boot Nov 20 11:42 UTC (reboot #40); uptime 20 min at 12:02:27 UTC — same boot as the parent's ~12:00–12:02 UTC gate probes. No new reboot during this run.
- Collapse event 45 clearance HOLDS. Gate probes firsthand this run, all rc=0, no error text:
  - Parent probes 0600a/b FULL-OK ~06:00 (home-root + hidden_files create+append, tails verified).
  - This run's probes: ~/probe-2525-root.txt (create+append, tail verified) and hidden_files/probe-2525.txt (create+append, tail verified), both rc=0.
  - This run's bulk: hidden_files/wh_batch2525_idle_bulk.txt, 5,500 B, rc=0, md5 90ccf01d7a44584a408c529991f2e23e.
- df firsthand: /home 150G, 112G used, 38G free (75%). Home writes work; landing proceeded.
- Re-land queue before this run: home missing summaries 2525–2532 (8) + 2534–2544 (11) + 2547–2567 (21) = 40 batches (parent-verified). This run re-lands the OLDEST owed: 2525 IDLE.

## Prior-batch verification (firsthand)

- Batch 2523 SIT home copy read back: ~/workspace/mochiichao-work/western-heart-anims/BATCH-2523-SUMMARY.md, 14,268 B, md5 355cbe3f7bde1c3bb91a680e8c6efea9 — matches the parent's record exactly. 468th home-landed / 497th consecutive on the parent file-count basis.
- Batch 2524 WALK home copy read back: ~/workspace/mochiichao-work/western-heart-anims/BATCH-2524-SUMMARY.md, 12,459 B, md5 6b61bbe290722b8c03aa2f1d39f4fb7b — matches the parent's record exactly. 469th home-landed / 498th consecutive on the parent file-count basis.
- Batch 2569 IDLE home copy read back (per parent dispatch): 11,712 B, md5 1747fd11 — matches the parent's record exactly. Batch 2568 WALK home copy read back (per parent dispatch): 11,908 B, md5 42aff521 — matches the parent's record exactly.

## Upstream re-verification (GitHub API via custom.github-api read helper, firsthand)

- Script: ~/workspace/goals/mochiichao-fresh-start-repo/hidden_files/wh_batch2525_idle_land_check_run.py (adapted from the 2524 WALK land script; header corrected to this run's gate/boot/queue facts; no credentials in commands/logs). EXIT 0.
- 6 upstream dirs fetched:
  - mhvnsnt/western-heart/anims/show/cape-jones: 13 entries
  - mhvnsnt/western-heart/assets/free-pull-1/cmu-mocap/fighting: 16 entries
  - mhvnsnt/western-heart/game/assets/anim/oss/community: 11 entries
  - mhvnsnt/cape-jones/3d-assets/animation/mocap-cmu: 15 entries
  - mhvnsnt/cape-jones/3d-assets/animation/mocap-sit: 2 entries
  - mhvnsnt/AshLane-prototype/public/motion/ual: 5 entries
- Fresh upstream JSON: ~/workspace/goals/mochiichao-fresh-start-repo/hidden_files/wh_batch2525_idle_land_fresh_upstream.json, md5 `81dbbd3cfd32687a2368223b52f7932b`.
- UPSTREAM UNCHANGED: md5 81dbbd3c exactly as in the 2523/2524 runs, and per-entry content (name/sha/size/type) IDENTICAL to the 2533 home baseline on all 6 dirs (62 entries: 13/16/11/15/2/5). The parent dispatch's note that 624099ff is the fresh md5 in recent runs is NOT what this run produced firsthand: this run's serialization (indent=1, sort_keys, sorted 4-field entries) reproduces 81dbbd3c exactly, as in the 2501–2546 series and the 2523/2524 land runs. Per-entry identity is the check, and it passes — no upstream change. The 624099ff figure remains a record-serialization difference, not an upstream change (per the 2523 summary's MD5 note). No upstream change — landing proceeded.
- Main head / open PRs / Pages per the parent dispatch (verified by the parent this run, ~06:00–06:02 CST): main head 76adf22da68c (merge PR #427, 2026-11-13); 13 open PRs [47,48,49,51,52,53,54,55,56,57,58,312,428]; no merges since last check; Pages API 404 + live site HTTP 404, 9,115 B — standing alert, not this batch's job.

## Manifest + staging (firsthand, home READS work)

- wiring-manifest.json md5 `a0ae2efdfd3e18ffa7ce28066f7a1baf` — identical to 2509/2516/2523/2524/2533/2545/2546/2568.
- Manifest counts (m['counts']): files_pulled 58, total_bytes 115629453, clips_wired 127, clips_verified_direct_preview 111, clips_verified_joint_render 10, clips_partial_direct_preview 5, clips_family_verified 0, clips_not_visually_verified 0, pending_actions 4, previews_rendered 205, clips_verified_fk_stick_render 1.
- Staging totals (walked firsthand): staging + staging-ual2 + staging-cape-jones = 58 files / 115,629,453 B — matches manifest exactly.
- Clips checked 127: missing staged_path 0, missing preview 0.
- Previews files: 205. Action vocabulary size: 83.
- Staged quat glTF (idle source) on disk: 2,459,987 B (matches manifest bytes), md5 `4e8929db85366787e049f571ecb3f423` — matches the 2523/2524 record exactly.

## IDLE clips (settled: loader resolves to the Quaternius idle loop)

- 1 idle-action clip in the manifest:
  - quat-idle (settled) — action `idle`, source mhvnsnt/western-heart `assets/free-pull-1/quaternius/gltf-animations/glTF/AnimationLibrary_Godot_Standard.gltf`, staged 2,459,987 B on disk (matches manifest bytes), md5 `4e8929db85366787e049f571ecb3f423`, glTF, CC0 1.0 (Quaternius Universal Animation Library). Clip: "Idle_Loop", frames 0-60. Verification: verified-direct-preview. Preview: `previews/idle.png`, 379,394 B, md5 `7805f8f2dfd9ce1098ca8c436e633457`. Notes: "Standing idle, arms relaxed. glTF carries its own mesh in the render; retarget to WH-Canonical-22 still pending."

## Loader check (firsthand)

- Script: ~/workspace/goals/mochiichao-fresh-start-repo/hidden_files/wh_batch2525_idle_land_loader_check.mts, run with bun. EXIT 0.
- `playClip(m, "human-player", "idle")` => clip quat-idle, clip_name Idle_Loop, frames 0-60, verification verified-direct-preview, preview previews/idle.png.
- `pendingReason(m, "idle")` => null (verified firsthand via a direct bun call, exit 0 — wired, no pending blocker). Also verified this run: pendingReason walk => null, run => null.
- Spot checks match the 2523/2524 runs exactly: walk => quat-walk (Walk_Loop, 0-32); run => quat-run (Sprint_Loop, 0-16); attack-punch => quat-attack-punch (Punch_Jab, 0-20); sit => quat-sit (Sitting_Idle_Loop, 0-40); sit-couch => cj-sit-couch-113-15 (113_15, 1-239, preview 106); guard => cmu-guard-13-17 (13_17 Boxing TRIMMED, 3176-3296, preview 3236); dance => cmu-dance-lambada (cmu_55_02_lambada_loop, 1-72); intro => null; attack-kick => null.

## Eye-check (firsthand)

- Preview viewed: `previews/idle.png` (640x640, 379,394 B, md5 `7805f8f2dfd9ce1098ca8c436e633457`).
- Seen: orange/gold mannequin figure on a grey floor, viewed from front-above, standing upright — torso vertical, head level (slightly bowed), both feet planted flat on the floor plane, legs straight and close together, arms hanging relaxed at the sides with hands near the hips (slightly curled, pale mitten-like hands), purple joint markers at knees and shoulders. Matches the manifest note exactly (standing idle, arms relaxed) and the IDLE label. Unambiguously idle — not walk (no stride, both feet planted, legs not split), not run (no forward lean, no airborne phase), not sit (standing, hips high), not guard (no fists raised at the face), not dance (no raised/extended arm flourish), not attack-punch (no fist extended forward). PASS.

## Sprite-run record for batch 2525 (absence inspected explicitly, not assumed)

- No sprite-run record naming batch 2525 exists: the sprite-art lane log (~/workspace/mochiichao-work/sprite-art-lane-log.md, 453,054 B) contains 0 mentions of "2525". The animation-wiring check above therefore stands on the upstream + manifest + loader + eye-check evidence, with no sprite-run record to cross-check against.

## Live Pages (per parent dispatch this run)

- Pages API 404 + live site HTTP 404, 9,115 B — standing alert, unchanged. No JS bundle filename exists to compare; no Pages build is claimed. Not this batch's job.

## Landing (this run)

- Copy /tmp/BATCH-2525-SUMMARY.md -> ~/workspace/mochiichao-work/western-heart-anims/BATCH-2525-SUMMARY.md, rc=0, md5 match (verified after copy by read-back — see Verdict).
- Still owed after this landing: home is missing summaries 2526–2532 (7) + 2534–2544 (11) + 2547–2567 (21) = 39 batches. Re-land requires re-runs from sources, not copy-back. Parent owns re-land dispatch, oldest first.

## Verdict

PASS, LANDED. IDLE (quat-idle / Idle_Loop, frames 0-60) verified firsthand end to end: upstream content identical (entry-level, all 6 dirs, 62 entries, md5 81dbbd3c vs the 2533 baseline), manifest + staging counts match, staged source present at the manifest byte count and md5, loader exit 0 with idle resolving to the correct clip and pendingReason null, eye-check unambiguously a standing idle. Collapse event 45 clearance re-verified firsthand (parent probes 0600a/b FULL-OK + this run's probes 2525-root/hidden FULL-OK + 5,500 B bulk rc=0); summary landed to home with md5 match. 470th home-landed / 499th consecutive (parent file-count basis; the 2524 summary's batch-number basis 469th/498th flagged, not adopted — see Basis note).

## Files produced this run

- /tmp/BATCH-2525-SUMMARY.md (this file)
- ~/workspace/goals/mochiichao-fresh-start-repo/hidden_files/wh_batch2525_idle_land_check_run.py
- ~/workspace/goals/mochiichao-fresh-start-repo/hidden_files/wh_batch2525_idle_land_fresh_upstream.json (md5 81dbbd3cfd32687a2368223b52f7932b)
- ~/workspace/goals/mochiichao-fresh-start-repo/hidden_files/wh_batch2525_idle_land_loader_check.mts
- ~/workspace/goals/mochiichao-fresh-start-repo/hidden_files/wh_batch2525_idle_bulk.txt (5,500 B, md5 90ccf01d7a44584a408c529991f2e23e)
- ~/probe-2525-root.txt (home-root probe)
- ~/workspace/goals/mochiichao-fresh-start-repo/hidden_files/probe-2525.txt (hidden_files probe)
- ~/workspace/mochiichao-work/western-heart-anims/BATCH-2525-SUMMARY.md (landed copy, md5 match)

## Next

- Next batch: 2526 RUN (471st home-landed / 500th consecutive on the parent file-count basis, if it lands), per rotation (SIT -> WALK -> IDLE -> RUN).
- Parent owns: re-land dispatch for the wiped check-only queue (2526–2532, 2534–2544, 2547–2567 — 39 batches owed), oldest first, one step per run.
