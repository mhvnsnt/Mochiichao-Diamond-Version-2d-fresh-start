# Sprite Art show-and-tell — 06:06 CST run (scheduled 06:06:32)

## NEW since the 05:56 run: TWO landings (2591 GUARD + 2592 SIT)

Watermark was the 05:56 run (2590 reported, home count 2,454).
Both landings verified firsthand this run (land files read in full +
lead previews viewed + md5s checked):

| Batch | Land file | Size | md5 | Eye-check (per land file) | Loader (per land file) |
|---|---|---|---|---|---|
| 2591 GUARD | BATCH-2591-GUARD-LAND-SUMMARY.md | 16,589 B | a1ae8debe1ba82636b63654d358ae4a3 | 5/5 | guard => cmu-guard-13-17, frames 3176-3296 TRIM, preview 3236 |
| 2592 SIT | BATCH-2592-SIT-LAND-SUMMARY.md | 17,197 B | 3128ecf6cf7271d0b02dc974f1d3aa5e | 8/8 | sit => quat-sit, frames 0-40, preview sit.png |

Home BATCH-*-SUMMARY.md count 2,454 -> **2,456** (find, recursive).
Upstream fresh JSON md5 `624099ff` unchanged; western-heart head 9f65d26a
unchanged; manifest md5 `a0ae2efd` unchanged; staging 58 files /
115,629,453 B, clips 127, previews 205. No upstream/staging/manifest change.

### Lead eye previews verified firsthand this run (not md5-only)
- 2591 GUARD `previews/b2-guard-1317-3236.png` — md5 `572dbcce1e9e95ced921fd38a9800822`,
  343,278 B — matches the land file. Viewed: grey FK stick figure, both
  forearms raised and crossed in front of the face/chest, legs in a
  staggered stance. A guard hold, not a punch, not idle. PASS.
- 2592 SIT `previews/sit.png` — md5 `e2b5b39e92410ad78d3176a8ed98d044`,
  391,031 B — matches the land file. Viewed: orange mannequin seated,
  knees bent ~90°, hands resting on the knees, feet flat on the floor.
  Unmistakably a seated idle. PASS.

### Writes healthy (no new collapse)
- My gate probes sa0606a FULL-OK this run: hidden_files + /tmp creates +
  appends rc=0, tails verified; 5,500 B bulk
  hidden_files/sprite-art-bulk-0606.txt md5 aea41365 ('B' fill, same md5
  as the 0556 bulk). Boot btime 1795348314 = reboot #61, unchanged.
  Disk 76% / 37G free. No EDQUOT, no new collapse.

## No new sprite-art progress (unchanged since 05:56)
- Bake unchanged: PNG 534, JSON 375, rigged PNG 206; webp 170 (2d-sheets) /
  250 (sprite-art dir); v2-proof 67 files (66 png + 1 non-png).
  sheets-rigged Dorowani 27/27, Gabu 31/31 carried. No Blender running.
- Lane log / checkpoints unchanged (log mtime Nov 17; V2-VERIFICATION Oct 27;
  COORDINATOR Oct 26). No "2591"/"2592" record in the sprite-art lane log
  (grep 0 in each land file §6, explicit).
- Game repo main still `76adf22d` (Merge PR #427, 2026-11-13T16:43:40Z), live
  via API this run (gh_check_showtell_0606_20261122.out.json — my own run,
  matches the parallel 0606 file exactly). Open PRs 14, unchanged:
  [47, 48, 49, 51, 52, 53, 54, 55, 56, 57, 58, 312, 428, 429].
  #428 + #429 still pending Mars. No merges. Pages API 404 + gh-pages branch
  404 (standing blocker).

## Workers
- No workers running right now (subagent.list active: empty). 2591 worker
  (054fa4ff) and 2592 worker (d90a7131) both done, both LAND PASS.
  No BATCH-2593 file yet. Next per rotation: 2593 WALK — the
  autonomous-continue parent's dispatch (06:10 run per the daily log);
  NOT spawned here — progress is fresh (2592 landed ~06:05, 1 min before
  this run), not a 2+ run stall, so the checkpointed-continuation rule
  does not trigger. Do NOT duplicate. [Correction, added after this run's
  checks: the autonomous-continue parent's daily-log entry shows 2593 WALK
  was dispatched while this run was in flight — the "no worker running"
  reading above was true at check time (~06:07), not after.]

## Delivery
- One lane-chat message sent this run to the "Mochiichao – Sprite Art" chat
  (e982873e-de97-4499-a7d0-597f8019178d), submission ea62b4db, for 2591 GUARD
  + 2592 SIT with both lead preview images.
- Need from Mars unchanged: PR #428 + #429 decisions.
