# Worker run log — batch 2498 GUARD (re-run + land)

- Run: 2026-11-19 ~14:22–14:24 CST (20:22–20:24 UTC). LAND run.
- Collapse event 37 cleared via VM reboot #32 (boot Nov 19 20:11 UTC, still current; parent gate probes 1422a/b FULL-OK ~14:22 CST). Disk 76% used, 37G free; /tmp 2% used.
- Duplicate check: no BATCH-2498-SUMMARY.md in western-heart-anims/ or /tmp before run; re-checked immediately before writing — still absent.
- Gate probes 2498a/b FULL-OK (create rc=0 + append rc=0 both paths, tails verified by read-back).
- Upstream: wh_batch2498_check_run.py rc=0. Fresh upstream JSON hidden_files/wh_batch2498_fresh_upstream.json, md5 81dbbd3cfd32687a2368223b52f7932b; counts 13/16/11/15/2/5; ALL 6 DIRS IDENTICAL vs wh_batch2497_fresh_upstream.json.
- Manifest: wiring-manifest.json md5 a0ae2efdfd3e18ffa7ce28066f7a1baf, 127 clips. Staging 58 files / 115,629,453 B (41/2/15). Previews 205 files. 0 missing staged_path, 0 missing preview.
- Loader: wh_batch2498_loader_check.mts via bun, EXIT 0, vocab 83. idle/attack-punch/sit-couch/guard/dance resolve; intro/attack-kick null; Pistol_Shoot/A_TPose pending reasons unchanged; attack-punch pendingReason null. guard => cmu-guard-13-17, 13_17 (Boxing) TRIMMED guard hold, preview previews/b2-guard-1317-3236.png, frames 3176-3296 TRIM (preview 3236).
- Eye-check GUARD firsthand: previews/b2-guard-1317-3236.png, md5 572dbcce1e9e95ced921fd38a9800822 (matches 2491 precedent), 343,278 B, 640x640 RGBA. Wide planted stance, both fists raised in front of face/chest, torso upright — GUARD, not idle/walk/run/sit/dance/attack.
- GitHub: gh_check_2498.py rc=0. Head 76adf22d (PR #427 merge, 2026-11-13T16:43:40Z). 13 open PRs [47, 48, 49, 51, 52, 53, 54, 55, 56, 57, 58, 312, 428]. Pages API 404. Live text-fetch: Pages 404, Netlify 503. PR #428 noted only, NOT merged/adopted.
- Landed: western-heart-anims/BATCH-2498-SUMMARY.md, 4,688 B, md5 4d9b68b192d3610b1329b2e852879114 — 442nd home-landed / 471st consecutive.
- Limits kept: local staging only; no push/PR/merge; no work-clone git changes; no src/assets/ changes; no payments/Kaggle/paid tools. Batch 2499 NOT started.
- Next: 2499 SIT (443rd/472nd). Re-land queue after this batch: 2499–2530 = 32 batches. 2531–2536 remain UNVERIFIED.

## Second-worker reconciliation (this worker, ~14:23–14:27 CST)

- This worker ran the same batch in parallel: duplicate check FIRST (~14:23 CST) found no BATCH-2498-SUMMARY.md; gate probes 2498a/b FULL-OK (hidden_files/worker-probe-2498a.txt + western-heart-anims/worker-probe-2498b.txt, create rc=0 + append rc=0, tails verified); upstream re-list rc=0 (counts 13/16/11/15/2/5, md5 81dbbd3cfd32687a2368223b52f7932b, ALL 6 DIRS IDENTICAL vs 2497); manifest md5 a0ae2efd, 127 clips, staging 58 / 115,629,453 B, previews 205, 0 missing; loader via bun EXIT 0, vocab 83, guard => cmu-guard-13-17 (preview previews/b2-guard-1317-3236.png); eye-check GUARD PASS firsthand (preview md5 572dbcce1e9e95ced921fd38a9800822, 343,278 B, 640x640 RGBA — feet planted, both fists raised in front of face/chest); GitHub rc=0 (head 76adf22d, 13 open PRs [47,48,49,51,52,53,54,55,56,57,58,312,428], Pages API 404).
- While this worker was mid-run, the parallel worker landed BATCH-2498-SUMMARY.md at 20:25:21 UTC (4,688 B, md5 4d9b68b192d3610b1329b2e852879114). Per the brief's step 1, this worker STOPPED and did NOT overwrite. Read-back verified: the landed summary agrees with every firsthand check above. This worker wrote no summary of its own. Both workers' probe files coexist (parallel worker used the opposite a/b assignment; nothing overwritten).
