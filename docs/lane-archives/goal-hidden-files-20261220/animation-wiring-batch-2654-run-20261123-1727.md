# Animation-wiring run log — batch 2654 DANCE (landed)

- Scheduled: Mon 2026-11-23 17:27:10 CST. Ran ~17:27–17:32 CST / 23:27–23:32 UTC.
- VM reboot: boot btime 1795474919 (2026-11-23 23:01:59 UTC), SAME as the 2650/2651/2652/2653 land runs. No new reboot during this run; boot unchanged at start, gate, and end. No collapse observed — gate probes FULL-OK — so no event number or reboot count is claimed.
- Gate probes firsthand: 2654a/b FULL-OK (hidden_files + /tmp creates + appends rc=0, tails verified) + 5,500 B bulk md5 23350b3ee6f02028c2d68babc7aa78b9 (standing value).
- Duplicate guard: no WH/BATCH-2654* before write; lane BATCH count 2,517 before / 2,518 after; LAND count 106 before / 107 after.
- Upstream: HF/wh_batch2654_land_fresh_upstream.json md5 624099ffcbf609e540dd7239aad7c87d, ALL 6 DIRS IDENTICAL vs 2653 baseline (62/62 entries, 0 changed). Heads unchanged: western-heart ebfd81e1 (2026-11-23T22:41:26Z, PR #1854); fresh-start 9d97e909 (2026-11-22T15:53:40Z, PR #430).
- Manifest: md5 a0ae2efdfd3e18ffa7ce28066f7a1baf unchanged; counts files 58 / 115,629,453 B / 127 clips / 205 previews; vocab 83; pending 4 (intro, attack-kick 143_24, Pistol_Shoot, A_TPose — all closed/never-wireable, unchanged).
- Loader: HF/wh_batch2654_land_loader_check.mts via bun, exit 0; log byte-identical to 2653 fresh log; dance => cmu-dance-lambada cmu_55_02_lambada_loop 1-72 (preview 36), pendingReason null.
- Eye-check: previews/b2-dance-lambada-36.png, 337,824 B, md5 8605a798974b15b0f1d8233aeb517660 — raised arm + wide arms + stepping legs; DANCE. Same md5 as the 2532/2650 DANCE checks.
- Live Pages: HTTP 404, 9,115 B (standing blocker, expected). Sprite-run record: no 2654 record (grep rc=1, absence inspected).
- LANDING VERIFIED: WH/BATCH-2654-DANCE-LAND-SUMMARY.md, 12,955 B, md5 231a9828e941f7725e9e98a4cd6f49a8. End probes rc=0 (hidden_files df4381fd, /tmp 1eb8c05a; both 113 B). Boot 1795474919 unchanged; disk 76% / 37G free.
- Next: 2655 GUARD. Frame discrepancy carried forward (parent MEMORY: owed 2566 AP, next dispatch 2571 AP-label; firsthand chain continues 2654 DANCE) — parent to adjudicate, no slot re-labelled by this run.
- Guardrails held: local staging only; no push, no work-clone git changes, no src/assets changes; no Tekken-derived or unclear-origin file touched (DANCE clips are CMU open motion); no payments, no Kaggle, no paid tools.
