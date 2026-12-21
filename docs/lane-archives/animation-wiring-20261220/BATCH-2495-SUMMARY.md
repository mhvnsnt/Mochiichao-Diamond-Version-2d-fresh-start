# BATCH 2495 — RUN — PASS (re-run + land, collapse event 36 clearance)

- **Batch:** 2495 RUN — **439th home-landed / 468th consecutive**
- **Run:** 2026-11-19 ~13:15 CST (19:15 UTC), LAND run (home writes working). Re-run from upstream: batch 2495's /tmp check-only record was destroyed by the reboot #31 /tmp wipe, so it was re-run fully and landed on home. Rotation: 2494 IDLE -> 2495 RUN. Check scripts were pre-authored by the parallel animation-wiring-continue parent run ~13:07 CST and used as-is (`wh_batch2495_check_run.py`, `wh_batch2495_loader_check.mts`, `gh_check_2495.py`); no fresh copies were made from the 2494 scripts and the pre-authored files were not overwritten.
- **Collapse event 36:** CLEARED via VM reboot #31 (boot Nov 19 18:02 UTC, still current). Attempt-33 gate OPEN — worker probes 2495a/b FULL-OK this run (see below). Disk 76% used, 37G free.

## Step results (all PASS, verified firsthand)

1. **Duplicate check — PASS.** No `BATCH-2495-SUMMARY.md` existed in `western-heart-anims/` before this run (checked first); no parallel worker had landed it. New file written by this run only.
2. **Gate probes — PASS.** `hidden_files/worker-probe-2495a.txt` create rc=0 + append rc=0; `western-heart-anims/worker-probe-2495b.txt` create rc=0 + append rc=0. Both tails verified by read-back.
3. **Upstream re-list — PASS.** `hidden_files/wh_batch2495_check_run.py` rc=0. Fresh upstream JSON `hidden_files/wh_batch2495_fresh_upstream.json`, md5 `81dbbd3cfd32687a2368223b52f7932b` — identical to 2494 (unchanged since 2238). Counts 13/16/11/15/2/5, ALL 6 DIRS IDENTICAL vs `wh_batch2494_fresh_upstream.json` (name/sha/size/type).
4. **Manifest + staging + previews — PASS.** Manifest `wiring-manifest.json` md5 `a0ae2efdfd3e18ffa7ce28066f7a1baf`, 127 clips wired — identical to 2494. Staging 58 files / 115,629,453 B — identical to 2494. Previews 205 files — identical to 2494. 0 missing staged_path, 0 missing preview. No differences from 2494.
5. **Loader check — PASS.** `hidden_files/wh_batch2495_loader_check.mts` via bun, EXIT 0. Vocab 83. idle / attack-punch / sit-couch / guard / dance all resolve; intro / attack-kick null; Pistol_Shoot / A_TPose pending reasons unchanged; attack-punch pendingReason null. Identical to 2494. Supplementary check (`/tmp/run_check_2495.mts`, not a repo/home file): `run` resolves to `quat-run`, clip `Sprint_Loop`, preview `previews/run.png`, verification `verified-direct-preview`, EXIT 0. A second run clip also exists in the manifest: `cj-run-02-03` (`02_03`, preview `previews/b5-run-0203-88-side.png`, verified-direct-preview).
6. **Eye-check RUN — PASS firsthand.** `previews/run.png`, md5 `448f38ba530accb837cbf80d920beece` — matches the expected md5 from the parallel parent run exactly. 375,270 B, 640x640 RGBA. Orange/gold mannequin in a clear sprint stride, three-quarter front view: torso leaning forward, head bowed forward, one leg extended forward with the foot off the ground (airborne), the other leg trailing back with a bent knee, arms bent and pumping (one fist forward near the chest, one arm back). Clearly a running pose — not idle (feet planted, upright), not walk (no airborne stride, no forward lean), not guard (fists not raised in front of face), not dance, not attack. Loader resolves action `run` (quat-run, Sprint_Loop, preview `previews/run.png`).
7. **GitHub + Pages — PASS (state unchanged).** `hidden_files/gh_check_2495.py` rc=0. Main head `76adf22d` (PR #427 merge, 2026-11-13T16:43:40Z). 12 open PRs [47, 48, 49, 51, 52, 53, 54, 55, 56, 57, 58, 312]. Pages API 404 (not enabled, same as before). Live Pages still 404 per the parent's check this run. **Pages still down.** No browser task started.

## What was NOT done

- No push, no PR, no merge, no Pages rebuild, no force-push, no deletions, no hand edits to sheets. Check + re-run + land only. Batch 2496 NOT started.

## Next

- **Next batch: 2496 ATTACK-PUNCH** (440th home-landed / 469th consecutive if it lands). Re-land queue after this batch: 2496–2530 = 35 batches. 2531–2536 remain UNVERIFIED — do not adopt as passed without a summary.
