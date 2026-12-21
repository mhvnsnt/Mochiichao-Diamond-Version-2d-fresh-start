# Batch 2422 — CORROBORATION, second (2026-11-18 ~18:25-18:32 CST, this run)

PRIMARY record: /tmp/BATCH-2422-SUMMARY.md (parallel run, ~17:44-17:47 CST) —
DESTROYED by the 00:29 UTC reboot /tmp clear, along with all other /tmp-only
2422/2423/2424 records. Substance survives in run messages + goal entries +
this corroboration, which is now the home-landed record of the 2422 counts.
No competing summary written, per the 1547/1617 precedent. A first
corroboration (1819 sibling, /tmp/BATCH-2422-CORROBORATION-1819.md) was also
destroyed by the same clear; this run agrees with it on every count.

## Corroboration, firsthand

- Event-28 STILL BLOCKED at run start (~18:25-18:27): gate probe 2422a
  create+append FAIL on both home paths (home root + hidden_files),
  "Disk quota exceeded" (Errno 122); /tmp fallback write OK. Boot then
  22:29 UTC (reboot #23 adopted), uptime ~1:57; disk 37G free / 76%.
- Event-28 CLEARED ~18:29-18:30 via VM reboot #24 (adopted numbering; boot
  Nov 19 00:29 UTC / 18:29 CST, verified by this run ~18:31: `who -b` Nov 19
  00:29, uptime 2 min). Clearance gate pairs 2422e + 2422f FULL-OK
  (create rc=0 + append rc=0 both home paths, 126 B / 140 B, tail-verified).
  Adopted onset (17:40:18, 17:44:31] CST; block lasted ~45-49 min.
- Upstream: 13/16/11/15/2/5 entries; md5 81dbbd3cfd32687a2368223b52f7932b; ALL 6
  DIRS IDENTICAL vs home 2420. 395th md5-chain; home-landed stays 385th
  (2421). This run's upstream JSON was /tmp-only and was destroyed by the
  reboot clear.
- Local: manifest md5 a0ae2efdfd3e18ffa7ce28066f7a1baf; 127 clips wired; staging
  58 / 115,629,453 B; previews 205; pending 4; 0 missing staged_path/preview.
- Loader check PASS (node v24.22.1 direct .mts; vocab 83; same resolutions
  as 2367-2424).
- Eye-check RUN PASS firsthand: previews/b5-run-0203-88-side.png, md5 f181f997,
  332,679 B — running stride, arms pumping; same file/md5 as the 2415 RUN PASS.
- GitHub: head 76adf22d (PR #427, 2026-11-13); open PRs 12, same set
  [47, 48, 49, 51, 52, 53, 54, 55, 56, 57, 58, 312]; Pages API 404; live site
  HTTP 404, 9,115 B, md5 1eb970ce (curl firsthand ~18:29).
- No push, no PR, no workers spawned. No active subagents at run start.
- Restore decision still pending Mars (asked 2026-11-17 21:28 CST). Pages
  rebuild stays stopped — no re-delegation.

## Next (stands)

Batch 2425, eye-check GUARD (previews/b2-guard-1317-3236.png). 2425 scripts
re-authored on home by this run (hidden_files, py_compile OK) after the
reboot clear destroyed the /tmp copies. Re-probe the gate first.
