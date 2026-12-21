# Sprite Art show-and-tell run — 2026-11-19 16:06 CST (16:06:32 sched)

## Gate (firsthand)
- Probes 1606a/b/c FULL-OK: create rc=0 + append rc=0, tails verified (hidden_files + home root + append to parent-probe-1825.txt).
- Boot Nov 19 22:00 UTC (reboot #33, supersedes #32; /tmp wiped again — tmp_files 6 vs 20 at 14:36). Disk 76%, 37G free.
- Check script sprite_art_check_20261119_1606.py rc=0, .err 0 B, .out.json landed in hidden_files.

## NEW since 14:36 run: batch 2500 WALK home-landed
- 2500 WALK PASS — 444th home-landed / 473rd consecutive. Landed ~14:37–14:40 CST by the autonomous-continue worker (full re-run from upstream; event-37 check-only /tmp record destroyed by reboot #32 wipe).
- Summary verified firsthand by read-back (read in full): mochiichao-work/western-heart-anims/BATCH-2500-SUMMARY.md, 4,536 B, md5 d6154802f33f8574e5da5365e4b2a0d7. Survived reboot #33 on home (main-parent anchor re-verified).
- Eye-check firsthand: previews/walk.png, md5 2cadfb9aca0e68e8d3acdf7b2654cd9b, 378,836 B, 640x640 RGBA — orange mannequin mid-stride, one leg forward with foot off the ground, one trailing back, arms swinging, torso upright. Unambiguously walking.
- Figures identical to 2499: upstream md5 81dbbd3c (13/16/11/15/2/5, ALL 6 DIRS IDENTICAL), manifest a0ae2efd 127 clips, staging 58 files / 115,629,453 B, previews 205, loader EXIT 0 vocab 83, walk => quat-walk / Walk_Loop / frames 0–32.
- GitHub verified firsthand via the check script (GitHub API, surrogate auth): head 76adf22d (PR #427, 2026-11-13T16:43:40Z), 13 open PRs [47, 48, 49, 51, 52, 53, 54, 55, 56, 57, 58, 312, 428]. PR #408/#409 still merged. Pages API 404 / live Pages 404 / Netlify 503 per the 2500 worker (site still down). PR #428 noted only, not merged/adopted.
- Sprite art unchanged: bake_png 534, bake_json 375, rigged_png 206, sprite_art_webp 250, v2_proof_files 67, renders-v2 22/22, sheets-rigged Dorowani 27 / Gabu 31; zero files modified in sprite-art/ or sprites-bake/ since the 2026-11-16 23:46 baseline and since the 14:36 run. Lane log mtime Nov 17 22:48; CHECKPOINT-V2-VERIFICATION.md Oct 27; CHECKPOINT-COORDINATOR.md Oct 26.

## Note: 15:46 / 15:56 runs
- The 15:46 run reported no new material and the 15:56 run failed its reads; neither delivered 2500 to the lane (verified by reading the lane's recent turns — no 2500 delivery present). This run's delivery is the first showing of the walk preview in the lane.

## Delivery
- Sent to Sprite Art lane chat e982873e-de97-4499-a7d0-597f8019178d (submission b8518050-d155-46bc-87a1-542407b79f6a) with the walk image shown.
- No goal entry from this run (2500 landing parent owns the entry per standing lane practice; 14:36 precedent).
- No worker spawned: 2501 IDLE re-run + land already in flight (autonomous-continue worker 709d9722, running at check time) — do not duplicate.

## Next
- 2501 IDLE (445th/474th if it lands). Re-land queue 2501–2530 = 30 batches; 2531–2536 unverified.
