# Batch 2240 addendum — 17:17–17:21 CST duplicate verification run

- This run (scheduled 17:17 CST) duplicated the 17:07–17:12 run's batch 2240 checks. All conclusions agree; this addendum records only what is NEW. The 17:07 /tmp/BATCH-2240-SUMMARY.md is NOT overwritten.

## New this run

- QUOTA #48 still collapsed at 17:17–17:18 CST: two consecutive FULL-FAIL home-create probe pairs (parent-probe-2240.txt, parent-probe-2240b.txt, both EDQUOT). Collapse onset still bounded 15:32–17:07 (first failure seen 17:07 run); the ~15:31–15:32 clearance held ~1h35m–1h45m. /tmp at 233–239 files during this run; no wipe observed (wipe count stays TWENTY-EIGHT). No home-disk artifact landed this run either.
- Fresh upstream re-fetched live this run (hidden_files/wh_batch2240_check_run.py): all 6 dirs IDENTICAL vs 2239, md5 81dbbd3cfd32687a2368223b52f7932b — 213th consecutive identical record. Record landed /tmp only (home write EDQUOT).
- Local state re-verified read-only, all PASS: manifest md5 e8424d87c99527303a85ea0b535d4211, 127 clips, staging 58 files / 115,629,453 B, 205 previews, 0 missing staged paths, 0 missing preview refs.
- Eye-check independently repeated: previews/b2-guard-1317-3236.png (sha256 62b25bd8...) — guard stance confirmed again, same description as the 17:07 run.

## Pending-actions bookkeeping dispute — RESOLVED this run (verified, not a claim)

- The standing "5 distinct pending actions" was WRONG. Genuinely unwired distinct actions = 4.
- Verified directly from the manifest: clip `ual2-reaction-no` (clip_name Idle_No_Loop, action reaction-no, source staging-ual2/public/motion/ual/UAL2_Standard.glb, preview previews/b7-ual2-Idle_No_Loop-14-front.png exists, retarget_status pending, verification partial-direct-preview, batch-7 motion-track proof in notes) IS wired. The batch4_not_wired Idle_No_Loop entry is STALE.
- A_TPose has 0 wired clips and appears in both pending_not_wired and batch4_not_wired — same action counted twice.
- Distinct genuinely-unwired: intro, attack-kick (from 143_24), Pistol_Shoot, A_TPose = 4. The manifest counts block already says pending_actions: 4 (correct); only run-summary narrative said 5.
- Manifest edit to remove the stale batch4_not_wired Idle_No_Loop entry NOT applied (home writes blocked). Next run with home writes: delete that one stale entry; no count changes needed.
- /tmp/wh_batch2241_check_run.py already exists (pre-authored by the 17:07 run, PREV = 2239 home record, correct). Next run: copy it to hidden_files/ when quota clears, or re-run hidden_files/wh_batch2240_check_run.py.
