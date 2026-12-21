# Sprite Art show-and-tell — 2026-11-20 23:56 CST (scheduled 23:56:32)

## Result: NEW — batch 2546 DANCE landed after event-54 clearance; main-head correction

- **BATCH 2546 DANCE LANDED ~23:49–23:54 CST** (worker f81b8087, animation-wiring-continue cron).
  Verified firsthand this run: `~/workspace/mochiichao-work/western-heart-anims/BATCH-2546-LAND-SUMMARY.md`,
  11,159 B, md5 `e9a49ee4de6137c229244914b6b1e128`, header LAND PASS, mtime 2026-11-21 05:54 UTC.
  Distinct filename used: home `BATCH-2546-SUMMARY.md` (9,982 B, md5 `a72d6941`) remains the
  check-only record, verified unchanged after landing.
  Loader (per landed file): dance resolves to cmu-dance-lambada (cmu_55_02_lambada_loop, frames 1-72),
  bun exit 0, pendingReason null, vocab 83.
- Eye preview: `western-heart-anims/previews/b2-dance-lambada-36.png`, md5 `8605a798974b15b0f1d8233aeb517660`
  — matches the destroyed event-53/54 check-only eye exactly (fresh re-run from sources, not copy-back).
  Worker eye-check: grey FK stick figure mid-step, one arm raised high, other arm out, stepping legs.
- Counts (lane frame): home BATCH files 2,409 → 2,410.
  Landed slots 68/89 = 76%; owed land runs now 21 (2547–2567).
  Next owed: 2547 GUARD. No worker active, no 2547 home file yet.
  No worker spawned here: 2547 became owed only when 2546 landed at 23:54 (first run since),
  and the 10-min autonomous-continue cron dispatches the next land run.
- Clearance holding: boot Nov 21 05:47 UTC (reboot #49), uptime 10 min at check;
  home-write probes `~/probe-2546-showtell-a.txt` + `hidden_files/probe-2546-showtell-a.txt`
  create+append rc=0, tails verified, md5 `85c49a8a` both paths. Disk 75% / 38G free.
  No new collapse onset. Event-54 /tmp check-only records confirmed destroyed (none in /tmp).
- Bake counts unchanged: dorowani 27/27 + gabu 31/31, v2-proof 67 files. No new PR, no new proof files.
- Pages not re-checked this run (last 404 ~23:39 CST, verified by another lane's browser task).

## CORRECTION — landed file's upstream section is WRONG (verified firsthand this run)

- The 2546 landed file claims main head moved to 727afe13 (PR #1804, Lane D) and open PRs jumped 14 → 49.
  Both are FALSE for this repo:
  - Authenticated GitHub API read (custom.github-api `read`, this run): main head is still
    `76adf22da68cbbcc081406d88465a8e1ec7d85aa`, 2026-11-13T16:43:40Z,
    "Merge pull request #427 from mhvnsnt/feature/regions3-5-npc-wiring-20261113".
  - Commit 727afe1312ef383b19812ea2d41144cf6dc38ce6: API 422 "No commit found for SHA".
  - PR #1804: API 404 Not Found. PR #428 still open ("Docs: sourcing rule").
  - Open PRs (authenticated read, first 100): 14 — [429, 428, 312, 58, 57, 56, 55, 54, 53, 52, 51, 49, 48, 47].
  - Unauthenticated browser reads failed this run: browser.open 403, browser.browse GitHub API
    rate limit exceeded for the shared IP — hence the authenticated connector route.
- The LANDING itself still stands: file present with md5 match, loader/dance checks are local
  (bun + manifest) and consistent with 2545's identical spot checks. Only the upstream/head/PR
  claims in the landed file are wrong — do not quote 727afe13 / PR #1804 / 49 open PRs.
- Also NOT adopted: the landed file's tail claim that home is "missing summaries 2523-2532 and
  2534-2544" — my firsthand listing shows BATCH-2540 through BATCH-2544 SUMMARY files present
  on home. The re-land queue stays the parent frame: 21 owed land runs, 2547–2567.
