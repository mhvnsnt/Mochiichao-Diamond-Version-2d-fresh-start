# wh_batch2500 worker run log — 2026-11-19 ~14:37–14:40 CST (20:37–20:40 UTC)

Batch 2500 WALK — LAND run, collapse event 37 clearance (reboot #32, boot Nov 19 20:11 UTC).
444th home-landed / 473rd consecutive if landed.

## Timeline (firsthand)
- 14:37:19 CST task received. Duplicate check: no BATCH-2500-SUMMARY.md in western-heart-anims/ or /tmp. 2499 confirmed landed (5,366 B, md5 d0c231a31dd43a5b7b26ea7bb4c8f5da).
- Gate probes 2500a/b: create rc=0 + append rc=0 both home paths, tails verified (own lines 2026-11-19T20:37:50Z).
- Scripts adapted from 2499 (wh_batch2500_check_run.py, wh_batch2500_loader_check.mts with walk added to resolved loop, gh_check_2500.py); docstring facts hand-corrected after sed (2500 check-only was 5,271 B, rotation 2499 SIT -> 2500 WALK).
- Upstream check wh_batch2500_check_run.py rc=0: md5 81dbbd3cfd32687a2368223b52f7932b, counts 13/16/11/15/2/5, ALL 6 DIRS IDENTICAL vs wh_batch2499_fresh_upstream.json. DIRS verified by hand before running (cape-jones mocap-sit intact).
- Manifest md5 a0ae2efdfd3e18ffa7ce28066f7a1baf, 127 clips; staging 58 files / 115,629,453 B; previews 205; 0 missing staged_path/preview.
- Loader wh_batch2500_loader_check.mts via bun EXIT 0, vocab 83. walk => quat-walk / Walk_Loop / previews/walk.png, frames 0-32.
- Eye-check PASS firsthand: previews/walk.png (md5 2cadfb9aca0e68e8d3acdf7b2654cd9b, 378,836 B, 640x640) — orange mannequin mid-stride, one leg forward extended foot off ground, one leg trailing foot lifted, arms swinging, torso upright. Unambiguously walking.
- GitHub gh_check_2500.py rc=0: head 76adf22d (PR #427 merge, 2026-11-13T16:43:40Z); 13 open PRs [47,48,49,51,52,53,54,55,56,57,58,312,428]; Pages API 404. Live: fresh-start Pages HTTP 404, Netlify HTTP 503 — still down. PR #428 noted only, NOT merged, NOT adopted.
- Duplicate re-check immediately before writing (~20:39 UTC): still absent. Landed BATCH-2500-SUMMARY.md (see verification below).

## Landed summary verification
- Path: ~/workspace/mochiichao-work/western-heart-anims/BATCH-2500-SUMMARY.md
- Size: 4,536 B; md5: d6154802f33f8574e5da5365e4b2a0d7 — verified by read-back (head + tail read back firsthand).

## What was NOT done
- No push, no PR, no merge, no work-clone git changes, no src/assets/ changes. Local staging only.

## Next
- Next batch: 2501 IDLE (445th home-landed / 474th consecutive). Re-land queue after 2500: 2501–2530 = 30 batches. 2531–2536 UNVERIFIED.
