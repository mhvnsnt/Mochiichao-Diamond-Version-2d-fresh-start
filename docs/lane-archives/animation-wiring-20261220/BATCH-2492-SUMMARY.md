# BATCH 2492 — SIT — PASS (re-run + land, collapse event 36 clearance)

- **Batch:** 2492 SIT — **436th home-landed / 465th consecutive**
- **Run:** 2026-11-19 ~13:00 CST (19:00 UTC), LAND run (home writes working). Re-run from upstream: batch 2492's /tmp check-only record was destroyed by the reboot #31 /tmp wipe, so it was re-run fully and landed on home. Rotation: 2491 GUARD -> 2492 SIT.
- **Collapse event 36:** CLEARED via VM reboot #31 (boot Nov 19 18:02 UTC, still current). Attempt-33 gate OPEN — worker probes 2492a/b FULL-OK this run (see below). Disk 76% used, 37G free. /tmp tmpfs 510M free.

## Step results (all PASS, verified firsthand)

1. **Gate probes — PASS.** `hidden_files/worker-probe-2492a.txt` create rc=0 + append rc=0; `western-heart-anims/worker-probe-2492b.txt` create rc=0 + append rc=0. Both tails verified.
2. **Upstream re-list — PASS.** `hidden_files/wh_batch2492_check_run.py` rc=0. Fresh upstream JSON `hidden_files/wh_batch2492_fresh_upstream.json`, md5 `81dbbd3cfd32687a2368223b52f7932b` — identical to 2491 (unchanged since 2238). Counts 13/16/11/15/2/5, ALL 6 DIRS IDENTICAL vs `wh_batch2491_fresh_upstream.json` (name/sha/size/type).
3. **Manifest + staging + previews — PASS.** Manifest `wiring-manifest.json` md5 `a0ae2efdfd3e18ffa7ce28066f7a1baf`, 127 clips wired — identical to 2491. Staging 58 files / 115,629,453 B — identical to 2491. Previews 205 files — identical to 2491. 0 missing staged_path, 0 missing preview. No differences from 2491.
4. **Loader check — PASS.** `hidden_files/wh_batch2492_loader_check.mts` via bun, EXIT 0. Vocab 83. idle / attack-punch / sit-couch / guard / dance all resolve; intro / attack-kick null; Pistol_Shoot / A_TPose pending reasons unchanged; attack-punch pendingReason null. Identical to 2491.
5. **Eye-check SIT — PASS firsthand.** `previews/b6-sitcouch-11315-106-side.png`, md5 `3019183259b893c27bd6a7673acab420`, 335,395 B, 640x640 RGBA. Grey joint-render figure seated in profile: hips low, thighs horizontal forward, shins vertical, feet flat on the ground plane, torso upright, arms forward resting (hands together in front). Clearly a seated pose — not a walk, run, idle, guard, dance, or attack. Loader resolves action `sit-couch` to clip cj-sit-couch-113-15 (CMU 113_15 "Sit in chair and get up", seated hold frame 106, hold ~71-150; hip Z ~44.9 seated vs ~81 standing per manifest note). NOTE: the event-36 record's "frame 30191832" is the first 8 hex chars of this file's md5, not a frame number — the eye-check file is the sit-couch preview per the 2485 parent addendum, not `previews/sit.png`.
6. **GitHub + Pages — PASS (state unchanged).** `hidden_files/gh_check_2492.py` rc=0. Main head `76adf22d` (PR #427 merge, 2026-11-13T16:43:40Z). 12 open PRs [47, 48, 49, 51, 52, 53, 54, 55, 56, 57, 58, 312]. Pages API 404 (not enabled, same as before). Live Pages text fetch HTTP 404 this run; live browser confirmed GitHub Pages "Site not found" 404 at ~12:52 CST. **Pages still down.** No browser task started (15-min browser-task limit).

## What was NOT done

- No push, no PR, no merge, no Pages rebuild, no force-push, no deletions, no hand edits to sheets. Check + re-run + land only.

## Next

- **Next batch: 2493 WALK** (437th home-landed / 466th consecutive if it lands). Re-land queue after this batch: 2493–2530 = 38 batches. 2531–2536 remain UNVERIFIED — do not adopt as passed without a summary.
