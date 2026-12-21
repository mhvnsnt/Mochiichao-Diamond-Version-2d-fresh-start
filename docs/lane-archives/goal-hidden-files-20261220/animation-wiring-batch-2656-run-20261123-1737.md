# Animation-wiring run log — batch 2656 WALK (landed)

- Scheduled: Mon 2026-11-23 17:37:10 CST. Ran ~17:37–17:39 CST / 23:37–23:39 UTC.
- VM reboot: boot btime 1795474919 (2026-11-23 23:01:59 UTC), SAME as the 2650/2651/2652/2653/2654/2655 land runs. No new reboot during this run; boot unchanged at start, gate, and end. No collapse observed — gate probes FULL-OK — so no event number or reboot count is claimed.
- Gate probes firsthand: 2656a/b FULL-OK (hidden_files + /tmp creates + appends rc=0, tails verified) + 5,500 B bulk md5 23350b3ee6f02028c2d68babc7aa78b9 (standing value).
- Duplicate guard: no WH/BATCH-2656* before write; lane BATCH count 2,519 before / 2,520 after; LAND count 108 before / 109 after.
- Upstream: HF/wh_batch2656_land_fresh_upstream.json md5 624099ffcbf609e540dd7239aad7c87d, ALL 6 DIRS IDENTICAL vs 2655 baseline (62/62 entries, 0 changed). Heads unchanged: western-heart ebfd81e1 (2026-11-23T22:41:26Z, PR #1854); fresh-start 9d97e909 (2026-11-22T15:53:40Z, PR #430).
- Manifest: md5 a0ae2efdfd3e18ffa7ce28066f7a1baf unchanged; counts files 58 / 115,629,453 B / 127 clips / 205 previews; vocab 83; pending 4 (intro, attack-kick 143_24, Pistol_Shoot, A_TPose — all closed/never-wireable, unchanged).
- Loader: HF/wh_batch2656_land_loader_check.mts via bun, exit 0; log byte-identical to 2655 fresh log; walk => quat-walk Walk_Loop 0-32 (preview walk.png), pendingReason null.
- Eye-check: previews/walk.png, 378,836 B, md5 2cadfb9aca0e68e8d3acdf7b2654cd9b — orange mannequin mid-stride, one leg forward, one back, arms relaxed, upright torso; WALK. Same md5 as the 2652 WALK check.
- Live Pages: HTTP 404, 9,115 B (standing blocker, expected). Sprite-run record: no 2656 record (grep -c 0, exit 1, absence inspected).
- LANDING VERIFIED: WH/BATCH-2656-WALK-LAND-SUMMARY.md, 12,278 B, md5 ea7f28f9ade56fb1f5a036d822975e21, mtime 2026-11-23 23:39 UTC. End probes rc=0 (hidden_files 1502947f, /tmp aa18d1a3; both 113 B). Boot 1795474919 unchanged; disk 76% / 37G free.
- Correction note: the land summary's run-end line first said 23:39 UTC then was corrected to 23:38 UTC at write time; §10 first said md5s were "recorded in the run log" and was then filled with the actual end-probe md5s before this log was written (final md5 above is post-correction).
- Next: 2657 RUN. Frame discrepancy carried forward (parent MEMORY: owed 2566 AP, next dispatch 2571 AP-label; firsthand chain continues 2656 WALK) — parent to adjudicate, no slot re-labelled by this run.
- Guardrails held: local staging only; no push, no work-clone git changes, no src/assets changes; no Tekken-derived or unclear-origin file touched (WALK clip is Quaternius CC0); no payments, no Kaggle, no paid tools.
