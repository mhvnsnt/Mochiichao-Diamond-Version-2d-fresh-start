# BATCH 2441 SUMMARY — 2026-11-18 ~20:17–20:19 CST (scheduled 20:17:10 run)

- Check-only no-op on content. Upstream md5 81dbbd3c identical vs 2440; ALL 6 dirs identical (13/16/11/15/2/5 entries). 402nd home-landed / 414th consecutive. Home write succeeded firsthand — NO quota event this run (event-29 clearance via reboot #25 held).
- Manifest a0ae2efd, 127 clips; staging 58 files / 115,629,453 B; previews 205, 0 missing staged_path/preview; pending 4.
- Loader check PASS firsthand (bun wh_batch2441_loader_check.mts): same resolutions, vocab 83; intro/attack-kick null.
- Eye-check DANCE PASS firsthand: previews/b2-dance-lambada-36.png (md5 8605a798, 337,824 B) — stick-figure render, one arm raised high, other arm out to the side, legs in a stepping pose — a dance step, not a stand, walk, or idle. Same file/md5 as the 2417, 2424, 2434 DANCE passes.
- GitHub head 76adf22d (PR #427, 2026-11-13, 16:43:40Z); open PRs 12, same set [47, 48, 49, 51, 52, 53, 54, 55, 56, 57, 58, 312]; Pages API 404 (not enabled).
- **LIVE PAGES BACK — FIRST SEEN THIS RUN:** live Pages curl now HTTP 200 (303 B, md5 3e632cda) — a real WESTERN HEART landing page redirecting to game/; game/ itself HTTP 200 (39,921 B, md5 a63ea59c), real game HTML with boot stamp. Was HTTP 404 (9,115 B) in batch 2440. Who restored it is not established by this run; the 2440 "restore decision pending Mars, rebuild stays stopped" note is now moot as a site-state statement — the site serves. Pages API still 404, so the API view and the live view disagree; the live curl is the ground truth for serving.
- No push, no PR, no workers.
- Records landed on home: wh_batch2441_fresh_upstream.json (8,196 B), wh_batch2441_check_run.py, wh_batch2441_loader_check.mts, gh_check_2441.py, BATCH-2441-SUMMARY.md (western-heart-anims), run-log-20261118-2017.md (hidden_files), daily-log entry.
- Next: batch 2442, eye-check GUARD (previews/b2-guard-1317-3236.png). Scripts pre-authored on home (wh_batch2442_check_run.py py_compile OK, PREV head 2441; loader + gh_check copied).
