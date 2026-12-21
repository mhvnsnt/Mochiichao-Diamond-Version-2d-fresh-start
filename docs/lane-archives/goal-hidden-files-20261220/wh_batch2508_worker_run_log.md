# Worker run log — batch 2508 RUN (re-run + land)

- **Run:** 2026-11-19 ~16:47–16:49 CST (22:47–22:49 UTC). Collapse event 38 clearance holding (reboot #33, boot Nov 19 22:00 UTC, `who -b` re-verified ~22:47 UTC; parent gate probes 1646a/b FULL-OK ~16:46 CST).
- **Anchor:** batch 2507 IDLE landed on home — `~/workspace/mochiichao-work/western-heart-anims/BATCH-2507-SUMMARY.md`, 5,406 B, md5 `17c583454f8e65acd23671c56e087ec1`, 451st home-landed / 480th consecutive.
- **Result:** batch 2508 RUN LANDED — `~/workspace/mochiichao-work/western-heart-anims/BATCH-2508-SUMMARY.md`, 5,556 B, md5 `ee993f27bf698da2ac590118879f976a`, verified by read-back (head + tail complete). **452nd home-landed / 481st consecutive.**

## Firsthand numbers

1. Duplicate check: no `BATCH-2508-SUMMARY.md` on home or /tmp at start; re-checked ~22:48 UTC immediately before writing — still absent. No other 2508 worker running (`ps` clean).
2. Gate probes FULL-OK: `~/wh_batch2508_gate_a.txt` create rc=0 + append rc=0; `hidden_files/wh_batch2508_gate_b.txt` create rc=0 + append rc=0; tails verified by read-back (2026-11-19T22:47:34Z). `hidden_files/wh_batch2508_bulk.txt` 5,500 B bulk write rc=0, md5 `aea4136523edd9484b1cd6bf5f95a022`. Disk 75% used, 38G free.
3. Upstream re-list: `wh_batch2508_check_run.py` rc=0. Fresh JSON `hidden_files/wh_batch2508_fresh_upstream.json`, md5 `81dbbd3cfd32687a2368223b52f7932b` — identical to `wh_batch2507_fresh_upstream.json`. Counts 13/16/11/15/2/5, ALL 6 DIRS IDENTICAL (name/sha/size/type).
4. Manifest + staging + previews: manifest md5 `a0ae2efdfd3e18ffa7ce28066f7a1baf`, 127 clips wired; staging 58 files / 115,629,453 B; previews 205 files; 0 missing staged_path, 0 missing preview. All identical to 2507.
5. Loader check: `wh_batch2508_loader_check.mts` via bun, EXIT 0. Vocab 83. `run` => `quat-run` / Sprint_Loop, frames 0-16, preview `previews/run.png`, verification verified-direct-preview. idle/walk/attack-punch/sit/sit-couch/guard/dance resolve; intro/attack-kick null; Pistol_Shoot/A_TPose pending reasons unchanged.
6. Eye-check RUN (firsthand): `previews/run.png`, md5 `448f38ba530accb837cbf80d920beece`, 375,270 B, 640x640 RGBA. Orange mannequin mid-sprint: torso leaning strongly forward, head bowed, one leg extended forward foot off ground, other leg trailing back knee bent foot lifted, arms pumped, BOTH feet airborne. A run/sprint — not walk/idle/sit/guard/dance/attack-punch. Loader named the file; no filename named in advance.
7. GitHub + Pages: `gh_check_2508.py` rc=0. Main head `76adf22d` (PR #427 merge, 2026-11-13T16:43:40Z). 13 open PRs [47, 48, 49, 51, 52, 53, 54, 55, 56, 57, 58, 312, 428]. Pages API 404 (not enabled). Live site curl firsthand: fresh-start Pages HTTP 404, 9,115 B — **Pages/site still down** (standing alert, not this batch's job). PR #428 noted only, NOT merged/adopted. No browser task, no push/PR/merge/rebuild.

## Not done

- No push, no PR, no merge, no Pages rebuild, no force-push, no deletions, no hand edits to sheets. Check + re-run + land only.

## Next

- Next batch: 2509 ATTACK-PUNCH (453rd home-landed / 482nd consecutive if it lands). Re-land queue after this batch: 2509–2530 = 22 batches. 2531–2536 remain UNVERIFIED — do not adopt as passed without a summary.
