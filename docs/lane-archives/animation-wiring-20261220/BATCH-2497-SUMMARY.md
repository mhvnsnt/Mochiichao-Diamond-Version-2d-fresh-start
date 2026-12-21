# BATCH 2497 — DANCE — PASS (re-run + land, collapse event 37 clearance)

- **Batch:** 2497 DANCE — **441st home-landed / 470th consecutive**
- **Run:** 2026-11-19 ~14:15–14:17 CST (20:15–20:17 UTC), LAND run (home writes working). Re-run from upstream: batch 2497's /tmp check-only record was destroyed by the reboot #32 /tmp wipe, so it was re-run fully and landed on home. Rotation: 2496 ATTACK-PUNCH -> 2497 DANCE. Check scripts adapted on home from the 2496 scripts (`wh_batch2497_check_run.py`, `wh_batch2497_loader_check.mts` copied + adapted; `gh_check_2497.py` pre-authored by the parent run, used as-is). DIRS line verified by hand before running (mocap-sit intact, no mocap-walk rewrite).
- **Collapse event 37:** CLEARED via VM reboot #32 (boot Nov 19 20:11 UTC, still current). Parent gate probes 1413a/b FULL-OK ~14:13–14:14 CST; worker probes 2497a/b FULL-OK this run (see below). Disk 76% used, 37G free.

## Step results (all PASS, verified firsthand)

1. **Duplicate check — PASS.** No `BATCH-2497-SUMMARY.md` existed in `western-heart-anims/` or `/tmp` before this run (checked first); re-checked immediately before writing — still absent. New file written by this run only.
2. **Gate probes — PASS.** `hidden_files/worker-probe-2497a.txt` create rc=0 + append rc=0; `western-heart-anims/worker-probe-2497b.txt` create rc=0 + append rc=0. Both tails verified by read-back.
3. **Upstream re-list — PASS.** `hidden_files/wh_batch2497_check_run.py` rc=0. Fresh upstream JSON `hidden_files/wh_batch2497_fresh_upstream.json`, md5 `81dbbd3cfd32687a2368223b52f7932b` — byte-identical to `wh_batch2496_fresh_upstream.json` (unchanged). Counts 13/16/11/15/2/5, ALL 6 DIRS IDENTICAL vs `wh_batch2496_fresh_upstream.json` (name/sha/size/type).
4. **Manifest + staging + previews — PASS.** Manifest `wiring-manifest.json` md5 `a0ae2efdfd3e18ffa7ce28066f7a1baf`, 127 clips wired — identical to 2496. Staging 58 files / 115,629,453 B (staging 41 / staging-ual2 2 / staging-cape-jones 15) — identical to 2496. Previews 205 files — identical to 2496. 0 missing staged_path, 0 missing preview. No differences from 2496.
5. **Loader check — PASS.** `hidden_files/wh_batch2497_loader_check.mts` via bun, EXIT 0. Vocab 83. idle / attack-punch / sit-couch / guard / dance all resolve; intro / attack-kick null; Pistol_Shoot / A_TPose pending reasons unchanged; attack-punch pendingReason null. `dance` resolves to `cmu-dance-lambada`, clip `cmu_55_02_lambada_loop`, preview `previews/b2-dance-lambada-36.png`, verification `verified-direct-preview`. Identical to 2496.
6. **Eye-check DANCE — PASS firsthand.** `previews/b2-dance-lambada-36.png`, md5 `8605a798974b15b0f1d8233aeb517660` — matches the expected md5 exactly. 337,824 B, 640x640 RGBA. Grey joint-render stick figure on a dark background over a light grey floor plane: one arm raised high overhead, the other arm extended out to the side, torso tilted, legs in a stepping pose with one foot lifted off the ground. Clearly a dance step — not idle (arms not relaxed at sides, torso not upright-neutral), not walk (no stride, one arm overhead), not run (no airborne stride or forward lean), not sit (standing, no seated hold), not guard (no fists up at face), not attack (no punch/kick extension). Loader resolves action `dance` (cmu-dance-lambada, cmu_55_02_lambada_loop, preview `previews/b2-dance-lambada-36.png`).
7. **GitHub + Pages — PASS (state nearly unchanged).** `hidden_files/gh_check_2497.py` rc=0. Main head `76adf22d` (PR #427 merge, 2026-11-13T16:43:40Z). 13 open PRs [47, 48, 49, 51, 52, 53, 54, 55, 56, 57, 58, 312, 428] — one more than 2496: PR #428 is newly open since the 2496 check. Pages API 404 (not enabled, same as before). Live site text-fetch only: fresh-start Pages HTTP 404, Netlify mochiichao-fresh-start.netlify.app HTTP 503 (paused/usage-exceeded, same as before). **Pages/site still down.** No browser task started.

## What was NOT done

- No push, no PR, no merge, no Pages rebuild, no force-push, no deletions, no hand edits to sheets. Check + re-run + land only. Batch 2498 NOT started.

## Next

- **Next batch: 2498 GUARD** (442nd home-landed / 471st consecutive if it lands). Re-land queue after this batch: 2498–2530 = 33 batches. 2531–2536 remain UNVERIFIED — do not adopt as passed without a summary.
