# Worker run log — batch 2506 SIT (chain 2506) — LANDED

- **Run:** 2026-11-19 ~18:06–18:09 CST (00:06–00:09 UTC). RE-RUN + LAND. Sole 2506 SIT worker — no other 2506 SIT worker in flight, no BATCH-2506-SUMMARY-SIT.md on home at start or immediately before writing.
- **Landed summary:** `~/workspace/mochiichao-work/western-heart-anims/BATCH-2506-SUMMARY-SIT.md`, 8,219 B, md5 `ec664e665e1fc0e617a7d6224d5f47bf`, 85 lines, head + tail verified by read-back. **450th home-landed / 479th consecutive (chain 2506 SIT, per parent adjudication ~18:05 CST).**
- **Non-clobbering:** BATCH-2506-SUMMARY.md (WALK check, chain 2507 WALK) NOT overwritten — still 5,338 B, md5 `e524f27848ae457d3e2f1b5efa71150b`, mtime Nov 19 22:38 UTC. Anchor BATCH-2509-SUMMARY.md untouched (5,928 B, md5 `0e45248760b5823295d3a5d5cf4ac5ca`).
- **Collapse event 39:** ENDED ~18:00 CST via VM reboot #34 (boot Nov 20 00:00 UTC, `who -b` re-verified this run). Parent gate probes 1803a/b FULL-OK ~18:05 CST + 6,400 B bulk rc=0 (parent-bulk-1803.txt, md5 `8ace8c9c`). Reboot #34 /tmp wipe destroyed ALL event-39 check-only records — this run is a fresh re-run from upstream, NOT a copy-back.
- **Adjudication applied (parent, ~18:05 CST):** anchor cycle 2500 WALK, 2501 IDLE, 2502 RUN, 2503 ATTACK-PUNCH, 2504 DANCE, 2505 GUARD determines chain 2506 SIT. File-2506 WALK stands as chain 2507 WALK; files 2507/2508/2509 hold checks for chain positions +1 (2508 IDLE / 2509 RUN / 2510 ATTACK-PUNCH). The 17:42 NEXT list (2517 DANCE / 2518 GUARD) is SUPERSEDED. Do NOT dispatch or land 2510 DANCE. The lane parent's 16:50 rejection of the +1 renumbering is a noted OPEN DISPUTE — not re-litigated in this run.

## Firsthand numbers

1. **Gate probes — PASS.** `~/wh_batch2506sit_gate_a.txt` (home root) create rc=0 + append rc=0, lines `batch2506sit gate a 2026-11-20T00:06:00Z` / `append a2`, verified by read-back. `hidden_files/wh_batch2506sit_gate_b.txt` create rc=0 + append rc=0, same probe lines verified. `hidden_files/wh_batch2506sit_bulk.txt` 5,500 B bulk write rc=0, md5 `f617b18ba0c95212e52eae296ba2e3c3`.
2. **Duplicate check — PASS.** No BATCH-2506-SUMMARY-SIT.md on home at ~00:06 UTC, re-checked ~00:08 UTC immediately before writing — still absent.
3. **Upstream re-list — PASS.** `wh_batch2506sit_check_run.py` rc=0 (adapted from the 2506 WALK script; docstring corrected to event 39 / reboot #34 / 2506 SIT; PREV head `wh_batch2509_fresh_upstream.json`). Fresh upstream JSON `wh_batch2506sit_fresh_upstream.json` md5 `81dbbd3cfd32687a2368223b52f7932b` — matches expected `81dbbd3c`. Counts 13/16/11/15/2/5, ALL 6 DIRS IDENTICAL vs 2509 anchor.
4. **Manifest + staging + previews — PASS.** Manifest md5 `a0ae2efdfd3e18ffa7ce28066f7a1baf`, 127 clips wired. Staging 58 files / 115,629,453 B. Previews 205 files. 0 missing staged_path, 0 missing preview. Identical to 2509.
5. **Loader check — PASS.** `wh_batch2506sit_loader_check.mts` via bun, EXIT 0. Vocab 83. idle / walk / run / attack-punch / sit / sit-couch / guard / dance all resolve; intro / attack-kick null; Pistol_Shoot / A_TPose pending reasons unchanged; attack-punch pendingReason null. `sit` resolves to `quat-sit`, clip `Sitting_Idle_Loop`, preview `previews/sit.png`, verification `verified-direct-preview`, frames `0-40`.
6. **Eye-check SIT — PASS firsthand.** Loader-named preview `previews/sit.png`, md5 `e2b5b39e92410ad78d3176a8ed98d044` — matches the event-37 check-only record md5 exactly. 391,031 B, 640x640 RGBA. Orange mannequin seated on a light grey floor plane: knees bent, feet flat on the floor, hands resting on thighs, torso upright, head slightly bowed. Reads as a seated pose — not idle, walk, run, guard, dance, or attack-punch. No preview filename was named in advance; the loader named this file. Cross-check: sit-couch preview `previews/b6-sitcouch-11315-106-side.png` md5 `3019183259b893c27bd6a7673acab420` — matches the 2499 SIT record (`30191832`) exactly.
7. **GitHub + Pages — PASS (state unchanged).** `gh_check_2506sit.py` rc=0. Main head `76adf22d` (PR #427 merge, 2026-11-13T16:43:40Z). 13 open PRs [47, 48, 49, 51, 52, 53, 54, 55, 56, 57, 58, 312, 428]. Pages API 404 (not enabled). Live Pages HTTP 404 (curl firsthand this run). Site still down. PR #428 noted only, NOT merged/adopted.

## What was NOT done

- No push, no PR, no merge, no Pages rebuild, no force-push, no deletions, no hand edits to sheets. Check + re-run + land only. Batch 2511 NOT started. No file-2506/2507/2508/2509 summary rewritten.

## Next

- **Next OPEN chain position: 2511 DANCE** (2507 WALK / 2508 IDLE / 2509 RUN / 2510 ATTACK-PUNCH already hold checks as files 2506–2509). Re-land queue after this batch: chain 2511–2530 positions. 2531–2536 remain UNVERIFIED — do not adopt as passed without a summary.
