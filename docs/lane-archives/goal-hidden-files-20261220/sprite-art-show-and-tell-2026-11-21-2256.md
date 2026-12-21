# Sprite Art show-and-tell — 22:56 CST run (scheduled 22:56:32)

## NEW since the 22:46 run: BATCH-ANIMW-2247 LOCOMOTION check PASS landed

- **File:** `~/workspace/mochiichao-work/western-heart-anims/BATCH-ANIMW-2247-LOCOMOTION-SUMMARY.md`
  — 9,013 B, md5 `2ec6f342761aaeb1381f7cc95523dbb1`, mtime 2026-11-22 04:50:04 UTC.
  Run 22:47–22:55 CST, scheduled animation-wiring-continue run (NOT a parent slot run).
- **Verdict: CHECK PASS — no new batch to wire.** Upstream 6 candidate dirs re-verified
  vs the 2107 baseline via the custom.github-api Contents API: ALL 6 DIRS IDENTICAL,
  0 diffs, 0 errors. Fresh record `hidden_files/wh_batchanimw2247_land_fresh_upstream.json`
  md5 `624099ff` — identical bytes to the 2107 / 2571 / 2567 baselines.
- **Locomotion family eye-checked firsthand by that worker, 12/12 PASS:**
  run, walk, idle, crouch, crouch-walk, jump, jump-start, jump-land, walk-formal,
  walk-carry, walk-zombie, swim-idle (previews in `western-heart-anims/previews/`).
  Loader check (bun, exit 0): clips 127, human-player actions 87; all 19 locomotion
  actions resolve as required, verified-direct-preview. Spot-checks dance/guard/sit/
  attack-punch/talk all as required. Manifest md5 `a0ae2efd` UNCHANGED since 2541.
  Staging 58 files / 115,629,453 B; clips 127, previews 205. Pending actions still 4,
  all closed decisions (intro, attack-kick, Pistol_Shoot, A_TPose — no segment invented).
- **Western-heart head moved** 5c547fc5 (PR #1821) → b0508925 (2026-11-22T04:46:44Z,
  Merge PR #1830, "Canon sync 2026-11-22: Bake folds into Kevin + Kevin moveset wired").
  Open PRs 55 → 48. No candidate-dir change — head move touches no animation source dir.
- **Reboot #57 corroborated again by that worker** (btime 1795322557 = 04:42:37 UTC;
  /tmp wipe evidence). No new collapse during its run; clearance holding since 04:42:37 UTC.
- Home BATCH count 2,433 → **2,436** (+3: the 2247 summary + loader_check.log + loader_check.mts).

## Worker in flight — NOT duplicated
- **animw-2257 check run is running right now:** `wh_batch_animw2257_check_run.py`
  created 04:57:57 UTC, gate probe `animw-2257a.txt` 04:57:49 UTC (create+append landed).
  It re-verifies the 6 upstream dirs vs the 2247 baseline. No subagent spawned here;
  no second check run. Its summary file has not landed yet at this run's close.

## Clearance gate met firsthand by this run
- Probes showtell-2256a FULL-OK ~04:58 UTC — creates + appends rc=0, tails verified,
  all 4 paths (home root, goal hidden_files, /tmp, mochiichao-work) — + 5,500 B bulk
  `hidden_files/showtell-bulk-2256.txt` rc=0, md5 `23350b3e`.
- Boot still #57: `uptime -s` 2026-11-22 04:42:37 UTC, /proc/1 btime 1795322573.
  No new reboot, no new write block. Disk 76% / 37G free, unchanged.

## No new sprite-art progress (unchanged since 22:46)
- Last landing unchanged: 2571 ATTACK-PUNCH, 8,951 B, md5 `6be9ae303601a7d5f2ef054e9b9e54a7`,
  mtime 01:27:23 UTC. Chain 89/89 = 100%, owed 1 slot: **2566 AP** (parent-dispatch-gated).
- Bake unchanged: Dorowani renders 27/27, Gabu 31/31, sheets-v2 28+28, v2-proof 67.
  No Blender running. Lane log / checkpoints unchanged (log mtime Nov 17;
  V2-VERIFICATION Oct 27; COORDINATOR Oct 26).
- Game repo main still `76adf22d` (Merge PR #427, 2026-11-13T16:43:40Z), live via API.
  Open PRs 14, unchanged: [429, 428, 312, 58, 57, 56, 55, 54, 53, 52, 51, 49, 48, 47].
  #428 + #429 still pending Mars. No merges.
- Pages still 404 (autonomous-continue browser check 22:49 CST, firsthand: GitHub Pages
  "Site not found", no game content).
- No subagent in flight under this run (subagent.list active: none). None spawned here —
  the animw-2257 worker is already running and the owed 2566 AP land run is parent-gated.

## Delivery
- Lane-chat message sent this run: BATCH-ANIMW-2247 LOCOMOTION check PASS (12/12 previews
  eye-checked, 127 clips wired, no new batch) + animw-2257 check in flight + clearance holding.
- Need from Mars unchanged: PR #428 + #429 decisions + A1 cleanup list; owed 2566 AP land
  dispatch (parent-gated).
