# WORKER RUN LOG — BATCH 2497 DANCE (2026-11-19 ~14:15–14:19 CST)

- Duplicate check FIRST (~14:15 CST): no BATCH-2497-SUMMARY.md existed.
- Gate probes 2497a/b FULL-OK ~14:16 CST (create rc=0 + append rc=0, tails verified).
- Upstream re-list `wh_batch2497_check_run.py` rc=0: counts 13/16/11/15/2/5, md5 `81dbbd3cfd32687a2368223b52f7932b`, ALL 6 DIRS IDENTICAL vs 2496. Fresh JSON saved to hidden_files.
- Manifest md5 `a0ae2efd`, 127 clips; staging 58 / 115,629,453 B; previews 205; 0 missing.
- Loader `wh_batch2497_loader_check.mts` via bun EXIT 0, vocab 83; dance resolves to `cmu-dance-lambada` (preview `previews/b2-dance-lambada-36.png`), NOT `quat-dance` — three dance clips exist in the manifest; `previews/dance.png` does not exist. Matches 2490 DANCE precedent exactly.
- Eye-check DANCE PASS firsthand: `previews/b2-dance-lambada-36.png`, md5 `8605a798974b15b0f1d8233aeb517660`, 337,824 B, 640x640 — one arm raised overhead, other arm out to the side, stepping legs. Clearly dance.
- GitHub `gh_check_2497.py` rc=0: head `76adf22d` (PR #427, 2026-11-13T16:43:40Z), 13 open PRs [47,48,49,51,52,53,54,55,56,57,58,312,428], Pages API 404. PR #428 noted only, not acted on.
- DUPLICATE LANDING: while this worker was running its steps, the parallel parent landed `western-heart-anims/BATCH-2497-SUMMARY.md` at 20:17:17 UTC (4,347 B, md5 `c4f35b3ae10c6b2262788feaac7b65fb`). Per the brief's step 1, this worker STOPPED and did NOT overwrite. Read-back verified: the landed summary's results agree with every firsthand check above (same md5s, counts, GitHub state, dance resolution). This worker's own summary draft was NOT written.
- Next batch: 2498 GUARD (442nd home-landed / 471st consecutive if it lands). Re-land queue: 2498–2530 = 33 batches. 2531–2536 UNVERIFIED.
