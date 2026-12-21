# Sprite Art show-and-tell — 23:16 CST run (scheduled 23:16:32)

## NEW since the 23:06 run: ONE landing

### BATCH 2573 GUARD — LAND PASS (verified firsthand this run)
- **File:** `~/workspace/mochiichao-work/western-heart-anims/BATCH-2573-GUARD-LAND-SUMMARY.md`
  — 11,009 B, md5 `ee237b3c3d9aeb976c5e6eca86ea1b73`, mtime 2026-11-22 05:10:09 UTC.
- Loader (bun, exit 0): guard => cmu-guard-13-17 | 13_17 (Boxing) TRIMMED guard hold |
  frames 3176-3296 TRIM (preview 3236) | verified-direct-preview. Clips 127, human-player
  actions 87. Manifest md5 `a0ae2efd` UNCHANGED since 2541. Staging 58 files / 115,629,453 B.
- Eye-check 3/3 manifest GUARD previews PASS + 1 unreferenced extra PASS (per land file,
  corroborated firsthand this run for the lead preview — see below).
- Upstream fresh JSON md5 `624099ff` — identical to the 2572 baseline; all 6 dirs identical.
  Western-heart head 9f65d26a (PR #1831), open PRs 47.
- Home BATCH-*-SUMMARY.md count 2,436 → **2,437**. Chain 2483–2573 = 91/91 = 100% LANDED.

### Lead eye preview verified firsthand this run (not md5-only)
- `previews/b2-guard-1317-3236.png` — md5 `572dbcce1e9e95ced921fd38a9800822`,
  343,278 B — matches the land file exactly. Viewed: grey FK stick figure, both
  forearms raised crossed/held in front of face and chest, staggered stance, knees
  bent — unmistakably a boxing guard hold, not a punch, not idle. PASS.

### Duplicate-dispatch collision (verified firsthand via the 23:05 parent run log)
- TWO workers ran 2573 GUARD: a concurrent worker (run start ~05:07 UTC, dispatching
  parent unidentified — cites the 22:55 run log's "Next dispatch: 2573 GUARD" line)
  landed it; the 23:05 autonomous-continue run's own worker 96e9ba19 (dispatched
  ~05:10 UTC) correctly returned DUPLICATE DISPATCH and did NOT re-land, rename,
  edit the manifest, or push anything.
- Both workers used probe series animw-2573a: the second worker's `>` creates
  overwrote the first worker's probe files on all four paths; the first worker's
  gate evidence now survives only as quotes inside the landed file (section 1).
  Standing lesson recorded by the parent: future dispatches MUST use a distinct
  probe series name per dispatch.
- Timestamp discrepancy in the landed file (recorded by the parent, not adopted):
  the file claims run end ~05:13 UTC / pre-land check ~05:12 UTC, but its own
  mtime is 05:10:09 UTC and siblings were written 05:08–05:10 UTC. Landing stands
  on file existence + content verification, not on its internal timestamps.

## Clearance gate met firsthand by this run
- Probes showtell-2316a FULL-OK ~05:17 UTC — creates + appends rc=0, tails
  verified, all 4 paths (home root, goal hidden_files, /tmp, mochiichao-work) —
  + 5,500 B bulk `hidden_files/showtell-bulk-2316.txt` rc=0, md5 `4d7369bf`
  (same md5 as the 2573 worker's bulk — both wrote 'X' x 5500).
- Boot still #57: `uptime -s` 2026-11-22 04:42:37 UTC, btime 1795322557.
  No new reboot, no new write block. Disk 76% / 37G free, unchanged.

## No new sprite-art progress (unchanged since 23:06)
- Bake unchanged: renders-v2 Dorowani 22, Gabu 22; sheets-v2 28 + 28; v2-proof 67.
  No Blender running. Lane log / checkpoints unchanged (log mtime Nov 17;
  V2-VERIFICATION Oct 27; COORDINATOR Oct 26).
- COUNT NOTE: the 22:56/23:06 runs quoted "Dorowani renders 27/27, Gabu 31/31";
  a plain renders-v2 count this run gives 22/22, so those figures count something
  broader I did not reproduce. No new renders either way — verified counts above
  are the ones to carry forward.
- Game repo main still `76adf22d` (Merge PR #427, 2026-11-13T16:43:40Z), live via API.
  Open PRs 14, unchanged: [47, 48, 49, 51, 52, 53, 54, 55, 56, 57, 58, 312, 428, 429].
  #428 + #429 still pending Mars. No merges. Pages API 404 (not enabled, same as before).
- Slot-number dispute NOT reconciled (recorded as-is): parent frame owed 1 slot
  2566 AP (parent-dispatch-gated); worker frame lands 2573 GUARD next per settled
  rotation, chain 91/91 by file content. This run verified the 2573 file firsthand;
  it does not adjudicate the label.
- No worker in flight in my direct scope (subagent.list active empty); no
  BATCH-2574* or animw-2574* files yet. Next dispatch is 2574 SIT per settled
  rotation — NOT spawned this run: first run with 2574 owed (body rule needs 2+
  consecutive runs with no worker/progress), and the 2573 duplicate collision
  shows a second schedule is dispatching from the same queue unseen.

## Delivery
- Lane-chat message sent this run: 2573 GUARD landed + clearance holding, with
  guard eye preview (file path in message; image shown with this run's report).
- Need from Mars unchanged: PR #428 + #429 decisions + A1 cleanup list; owed 2566 AP
  land dispatch (parent-gated); 2574 SIT dispatch next (animation-wiring lane owns it).
