# Batch 2574 SIT — duplicate-dispatch note (second worker, series r2315)

- This worker (dispatch r2315) found a parallel worker already running batch 2574 SIT.
  Evidence firsthand: wh_batch2574_check_run.py / .mts / .log, wh_batch2574_head_prs.json,
  wh_batch2574_land_fresh_upstream.json all created 05:18 UTC; animw-2574a.txt grew
  86 B (05:17) -> 133 B (05:19) between this worker's checks (active writer).
- The parallel worker LANDED BATCH-2574-SIT-LAND-SUMMARY.md at 05:20 UTC while this
  worker was verifying. Per the duplicate guard, this worker did NOT re-land, did NOT
  overwrite, did NOT edit the manifest, and wrote no animw-2574a-r2315 probe files
  (parent probes 4413 + the parallel worker's animw-2574a series already proved
  writability; extra probe files mid-collision would only add noise).
- Verified firsthand by this worker (not copied from the land file):
  - Land file: 12,449 B, md5 80b62624cb8545f22b4fd237511eff9d, mtime 05:20 UTC, stable
    across two measurements (05:20 and 05:21 UTC).
  - Home BATCH-*-SUMMARY.md count: 2,437 -> 2,438 (2574 is the +1).
  - Loader log wh_batch2574_land_loader_check.log read firsthand: sit => quat-sit |
    Sitting_Idle_Loop | frames 0-40 | verified-direct-preview | previews/sit.png |
    Quaternius glTF library; pendingReason sit => null; spot-checks run/walk/idle/
    dance/attack-punch/guard/sit-enter/sit-exit/talk match 2573; intro => null with
    pending reason, attack-kick => null.
  - Manifest wiring-manifest.json md5 a0ae2efdfd3e18ffa7ce28066f7a1baf — unchanged.
  - Upstream JSON md5 624099ffcbf609e540dd7239aad7c87d (matches 2573 baseline);
    western-heart head 9f65d26a, 47 open PRs (wh_batch2574_head_prs.json).
  - All 8 SIT-family preview md5s match the dispatch values exactly (sit e2b5b39e,
    Sitting_Enter 41c1303f, Sitting_Exit d871814d, Sitting_Talking_Loop da830376,
    b5-sit-1305 0d80b122, b5-sitstand-1301 d45fae45, b5-sitstand-1329 af57fe7f,
    b6-sitcouch-11315 30191832). All 8 images viewed firsthand by this worker:
    sit = seated idle hands on knees; enter/exit = bent-forward transitions
    (near-identical single frames, as the land file honestly notes); talking loop =
    seated with hands raised gesturing; b5-sit = seated stick figure; b5-sitstand-1301
    = mid-rise; b5-sitstand-1329 = reclined/seated, hardest to parse (land file's
    honest note agrees); b6-sitcouch = unmistakably seated, thighs horizontal.
    Land file §5A corrects its own 7->8 count; the corrected 8/8 stands.
  - Sprite-log grep for "2574": 0 matches (rc=1). Pages curl: HTTP 404, 9,115 B.
  - Boot btime 1795322557 (boot #57), disk 76% / 37G free, no EDQUOT.
- Verdict for this worker: DUPLICATE DISPATCH — batch 2574 SIT already landed by
  the parallel worker; this worker verified the landing instead of re-landing.
- Flags for the parent (do not change the LAND PASS, but adjudicate):
  - The parallel worker's timestamps run ~4-5 min fast: its land file claims run end
    ~05:24 UTC and §5A "~05:28 UTC" while the file mtime is 05:20 UTC and this
    worker's clock read 05:20-05:21 UTC; its probe appends claim 05:24Z at real ~05:19.
    Content md5s/sizes/counts all verify; only the clock is off.
  - Its land file §1 claims "No concurrent 2574 worker" — true at its ~05:17 pre-land
    check, but the parent dispatched two workers for this batch (this worker is the
    second). Same duplicate pattern as the 2573 run.
  - Cosmetic: wh_batch2574_check_run.py docstring still says "Batch 2574 GUARD"
    (copy-paste from 2573). Not edited by this worker.
- Next batch per the landed file: 2575 WALK.
