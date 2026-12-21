# BATCH 2514 — WALK — PASS (re-run + land, collapse event 40 clearance)

- **Batch:** 2514 WALK — **458th home-landed / 487th consecutive**
- **Run:** 2026-11-19 ~20:04–20:08 CST (2026-11-20 02:04–02:08 UTC), LAND run (home writes working). Full re-run from upstream: batch 2514 was already run once as CHECK-ONLY during event 40 (summary /tmp only, per parent); that /tmp record was destroyed by the reboot #35 /tmp wipe, so it was re-run fully and landed on home. Rotation: 2513 WALK -> 2514 WALK. Check scripts adapted on home from the 2513 scripts (`wh_batch2514_check_run.py`, `wh_batch2514_loader_check.mts`, `gh_check_2510.py` reused — batch-generic; walk already in the loader's resolved-actions loop; script docstring corrected to event 40 / reboot #35 / 2514 WALK).
- **Collapse event 40:** CLEARED via VM reboot #35 (boot Nov 20 02:02 UTC, still current). Parent gate probes 2003a/b FULL-OK ~20:03 + 2004a/b FULL-OK ~20:04 + 5,500 B bulk write rc=0; worker probes 2005a/b FULL-OK this run (see below). Disk 75% used, 38G free; /tmp OK.
- **Anchor:** BATCH-2513-SUMMARY.md on home, 5,952 B, md5 `c405d233ce6bc971ad199115e88ad0f2` (verified firsthand this run).
- **Numbering note:** Settled record followed — 2513 WALK landed, next is 2514 WALK (parent settled record this run). No re-litigation of numbering or the lane-parent adjudication dispute in this run.

## Step results (all PASS, verified firsthand)

1. **Duplicate check — PASS.** No `BATCH-2514-SUMMARY.md` existed in `western-heart-anims/` or `/tmp` before this run (checked first); re-checked immediately before writing (~02:07 UTC) — still absent. No other 2514 worker running (`ps` clean). New file written by this run only.
2. **Gate probes — PASS.** `~/gate-probe-2005a.txt` (home-root) create rc=0 + append rc=0, content read back (own firsthand lines 2026-11-19 20:05 CST); `hidden_files/gate-probe-2005b.txt` create rc=0 + append rc=0; `hidden_files/wh_batch2514_bulk.txt` 5,500 B bulk write rc=0, md5 `337a07b25f52b050bb846361ad782a17`. Boot Nov 20 02:02 UTC (reboot #35) verified by `who -b`.
3. **Upstream re-list — PASS.** `hidden_files/wh_batch2514_check_run.py` rc=0. Fresh upstream JSON `hidden_files/wh_batch2514_fresh_upstream.json`, md5 `81dbbd3cfd32687a2368223b52f7932b` — identical to `wh_batch2513_fresh_upstream.json` (unchanged). Counts 13/16/11/15/2/5, ALL 6 DIRS IDENTICAL vs `wh_batch2513_fresh_upstream.json` (name/sha/size/type).
4. **Manifest + staging + previews — PASS.** Manifest `wiring-manifest.json` md5 `a0ae2efdfd3e18ffa7ce28066f7a1baf`, 127 clips wired — identical to 2513. Staging 58 files / 115,629,453 B — identical to 2513. Previews 205 files — identical to 2513. 0 missing staged_path, 0 missing preview. No differences from 2513.
5. **Loader check — PASS.** `hidden_files/wh_batch2514_loader_check.mts` via bun, EXIT 0. Vocab 83. idle / walk / run / attack-punch / sit / sit-couch / guard / dance all resolve; intro / attack-kick null; Pistol_Shoot / A_TPose pending reasons unchanged; attack-punch pendingReason null. `walk` resolves to `quat-walk`, clip `Walk_Loop`, preview `previews/walk.png`, verification `verified-direct-preview`, frames `0-32`, notes "Walk stride, one leg forward / one back."
6. **Eye-check WALK — PASS firsthand.** Loader-named `walk` preview `previews/walk.png`, md5 `2cadfb9aca0e68e8d3acdf7b2654cd9b`, 378,836 B, 640x640 RGBA. Orange mannequin render, three-quarter front view, mid-stride: one leg forward (foot off ground plane), one leg trailing back, arms relaxed at sides with slight swing, torso upright, head forward. Unambiguously walking — not idle (legs in stride, one foot off ground), not run (upright torso, no forward lean, no sprint arm pump), not sit (standing, hips high), not guard (no fists at face), not dance (no raised arm / hip step), not attack-punch (no fist extended forward).
7. **GitHub + Pages — PASS (state unchanged).** `hidden_files/gh_check_2510.py` rc=0. Main head `76adf22d` (PR #427 merge, 2026-11-13T16:43:40Z). 13 open PRs [47, 48, 49, 51, 52, 53, 54, 55, 56, 57, 58, 312, 428] — same as 2513. Pages API 404 (not enabled, same as before). Live site text-fetch per parent ~20:03: fresh-start Pages HTTP 404. **Pages/site still down.** PR #428 ("Docs: sourcing rule", Mars, 2026-11-19) noted ONLY — NOT merged, NOT adopted (conflicts with the standing no-commercial-files / no-leaked-source boundary; needs Mars's direct confirmation). No browser task started.

## What was NOT done

- No push, no PR, no merge, no Pages rebuild, no force-push, no deletions, no hand edits to sheets. Check + re-run + land only. Batch 2515 NOT started.

## Next

- **Next batch: 2515 IDLE** (459th home-landed / 488th consecutive if it lands), per the rotation recorded in BATCH-2509-SUMMARY.md line 79. Re-land queue after this batch: 2515–2530 = 16 batches. 2531–2536 remain UNVERIFIED — do not adopt as passed without a summary.
