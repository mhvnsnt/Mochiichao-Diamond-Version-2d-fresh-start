# BATCH 2500 — WALK — PASS (re-run + land, collapse event 37 clearance)

- **Batch:** 2500 WALK — **444th home-landed / 473rd consecutive**
- **Run:** 2026-11-19 ~14:37–14:40 CST (20:37–20:40 UTC), LAND run (home writes working). Full re-run from upstream: batch 2500 was already run once as CHECK-ONLY during event 37 (summary /tmp only, 5,271 B, per parent ~13:47 CST check); that /tmp record was destroyed by the reboot #32 /tmp wipe, so it was re-run fully and landed on home. Rotation: 2499 SIT -> 2500 WALK. Check scripts adapted on home from the 2499 scripts (`wh_batch2500_check_run.py`, `wh_batch2500_loader_check.mts`, `gh_check_2500.py` copied + adapted; walk added to the loader's resolved-actions loop). DIRS line verified by hand before running (cape-jones sit dir `3d-assets/animation/mocap-sit` intact, no mocap-walk rewrite — the 2500 lesson).
- **Collapse event 37:** CLEARED via VM reboot #32 (boot Nov 19 20:11 UTC, still current). Parent gate probes FULL-OK ~14:37 CST; worker probes 2500a/b FULL-OK this run (see below). Disk 76% used, 37G free; /tmp 2% used.

## Step results (all PASS, verified firsthand)

1. **Duplicate check — PASS.** No `BATCH-2500-SUMMARY.md` existed in `western-heart-anims/` or `/tmp` before this run (checked first); re-checked immediately before writing (~20:39 UTC) — still absent. New file written by this run only.
2. **Gate probes — PASS.** `hidden_files/worker-probe-2500a.txt` create rc=0 + append rc=0; `western-heart-anims/worker-probe-2500b.txt` create rc=0 + append rc=0. Both tails verified by read-back (own firsthand lines 2026-11-19T20:37:50Z).
3. **Upstream re-list — PASS.** `hidden_files/wh_batch2500_check_run.py` rc=0. Fresh upstream JSON `hidden_files/wh_batch2500_fresh_upstream.json`, md5 `81dbbd3cfd32687a2368223b52f7932b` — identical to `wh_batch2499_fresh_upstream.json` (unchanged). Counts 13/16/11/15/2/5, ALL 6 DIRS IDENTICAL vs `wh_batch2499_fresh_upstream.json` (name/sha/size/type).
4. **Manifest + staging + previews — PASS.** Manifest `wiring-manifest.json` md5 `a0ae2efdfd3e18ffa7ce28066f7a1baf`, 127 clips wired — identical to 2499. Staging 58 files / 115,629,453 B — identical to 2499. Previews 205 files — identical to 2499. 0 missing staged_path, 0 missing preview. No differences from 2499.
5. **Loader check — PASS.** `hidden_files/wh_batch2500_loader_check.mts` via bun, EXIT 0. Vocab 83. idle / walk / attack-punch / sit / sit-couch / guard / dance all resolve; intro / attack-kick null; Pistol_Shoot / A_TPose pending reasons unchanged; attack-punch pendingReason null. `walk` resolves to `quat-walk`, clip `Walk_Loop`, preview `previews/walk.png`, verification `verified-direct-preview`, frames `0-32`, notes "Walk stride, one leg forward / one back."
6. **Eye-check WALK — PASS firsthand.** Loader-named `walk` preview `previews/walk.png`, md5 `2cadfb9aca0e68e8d3acdf7b2654cd9b`, 378,836 B, 640x640 RGBA. Orange mannequin figure mid-stride on a light grey floor plane: one leg forward extended with the foot off the ground plane, one leg trailing back with the foot lifted, arms swinging at the sides (one forward, one back), torso upright, head slightly bowed. Unambiguously walking — not idle (legs split in stride, feet off the ground), not run (no deep lean, no tucked airborne pose), not sit (standing, hips high), not guard (no fists raised), not dance (no raised arm or hip step), not attack-punch (no fist extended).
7. **GitHub + Pages — PASS (state unchanged).** `hidden_files/gh_check_2500.py` rc=0. Main head `76adf22d` (PR #427 merge, 2026-11-13T16:43:40Z). 13 open PRs [47, 48, 49, 51, 52, 53, 54, 55, 56, 57, 58, 312, 428] — same as 2499. Pages API 404 (not enabled, same as before). Live site text-fetch only: fresh-start Pages HTTP 404, Netlify mochiichao-fresh-start.netlify.app HTTP 503 (paused/usage-exceeded, same as before). **Pages/site still down.** PR #428 ("Docs: sourcing rule", Mars, 2026-11-19) noted ONLY — NOT merged, NOT adopted (conflicts with the standing no-commercial-files / no-leaked-source boundary; needs Mars's direct confirmation). No browser task started.

## What was NOT done

- No push, no PR, no merge, no Pages rebuild, no force-push, no deletions, no hand edits to sheets. Check + re-run + land only. Batch 2501 NOT started.

## Next

- **Next batch: 2501 IDLE** (445th home-landed / 474th consecutive if it lands). Re-land queue after this batch: 2501–2530 = 30 batches. 2531–2536 remain UNVERIFIED — do not adopt as passed without a summary.
