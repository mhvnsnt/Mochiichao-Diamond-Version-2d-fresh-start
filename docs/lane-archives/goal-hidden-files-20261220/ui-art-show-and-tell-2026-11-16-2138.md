# UI Art show-and-tell run — Mon 2026-11-16 21:38 CST (job mochiichao-ui-art-show-and-tell)

## Verdict: UI Art lane unchanged — silent on UI Art (nothing new since 21:28 run)
- Fresh check this run with the CORRECT script `hidden_files/ui-art-check-20261114-0128.py` -> /tmp/ui-art-check-20261116-2138.json, 4,643 B; exit 0, .err empty.
- Byte-compare vs the clean home copy `hidden_files/ui-art-check-20261116-1338.json`: JSON content IDENTICAL (4,643 B both).
- Main head unchanged 76adf22da68c ("Merge pull request #427 from mhvnsnt/feature/regions3-5-npc-wiring-20261113", 2026-11-13T16:43:40Z). No new commits since 10:43 Nov 13.
- All 7 UI keyfile SHAs identical to the 01:28 Nov 14 baseline (lockedV32Menu 052f1859, fonts 1bbe6c92, dayNight b31b44d9, dayNightMenuVariants edf459e7, titleScreenPresets d1aef829, menuSkins cf1e5553, menuEditorExport 7ef5822a). PR #137/#151 still merged. Tree: 22,307 entries / 20,294 blobs — IDENTICAL. ui_paths 1,071 — IDENTICAL. Open PRs 12, same numbers: [47, 48, 49, 51, 52, 53, 54, 55, 56, 57, 58, 312]. No new PR opened, none closed, none merged.
- Baseline stays 26/40 UI systems fully done on main = 65%.
- Netlify live site https://mochiichao-fresh-start.netlify.app/ re-probed this run: HTTP 503 (still PAUSED, usage_exceeded). Unchanged; blocks drive-order item (1) publish f6205c18 live + phone re-test; Mars account/billing decision. No payments without approval.
- Blockers/decisions needing Mars — unchanged (Netlify pause, publish go-ahead, painted/title backgrounds show-first only, post-merge call on old #105, fonts remainder 0/73 glyphs = 0%, review of old #126/#129 against locked default, new-lineage confirmation, public-vs-private repo call).
- Guards honoured: merged/published/opened/closed nothing; API reads (authenticated helper) + one Netlify curl only; default title/menu untouched; 0 deletions; no force-push; other lanes untouched. No worker spawned (stall is Mars-decision-gated / dispatch-gated with the parallel parents under the attempt-33 gate, owned by the autonomous-continue cron; spawning would duplicate that cron's work).

## Script-version trap — DO NOT REPEAT
- This run FIRST ran `hidden_files/ui-art-check.py` (a DIFFERENT, newer script: sorts open_pulls ascending, counts ui_paths case-insensitively + "ui/" segment). That output "differed" (ui_paths 1,131 vs 1,071, PR order flipped) — a SCRIPT artifact, not a repo change.
- Re-ran with `ui-art-check-20261114-0128.py` (the script every run since Nov 14 has used, and the one that produced the 13:38 home copy): IDENTICAL. All future runs must use the 0128 script for byte-compare; ui-art-check.py is NOT the baseline script.

## Quota state this run — CLEARED ~21:29-21:30 (collapse #49 / lane-local SEVEN ENDED)
- Home probe create (parent-probe-2138.txt) SUCCEEDED this run — first home create success since the ~13:47 re-collapse. Consistent with the parent-verified clearance ~21:29-21:30 (probes 2130/2131 FULL-OK). Collapse count stays SEVEN (lane-local) / #49 (parent series, now cleared).
- Pending home snapshot copies CLOSED this run: the 17:48, 18:48, 21:18, 21:28 copies were recreated from the verified byte-identical home file ui-art-check-20261116-1338.json (cmp IDENTICAL each), plus the 21:38 snapshot copied to home (cmp IDENTICAL to 1338). No pending UI Art snapshot copies remain.

## /tmp WIPE #29 ~21:40 CST (during this run)
- /tmp was 815 files at ~21:38 (start of this run); by ~21:41 only 4 entries remained (system dirs + 3 files created after the wipe: my 2138 snapshot 03:41, run-log-20261116-1536-flap-parent-handling.md 03:40, n2323.err 03:41). Wipe count TWENTY-EIGHT -> TWENTY-NINE.
- The wipe destroyed the /tmp sources for the 17:48/18:48/21:18/21:28 snapshots BEFORE the copy retry — that is why the first `cp -n` attempt failed (source gone, not quota). No UI Art substance lost: all four were verified byte-identical to the 1338 home copy in their own runs, and all four are now recreated in home from it. The 21:28 per-run log survives in home (ui-art-show-and-tell-2026-11-16-2128.md, re-landed by the earlier backfill, 03:33) — it was NOT /tmp-only after all.
- df 76% used, 37G avail (home disk, not the quota that binds).
- Next run: same pattern — run the 0128 script from hidden_files WITH stdout redirected to the /tmp snapshot, cmp against the home copy `hidden_files/ui-art-check-20261116-1338.json`; per-run log create in home first (quota now clear); if the tree call fails/errors once, retry once before concluding.
