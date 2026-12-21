# BATCH 2533 — GUARD — CHECK-ONLY SUMMARY

- Batch: 2533
- Label (settled record): GUARD — event-41 record: summary 9,106 B, md5 `abe4f544`.
  NOT rotation-derived: the 6-cycle and 7-cycle rotation frames disagree with each
  other and with the settled record for nearby slots; rotation labels for 2522–2526
  were explicitly NOT adopted.
- Run time: Fri 2026-11-20 ~01:42–01:44 CST / 07:42–07:44 UTC
- Verdict: CHECK-ONLY PASS
- Would-be landing if the queue lands in order: 478th home-landed / 507th consecutive
  (2522 GUARD landed 467th/496th; 2533 is 11th in the 2523–2540 queue).
- Landing: NOT attempted this run (task: check-only, /tmp only).

## Collapse / gate status — NEW DEVELOPMENT FIRSTHAND

- Collapse event 43 was STILL ACTIVE at dispatch (~01:36–01:37 CST): home writes
  all rc=1 "Disk quota exceeded".
- NEW REBOOT between dispatch and this run: `who -b` shows boot Nov 20 07:39 UTC,
  `uptime` 2 min at 07:42 UTC. That is reboot #38 (dispatch boot was Nov 20 06:02 UTC,
  reboot #37). /tmp was wiped by it: ALL staged event-43 check-only summaries
  2523–2541 and wh_batch25* files are GONE from /tmp (only 3 post-reboot files
  remain: autonomous-continue-run-20261120-0135.md, netlify-0138.txt,
  pages-check-0136.html). The re-land queue's /tmp staging is destroyed — re-land
  now requires re-runs from sources, not copy-back. The parent owns the clearance
  call; this run only reports firsthand numbers.
- Gate probes this run, FIRSTHAND ~07:42 UTC (home writes):
  - home-root create rc=0 (`~/probe-2533-guard-a.txt`, 39 B)
  - home-root append rc=0
  - hidden_files create rc=0
    (`~/workspace/goals/mochiichao-fresh-start-repo/hidden_files/probe-2533-guard-b.txt`, 19 B)
  - /home 38G free / 75% used (quota, not disk-full); /tmp 512M avail.
  - Event 43 appears CLEARED by reboot #38 (same pattern as reboot #37 clearing
    event 42), but this run did NOT land anything — clearance delivery and any
    re-land dispatch belong to the parent.

## Duplicate check (2537-precedent duplicate-stop rule)

- Before start: no /tmp/BATCH-2533-SUMMARY.md, no home copy under
  ~/workspace/mochiichao-work/western-heart-anims/BATCH-2533-SUMMARY.md.
- Re-checked immediately before writing: still absent on both paths.
- No parallel worker in flight for 2533. No DUPLICATE-STOP.

## Upstream re-verification (GitHub API, firsthand)

- Script: /tmp/wh_batch2533_guard_check_run.py (adapted from
  wh_batch2523_sit_check_run.py; output /tmp only).
- 6 dirs fetched:
  - mhvnsnt/western-heart/anims/show/cape-jones: 13 entries
  - mhvnsnt/western-heart/assets/free-pull-1/cmu-mocap/fighting: 16 entries
  - mhvnsnt/western-heart/game/assets/anim/oss/community: 11 entries
  - mhvnsnt/cape-jones/3d-assets/animation/mocap-cmu: 15 entries
  - mhvnsnt/cape-jones/3d-assets/animation/mocap-sit: 2 entries
  - mhvnsnt/AshLane-prototype/public/motion/ual: 5 entries
- Fresh upstream JSON: /tmp/wh_batch2533_guard_fresh_upstream.json,
  md5 `81dbbd3cfd32687a2368223b52f7932b` (first 8 `81dbbd3c` — unchanged since 2501).
- Diff vs PREV head wh_batch2522_fresh_upstream.json (home, survived the reboot):
  ALL 6 DIRS IDENTICAL (name/sha/size/type). No upstream change.

## Manifest + staging (firsthand, home READS work)

- wiring-manifest.json md5 `a0ae2efdfd3e18ffa7ce28066f7a1baf`
- Manifest counts: files_pulled 58, total_bytes 115629453, clips_wired 127,
  clips_verified_direct_preview 111, clips_verified_joint_render 10,
  clips_partial_direct_preview 5, clips_family_verified 0,
  clips_not_visually_verified 0, pending_actions 4, previews_rendered 205,
  clips_verified_fk_stick_render 1.
- Staging totals (walked firsthand): 58 files, 115,629,453 B — matches manifest.
- Clips checked 127: missing staged_path 0, missing preview 0.
- Previews files: 205. pending_not_wired 4, batch4_not_wired 1.

## GUARD clips (settled: held guard is the CMU 13_17 trim)

- cmu-guard-13-17 — action `guard`, source
  mhvnsnt/western-heart `assets/free-pull-1/cmu-mocap/fighting/13_17.bvh`,
  staged `staging/assets/free-pull-1/cmu-mocap/fighting/13_17.bvh`,
  3,675,245 B on disk (matches manifest bytes), BVH, CMU Mocap free-use.
  Clip: "13_17 (Boxing) TRIMMED guard hold", frames 3176–3296 TRIM (preview 3236).
  Verification: verified-direct-preview. Preview:
  `previews/b2-guard-1317-3236.png`, 343,278 B, md5 `572dbcce1e9e95ced921fd38a9800822`.
  Notes: low-motion window, mean joint speed 0.10, hands ~2 units below head =
  face height; whole 13_17 file is a boxing sequence and must NOT be used as guard.
- quat-guard-enter — action `guard`, Punch_Enter, frames 0–20, guard ENTRY not a
  held guard. Preview `previews/b3-quat-Punch_Enter.png`,
  md5 `6300c69db666290eca34df1d2aceaf60`.
- ual2-guard-sword — action `guard-sword`, Sword_Block, frames 0–29.
  Preview `previews/b4-ual2-Sword_Block.png`, md5 `808c2ceb8b5c385dcfcf5b7d5c44119b`.
- Secondary on-disk guard preview `previews/guard.png`, 352,000 B,
  md5 `ab7673031fbbbc7f8fc3bc7414975662` (matches parent note; a different file
  from b2-guard-1317-3236.png).

## Loader check (firsthand)

- Script: /tmp/wh_batch2533_guard_loader_check.mts (adapted from
  wh_batch2523_sit_loader_check.mts), run with node v24.22.1.
- Loader exit code: 0.
- `playClip(m, "human-player", "guard")` => clip cmu-guard-13-17,
  path `staging/assets/free-pull-1/cmu-mocap/fighting/13_17.bvh`, trim 3176–3296.
- `playClip(m, "human-player", "guard-sword")` => clip ual2-guard-sword.
- `pendingReason(m, "guard")` => null (no pending blocker).
- Action vocabulary size: 83.

## Eye-check (firsthand)

- Preview viewed: `previews/b2-guard-1317-3236.png` (frame 3236).
- Seen: FK stick figure, feet planted in a staggered boxing stance, torso
  upright, BOTH fists raised up in front of face/chest. Unambiguously a guard
  hold — matches the manifest notes exactly (feet planted, fists up at face/chest,
  torso upright). PASS.

## Verdict

CHECK-ONLY PASS. Guard (cmu-guard-13-17 trim) verified firsthand end to end:
upstream identical, manifest + staging counts match, staged source present at the
manifest byte count, loader exit 0 with guard resolving to the correct trim,
pendingReason null, eye-check unambiguously a guard hold. Summary staged on /tmp
only; home landing NOT attempted (check-only task; parent owns clearance + re-land
dispatch after reboot #38 wiped the /tmp staging queue).

## Files produced this run (/tmp only)

- /tmp/BATCH-2533-SUMMARY.md (this file)
- /tmp/wh_batch2533_guard_check_run.py
- /tmp/wh_batch2533_guard_fresh_upstream.json (md5 81dbbd3cfd32687a2368223b52f7932b)
- /tmp/wh_batch2533_guard_loader_check.mts

## Probe files left on home (clearance evidence, per standing practice)

- ~/probe-2533-guard-a.txt (39 B)
- ~/workspace/goals/mochiichao-fresh-start-repo/hidden_files/probe-2533-guard-b.txt (19 B)
