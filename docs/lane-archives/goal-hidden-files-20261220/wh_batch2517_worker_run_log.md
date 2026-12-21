# Batch 2517 DANCE worker run log — 2026-11-19 ~22:15–22:17 CST

- Duplicate check first: no BATCH-2517-SUMMARY.md in /tmp, western-heart-anims/, or hidden_files/; re-checked ~04:16 UTC before writing — still absent.
- Gate probes 2215a/b FULL-OK (home-root + hidden_files, create rc=0 + append rc=0, tails read back). Bulk wh_batch2517_bulk.txt 5,560 B rc=0, md5 a6050a4d6356eb775ac3e750d8df144f.
- Upstream re-list rc=0: wh_batch2517_fresh_upstream.json md5 81dbbd3cfd32687a2368223b52f7932b, counts 13/16/11/15/2/5, ALL 6 DIRS IDENTICAL vs 2516.
- Manifest md5 a0ae2efdfd3e18ffa7ce28066f7a1baf, 127 clips; staging 58 files / 115,629,453 B; previews 205; 0 missing staged_path/preview.
- Loader bun EXIT 0, vocab 83; dance -> cmu-dance-lambada, preview previews/b2-dance-lambada-36.png.
- Eye-check DANCE PASS firsthand: b2-dance-lambada-36.png md5 8605a798974b15b0f1d8233aeb517660, 337,824 B, 640x640 RGBA — grey joint render, one arm raised overhead, other arm out to side, stepping legs. NOTE: no previews/dance.png exists; loader-named file is b2-dance-lambada-36.png, md5 matches parent-quoted value.
- GitHub gh_check_2217.py rc=0: head 76adf22d (PR #427, 2026-11-13T16:43:40Z), 13 open PRs [47,48,49,51,52,53,54,55,56,57,58,312,428], Pages API 404.
- LANDED: ~/workspace/mochiichao-work/western-heart-anims/BATCH-2517-SUMMARY.md, 5,881 B, md5 4eb95a6f97875e474f4a8c6ca12b42c5 — 461st home-landed / 490th consecutive. Verified by read-back ~04:16 UTC.
- Next: 2518 GUARD. Re-land queue after this batch: 2518–2540 = 23 batches.
