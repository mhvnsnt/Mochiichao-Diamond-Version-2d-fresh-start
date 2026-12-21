# Animation-wiring run log — batch 2655 GUARD (landed)

- Scheduled: Mon 2026-11-23 17:30:40 CST. Ran ~17:31–17:34 CST / 23:31–23:34 UTC.
- VM reboot: boot btime 1795474919 (2026-11-23 23:01:59 UTC), SAME as the 2650/2651/2652/2653/2654 land runs. No new reboot during this run; boot unchanged at start, gate, and end. No collapse observed — gate probes FULL-OK — so no event number or reboot count is claimed.
- Gate probes firsthand: 2655a/b FULL-OK (hidden_files + /tmp creates + appends rc=0, tails verified) + 5,500 B bulk md5 23350b3ee6f02028c2d68babc7aa78b9 (standing value).
- Duplicate guard: no WH/BATCH-2655* before write; lane BATCH count 2,518 before / 2,519 after; LAND count 107 before / 108 after.
- Upstream: HF/wh_batch2655_land_fresh_upstream.json md5 624099ffcbf609e540dd7239aad7c87d, ALL 6 DIRS IDENTICAL vs 2654 baseline (62/62 entries, 0 changed). Heads unchanged: western-heart ebfd81e1 (2026-11-23T22:41:26Z, PR #1854); fresh-start 9d97e909 (2026-11-22T15:53:40Z, PR #430).
- Manifest: md5 a0ae2efdfd3e18ffa7ce28066f7a1baf unchanged; counts files 58 / 115,629,453 B / 127 clips / 205 previews; vocab 83; pending 4 (intro, attack-kick 143_24, Pistol_Shoot, A_TPose — all closed/never-wireable, unchanged).
- Loader: HF/wh_batch2655_land_loader_check.mts via bun, exit 0; log byte-identical to 2654 fresh log; guard => cmu-guard-13-17 13_17 (Boxing) TRIMMED guard hold 3176-3296 (preview 3236), pendingReason null.
- Eye-check: previews/b2-guard-1317-3236.png, 343,278 B, md5 572dbcce1e9e95ced921fd38a9800822 — both forearms raised in front of face/chest, fists up, staggered legs; GUARD. CMU origin verified (13_17.bvh, 3,675,245 B, CMU Graphics Lab free for commercial use).
- Live Pages: HTTP 404, 9,115 B (standing blocker, expected). Sprite-run record: no 2655 record (grep -c 0, exit 1, absence inspected).
- LANDING VERIFIED: WH/BATCH-2655-GUARD-LAND-SUMMARY.md, 13,963 B, md5 5bb5a21616279fd2bae4eba7b498c465, mtime 2026-11-23 23:33:54 UTC. End probes rc=0 (hidden_files e72400b7, /tmp 9fbb44a4; both 116 B). Boot 1795474919 unchanged; disk 76% / 37G free.
- Correction note: the land summary's §10 first draft said end-probe files were 117 B; read-back showed 116 B, corrected in the file before this log was written (final md5 above is post-correction).
- Next: 2656 WALK. Frame discrepancy carried forward (parent MEMORY: owed 2566 AP, next dispatch 2571 AP-label; firsthand chain continues 2655 GUARD) — parent to adjudicate, no slot re-labelled by this run.
- Guardrails held: local staging only; no push, no work-clone git changes, no src/assets changes; no Tekken-derived or unclear-origin file touched (GUARD clips are CMU open motion); no payments, no Kaggle, no paid tools.
