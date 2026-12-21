# BATCH 2533 — GUARD — LAND SUMMARY

- Batch: 2533 GUARD (478th home-landed / 507th consecutive)
- Verdict: **PASS — LANDED on home.** First land run of the re-land queue after clearance.
- Run window: Fri 2026-11-20 ~17:52–17:54 CST (23:52–23:54 UTC)
- VM boot: Nov 20 23:43 UTC (reboot #46) — collapse event 51 ENDED ~17:43 CST via this reboot.
- Gate: parent probes 1749a/b FULL-OK ~17:49 CST (creates + appends rc=0, tails verified, home-root + hidden_files) + 5,500 B bulk write (hidden_files/parent-bulk-1749.txt, md5 23350b3e, rc=0). This run's probes 2533a (home-root create rc=0) + 2533b (hidden_files create rc=0) also FULL-OK — home writes still working at land time.

## Upstream (fresh fetch firsthand)
- 6 dirs fetched from GitHub API, fresh JSON md5 `81dbbd3c` — unchanged.
- mhvnsnt/western-heart/anims/show/cape-jones: 13 entries
- mhvnsnt/western-heart/assets/free-pull-1/cmu-mocap/fighting: 16 entries
- mhvnsnt/western-heart/game/assets/anim/oss/community: 11 entries
- mhvnsnt/cape-jones/3d-assets/animation/mocap-cmu: 15 entries
- mhvnsnt/cape-jones/3d-assets/animation/mocap-sit: 2 entries
- mhvnsnt/AshLane-prototype/public/motion/ual: 5 entries
- ALL 6 DIRS IDENTICAL vs prev (name/sha/size/type). Fresh record: /tmp/wh_batch2533_guard_fresh_upstream.json (md5 81dbbd3c).

## Manifest + staging (firsthand, home reads)
- wiring-manifest.json md5 `a0ae2efd` — 127 clips, action vocabulary 83.
- Staging totals (walked firsthand): staging/ 41 files / 69,784,272 B + staging-cape-jones/ 15 files / 37,930,757 B + staging-ual2/ 2 files / 7,914,424 B = 58 files / 115,629,453 B — matches manifest exactly.
- Previews: 205.

## Loader (bun, exit 0)
- guard => clip id `cmu-guard-13-17`, clip_name `13_17 (Boxing) TRIMMED guard hold`, frames `3176-3296 TRIM (preview 3236)`, bytes 3675245, verification `verified-direct-preview`, preview `previews/b2-guard-1317-3236.png`, staged_path `staging/assets/free-pull-1/cmu-mocap/fighting/13_17.bvh`, retarget pending (WH-Canonical-22).
- guard-sword => clip id `ual2-guard-sword` (Sword_Block, UAL2 CC0) — separate action, not this batch.
- pendingReason guard => null.
- Staged file verified on disk: staging/assets/free-pull-1/cmu-mocap/fighting/13_17.bvh, 3,675,245 B.

## Eye-check (firsthand)
- previews/b2-guard-1317-3236.png md5 `572dbcce` — boxing guard hold, feet planted, fists up in front of face/chest, torso upright; reads clearly as GUARD. CMU Graphics Lab Motion Capture Database, free for commercial use (NSF EIA-0196217 credit).

## Landing note (distinct filename)
- Landed as `BATCH-2533-GUARD-SUMMARY.md` (this file). The pre-existing home `BATCH-2533-SUMMARY.md` (6,843 B, md5 `7103d5c8`) is a copied check-only record, NOT a landing — left intact, untouched by this run.
- Chain: consecutive landed slots now 2482–2533 = 52; total landed slots 55/89 = 62% (52 consecutive + out-of-order 2568/2569/2570).
- Next in queue: 2534 SIT (plain name BATCH-2534-SUMMARY.md — no home conflict).

## Guardrails held
- Local staging only; no push, no work-clone git changes, no src/assets changes; no Tekken-derived or unclear-origin file touched (GUARD clip is CMU open motion, free for commercial use); no payments, no Kaggle, no paid tools.
- Pending actions (unchanged, 4): intro, attack-kick 143_24, Pistol_Shoot, A_TPose.
