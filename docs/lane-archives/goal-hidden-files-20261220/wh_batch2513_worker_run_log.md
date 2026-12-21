# Batch 2513 WALK worker run log — 2026-11-19 ~18:39–18:43 CST (00:39–00:43 UTC)

## Assignment
Re-run + land batch 2513 WALK (457th home-landed / 486th consecutive). Event-39
check-only record (11,160 B, md5 4d9ec9fc, per parent) was /tmp-only, destroyed by
reboot #34 /tmp wipe. Full re-run from upstream, not a copy-back.

## Anchor (verified firsthand)
- BATCH-2512-SUMMARY.md on home: 5,606 B, md5 30283b3e15c04027c97dc7ab92c88ac2
  (matches parent context exactly).
- Boot Nov 20 00:00 UTC (reboot #34) verified by `who -b` at run start; disk 75%
  used, 38G free; /tmp OK.

## Numbering (settled, not re-litigated)
- 2513 = WALK per parent's settled adjudication (MEMORY.md event 39) + rotation
  2511 GUARD -> 2512 SIT -> 2513 WALK.
- Corroboration found firsthand this run: BATCH-2509-SUMMARY.md line 79 records
  "2510 DANCE -> 2511 GUARD -> 2512 SIT -> 2513 WALK -> 2514 WALK -> 2515 IDLE
  -> 2516 RUN -> 2517 DANCE -> 2518 GUARD"; BATCH-2506-SUMMARY.md line 4 records
  "2507=IDLE, 2513=WALK".
- FLAG: the 2512 summary's tail line "Next: 2513 IDLE" contradicts both landed
  summaries above and the parent's settled numbering. NOT followed; recorded
  here as a stale/incorrect next-batch guess by the 2512 worker, not re-litigated.
  The +1 renumbering note in BATCH-2506-SUMMARY-SIT.md remains REJECTED per the
  parent's settled event-39 adjudication.

## Duplicate check
- Before starting: no BATCH-2513-SUMMARY.md in western-heart-anims/ or /tmp;
  `ps` clean (no 2513 worker).
- Re-checked immediately before writing (~00:42 UTC): still absent, `ps` clean.

## Gate probes (firsthand, FULL-OK)
- 1839a home-root: `~/gate-probe-1839a.txt` create rc=0 + append rc=0, tails read
  back (own lines 2026-11-19 18:39 CST).
- 1839b hidden_files: `hidden_files/gate-probe-1839b.txt` create rc=0 + append
  rc=0, tails read back.
- Bulk: `hidden_files/wh_batch2513_bulk.txt` exactly 5,500 B, md5
  bb2e18c80e170c49558a4c7855cdfaf4, rc=0, tail read back.
- Parent gate probes 1837a/b FULL-OK ~18:37 CST corroborate.

## Scripts adapted
- `hidden_files/wh_batch2513_check_run.py` from the 2512 script; docstring
  corrected to event 39 / reboot #34 / 2513 WALK; event-39 check-only record
  corrected to 11,160 B / md5 4d9ec9fc; PREV head wh_batch2512_fresh_upstream.json;
  OUT wh_batch2513_fresh_upstream.json. One docstring slip caught and fixed
  before running (PREV head line briefly named the 2513 file).
- `hidden_files/wh_batch2513_loader_check.mts` copied from 2512 (batch-generic;
  walk already in the resolved-actions loop).
- `gh_check_2510.py` reused (batch-generic).
- DIRS line verified by hand before running: 6 dirs, cape-jones sit dir
  `3d-assets/animation/mocap-sit` intact (2 entries), no mocap-walk rewrite
  (the 2500 lesson).

## Check results (all PASS, firsthand)
1. Upstream re-list rc=0. Counts 13/16/11/15/2/5. Fresh upstream JSON
   `hidden_files/wh_batch2513_fresh_upstream.json`, md5
   81dbbd3cfd32687a2368223b52f7932b — identical to 2512 (unchanged).
   ALL 6 DIRS IDENTICAL vs wh_batch2512_fresh_upstream.json (name/sha/size/type).
2. Manifest + staging + previews: manifest md5
   a0ae2efdfd3e18ffa7ce28066f7a1baf, 127 clips wired — identical to 2512.
   Staging 58 files / 115,629,453 B — identical to 2512. Previews 205 files —
   identical to 2512. 0 missing staged_path, 0 missing preview.
   pending_not_wired 4, batch4_not_wired 1 (same as 2512).
3. Loader check rc=0 (bun, EXIT 0). Vocab 83. idle / walk / run / attack-punch /
   sit / sit-couch / guard / dance all resolve; intro / attack-kick null;
   Pistol_Shoot / A_TPose pending reasons unchanged; attack-punch pendingReason
   null. `walk` resolves to `quat-walk`, clip `Walk_Loop`, preview
   `previews/walk.png`, verification `verified-direct-preview`, frames `0-32`,
   notes "Walk stride, one leg forward / one back."
4. Eye-check WALK — PASS firsthand. Loader-named `walk` preview
   `previews/walk.png`, md5 2cadfb9aca0e68e8d3acdf7b2654cd9b, 378,836 B,
   640x640 RGBA. Orange mannequin render, three-quarter front view, mid-stride:
   one leg forward (foot off ground plane), one leg trailing back, arms relaxed
   at sides with slight swing, torso upright, head forward. Unambiguously
   walking — not idle (legs in stride, one foot off ground), not run (upright
   torso, no forward lean, no sprint arm pump), not sit (standing, hips high),
   not guard (no fists at face), not dance (no raised arm / hip step), not
   attack-punch (no fist extended forward).
5. GitHub + Pages — state unchanged. `gh_check_2510.py` rc=0. Main head
   `76adf22d` (PR #427 merge, 2026-11-13T16:43:40Z). 13 open PRs [47, 48, 49,
   51, 52, 53, 54, 55, 56, 57, 58, 312, 428] — same as 2512. Pages API 404
   (not enabled, same as before). Live text-fetch only: fresh-start Pages
   HTTP 404, Netlify mochiichao-fresh-start.netlify.app HTTP 503
   (paused/usage-exceeded, same as before). Pages/site still down. PR #428
   ("Docs: sourcing rule", Mars, 2026-11-19) noted ONLY — NOT merged, NOT
   adopted (conflicts with the standing no-commercial-files / no-leaked-source
   boundary; needs Mars's direct confirmation). No browser task started.

## Landing
- Summary written to
  `~/workspace/mochiichao-work/western-heart-anims/BATCH-2513-SUMMARY.md`,
  verified by read-back (head + tail, size + md5) — see summary file.

## What was NOT done
- No push, no PR, no merge, no Pages rebuild, no force-push, no deletions,
  no hand edits to sheets. Check + re-run + land only. Batch 2514 NOT started.

## Next
- Next batch: 2514 WALK (458th home-landed / 487th consecutive if it lands),
  per the rotation recorded in BATCH-2509-SUMMARY.md line 79. Re-land queue
  after 2513: 2514–2530 = 17 batches. 2531–2536 remain UNVERIFIED — do not
  adopt as passed without a summary.
