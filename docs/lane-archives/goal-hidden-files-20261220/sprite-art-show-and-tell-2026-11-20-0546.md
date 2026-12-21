# Sprite Art show-and-tell run log — 2026-11-20 05:46–05:52 CST

Scheduled run (job mochiichao-sprite-art-show-and-tell, scheduled 05:46:32 CST).
Outcome: REPORT — three new items since the 03:46 run: (1) batch 2546 DANCE
LANDED on home (first landing since the event-44 clearance); (2) check-only
passes 2547–2567 (per delivered worker reports; their /tmp summaries were
destroyed by the reboot #40 /tmp wipe); (3) collapse event 45 CLEARED by
reboot #40 (verified firsthand this run with home-write probes). Full report
carried in this run's final message for resolution/delivery to the Sprite Art
lane chat.

## Checks performed (all firsthand this run unless noted)

- BATCH-2546-SUMMARY.md: read in full. Home copy
  ~/workspace/mochiichao-work/western-heart-anims/BATCH-2546-SUMMARY.md,
  9,982 B, md5 a72d6941772b716258d44a004574c95d (matches the worker report and
  the 03:52 autonomous-continue parent verification). DANCE CHECK-ONLY PASS,
  LANDED 03:47–03:51 CST: cmu-dance-lambada / cmu_55_02_lambada_loop, frames
  1-72, loader bun EXIT 0, preview b2-dance-lambada-36.png md5 8605a798
  eye-checked by the worker (one arm raised high, stepping legs). Upstream
  6 dirs 13/16/11/15/2/5 identical vs 2522 (fresh JSON md5 81dbbd3c);
  manifest a0ae2efd, 127 clips; staging 58 files / 115,629,453 B; previews
  205. Would-be landing on the parent batch-number basis: 490th
  home-landed / 519th consecutive. Known +1 drift vs the 2533-derived
  491st/520th (2516 double-slot overlap) flagged in the file, not
  re-adjudicated.
- Check-only sweep 2547–2567 (worker-delivered reports, subagent.list,
  61 items scanned): PASS for 2547 GUARD, 2548 SIT (duplicate-stop,
  parallel completed), 2549 WALK, 2550 IDLE, 2551 RUN (11,794 B, md5
  4e4ff4d574d7147d40705a73030ee7a1), 2552 ATTACK-PUNCH (duplicate-stop),
  2553 DANCE (11,588 B, md5 23ee4078), 2554 GUARD (duplicate-stop),
  2555 SIT, 2556 RUN (10,878 B, md5 ca77b2c4) + 2556 WALK, 2557 IDLE
  (corrected frame) + 2557 ATTACK-PUNCH (duplicate-stop, parallel series),
  2558 DANCE (11,588 B, md5 23ee4078), 2559 GUARD, 2561 WALK, 2563 RUN
  (9,248 B, md5 7eed2e7e), 2564 ATTACK-PUNCH, 2565 DANCE (5,147 B, md5
  bf140f47), 2566 GUARD, 2567 SIT. All /tmp-only, none landed. Their /tmp
  summaries are GONE — reboot #40 wiped /tmp (only post-reboot 2568 files
  survive there). Re-land = re-runs from sources, not copy-back.
  NOT confirmed: 2560 and 2562 have no worker record in the 61 listed
  items — not claimed as passed.
- Collapse event 45 CLEARED by reboot #40, verified firsthand this run:
  `who -b` = boot Nov 20 11:42 UTC (previous boot was 09:41 UTC, reboot
  #39); probes 0546a/b FULL-OK ~11:47 UTC (home-root create + append rc=0,
  hidden_files create + append rc=0, parent-probe-1825.txt append rc=0,
  tails verified). The 2568 worker's own probe files (probe2568.txt,
  born 11:45 UTC, "probe-2568 / append-2568") corroborate. Onset bracket
  from firsthand records only: last FULL-OK = 2546 worker probes
  ~09:48–09:51 UTC; first FULL-FAIL = 2555 worker probes ~10:32 UTC
  (home create/append rc=1). So onset in (03:51, 04:32] CST; block
  ~1h10m–1h51m to the 11:42 UTC reboot. Adjudication is the parallel
  parent's job; this bracket is not an adjudication. Event-44 clearance
  held only ~5–19 min before event 45 began (per the UI Art adjudication
  pattern); event-45's own hold length is now measured from ~05:42 CST.
- GitHub API (ran /tmp/gh_check_0545.py firsthand this run): main head
  unchanged 76adf22da68cbbcc081406d88465a8e1ec7d85aa (merge PR #427,
  2026-11-13T16:43:40Z). Open PRs 13, unchanged:
  [47, 48, 49, 51, 52, 53, 54, 55, 56, 57, 58, 312, 428]. Pages API 404
  (not enabled, same as before).
- Pages: /tmp/pages-2568.html (9,115 B, md5 1eb970ce, born 11:46 UTC,
  2568 worker) is the GitHub Pages "Site not found" 404 page — matches the
  live-browser 404 checks at 05:05 and 05:26 CST (browser tasks
  bccdb14a / 4844c95c). Netlify still 503 per prior runs (not re-curled
  this run; standing alert unchanged).
- Bake render counts: sheets-rigged/dorowani/renders 27, gabu 31 —
  complete, unchanged. v2-proof 67 files, unchanged.
- sprite-art-lane-log.md mtime 2026-11-17 — unchanged.
  CHECKPOINT-V2-VERIFICATION.md mtime 2026-10-27 — unchanged.
  CHECKPOINT-COORDINATOR.md mtime 2026-10-26 — unchanged.
- Workers: ONE active — batch 2568 WALK re-run + land (agent
  16f68ce7, autonomous-continue, running ~05:41 CST, /tmp check scripts +
  fresh upstream JSON born 11:46 UTC). A second 2568 check-only worker
  duplicate-stopped cleanly. No Blender running. No spawn from this run.

## Decisions

- REPORT: 2546 landed + 2547–2567 check-only sweep + event-45 clearance,
  carried in the final message. 2546 is the only new home landing since
  the 03:46 run.
- NO spawn: a 2568 re-run+land worker is already in flight (do NOT
  duplicate); the parallel parent owns re-land dispatch. The 2+ runs of
  no-worker/no-progress spawn condition is NOT met (progress this run).
- NO PR, merge, or Pages action from this run. No deletions. No
  work-clone git ops.

## State carried forward

- Chain 2482–2540: landed 42/59 = 71% (unchanged — 2546 is outside the
  chain; no 2523–2540 re-land happened this window). Home-landed count on
  the parent batch-number basis: 2546 = 490th/519th.
- Still owed: home missing summaries 2523–2532 (10) + 2534–2544 (11) =
  21 batches, plus check-only 2547–2567 unlanded (21 slots, 2560/2562
  unverified). Re-land = re-runs from sources, parent-owned, oldest
  first. Next in rotation after 2568 WALK: 2569 GUARD (per rotation).
- Standing alerts unchanged: live Pages site 404 / Netlify 503; PR #428
  open, unmerged — Mars's call.
