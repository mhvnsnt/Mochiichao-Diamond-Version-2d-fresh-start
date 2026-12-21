# Worker run log — batch 2501 IDLE (re-run + land, collapse event 38 clearance)

- Run: 2026-11-19 ~16:04–16:06 CST (22:04–22:06 UTC). Worker session 709d9722-1245-483b-a695-e95938f2cfc7.
- Context: collapse event 38 cleared by VM reboot #33 (boot Nov 19 22:00 UTC). Parent gate probes 1601a/b FULL-OK ~16:02 CST. /tmp wiped by reboot #33 — no BATCH-25*.md in /tmp; event-38 check-only record for 2501 (4,868 B, md5 301a9fe3) destroyed, so fresh re-run from upstream, not a copy.
- Anchor: batch 2500 WALK still landed on home — BATCH-2500-SUMMARY.md 4,536 B, md5 d6154802f33f8574e5da5365e4b2a0d7 (444th/473rd). Home survived the reboot intact.

## Steps (all firsthand)

1. Duplicate check — PASS. No BATCH-2501-SUMMARY.md on home or in /tmp before the run; `ps` showed no other 2501 worker. Re-checked immediately before writing (~22:06 UTC) — still absent.
2. Gate probes — PASS. hidden_files/wh_batch2501_gate_a.txt create rc=0 + append rc=0, tails verified (lines 2026-11-19T22:04:38Z). hidden_files/wh_batch2501_bulk.txt 5,500 B bulk write rc=0.
3. Scripts adapted — wh_batch2501_check_run.py, wh_batch2501_loader_check.mts, gh_check_2501.py (copied from 2500 versions, 2500→2501). Docstring corrected to event 38 / reboot #33 / 2501 IDLE (sed had carried over the 2500 WALK / event-37 text). DIRS verified by hand: 6 dirs intact, cape-jones sit dir 3d-assets/animation/mocap-sit present, no mocap-walk rewrite.
4. Upstream re-list — PASS, rc=0. wh_batch2501_fresh_upstream.json md5 81dbbd3cfd32687a2368223b52f7932b, counts 13/16/11/15/2/5, ALL 6 DIRS IDENTICAL vs wh_batch2500_fresh_upstream.json.
5. Manifest/staging/previews — PASS. Manifest md5 a0ae2efdfd3e18ffa7ce28066f7a1baf, 127 clips wired; staging 58 files / 115,629,453 B; previews 205 files; 0 missing staged_path, 0 missing preview. All identical to 2500.
6. Loader — PASS, bun EXIT 0, vocab 83. idle resolves to quat-idle, clip Idle_Loop, preview previews/idle.png, verification verified-direct-preview, frames 0-60, notes "Standing idle, arms relaxed." walk/attack-punch/sit/sit-couch/guard/dance resolve; intro/attack-kick null; Pistol_Shoot/A_TPose pending reasons unchanged; attack-punch pendingReason null.
7. Eye-check IDLE — PASS firsthand. previews/idle.png md5 7805f8f2dfd9ce1098ca8c436e633457, 379,394 B, 640x640 RGBA — md5 matches the event-38 cross-check exactly. Orange mannequin standing upright, both feet planted on the floor plane, arms relaxed at sides, hands loosely curled near thighs, torso upright, head slightly bowed. Not walk/run/sit/guard/dance/attack-punch.
8. GitHub + Pages — rc=0. Main head 76adf22d (PR #427 merge, 2026-11-13T16:43:40Z). 13 open PRs [47, 48, 49, 51, 52, 53, 54, 55, 56, 57, 58, 312, 428]. Pages API 404 (not enabled). Live: fresh-start Pages HTTP 404, Netlify 503 (paused/usage-exceeded). Pages/site still down. PR #428 noted only — NOT merged, NOT adopted.
9. Landing — BATCH-2501-SUMMARY.md written to ~/workspace/mochiichao-work/western-heart-anims/, verified by read-back: 4,721 B, md5 a70a6af1f8835298f05a78b4545404ca. 445th home-landed / 474th consecutive.

## Not done

- No push, PR, merge, Pages rebuild, force-push, deletions, or hand edits. Batch 2502 NOT started.
- Next batch: 2502 RUN (446th/475th if it lands). Re-land queue after 2501: 2502–2530 = 29 batches. 2531–2536 remain UNVERIFIED.
