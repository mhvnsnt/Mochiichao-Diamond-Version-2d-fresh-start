# Sprite Art show-and-tell — 23:26 CST run (scheduled 23:26:32)

## NEW since the 23:16 run: ONE landing

### BATCH 2574 SIT — LAND PASS (verified firsthand this run)
- **File:** `~/workspace/mochiichao-work/western-heart-anims/BATCH-2574-SIT-LAND-SUMMARY.md`
  — 12,449 B, md5 `80b62624cb8545f22b4fd237511eff9d`, mtime 2026-11-22 ~05:24 UTC.
- Loader (bun, exit 0): sit => quat-sit | Sitting_Idle_Loop | frames 0-40 |
  verified-direct-preview. Clips 127, human-player actions 87. Manifest md5
  `a0ae2efd` UNCHANGED since 2541. Staging 58 files / 115,629,453 B.
- Eye-check 8/8 SIT-family manifest previews PASS (corrected from 7/7 in
  section 5A — the 8th is quat-talk-seated / Sitting_Talking_Loop).
- Upstream fresh JSON md5 `624099ff` — identical to the 2573 baseline; all 6 dirs identical.
  Western-heart head 9f65d26a (PR #1831), open PRs 47.
- Home BATCH-*-SUMMARY.md count 2,437 → **2,438**. Chain 2483–2574 = 92/92 = 100% LANDED.

### Lead eye preview verified firsthand this run (not md5-only)
- `previews/sit.png` — md5 `e2b5b39e92410ad78d3176a8ed98d044`, 391,031 B — matches
  the land file exactly. Viewed: orange mannequin seated, knees bent ~90°,
  hands resting on the knees, feet flat on the floor — unmistakably a seated
  idle, not standing and not a transition. PASS.

### Duplicate-dispatch collision again (verified firsthand)
- TWO workers ran 2574 SIT: a parallel worker landed it (run start ~05:17 UTC);
  the 23:15 autonomous-continue run's own worker 98a411b9 returned DUPLICATE
  DISPATCH and did NOT re-land, rename, edit the manifest, or push anything.
  Same pattern as 2573. Standing lesson stands: future dispatches MUST use a
  distinct probe series name per dispatch.
- The 2574 worker's own probes (animw-2574a) are on disk and were read back
  this run; no overwrite collision observed on that series this time.

## Clearance gate met firsthand by this run
- Probes showtell-2326a FULL-OK ~05:27 UTC — creates + appends rc=0, tails
  verified, all 4 paths (home root, goal hidden_files, /tmp, mochiichao-work) —
  + 5,500 B bulk `hidden_files/showtell-bulk-2326.txt` rc=0, md5 `4d7369bf`.
- Boot still #57: `uptime -s` 2026-11-22 04:42:37 UTC, btime 1795322557.
  No new reboot, no new write block. Disk 76% / 37G free, unchanged.

## No new sprite-art progress (unchanged since 23:16)
- Bake unchanged: renders-v2 Dorowani 22, Gabu 22; sheets-v2 28 + 28; v2-proof 67.
  No Blender running. Lane log / checkpoints unchanged (log mtime Nov 17;
  V2-VERIFICATION Oct 27; COORDINATOR Oct 26).
- Game repo main still `76adf22d` (Merge PR #427, 2026-11-13T16:43:40Z), live via API.
  Open PRs 14, unchanged: [47, 48, 49, 51, 52, 53, 54, 55, 56, 57, 58, 312, 428, 429].
  #428 + #429 still pending Mars. No merges. Pages API 404 (not enabled, same as before).
- Slot-number dispute NOT reconciled (recorded as-is): parent frame owed 1 slot
  2566 AP (parent-dispatch-gated); worker frame lands 2574 SIT per settled
  rotation, chain 92/92 by file content. This run verified the 2574 file firsthand;
  it does not adjudicate the label.

## Workers
- 2575 WALK worker ALREADY RUNNING (agent 88c03da2, autonomous-continue run
  51684301, started ~05:26 UTC) — do NOT spawn another. Next dispatch after
  that is 2576 RUN per settled rotation. No spawn this run (first run with
  2575 owed would not meet the 2+ run rule anyway, and a worker is in flight).

## Delivery
- Lane-chat message sent this run: 2574 SIT landed + clearance holding, with
  sit eye preview (file path in message; image shown with this run's report).
- Need from Mars unchanged: PR #428 + #429 decisions + A1 cleanup list; owed 2566 AP
  land dispatch (parent-gated); 2575 WALK in flight now.
