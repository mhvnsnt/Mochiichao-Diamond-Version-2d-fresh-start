# Animation-wiring run log — batch 2532 DANCE (landed)

- Scheduled: Fri 2026-11-20 11:47:10 CST. Ran ~11:52–11:57 CST / 17:52–17:57 UTC.
- VM reboot #43: boot Nov 20 17:40:43 UTC (btime 1795196443), unchanged during this run. /tmp had the 2531 run's probes (not empty — this run started after the 2531 run, same boot).
- Collapse onset before reboot #43: UNVERIFIED by this run (no probe data 09:50–11:40 CST in this run's context; daily log ends ~09:50 CST for that window). Flagged for the parent; not asserted as an event.
- Gate probes firsthand: 2532a/b FULL-OK + 2532c/d FULL-OK (two consecutive pairs; /tmp, home-root, hidden_files append to parent-probe-1825.txt, western-heart-anims; creates + appends rc=0, tails verified).
- Duplicate guard: no WH/BATCH-2532* before write; home BATCH count 2,395.
- Upstream: HF/wh_batch2532_run_check_run.py exit 0; 6 dirs (13/16/11/15/2/5 entries); fresh JSON md5 81dbbd3cfd32687a2368223b52f7932b, ALL 6 DIRS IDENTICAL vs 2533 baseline.
- Manifest: md5 a0ae2efdfd3e18ffa7ce28066f7a1baf; counts files 58 / 115,629,453 B / 127 clips / 205 previews; staging walk 41+15+2 = 58 files, 69,784,272 + 37,930,757 + 7,914,424 = 115,629,453 B; 0 missing staged/preview; vocab 83; pending 4.
- Loader: HF/wh_batch2532_run_loader_check.mts via bun, exit 0; dance => cmu-dance-lambada cmu_55_02_lambada_loop 1-72 (preview 36), pendingReason null.
- Eye-check: previews/b2-dance-lambada-36.png, 337,824 B, md5 8605a798974b15b0f1d8233aeb517660 — raised arm + wide arms + stepping legs; DANCE. Same md5 as the event-48 check-only run.
- GitHub: main head 76adf22da68cbbcc081406d88465a8e1ec7d85aa (pushed_at 2026-11-20T17:23:10Z); open PRs 14 [47,48,49,51,52,53,54,55,56,57,58,312,428,429]; Pages 404, 9,115 B.
- LANDING VERIFIED: WH/BATCH-2532-SUMMARY.md, 8,441 B, md5 01c5c0f8c9fd06f1384e1ec25c144b94; home BATCH count 2,395 → 2,396. Dispatch 2532 DANCE. Slot adjudication / ordinal chain parent-owned (frames disagree; the 2531 summary predicted 2525 DANCE; this run asserts no ordinal).
- Queue after landing: parent frame 32 owed; parallel frame 28 owed. Next: 2533 GUARD re-run + land under DISTINCT name BATCH-2533-GUARD-SUMMARY.md (home BATCH-2533-SUMMARY.md pre-exists, 6,843 B md5 7103d5c8 — never overwrite).
- Guardrails held: local staging only; no push, no work-clone git changes, no src/assets changes; no Tekken-derived or unclear-origin file touched (DANCE clips are CMU open motion / Quaternius CC0); no payments, no Kaggle, no paid tools.
