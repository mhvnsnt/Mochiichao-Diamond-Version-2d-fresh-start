# BATCH-2837 RUN LAND SUMMARY (run0205, 2026-12-05 02:05 CST autonomous-continue)

## Verdict: LANDED (local staging only)

- Scope: local-staging-only verification. NO GitHub push, NO PR, NO repo writes, NO git commits, NO deletions, NO overwrites. Manifest/INVENTORY/loader READ-ONLY. No held confirmation items decided. CMU/open or Quaternius CC0 motion only. Playable/deployable NOT claimed.
- Rotation: 2836 WALK -> **2837 RUN** -> next 2838 DANCE.

## Duplicate guard (before any 2837 write)

- Lane home `BATCH-2837*`: none (ls: No such file or directory) — PASS.
- Hidden files `*batch2837*` / `*run0205*` worker files: none before this run (parent files ac-0205*/wh_parent_20261205_0205*/fetch_upstream_parent_20261205_0205.py pre-exist and are not mine) — PASS.
- Lane counts before: BATCH-*.md 2721, *-LAND-SUMMARY.md 290, total files 4265.

## Gate probes (series run0205)

- hidden_files/batch2837-run0205-probe-a.txt: create+append rc=0, 51 B, md5 8d17478979004650f743aa49cbf2838f, contents verified (2 lines).
- Lane home batch2837-run0205-probe-b.txt: rc=0, 51 B, md5 8d17478979004650f743aa49cbf2838f, contents verified.
- /tmp/batch2837-run0205-probe-c.txt: rc=0, 51 B, md5 8d17478979004650f743aa49cbf2838f, contents verified.
- ~/batch2837-run0205-probe-d.txt: rc=0, 51 B, md5 8d17478979004650f743aa49cbf2838f, contents verified.
- Bulk: hidden_files/batch2837-run0205-bulk.txt 5500 B, md5 aea4136523edd9484b1cd6bf5f95a022.
- Date: Sat Dec 5 08:07:03 UTC 2026. btime 1796456537. Disk: 150G total, 112G used, 37G free (76%). Uptime 24 min.

## Previous-batch verification (firsthand)

- BATCH-2836-WALK-LAND-SUMMARY.md: 10353 B, 93 lines, md5 b4b4c9053b8ee9076ce4303adca6bf13 — matches parent claim.
- wiring-manifest.json: 158555 B, md5 5fea771be977af36996052af5091355d — matches.
- INVENTORY.md: 64015 B, md5 a34f1491b0711723af27593d4d720659 — matches.
- wiring-loader.ts: 10850 B, md5 e0f9940cc2ec8c0958dcc8f4378d37a9 — matches.
- Parent upstream wh_parent_20261205_0205_fresh_upstream.json: md5 624099ffcbf609e540dd7239aad7c87d — matches.
- BATCH-2837 did not exist before this run — verified.

## RUN family (re-derived from manifest firsthand)

- Strict action `run` = 2 clips of 128 total (2/128 = 2%):
  - index 2: quat-run | Sprint_Loop | frames 0-16 | previews/run.png | verified-direct-preview | [human-player, human-npc]
  - index 116: cj-run-02-03 | 02_03 (cape-jones motion) | frames 1-174 | previews/b5-run-0203-88-side.png | verified-direct-preview | [human-player, human-npc]
- Matches parent-derived family exactly.

## Fresh upstream fetch (this run)

- Script: hidden_files/fetch_upstream_2837_run0205_land.py (adapted from fetch_upstream_2836_run0200_land.py; dest grep-verified: wh_batch2837_run0205_fresh_upstream.json; 0 stale 2836 refs).
- Run rc=0. Output wh_batch2837_run0205_fresh_upstream.json md5 624099ffcbf609e540dd7239aad7c87d.
- cmp vs parent wh_parent_20261205_0205_fresh_upstream.json: IDENTICAL (0/62 changed).
- 6 candidate dirs, 62 entries. Per-dir: AshLane-prototype/public/motion/ual 5; cape-jones/3d-assets/animation/mocap-cmu 15; cape-jones/3d-assets/animation/mocap-sit 2; western-heart/anims/show/cape-jones 13; western-heart/assets/free-pull-1/cmu-mocap/fighting 16; western-heart/game/assets/anim/oss/community 11.
- Main heads: western-heart 39c142e5add6e38fc4afa3833681181f5ea13155 (2026-12-05T03:07:36Z); Mochiichao fresh-start 4d43886e6b0122c8160409a41c6a2b096ec63fed (2026-12-05T02:59:21Z).
- Open PRs: 14 — [47, 48, 49, 51, 52, 53, 54, 55, 56, 57, 58, 312, 428, 429]. PR #428/#429 pending Mars — not touched.

## Loader check (this run)

- Script: hidden_files/wh_batch2837_run0205_loader_check.mts; log: wh_batch2837_run0205_loader_check.log. rc=0.
- Total clips: 128.
- human-player: actions 88, resolve 88/88 = 100%.
- human-npc: actions 88, resolve 88/88 = 100%.
- run first-resolved: human-player => quat-run (Sprint_Loop, 0-16, verified-direct-preview, previews/run.png); human-npc => quat-run (same).
- pending_not_wired: 3 entries, all resolve null with reason present: intro; attack-kick (from 143_24); A_TPose.
- Retarget: pending=128 (0/128 = 0% retargeted).

## RUN eye-check (firsthand, muse.read)

- previews/run.png (375270 B): orange mannequin in clear sprint pose — forward lean, knee drive, arm pump, trailing leg extended. PASS.
- previews/b5-run-0203-88-side.png (332679 B): grey stick skeleton in mid-stride running gait — legs split front/back, arms counter-swung. PASS.
- Result: 2/2 = 100% PASS.

## Pages check

- curl -sI https://mhvnsnt.github.io/Mochiichao-Diamond-Version-2d-fresh-start/ -> HTTP/1.1 404 Not Found. Pages still 404 — deploy NOT claimed.

## Owed items

- Retarget: 0/128 = 0% done (128 pending).
- pending_not_wired: 3 (intro, attack-kick (from 143_24), A_TPose).
- Pages: 404, not deployed.
- PR #428 + PR #429 pending Mars (not touched).
- Next batch: 2838 DANCE.

## Counts after

- BATCH-*.md: 2722 (+1). *-LAND-SUMMARY.md: 291 (+1). Total lane files: 4267 (+2: land file + lane probe-b).
