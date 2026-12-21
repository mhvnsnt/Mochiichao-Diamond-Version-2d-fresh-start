COLLAPSE EVENT 41 — CLEARANCE RECORD (parent, firsthand)
Run: 2026-11-19 ~22:01-22:07 CST (2026-11-20 04:01-04:07 UTC)
Clearance via VM reboot #36 (boot Nov 20 04:01 UTC; was 02:02 UTC, reboot #35).
Gate met firsthand by parent ~22:06 CST:
- parent probes 2206a/b FULL-OK (creates rc=0 both paths, appends rc=0, tails verified)
- 5,500 B bulk write rc=0: hidden_files/parent-bulk-2206.txt, md5 aea4136523edd9484b1cd6bf5f95a022
Worker corroboration: probes 2202a/b + 2203a/b FULL-OK, bulk rc=0 (same md5).
Onset: after event-40 clearance ~20:02 CST; block held until ~22:01 CST.
Event-41 clearance held: N/A (this IS the clearance). /home 38G free / 75% — quota, not disk-full.

BATCH 2540 GUARD — CHECK PASS, NOT LANDED (check-only dispatch).
Summary: /tmp/BATCH-2540-SUMMARY.md, 8,467 B, md5 fe87d76bf8a7a6f45b95912afdf04344.
Correction: guard resolves to cmu-guard-13-17 (13_17 Boxing TRIMMED guard hold, frames 3176-3296, preview 3236), NOT quat-guard.
Preview b2-guard-1317-3236.png 343,278 B md5 572dbcce1e9e95ced921fd38a9800822, eye-check PASS.
Manifest md5 a0ae2efdfd3e18ffa7ce28066f7a1baf, 127 clips; staging 58 files / 115,629,453 B; previews 205 files; 0 missing. Loader bun EXIT 0, vocab 83.

REBOOT #36 /tmp WIPE: all event-41 /tmp records destroyed (2515-2539 check-only summaries gone; 2539 DANCE has no surviving record — must be re-run before landing).
Verified on home: BATCH-2515-SUMMARY.md IS in western-heart-anims/ (2515 landed pre-collapse); 2516+ absent.
RE-LAND QUEUE = 2516-2540 = 25 batches, re-runs in order from 2516 RUN.
2540 lands as 484th home-landed / 513th consecutive only after 2516-2539.
2531-2536 range still UNVERIFIED — do NOT adopt as passed without a summary.

PAGES ALERT: live site HTTP 404 firsthand (9,115 B, Site not found); gh-pages branch API 404; Pages API status 404, no url/source. Site GONE, not just stale — likely lost in 2026-10-28 private swap. No rebuild attempted; needs Mars decision.
Main head unchanged: 76adf22d (PR #427 merge, 2026-11-13). 13 open PRs.
Next: batch 2516 RUN re-run + land. Attempt-33 gate OPEN again (fresh FULL-OK pair); parallel parent owns dispatch.
Clearance DELIVERED to lane ~22:07 by this parent.
