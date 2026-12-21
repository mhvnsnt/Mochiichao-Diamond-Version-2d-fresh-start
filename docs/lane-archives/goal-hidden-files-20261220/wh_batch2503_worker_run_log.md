# Worker run log — batch 2503 ATTACK-PUNCH (re-run + land)

- **Run:** 2026-11-19 ~16:14–16:17 CST (22:14–22:17 UTC). Worker: autonomous-continue lane, batch 2503.
- **Result:** PASS, LANDED on home — `western-heart-anims/BATCH-2503-SUMMARY.md`, 5,058 B, md5 `7c43ee3ce8d32d9b615a8de930f66344`, verified by read-back. **447th home-landed / 476th consecutive.**
- **Context:** Collapse event 38 CLEARED via VM reboot #33 (boot Nov 19 22:00 UTC, still current — `who -b` re-verified ~22:16 UTC). Parent gate probes 1608a FULL-OK ~16:12 CST. Event-38 check-only /tmp record for 2503 destroyed by the reboot #33 /tmp wipe — this was a FRESH RE-RUN from upstream, NOT a copy. Anchor 2502 still landed: 4,777 B, md5 `699dc9b62700cead70f4b9a16b4b63fa`.

## Firsthand numbers

1. **Duplicate check — PASS.** No `BATCH-2503-SUMMARY.md` on home or in /tmp before the run; `ps` showed no other 2503 worker. Re-checked immediately before writing (~22:16 UTC) — still absent.
2. **Gate probes — PASS (FULL-OK).** `hidden_files/wh_batch2503_gate_a.txt` create rc=0 + append rc=0, tails read back. `hidden_files/wh_batch2503_bulk.txt` 5,500 B bulk write rc=0, md5 `351f583d8674b0df7b7270dff3309d94`. (First bulk attempt wrote 4,950 B — the 9-char fill string; re-wrote with a 10-char string to hit exactly 5,500 B.)
3. **Scripts adapted on home** from the 2502 versions: `wh_batch2503_check_run.py`, `wh_batch2503_loader_check.mts`, `gh_check_2503.py`. Docstring corrected to event 38 / reboot #33 / 2503 ATTACK-PUNCH.
4. **DIRS hand-check (2500 lesson) — PASS.** cape-jones `3d-assets/animation/mocap-sit`: 2 entries, IDENTICAL vs 2502's fresh upstream. Animation dirs only `mocap-cmu` + `mocap-sit` — no mocap-walk rewrite.
5. **Upstream re-list — PASS.** `wh_batch2503_check_run.py` rc=0. Fresh upstream `hidden_files/wh_batch2503_fresh_upstream.json`, md5 `81dbbd3cfd32687a2368223b52f7932b` (matches expected). Counts 13/16/11/15/2/5. ALL 6 DIRS IDENTICAL vs `wh_batch2502_fresh_upstream.json`.
6. **Manifest/staging/previews — PASS.** Manifest md5 `a0ae2efdfd3e18ffa7ce28066f7a1baf`, 127 clips wired. Staging 58 files / 115,629,453 B. Previews 205 files. 0 missing staged_path, 0 missing preview. All identical to 2502.
7. **Loader check — PASS.** `wh_batch2503_loader_check.mts` via bun, EXIT 0, vocab 83. attack-punch resolves: clip id `quat-attack-punch`, clip_name `Punch_Jab`, preview `previews/attack-punch-quaternius.png`, frames `0-20`, notes "Fists up in boxing guard, one fist forward at frame 12 of 20." idle/walk/run/sit/sit-couch/guard/dance resolve; intro/attack-kick null; attack-punch pendingReason null.
8. **Eye-check ATTACK-PUNCH — PASS firsthand.** `previews/attack-punch.png` md5 `538fcd1ef664e4c1f35312a810255c8a`, 350,582 B, 640x640 RGBA — same md5 as every prior ATTACK-PUNCH pass. Grey stick figure, one arm extended straight out at shoulder height, other arm back, staggered boxing stance — reads as a punch, not another action. Loader-named `previews/attack-punch-quaternius.png` md5 `9060908c6e8981d004c52834b6462d5e`, 378,725 B, 640x640 RGBA — gold/purple mannequin, both fists up in boxing guard, knees bent, one foot forward — guard phase of the punch. Both read as attack-punch.
9. **GitHub + Pages — state unchanged.** `gh_check_2503.py` rc=0. Head `76adf22d` (PR #427 merge, 2026-11-13T16:43:40Z). 13 open PRs [47, 48, 49, 51, 52, 53, 54, 55, 56, 57, 58, 312, 428]. Pages API 404 (not enabled). Live Pages HTTP 404, Netlify HTTP 503 — site still down. PR #428 noted only, NOT merged/adopted. No browser task started.

## Not done

- No push, no PR, no merge, no Pages rebuild, no force-push, no deletions, no hand edits to sheets. Batch 2504 NOT started.

## Next

- **Next batch: 2504 DANCE** (448th home-landed / 477th consecutive if it lands). Re-land queue after this batch: 2504–2530 = 27 batches. 2531–2536 remain UNVERIFIED — do not adopt as passed without a summary.
