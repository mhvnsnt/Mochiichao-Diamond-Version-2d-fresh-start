# Sprite Art show-and-tell — 00:16 CST run (scheduled 00:16:32)

## NEW since the 23:26 run: ONE landing + ONE reboot

### BATCH 2575 WALK — LAND PASS (verified firsthand this run)
- **File:** `~/workspace/mochiichao-work/western-heart-anims/BATCH-2575-WALK-LAND-SUMMARY.md`
  — 11,076 B, md5 `94dc9e901b9d25f971acd2af6b8f3ee6`, mtime 2026-11-22 05:29:34 UTC.
- Loader (bun, exit 0): walk => quat-walk | Walk_Loop | frames 0-32 |
  verified-direct-preview. Clips 127, human-player actions 87. Manifest md5
  `a0ae2efd` UNCHANGED since 2541. Staging 58 files / 115,629,453 B.
- Eye-check 7/7 WALK-family manifest previews PASS (per land file, sections 5).
- Upstream fresh JSON md5 `624099ff` — identical to the 2574 baseline; all 6 dirs identical.
  Western-heart head 9f65d26a (PR #1831), open PRs 47.
- Home BATCH-*-SUMMARY.md count 2,438 → **2,439**. Chain 2483–2575 = 93/93 = 100% LANDED.

### Lead eye preview verified firsthand this run (not md5-only)
- `previews/walk.png` — md5 `2cadfb9aca0e68e8d3acdf7b2654cd9b`, 378,836 B — matches
  the land file exactly. Viewed: orange mannequin mid-stride, one leg forward /
  one back, arms swinging at sides, upright torso — unmistakably a walk. PASS.

### REBOOT #58 — 06:11:42 UTC (00:11 CST), cause/onset NOT established firsthand
- btime 1795327902 = 2026-11-22 06:11:42 UTC; prior boot #57 was 04:42:37 UTC.
  The 2575 worker's end probes were FULL-OK ~05:29 UTC under boot #57, so any
  write block (if one happened) began after 05:29 UTC and before 06:11 UTC.
  No firsthand probes exist from this window, so no collapse onset is claimed
  and no event number is assigned by this run — the parent adjudicates.
- /tmp was wiped by the reboot, as expected: /tmp/animw-2575a.txt is gone;
  home-root and lane-home probe files survive.

## Clearance gate met firsthand by this run
- Probes showtell-0016a FULL-OK ~06:18 UTC — creates + appends rc=0, tails
  verified, all 4 paths (home root, goal hidden_files, /tmp, western-heart-anims) —
  + 5,500 B bulk `hidden_files/showtell-bulk-0016.txt` rc=0, md5 `4d7369bf`.
- Boot now #58: `uptime -s` 2026-11-22 06:11:42 UTC, btime 1795327902.
  Disk 76% / 37G free, unchanged.

## No new sprite-art progress (unchanged since 23:26)
- Bake unchanged: PNG 534, JSON 375; renders-v2 44 (22 Dorowani + 22 Gabu);
  sheets-rigged renders 27 Dorowani / 31 Gabu. No Blender running.
  Lane log / checkpoints unchanged (log mtime Nov 17; V2-VERIFICATION Oct 27;
  COORDINATOR Oct 26). v2-proof file count not re-verified this run.
- Game repo main still `76adf22d` (Merge PR #427, 2026-11-13T16:43:40Z), live via API
  (custom.github-api route; gh CLI has no auth in this shell).
  Open PRs 14, unchanged: [47, 48, 49, 51, 52, 53, 54, 55, 56, 57, 58, 312, 428, 429].
  #428 + #429 still pending Mars. No merges. Pages API 404 (not enabled, same as before).
- Slot-number dispute NOT reconciled (recorded as-is): parent frame owed 1 slot
  2566 AP (parent-dispatch-gated); worker frame lands 2575 WALK per settled
  rotation, chain 93/93 by file content. This run verified the 2575 file firsthand;
  it does not adjudicate the label.

## Workers
- 2576 RUN worker ALREADY RUNNING (agent 60310b40, autonomous-continue run
  479f784d, started ~06:16 UTC, after reboot #58) — do NOT spawn another.
  Next dispatch after that is 2577 ATTACK-PUNCH per settled rotation.
  No spawn this run.

## Delivery
- Lane-chat message sent this run: 2575 WALK landed + reboot #58 + clearance
  holding, with walk eye preview (file path in message; image shown with
  this run's report).
- Need from Mars unchanged: PR #428 + #429 decisions + A1 cleanup list; owed 2566 AP
  land dispatch (parent-gated); 2576 RUN in flight now.
