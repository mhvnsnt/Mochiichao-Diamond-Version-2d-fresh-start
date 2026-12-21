# BATCH 2494 — IDLE — PASS (re-run + land, collapse event 36 clearance)

- **Batch:** 2494 IDLE — **438th home-landed / 467th consecutive**
- **Run:** 2026-11-19 ~13:09 CST (19:09 UTC), LAND run (home writes working). Re-run from upstream: batch 2494's /tmp check-only record was destroyed by the reboot #31 /tmp wipe, so it was re-run fully and landed on home. Rotation: 2493 WALK -> 2494 IDLE. NOTE: one worker report once called 2494 "WALK" — that designation is WRONG; 2494 is IDLE, verified by firsthand eye-check below.
- **Collapse event 36:** CLEARED via VM reboot #31 (boot Nov 19 18:02 UTC, still current). Attempt-33 gate OPEN — worker probes 2494a/b FULL-OK this run (see below). Disk 76% used, 37G free.

## Step results (all PASS, verified firsthand)

1. **Gate probes — PASS.** `hidden_files/worker-probe-2494a.txt` create rc=0 + append rc=0; `western-heart-anims/worker-probe-2494b.txt` create rc=0 + append rc=0. Both tails verified by read-back.
2. **Upstream re-list — PASS.** `hidden_files/wh_batch2494_check_run.py` rc=0. Fresh upstream JSON `hidden_files/wh_batch2494_fresh_upstream.json`, md5 `81dbbd3cfd32687a2368223b52f7932b` — identical to 2493 (unchanged since 2238). Counts 13/16/11/15/2/5, ALL 6 DIRS IDENTICAL vs `wh_batch2493_fresh_upstream.json` (name/sha/size/type).
3. **Manifest + staging + previews — PASS.** Manifest `wiring-manifest.json` md5 `a0ae2efdfd3e18ffa7ce28066f7a1baf`, 127 clips wired — identical to 2493. Staging 58 files / 115,629,453 B — identical to 2493. Previews 205 files — identical to 2493. 0 missing staged_path, 0 missing preview. No differences from 2493.
4. **Loader check — PASS.** `hidden_files/wh_batch2494_loader_check.mts` via bun, EXIT 0. Vocab 83. idle / attack-punch / sit-couch / guard / dance all resolve; intro / attack-kick null; Pistol_Shoot / A_TPose pending reasons unchanged; attack-punch pendingReason null. Identical to 2493.
5. **Eye-check IDLE — PASS firsthand.** `previews/idle.png`, md5 `7805f8f2dfd9ce1098ca8c436e633457`, 379,394 B, 640x640 RGBA. Orange/gold mannequin figure standing upright on the ground plane, three-quarter front view: head slightly bowed, arms hanging relaxed at the sides with loosely closed hands, legs straight, feet planted. Clearly a standing idle pose — not seated (hips high, thighs vertical), not walking (feet together, no stride), not guard (fists not raised), not dance, not attack. Loader resolves action `idle` (quat-idle, Idle_Loop, preview `previews/idle.png`). No prior md5 existed for comparison (2494's event-36 /tmp summary was destroyed in the reboot #31 wipe); this is a fresh firsthand verification.
6. **GitHub + Pages — PASS (state unchanged).** `hidden_files/gh_check_2494.py` rc=0. Main head `76adf22d` (PR #427 merge, 2026-11-13T16:43:40Z). 12 open PRs [47, 48, 49, 51, 52, 53, 54, 55, 56, 57, 58, 312]. Pages API 404 (not enabled, same as before). Live Pages still 404 per the parent's check this run. **Pages still down.** No browser task started.

## What was NOT done

- No push, no PR, no merge, no Pages rebuild, no force-push, no deletions, no hand edits to sheets. Check + re-run + land only. Batch 2495 NOT started.

## Next

- **Next batch: 2495 RUN** (439th home-landed / 468th consecutive if it lands). Re-land queue after this batch: 2495–2530 = 36 batches. 2531–2536 remain UNVERIFIED — do not adopt as passed without a summary.
