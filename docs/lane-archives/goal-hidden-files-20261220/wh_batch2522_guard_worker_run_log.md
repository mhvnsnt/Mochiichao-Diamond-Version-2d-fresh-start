# Worker run log — batch 2522 GUARD re-run + land

- Run: 2026-11-20 ~00:17–00:20 CST (06:17–06:20 UTC). Scheduled animation-wiring run (job mochiichao-animation-wiring-continue).
- Slot: 2522 GUARD, settled label (MEMORY.md event-40/41/42 flags + event-36 record + parent adjudication ~00:11–00:14 CST). 467th home-landed / 496th consecutive if it lands.
- Duplicate check: no BATCH-2522-GUARD-SUMMARY.md in western-heart-anims/, /tmp, or hidden_files/ at start and re-checked ~06:19 UTC before writing. BATCH-2522-SUMMARY.md (RUN, 5,910 B, md5 3573af24) left untouched; re-verified md5 after landing.
- Gate probes: ~/probe-2522-guard-a.txt rc=0; hidden_files/wh_batch2522_guard_probe_b.txt rc=0; hidden_files/wh_batch2522_guard_bulk.txt 5,500 B rc=0 md5 85c91f6808da953180db1ea9cd31240b. Boot Nov 20 06:02 UTC (reboot #37). /home 38G free / 75%. No new collapse.
- Scripts: wh_batch2522_guard_check_run.py (adapted from 2522 RUN script; docstring corrected to settled GUARD, probes 2522-guard-a/b, 467th/496th), wh_batch2522_guard_loader_check.mts (content-identical copy, md5 1539e223), gh_check_2522_guard.py (content-identical copy of gh_check_2522.py).
- Upstream re-list rc=0: fresh JSON wh_batch2522_guard_fresh_upstream.json md5 81dbbd3cfd32687a2368223b52f7932b, identical to 2522; counts 13/16/11/15/2/5; ALL 6 DIRS IDENTICAL vs prev.
- Manifest md5 a0ae2efdfd3e18ffa7ce28066f7a1baf, 127 clips; counts files_pulled 58, total_bytes 115629453, verified-direct-preview 111, joint-render 10, partial 5, previews_rendered 205, pending_actions 4. Staging 58 files / 115,629,453 B. Previews 205 files. 0 missing staged_path, 0 missing preview.
- Loader via bun EXIT 0, vocab 83. guard => cmu-guard-13-17, clip "13_17 (Boxing) TRIMMED guard hold", preview previews/b2-guard-1317-3236.png, verified-direct-preview, frames 3176-3296 TRIM (preview 3236). intro/attack-kick null; Pistol_Shoot/A_TPose pending reasons unchanged; attack-punch pendingReason null.
- Eye-check GUARD firsthand: previews/b2-guard-1317-3236.png md5 572dbcce1e9e95ced921fd38a9800822, 343,278 B, 640x640 RGBA — grey FK stick figure, boxing guard stance, torso upright, staggered stance, both feet planted, both forearms raised with fists up in front of face/chest. Unambiguously guard. Matches event-41 check-only md5 572dbcce. previews/guard.png (352,000 B, md5 ab767303) is a different file, not the loader-named preview.
- GitHub: head 76adf22d (PR #427 merge, 2026-11-13T16:43:40Z); 13 open PRs [47,48,49,51,52,53,54,55,56,57,58,312,428]; Pages API 404. PR #428 noted only, not merged/adopted. No browser task.
- Landed: BATCH-2522-GUARD-SUMMARY.md, 6,713 B, md5 355d7dac4ca7e235c7c889edfd8f1a60 (verified by re-read after write). Slot 2522 now closed. Chain 2482–2540 = 59, landed 41/59 = 69%.
- Next: 2523 SIT (468th/497th). Re-land queue 2523–2540 = 18 batches.
- No push, no PR, no merge, no Pages rebuild, no deletions, no work-clone git changes, no src/assets/ changes. Tekken-derived material stayed local-only.
