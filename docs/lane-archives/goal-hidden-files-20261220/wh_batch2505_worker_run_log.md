# Worker run log — batch 2505 GUARD — LANDED

- **Run:** 2026-11-19 ~16:27–16:30 CST (22:27–22:30 UTC). LAND run (home writes working). Sole 2505 worker — no other 2505 worker in flight, no BATCH-2505-SUMMARY.md on home or /tmp at start or immediately before writing.
- **Landed summary:** `~/workspace/mochiichao-work/western-heart-anims/BATCH-2505-SUMMARY.md`, 5,188 B, md5 `7eb212ad01359a9b954ef165e8746b38`, 23 lines, head + tail verified by read-back. **449th home-landed / 478th consecutive.**
- **Collapse event 38:** CLEARED via VM reboot #33 (boot Nov 19 22:00 UTC, `who -b` re-verified ~22:27 UTC). Parent gate probes 1625a/b FULL-OK ~16:25 CST (per parent context). Disk 76% used, 37G free; /tmp 1% used.

## Firsthand numbers

1. **Gate probes — PASS.** `~/wh_batch2505_gate_a.txt` (home root) create rc=0 + append rc=0, lines `wh_batch2505_gate_probe 2026-11-19T22:27:22Z attempt-1` / `append-line-2505a ...`, verified by read-back. `hidden_files/wh_batch2505_gate_b.txt` create rc=0 + append rc=0, same probe lines verified. `hidden_files/wh_batch2505_bulk.txt` 5,500 B bulk write rc=0, md5 `2360ccbf07fcd4992bdb3ab8f7d78cd0`.
2. **Duplicate check — PASS.** No BATCH-2505-SUMMARY.md on home or /tmp at ~22:27 UTC, re-checked ~22:29 UTC immediately before writing — still absent. `ps` clean both times.
3. **Upstream re-list — PASS.** `wh_batch2505_check_run.py` rc=0 (adapted from 2504 scripts on home; docstring corrected to event 38 / reboot #33 / 2505 GUARD; DIRS verified by hand before running — cape-jones `3d-assets/animation/mocap-sit` intact, 2 entries, animation dirs only `mocap-cmu` + `mocap-sit`, no mocap-walk rewrite). Fresh upstream JSON `wh_batch2505_fresh_upstream.json` md5 `81dbbd3cfd32687a2368223b52f7932b` — identical to `wh_batch2504_fresh_upstream.json`. Counts 13/16/11/15/2/5, ALL 6 DIRS IDENTICAL vs 2504.
4. **Manifest + staging + previews — PASS.** Manifest md5 `a0ae2efdfd3e18ffa7ce28066f7a1baf`, 127 clips wired. Staging 58 files / 115,629,453 B. Previews 205 files. 0 missing staged_path, 0 missing preview. Identical to 2504.
5. **Loader check — PASS.** `wh_batch2505_loader_check.mts` via bun, EXIT 0. Vocab 83. idle / walk / run / attack-punch / sit / sit-couch / guard / dance all resolve; intro / attack-kick null; Pistol_Shoot / A_TPose pending reasons unchanged; attack-punch pendingReason null. `guard` resolves to `cmu-guard-13-17`, clip `13_17 (Boxing) TRIMMED guard hold`, preview `previews/b2-guard-1317-3236.png`, verification `verified-direct-preview`, frames `3176-3296 TRIM (preview 3236)`.
6. **Eye-check GUARD — PASS firsthand.** Loader-named preview `previews/b2-guard-1317-3236.png`, md5 `572dbcce1e9e95ced921fd38a9800822` — matches the 2498 GUARD precedent md5 exactly. 343,278 B, 640x640 RGBA. Grey joint-render stick figure on dark background over light grey floor plane: feet planted wide apart, one leg forward, knees slightly bent, torso upright, both forearms/fists raised in front of face/chest in a boxing guard. Reads as a guard hold — not idle, walk, run, sit, dance, or attack-punch. No preview filename was named in advance; the loader named this file.
7. **GitHub + Pages — PASS (state unchanged).** `gh_check_2505.py` rc=0. Main head `76adf22d` (PR #427 merge, 2026-11-13T16:43:40Z). 13 open PRs [47, 48, 49, 51, 52, 53, 54, 55, 56, 57, 58, 312, 428]. Pages API 404 (not enabled). Live Pages HTTP 404, Netlify HTTP 503. Site still down. PR #428 noted only, NOT merged/adopted.

## What was NOT done

- No push, no PR, no merge, no Pages rebuild, no force-push, no deletions, no hand edits to sheets. Check + re-run + land only. Batch 2506 NOT started.

## Next

- **Next batch: 2506 WALK** (450th home-landed / 479th consecutive if it lands). Re-land queue after this batch: 2506–2530 = 25 batches. 2531–2536 remain UNVERIFIED — do not adopt as passed without a summary.
