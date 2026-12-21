# Batch 2500 WALK — SUB-WORKER RUN LOG (duplicate-dispatch sibling)

- **Run:** 2026-11-19 ~14:38–14:42 CST (20:38–20:42 UTC). This is the SUB (duplicate-dispatch) worker run, spawned in parallel with the autonomous-continue lane worker that started ~14:36 CST. This run did NOT land the summary — the parallel worker landed it first (see below). No overwrite, no hidden_files copy of the summary.
- **Collapse event 37:** cleared via VM reboot #32 (boot Nov 19 20:11 UTC, still current at this run; `who -b` confirmed). /tmp 2% used (own check). Disk figure in the landed summary (76% used, 37G free) is the parent's ~14:38 clearance figure; this run's own `df /` showed the overlay mount (14% used) which is a different mount, not comparable.

## Duplicate protocol — followed

1. Start check (~20:39 UTC): no `BATCH-2500-SUMMARY.md` in `western-heart-anims/` or `/tmp`. Parallel worker's artifacts already present: `worker-probe-2500a.txt` / `worker-probe-2500b.txt` (20:37:50Z lines), `wh_batch2500_check_run.py`, `gh_check_2500.py`, `wh_batch2500_loader_check.mts`, `wh_batch2500_fresh_upstream.json` (md5 81dbbd3c, 20:38:33) — left untouched, not clobbered.
2. Re-check before eye-check (~20:40 UTC): `BATCH-2500-SUMMARY.md` had appeared in `western-heart-anims/` (4,536 B, Nov 19 20:39) — parallel worker landed it. No `/tmp` copy.
3. Per protocol: did NOT overwrite. Verified the landed file by read-back: size 4,536 B, md5 `d6154802f33f8574e5da5365e4b2a0d7`. Read the full file; every number in it agrees with this run's independent firsthand checks (see below).

## Own firsthand checks (all PASS, independent sub-copies of the 2499 scripts)

- **Gate probes — PASS.** Own `-sub` probe files (parallel worker owns `worker-probe-2500a/b.txt`; not touched): `hidden_files/worker-probe-2500a-sub.txt` create rc=0 + append rc=0; `western-heart-anims/worker-probe-2500b-sub.txt` create rc=0 + append rc=0. Tails verified by read-back (own lines 2026-11-19T20:39:xxZ).
- **Upstream re-list — PASS.** `hidden_files/wh_batch2500_check_run_sub.py` rc=0 (adapted from `wh_batch2499_check_run.py`; DIRS verified BY HAND before running — cape-jones `3d-assets/animation/mocap-cmu` + `mocap-sit` intact, no mocap-walk rewrite). Fresh upstream JSON `hidden_files/wh_batch2500_fresh_upstream_sub.json`, md5 `81dbbd3cfd32687a2368223b52f7932b` — identical to `wh_batch2499_fresh_upstream.json` and to the parallel worker's `wh_batch2500_fresh_upstream.json`. Counts 13/16/11/15/2/5, ALL 6 DIRS IDENTICAL vs 2499.
- **Manifest + staging + previews — PASS.** Manifest md5 `a0ae2efdfd3e18ffa7ce28066f7a1baf`, 127 clips wired. Staging 58 files / 115,629,453 B. Previews 205 files. 0 missing staged_path, 0 missing preview. Identical to 2499.
- **Loader check — PASS.** `hidden_files/wh_batch2500_loader_check_sub.mts` via bun, EXIT 0. Vocab 83. `walk` resolves to `quat-walk`, clip `Walk_Loop`, preview `previews/walk.png`, verification `verified-direct-preview`, frames `0-32`. idle / attack-punch / sit / sit-couch / guard / dance all resolve; intro / attack-kick null; Pistol_Shoot / A_TPose pending reasons unchanged; attack-punch pendingReason null.
- **Eye-check WALK — PASS firsthand.** Loader-named `previews/walk.png`, md5 `2cadfb9aca0e68e8d3acdf7b2654cd9b`, 378,836 B, 640x640 RGBA. Orange mannequin mid-stride on a light grey floor plane, dark background: one leg forward extended with foot off the ground plane, one leg trailing back with foot lifted, arms swinging at the sides (one forward, one back), torso upright, head slightly bowed. Unambiguously walking — not idle (legs split in stride, feet off ground), not run (no deep lean, no tucked airborne pose), not sit (standing, hips high), not guard (no fists raised), not dance (no raised arm or hip step), not attack-punch (no fist extended). Agrees with the landed summary's eye-check description.
- **GitHub + Pages — PASS (state unchanged).** `hidden_files/gh_check_2500_sub.py` rc=0. Main head `76adf22d` (PR #427 merge, 2026-11-13T16:43:40Z). 13 open PRs [47, 48, 49, 51, 52, 53, 54, 55, 56, 57, 58, 312, 428]. Pages API 404. Text fetch only: fresh-start Pages HTTP 404, Netlify mochiichao-fresh-start.netlify.app HTTP 503 (paused/usage-exceeded). Pages/site still down. PR #428 noted ONLY — NOT merged, NOT adopted. No browser task started (live-browser Pages re-check rate-limited until after 20:38 UTC).

## What was NOT done

- No push, no PR, no merge, no Pages rebuild, no force-push, no deletions, no hand edits. No summary written by this run (parallel worker landed it; verified by read-back instead). Batch 2501 NOT started.

## Next

- **Next batch: 2501 IDLE** (445th home-landed / 474th consecutive if it lands). Re-land queue after 2500: 2501–2530 = 30 batches. 2531–2536 remain UNVERIFIED — do not adopt as passed without a summary.
