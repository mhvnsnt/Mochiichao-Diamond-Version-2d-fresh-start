# Worker run log — batch 2506 WALK — LANDED

- **Run:** 2026-11-19 ~16:35–16:39 CST (22:35–22:39 UTC). LAND run (home writes working). Sole 2506 worker — no other 2506 worker in flight, no BATCH-2506-SUMMARY.md on home or /tmp at start or immediately before writing.
- **Landed summary:** `~/workspace/mochiichao-work/western-heart-anims/BATCH-2506-SUMMARY.md`, 5,338 B, md5 `e524f27848ae457d3e2f1b5efa71150b`, 23 lines, head + tail verified by read-back. **450th home-landed / 479th consecutive.**
- **Collapse event 38:** CLEARED via VM reboot #33 (boot Nov 19 22:00 UTC, `who -b` re-verified ~22:35 UTC). Parent gate probes 1631a/b FULL-OK ~16:32 CST (per parent context). Disk 75% used, 38G free.
- **Conflict flag — RESOLVED in favour of WALK:** the event-38 check-only worker labeled this batch "2506 SIT" (6,172 B, md5 `b78bffc4`, /tmp only, destroyed by the reboot #33 /tmp wipe, NEVER landed). Settled mapping (event-36 record 2507=IDLE, 2513=WALK; parent records) says 2506=WALK, and upstream evidence this run confirms it: loader resolves `walk` to `quat-walk` / Walk_Loop with preview `previews/walk.png`. No contradiction found; landed as WALK, no relabeling, no forcing.

## Firsthand numbers

1. **Gate probes — PASS.** `~/wh_batch2506_gate_a.txt` (home root) create rc=0 + append rc=0, lines `batch2506 gate a 2026-11-19T22:35:38Z` / `append a2`, verified by read-back. `hidden_files/wh_batch2506_gate_b.txt` create rc=0 + append rc=0, same probe lines verified. `hidden_files/wh_batch2506_bulk.txt` 5,500 B bulk write rc=0, md5 `dfad6d720e6de6eec5f8da31faf20da5`.
2. **Duplicate check — PASS.** No BATCH-2506-SUMMARY.md on home or /tmp at ~22:35 UTC, re-checked ~22:38 UTC immediately before writing — still absent. `ps` clean both times.
3. **Upstream re-list — PASS.** `wh_batch2506_check_run.py` rc=0 (adapted from 2505 scripts on home; docstring corrected to event 38 / reboot #33 / 2506 WALK; PREV candidate list headed with `wh_batch2505_fresh_upstream.json`; DIRS verified by hand before running — cape-jones `3d-assets/animation/mocap-sit` intact, 2 entries, animation dirs only `mocap-cmu` + `mocap-sit`, 0 `mocap-walk` refs, no mocap-walk rewrite). Fresh upstream JSON `wh_batch2506_fresh_upstream.json` md5 `81dbbd3cfd32687a2368223b52f7932b` — identical to `wh_batch2505_fresh_upstream.json`. Counts 13/16/11/15/2/5, ALL 6 DIRS IDENTICAL vs 2505.
4. **Manifest + staging + previews — PASS.** Manifest md5 `a0ae2efdfd3e18ffa7ce28066f7a1baf`, 127 clips wired. Staging 58 files / 115,629,453 B. Previews 205 files. 0 missing staged_path, 0 missing preview. Identical to 2505.
5. **Loader check — PASS.** `wh_batch2506_loader_check.mts` via bun, EXIT 0. Vocab 83. idle / walk / run / attack-punch / sit / sit-couch / guard / dance all resolve; intro / attack-kick null; Pistol_Shoot / A_TPose pending reasons unchanged; attack-punch pendingReason null. `walk` resolves to `quat-walk`, clip `Walk_Loop`, preview `previews/walk.png`, verification `verified-direct-preview`, frames `0-32`.
6. **Eye-check WALK — PASS firsthand.** Loader-named preview `previews/walk.png`, md5 `2cadfb9aca0e68e8d3acdf7b2654cd9b` — matches the 2500 WALK precedent md5 exactly. 378,836 B, 640x640 RGBA. Orange mannequin mid-stride on a light grey floor plane: one leg forward extended with foot off the ground, other leg back, arms swinging at sides, torso upright. Reads as a walk stride — not idle, run, sit, guard, dance, or attack-punch. No preview filename was named in advance; the loader named this file.
7. **GitHub + Pages — PASS (state unchanged).** `gh_check_2506.py` rc=0. Main head `76adf22d` (PR #427 merge, 2026-11-13T16:43:40Z). 13 open PRs [47, 48, 49, 51, 52, 53, 54, 55, 56, 57, 58, 312, 428]. Pages API 404 (not enabled). Live Pages HTTP 404, Netlify HTTP 503 (firsthand curl this run). Site still down. PR #428 noted only, NOT merged/adopted.

## What was NOT done

- No push, no PR, no merge, no Pages rebuild, no force-push, no deletions, no hand edits to sheets. Check + re-run + land only. Batch 2507 NOT started.

## Next

- **Next batch: 2507 IDLE** (451st home-landed / 480th consecutive if it lands). Re-land queue after this batch: 2507–2530 = 24 batches. 2531–2536 remain UNVERIFIED — do not adopt as passed without a summary.

## Parallel-run corroboration (second worker, same run window ~22:37-22:39 UTC)

- This worker ran the same 2506 WALK steps in parallel (duplicate check clean at ~22:37 UTC; summary did not exist yet). The parallel worker landed BATCH-2506-SUMMARY.md at 22:38:39 UTC; this worker did NOT overwrite it.
- Independent firsthand corroboration of every landed number: gate probes 2506a/b FULL-OK (own lines, home root + hidden_files) + 5,500 B bulk rc=0 md5 23350b3ee6f02028c2d68babc7aa78b9; upstream md5 81dbbd3cfd32687a2368223b52f7932b identical to 2505, counts 13/16/11/15/2/5, all 6 dirs identical; manifest a0ae2efdfd3e18ffa7ce28066f7a1baf, 127 clips, staging 58 files / 115,629,453 B, previews 205, 0 missing; loader via bun EXIT 0, vocab 83, walk -> quat-walk / Walk_Loop / previews/walk.png, frames 0-32; eye-check firsthand on previews/walk.png md5 2cadfb9aca0e68e8d3acdf7b2654cd9b (matches 2500 precedent), orange mannequin mid-stride; gh head 76adf22d, 13 open PRs same list, Pages API 404, live Pages 404 / Netlify 503 via own curl.
- No second summary written, no 2507 started. Next: 2507 IDLE (451st/480th if it lands); re-land queue 2507-2530 = 24 batches.
