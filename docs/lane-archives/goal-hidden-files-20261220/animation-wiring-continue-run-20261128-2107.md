# Animation-wiring continue run — 2026-11-28 21:07 CST (worker series run2107, 2807 GUARD LAND)

- Job: mochiichao-animation-wiring-continue (scheduled, goal:mochiichao-fresh-start-repo).
- Verdict: LANDED 2807 GUARD (verification batch, no manifest change — upstream 0 changed). Full record: ~/workspace/mochiichao-work/western-heart-anims/BATCH-2807-GUARD-LAND-SUMMARY.md (12,798 B, md5 3b830a0d8c82ec72c4867b2eaa1ca4e7).
- Rotation: WALK -> RUN -> DANCE -> GUARD. Chain: 2806 DANCE (landed 03:02 UTC) -> 2807 GUARD (this run) -> next 2808 WALK.

## Parent gate probes (run2107, firsthand)

- hidden_files run2107-2807-hidden-a.txt: create rc=0, append rc=0; 58 B, md5 512bee982efe5abcc5396dcebc2f8678.
- lane home run2107-2807-lane-a.txt: create rc=0, append rc=0; 54 B, md5 cf41ff3c089b4fea7cd240e17da6bf24.
- /tmp run2107-2807-tmp.txt: create rc=0, append rc=0; 48 B, md5 b22846fe601bcf6c2be1f2ab5a063b02.
- hidden_files run2107-2807-bulk.txt: 5,500 B rc=0, md5 23350b3ee6f02028c2d68babc7aa78b9.
- Gate: FULL-OK. Boot btime 1795920264 (same boot as 2806 run). Disk: /home/hatch 150G, 113G used, 36G avail (76 pct); /tmp 512M, 6.8M used, 506M avail (2 pct).

## Fresh upstream fetch (firsthand this run)

- fetch_upstream_2807_run2107_land.py (2,547 B, md5 51ab47e3) rc=0; output wh_batch2807_run2107_fresh_upstream.json 9,200 B md5 624099ff; cmp identical vs 2806 baseline, changed 0/62 = 0 pct. No new candidate file; nothing to wire or pull.
- Main heads: western-heart 54cf05f4 (2026-11-27T22:08:24Z, Merge PR #1868); fresh-start 2f544714 (2026-11-27T16:06:59Z, Merge PR #431). Both unchanged.
- Pages: HTTP 404, 9,115 B, md5 1eb970ce. Playable/deployable NOT claimed.
- Open PRs: 14 [47, 48, 49, 51, 52, 53, 54, 55, 56, 57, 58, 312, 428, 429]; #428 + #429 open, pending Mars.

## Manifest + loader (read-only, verified firsthand)

- wiring-manifest.json 158,555 B md5 5fea771b; INVENTORY.md 64,015 B md5 a34f1491; wiring-loader.ts 10,850 B md5 e0f9940c. All untouched.
- Clips 128; actions 88/88 resolve both slots; staged missing 0/128; previews missing 0/128; previews on disk 209; staging 58 files / 115,629,453 B.
- Loader log: wh_batch2807_run2107_loader_check.log (4,614 B, md5 bf44ca22). GUARD family: guard => cmu-guard-13-17 13_17 TRIMMED 3176-3296; guard => quat-guard-enter Punch_Enter 0-20; guard-sword => ual2-guard-sword Sword_Block 0-29.
- Eye-check GUARD: 3/3 PASS (b2-guard-1317-3236.png guard hold, b3-quat-Punch_Enter.png guard entry, b4-ual2-Sword_Block.png block brace; previews/guard.png also viewed, not counted).

## Guardrails

- Local-staging-only; no push/PR/repo writes/git commits/deletions/overwrites; no repo touched; no new files pulled (0 new). Manifest/INVENTORY/loader untouched. No code from repo content was executed.

## Owed (with counts)

- Retarget 0/128 = 0 pct (128/128 pending, verified this run).
- Pending_not_wired 3 (intro, attack-kick from 143_24, A_TPose) held with documented reasons (verified this run).
- Pages 404; PR #428/#429 pending Mars.
- Next: 2808 WALK.

New files this run (run2107): hidden_files run2107-2807-hidden-a.txt, lane run2107-2807-lane-a.txt, /tmp run2107-2807-tmp.txt, hidden_files run2107-2807-bulk.txt, fetch_upstream_2807_run2107_land.py, wh_batch2807_run2107_fresh_upstream.json, wh_batch2807_run2107_loader_check.mts + .log, /tmp run2107 pages/prs captures, BATCH-2807-GUARD-LAND-SUMMARY.md, and this run log.
