# BATCH 2496 — ATTACK-PUNCH — PASS (re-run + land, collapse event 36 clearance)

- **Batch:** 2496 ATTACK-PUNCH — **440th home-landed / 469th consecutive**
- **Run:** 2026-11-19 ~13:20 CST (19:20 UTC), LAND run (home writes working). Re-run from upstream: batch 2496's /tmp check-only record was destroyed by the reboot #31 /tmp wipe, so it was re-run fully and landed on home. Rotation: 2495 RUN -> 2496 ATTACK-PUNCH. Check scripts were pre-authored by the parent run ~13:17 CST and used as-is (`wh_batch2496_check_run.py`, `wh_batch2496_loader_check.mts`, `gh_check_2496.py`); no fresh copies were made and the pre-authored files were not overwritten.
- **Collapse event 36:** CLEARED via VM reboot #31 (boot Nov 19 18:02 UTC, still current). Attempt-33 gate OPEN — worker probes 2496a/b FULL-OK this run (see below). Disk 76% used, 37G free.

## Step results (all PASS, verified firsthand)

1. **Duplicate check — PASS.** No `BATCH-2496-SUMMARY.md` existed in `western-heart-anims/` before this run (checked first); no parallel worker had landed it. New file written by this run only.
2. **Gate probes — PASS.** `hidden_files/worker-probe-2496a.txt` create rc=0 + append rc=0; `western-heart-anims/worker-probe-2496b.txt` create rc=0 + append rc=0. Both tails verified by read-back.
3. **Upstream re-list — PASS.** `hidden_files/wh_batch2496_check_run.py` rc=0. Fresh upstream JSON `hidden_files/wh_batch2496_fresh_upstream.json`, md5 `81dbbd3cfd32687a2368223b52f7932b` — byte-identical to `wh_batch2495_fresh_upstream.json` (unchanged). Counts 13/16/11/15/2/5, ALL 6 DIRS IDENTICAL vs `wh_batch2494_fresh_upstream.json` (name/sha/size/type).
4. **Manifest + staging + previews — PASS.** Manifest `wiring-manifest.json` md5 `a0ae2efdfd3e18ffa7ce28066f7a1baf`, 127 clips wired — identical to 2495. Staging 58 files / 115,629,453 B (staging 41 / staging-ual2 2 / staging-cape-jones 15) — identical to 2495. Previews 205 files — identical to 2495. 0 missing staged_path, 0 missing preview. No differences from 2495.
5. **Loader check — PASS.** `hidden_files/wh_batch2496_loader_check.mts` via bun, EXIT 0. Vocab 83. idle / attack-punch / sit-couch / guard / dance all resolve; intro / attack-kick null; Pistol_Shoot / A_TPose pending reasons unchanged; attack-punch pendingReason null. `attack-punch` resolves to `quat-attack-punch`, clip `Punch_Jab`, preview `previews/attack-punch-quaternius.png`, verification `verified-direct-preview`. Identical to 2495.
6. **Eye-check ATTACK-PUNCH — PASS firsthand.** `previews/attack-punch-quaternius.png`, md5 `9060908c6e8981d004c52834b6462d5e` — matches the expected md5 exactly. 378,725 B, 640x640 RGBA. Orange/gold mannequin in a boxing stance, three-quarter front view: both fists raised up at face/chest height, one fist slightly forward (the jab), elbows bent, knees bent in a crouch, weight forward, one foot slightly forward. Clearly an attack-punch (boxing jab/guard) — not idle (fists not relaxed at sides, stance not upright), not walk (no stride), not run (no airborne stride or forward lean), not guard-hold (one fist extended forward in a jab), not dance, not sit. Loader resolves action `attack-punch` (quat-attack-punch, Punch_Jab, preview `previews/attack-punch-quaternius.png`).
7. **GitHub + Pages — PASS (state unchanged).** `hidden_files/gh_check_2496.py` rc=0. Main head `76adf22d` (PR #427 merge, 2026-11-13T16:43:40Z). 12 open PRs [47, 48, 49, 51, 52, 53, 54, 55, 56, 57, 58, 312]. Pages API 404 (not enabled, same as before). Live site text-fetch (mochiichao-fresh-start.netlify.app) returned HTTP 503 after 3 attempts — paused/usage-exceeded, same as the parent's ~13:13 live-browser check (which read 404). **Pages/site still down.** No browser task started; no repeat fetch attempted.

## What was NOT done

- No push, no PR, no merge, no Pages rebuild, no force-push, no deletions, no hand edits to sheets. Check + re-run + land only. Batch 2497 NOT started.

## Next

- **Next batch: 2497 DANCE** (441st home-landed / 470th consecutive if it lands). Re-land queue after this batch: 2497–2530 = 34 batches. 2531–2536 remain UNVERIFIED — do not adopt as passed without a summary.
