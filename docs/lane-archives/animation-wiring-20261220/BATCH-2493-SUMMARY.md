# BATCH 2493 — WALK — PASS (re-run + land, collapse event 36 clearance)

- **Batch:** 2493 WALK — **437th home-landed / 466th consecutive**
- **Run:** 2026-11-19 ~13:03 CST (19:03 UTC), LAND run (home writes working). Re-run from upstream: batch 2493's /tmp check-only record was destroyed by the reboot #31 /tmp wipe, so it was re-run fully and landed on home. Rotation: 2492 SIT -> 2493 WALK.
- **Collapse event 36:** CLEARED via VM reboot #31 (boot Nov 19 18:02 UTC, still current). Attempt-33 gate OPEN — worker probes 2493a/b FULL-OK this run (see below). Disk 76% used, 37G free.

## Step results (all PASS, verified firsthand)

1. **Gate probes — PASS.** `hidden_files/worker-probe-2493a.txt` create rc=0 + append rc=0; `western-heart-anims/worker-probe-2493b.txt` create rc=0 + append rc=0. Both tails verified by read-back.
2. **Upstream re-list — PASS.** `hidden_files/wh_batch2493_check_run.py` rc=0. Fresh upstream JSON `hidden_files/wh_batch2493_fresh_upstream.json`, md5 `81dbbd3cfd32687a2368223b52f7932b` — identical to 2492 (unchanged since 2238). Counts 13/16/11/15/2/5, ALL 6 DIRS IDENTICAL vs `wh_batch2492_fresh_upstream.json` (name/sha/size/type).
3. **Manifest + staging + previews — PASS.** Manifest `wiring-manifest.json` md5 `a0ae2efdfd3e18ffa7ce28066f7a1baf`, 127 clips wired — identical to 2492. Staging 58 files / 115,629,453 B — identical to 2492. Previews 205 files — identical to 2492. 0 missing staged_path, 0 missing preview. No differences from 2492.
4. **Loader check — PASS.** `hidden_files/wh_batch2493_loader_check.mts` via bun, EXIT 0. Vocab 83. idle / attack-punch / sit-couch / guard / dance all resolve; intro / attack-kick null; Pistol_Shoot / A_TPose pending reasons unchanged; attack-punch pendingReason null. Identical to 2492.
5. **Eye-check WALK — PASS firsthand.** `previews/walk.png`, md5 `2cadfb9aca0e68e8d3acdf7b2654cd9b`, 378,836 B, 640x640 RGBA. Orange mannequin figure mid-stride on the ground plane: one leg forward with foot lifted, other leg back, arms swinging at the sides, torso upright and leaning slightly forward. Clearly a walking gait — not seated, not a guard stance, not a dance step, not an attack. Loader resolves action `walk` per the manifest (preview `previews/walk.png`).
6. **GitHub + Pages — PASS (state unchanged).** `hidden_files/gh_check_2493.py` rc=0. Main head `76adf22d` (PR #427 merge, 2026-11-13T16:43:40Z). 12 open PRs [47, 48, 49, 51, 52, 53, 54, 55, 56, 57, 58, 312]. Pages API 404 (not enabled, same as before). Live Pages still 404 per the parent's check this run. **Pages still down.** No browser task started.

## What was NOT done

- No push, no PR, no merge, no Pages rebuild, no force-push, no deletions, no hand edits to sheets. Check + re-run + land only. Batch 2494 NOT started.

## Next

- **Next batch: 2494 IDLE** (438th home-landed / 467th consecutive if it lands). Re-land queue after this batch: 2494–2530 = 37 batches. 2531–2536 remain UNVERIFIED — do not adopt as passed without a summary.
