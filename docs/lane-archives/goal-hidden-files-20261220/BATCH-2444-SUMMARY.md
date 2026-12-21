# Batch 2444 summary — 2026-11-18 20:30 CST (scheduled 20:30:40)

- Check-only run, no push, no PR, no workers in flight (subagent.list active empty; no Blender running).
- Upstream: md5 81dbbd3c, ALL 6 dirs identical vs 2443 (13/16/11/15/2/5 entries); manifest a0ae2efd, 127 clips, staging 58 files / 115,629,453 B, previews 205, 0 missing. 405th home-landed / 417th consecutive. Fresh upstream JSON landed on home (8,196 B), not /tmp fallback.
- Loader check wh_batch2444_loader_check.mts: PASS, EXIT 0, vocab 83, same resolutions; intro/attack-kick null; Pistol_Shoot/A_TPose pending reasons unchanged.
- Eye-check WALK PASS firsthand: previews/walk.png (md5 2cadfb9a, 378,836 B) — orange mannequin mid-stride, one leg forward with foot lifted, opposite leg back, arms swinging at sides, torso upright. A walk pose, not idle/run/dance/guard.
- Live main: 76adf22d (PR #427 merge, 2026-11-13T16:43:40Z) — unchanged. Open PRs 12, same set [47, 48, 49, 51, 52, 53, 54, 55, 56, 57, 58, 312]. Pages API 404 (not enabled, same as before).
- Live Pages: fresh-start STILL HTTP 404 (9,115 B, md5 1eb970ce — same 404 page, confirmed by curl this run). western-heart STILL back: / HTTP 200 (303 B, md5 3e632cda), /game/ HTTP 200 (39,921 B, md5 a63ea59c). Restorer not established.
- Event-29 clearance HOLDING: boot Nov 19 02:11 UTC (reboot #25), uptime ~24 min; gate probes 2444a/b FULL-OK both paths (create + append, home root + hidden_files, 58 B each, tail-verified); disk 37G free / 76%.
- Render counts unchanged: sheets-rigged dorowani 27, gabu 31, v2-proof 67. No bake running.
- Still owed (unchanged): BATCH-2438-SUMMARY.md reconstruction, BATCH-2441-SUMMARY.md (never landed — only run-log-20261118-2017.md + upstream JSON); lane parent's own re-lands. Standing adjudication item: parent [3039] ~19:48 note on the (19:43, 20:08] onset bracket.
- Pre-authored batch 2445 scripts on home (check_run.py py_compile OK, PREV head 2444; loader + gh_check copied). Next eye-check: IDLE (previews/idle.png).
