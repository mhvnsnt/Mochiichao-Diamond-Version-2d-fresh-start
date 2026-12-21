# BATCH 2533 — GUARD — LAND SUMMARY

- Batch: 2533 GUARD
- Verdict: **PASS — LANDED in hidden_files.** Fresh re-run + land, not a copy-back.
- Run window: Fri 2026-11-20 ~19:49–19:55 CST (01:49–01:55 UTC 2026-11-21)
- VM boot: Nov 21 01:43 UTC (reboot #47) — collapse event 52 ENDED ~19:43 CST via this reboot. /tmp was wiped: no /tmp/BATCH-25* records remain.
- Gate probes this run FIRSTHAND (named 2533a/b): /tmp create+append rc=0 (probe 2533a, tail verified), home hidden_files create+append rc=0 (probe 2533b, tail verified). Home writes working at land time.
- Land target: `~/workspace/goals/mochiichao-fresh-start-repo/hidden_files/BATCH-2533-GUARD-SUMMARY.md` (this file, distinct filename). No BATCH-2533* file existed in hidden_files before this run (ls: No such file or directory, verified firsthand).

## Upstream (fresh fetch firsthand, GitHub API via custom.github-api)

- 6 dirs fetched, fresh JSON md5 `81dbbd3cfd32687a2368223b52f7932b` — unchanged.
- mhvnsnt/western-heart/anims/show/cape-jones: 13 entries
- mhvnsnt/western-heart/assets/free-pull-1/cmu-mocap/fighting: 16 entries
- mhvnsnt/western-heart/game/assets/anim/oss/community: 11 entries
- mhvnsnt/cape-jones/3d-assets/animation/mocap-cmu: 15 entries
- mhvnsnt/cape-jones/3d-assets/animation/mocap-sit: 2 entries
- mhvnsnt/AshLane-prototype/public/motion/ual: 5 entries
- ALL 6 DIRS IDENTICAL vs prev wh_batch2522_fresh_upstream.json (name/sha/size/type). Fresh record: /tmp/wh_batch2533_guard_fresh_upstream.json (md5 81dbbd3c); dated copy saved to hidden_files as wh_batch2533_guard_fresh_upstream_20261120-1949.json (same md5).
- Main head (fresh firsthand): SHA 76adf22da68cbbcc081406d88465a8e1ec7d85aa, 2026-11-13T16:43:40Z, "Merge pull request #427 from mhvnsnt/feature/regions3-5-npc-wiring-20261113". No merge since the last check.
- Open PRs (fresh firsthand): 14 — [47, 48, 49, 51, 52, 53, 54, 55, 56, 57, 58, 312, 428, 429].
- Pages API 404 (not enabled, same as before).

## Manifest + staging (firsthand, home reads)

- wiring-manifest.json md5 `a0ae2efdfd3e18ffa7ce28066f7a1baf` — 127 clips, action vocabulary 83.
- Staging totals (walked firsthand): staging/ 41 files / 69,784,272 B + staging-cape-jones/ 15 files / 37,930,757 B + staging-ual2/ 2 files / 7,914,424 B = 58 files / 115,629,453 B — matches manifest exactly.
- Previews: 205.

## Loader (bun, exit 0)

- guard => clip id `cmu-guard-13-17`, clip_name `13_17 (Boxing) TRIMMED guard hold`, frames `3176-3296 TRIM (preview 3236)`, bytes 3675245, verification `verified-direct-preview`, preview `previews/b2-guard-1317-3236.png`, staged_path `staging/assets/free-pull-1/cmu-mocap/fighting/13_17.bvh`, retarget pending (WH-Canonical-22).
- guard-sword => clip id `ual2-guard-sword` (Sword_Block, UAL2 CC0) — separate action, not this batch.
- pendingReason guard => null.
- Staged file verified on disk: staging/assets/free-pull-1/cmu-mocap/fighting/13_17.bvh, 3,675,245 B, md5 `808fb346d6bdf8bc2f29394283519d45`.

## Eye-check (firsthand)

- previews/b2-guard-1317-3236.png md5 `572dbcce1e9e95ced921fd38a9800822` — image read directly this run: stick figure in a boxing guard stance, feet planted wide, both fists raised up in front of face/chest, torso upright; reads clearly as GUARD. CMU Graphics Lab Motion Capture Database, free for commercial use (NSF EIA-0196217 credit).

## Prior-record note (not a copy source)

- A prior record exists at the lane work dir, `~/workspace/mochiichao-work/western-heart-anims/BATCH-2533-GUARD-SUMMARY.md` (3,330 B, md5 `73f683e6`, written 23:54 UTC / 17:54 CST during the event-51 clearance window). This run did NOT copy it: every value above was re-verified fresh firsthand this run, and every checkable value matches it exactly (upstream md5 81dbbd3c, manifest a0ae2efd, staging 58 files / 115,629,453 B, preview md5 572dbcce, loader clip id/frames/bytes). The pre-existing work-dir `BATCH-2533-SUMMARY.md` (6,843 B, md5 `7103d5c8`) is a copied check-only record, left intact, untouched by this run.
- Hidden-files state verified firsthand: 0 BATCH-25xx summaries existed in hidden_files before this run, so this is the first 25xx landing there. No hidden-files chain count is claimed here — the 478th/507th figures in the work-dir record belong to that dir's chain, not verified for hidden_files this run.

## Re-land queue status

- This batch (2533 GUARD) now landed in hidden_files. Remaining owed per parent dispatch: 32 slots — 2534–2544 + 2547–2567.
- Next owed batch per parent task: 2534 WALK. Flag (parent to adjudicate, not decided here): the lane work-dir 2533 record says next is 2534 SIT; the parent dispatch for this run says 2534 WALK. Label dispute is parent-owned.

## Guardrails held

- Local staging only; no push, no work-clone git changes, no src/assets changes; no Tekken-derived or unclear-origin file touched (GUARD clip is CMU open motion, free for commercial use); no payments, no Kaggle, no paid tools.
- Pending actions (unchanged, 4): intro, attack-kick 143_24, Pistol_Shoot, A_TPose.
