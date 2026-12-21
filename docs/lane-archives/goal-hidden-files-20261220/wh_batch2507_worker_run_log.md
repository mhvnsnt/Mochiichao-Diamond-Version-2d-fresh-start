# Worker run log — batch 2507 IDLE — LANDED

- **Run:** 2026-11-19 ~16:42–16:45 CST (22:42–22:45 UTC). LAND run (home writes working). Sole 2507 worker — no other 2507 worker in flight, no BATCH-2507-SUMMARY.md on home or /tmp at start or immediately before writing.
- **Landed summary:** `~/workspace/mochiichao-work/western-heart-anims/BATCH-2507-SUMMARY.md`, 5,406 B, md5 `17c583454f8e65acd23671c56e087ec1`, 23 lines, head + tail verified by read-back. **451st home-landed / 480th consecutive.**
- **Collapse event 38:** CLEARED via VM reboot #33 (boot Nov 19 22:00 UTC, `who -b` re-verified ~22:43–22:45 UTC). Parent gate probes 1641a/b FULL-OK ~16:41 CST (per parent context). Disk 75% used, 38G free.
- **Conflict flag — RESOLVED in favour of IDLE:** the event-38 check-only worker record was /tmp-only (md5 `16710260`), destroyed by the reboot #33 /tmp wipe, NEVER landed. A 15:37 event-38 animation run labeled a check "2507 WALK" — REJECTED as a mislabel (settled mapping: 2507 = IDLE, event 36 + MEMORY.md event 38 + parent records). Upstream evidence this run confirms IDLE: loader resolves `idle` to `quat-idle` / Idle_Loop with preview `previews/idle.png`, while `walk` remains a separate clip (`quat-walk` / Walk_Loop). No contradiction found; landed as IDLE, no relabeling, no forcing.

## Firsthand numbers

1. **Gate probes — PASS.** `~/wh_batch2507_gate_a.txt` (home root) create rc=0 + append rc=0, lines `batch2507 gate a 2026-11-19T22:42:00Z` / `append a2`, verified by read-back. `hidden_files/wh_batch2507_gate_b.txt` create rc=0 + append rc=0, same probe lines verified. `hidden_files/wh_batch2507_bulk.txt` 5,500 B bulk write rc=0, md5 `23350b3ee6f02028c2d68babc7aa78b9`.
2. **Duplicate check — PASS.** No BATCH-2507-SUMMARY.md on home or /tmp at ~22:43 UTC, re-checked ~22:44 UTC immediately before writing — still absent. `ps` clean both times.
3. **Upstream re-list — PASS.** `wh_batch2507_check_run.py` rc=0 (adapted from 2506 scripts on home; docstring corrected to event 38 / reboot #33 / 2507 IDLE; PREV candidate list headed with `wh_batch2506_fresh_upstream.json`). Fresh upstream JSON `wh_batch2507_fresh_upstream.json` md5 `81dbbd3cfd32687a2368223b52f7932b` — identical to `wh_batch2506_fresh_upstream.json`. Counts 13/16/11/15/2/5, ALL 6 DIRS IDENTICAL vs 2506.
4. **Manifest + staging + previews — PASS.** Manifest md5 `a0ae2efdfd3e18ffa7ce28066f7a1baf`, 127 clips wired. Staging 58 files / 115,629,453 B. Previews 205 files. 0 missing staged_path, 0 missing preview. Identical to 2506.
5. **Loader check — PASS.** `wh_batch2507_loader_check.mts` via bun, EXIT 0. Vocab 83. idle / walk / run / attack-punch / sit / sit-couch / guard / dance all resolve; intro / attack-kick null; Pistol_Shoot / A_TPose pending reasons unchanged; attack-punch pendingReason null. `idle` resolves to `quat-idle`, clip `Idle_Loop`, preview `previews/idle.png`, verification `verified-direct-preview`, frames `0-60`.
6. **Eye-check IDLE — PASS firsthand.** Loader-named preview `previews/idle.png`, md5 `7805f8f2dfd9ce1098ca8c436e633457` — matches the 2501 IDLE precedent md5 exactly (landed BATCH-2501-SUMMARY.md, 22:06 UTC, 445th/474th). 379,394 B, 640x640 RGBA. Orange mannequin standing upright on a light grey floor plane: both feet planted on the ground plane, arms hanging relaxed at the sides with hands loosely curled near the thighs, torso upright, head slightly bowed. Reads as a standing idle — not walk, run, sit, guard, dance, or attack-punch. No preview filename was named in advance; the loader named this file.
7. **GitHub + Pages — PASS (state unchanged).** `gh_check_2507.py` rc=0. Main head `76adf22d` (PR #427 merge, 2026-11-13T16:43:40Z). 13 open PRs [47, 48, 49, 51, 52, 53, 54, 55, 56, 57, 58, 312, 428]. Pages API 404 (not enabled). Live Pages HTTP 404, Netlify HTTP 503 (firsthand curl this run). Site still down — separate lane issue, not this batch. PR #428 noted only, NOT merged/adopted.

## What was NOT done

- No push, no PR, no merge, no Pages rebuild, no force-push, no deletions, no hand edits to sheets. Check + re-run + land only. Batch 2508 NOT started.

## Next

- **Next batch: 2508 RUN** (452nd home-landed / 481st consecutive if it lands). Re-land queue after this batch: 2508–2530 = 23 batches. 2531–2536 remain UNVERIFIED — do not adopt as passed without a summary.
