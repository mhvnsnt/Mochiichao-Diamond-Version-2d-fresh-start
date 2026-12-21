# Batch 2545 ATTACK-PUNCH — verification note (worker 2545a/b, duplicate-guard outcome)

- Run: Fri 2026-11-20 ~22:21-22:26 CST / 2026-11-21 04:21-04:26 UTC.
- This worker did a full fresh re-run from sources AND found a parallel
  worker's genuine LAND file on home before writing. Per the duplicate guard,
  this worker VERIFIED that landing instead of overwriting anything.
- Parallel landing verified: ~/workspace/mochiichao-work/western-heart-anims/BATCH-2545-LAND-SUMMARY.md,
  8,808 B, md5 8081e26908360fc58089862c38205e67, mtime Nov 21 04:24:16 UTC.
  Header "# BATCH-2545-SUMMARY (LAND)", verdict PASS LANDED. Appeared between
  this worker's 04:23 check (absent) and 04:25 pre-write re-check (present).
- Check-only file NOT touched: BATCH-2545-SUMMARY.md still 10,044 B,
  md5 3f78a4a9717be0a80d05b2315e9fa7b2, mtime Nov 20 09:46:58 UTC.
- Home BATCH-*-SUMMARY.md count: 2,408 -> 2,409 (+1, the LAND file).
- This worker's independent fresh checks (all match the parallel file):
  - Gate probes 2545a (home-root) + 2545b (hidden_files): creates rc=0,
    appends rc=0, tails verified. Bulk 5,500 B md5 4d7369bf5176fd1ae39bb78d2f56c7e7.
  - Upstream (own script wh_batch2545_land_check_run.py, rc=0): 6 dirs
    identical vs 2544, JSON md5 81dbbd3cfd32687a2368223b52f7932b; main head
    76adf22da68cbbcc081406d88465a8e1ec7d85aa, pushed 2026-11-20T21:06:40Z;
    open PRs 14 [47,48,49,51,52,53,54,55,56,57,58,312,428,429].
  - Manifest md5 a0ae2efdfd3e18ffa7ce28066f7a1baf; counts files 58 /
    115,629,453 B / 127 clips / 111 direct-preview / 10 joint-render /
    5 partial / 0 family / 0 not-verified / 4 pending / 205 previews / 1 fk-stick.
  - Staging (recursive walk): 41 / 69,784,272 + 15 / 37,930,757 + 2 / 7,914,424
    = 58 files / 115,629,453 B. Previews 205 PNG. Clips missing staged_path 0,
    missing preview 0, missing on disk 0.
  - Loader (bun, rc=0): attack-punch => quat-attack-punch Punch_Jab 0-20,
    pendingReason null, vocab 83, attack-punch-cross null, family 10 clips.
    Spot checks match 2509: idle quat-idle 0-60, walk quat-walk 0-32,
    run quat-run 0-16, guard cmu-guard-13-17 3176-3296, dance cmu-dance-lambada
    1-72, sit quat-sit 0-40, intro null, attack-kick null.
  - Eye-check (viewed directly): previews/attack-punch-quaternius.png
    378,725 B md5 9060908c6e8981d004c52834b6462d5e — orange mannequin, boxing
    guard, one fist extended forward, frame 12 of 20. PASS, unambiguous
    attack-punch. Second eye file verified on disk: previews/attack-punch.png
    350,582 B md5 538fcd1ef664e4c1f35312a810255c8a (matches parallel file).
  - Boot still Nov 21 03:41 UTC (reboot #48) at start and end; disk 111G/150G
    (75%), 38G free; no new collapse in this run.
- FLAG (parent-owned, not resolved here): the parallel file counts the
  landing as "67th of 89 (66/89 before; 67/89 after)", but the parent frame
  for this dispatch said 67/89 AFTER 2544 landed — so on the parent frame's
  counting 2545 should be 68/89 = 76%. The landing itself is verified; the
  slot ordinal is off by one in the parallel file and needs the parent's call.
  The parallel file also states no home-landed ordinal; sequential chain from
  2538 = 483rd/512th puts 2545 at 490th/519th (check-only file's alternate
  parent batch-number basis read 489th/518th — known 2516 overlap, parent-owned).
- Pre-existing parallel-worker files in hidden_files (NOT this worker's, NOT
  followed): wh_batch2545_ap_check_run.py (probes 2545w, distinct-filename plan),
  wh_batch2545_ap_fresh_upstream.json, wh_batch2545_ap_loader_check.mts,
  wh_batch2545_ap_loader_spotcheck.mts, worker-probe-2545w.txt, parent-bulk-2545w.txt.
- This worker's own files: wh_batch2545_land_check_run.py,
  wh_batch2545_land_fresh_upstream.json, wh_batch2545_ap_loader_check.mts
  (written by this worker), worker-probe-2545a.txt (home root),
  worker-probe-2545b.txt + worker-bulk-2545.txt (hidden_files), this note.
- Next owed batch: 2546 DANCE. Owed land runs after 2545: 22 (2546-2567).
