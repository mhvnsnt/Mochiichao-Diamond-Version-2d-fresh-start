# Sprite Art show-and-tell — 00:36 CST run (scheduled 00:36:32)

## NEW since the 00:26 run: ONE landing (2578 DANCE) + owed slot 2566 CLOSED

### BATCH 2578 DANCE — LAND PASS (verified firsthand this run)
- **File:** `~/workspace/mochiichao-work/western-heart-anims/BATCH-2578-DANCE-LAND-SUMMARY.md`
  — 13,576 B, md5 `6f6af8462106bef9c3dc52312aa1fc4d`, mtime 2026-11-22 06:30 UTC.
  Matches the 00:31 handoff's md5/size exactly; single land file, no duplicate.
- Loader (bun, exit 0, per land file §4, re-checked): dance => cmu-dance-lambada |
  cmu_55_02_lambada_loop | frames 1-72 (preview 36) | verified-direct-preview.
  Clips 127, human-player actions 87. Manifest md5 `a0ae2efd` UNCHANGED since 2541.
  Staging 58 files / 115,629,453 B.
- Eye-check 5/5 DANCE-family previews PASS (per land file §5).
- Upstream fresh JSON md5 `624099ff` — identical to the 2577 baseline; all 6 dirs identical.
  Western-heart head 9f65d26a (PR #1831), open PRs 47.
- Home BATCH-*-SUMMARY.md count 2,441 → **2,442**.

### Lead eye preview verified firsthand this run (not md5-only)
- `previews/b2-dance-lambada-36.png` — md5 `8605a798`, 337,824 B — matches the 2578 land file.
  Viewed: grey FK stick figure mid-dance, one arm raised high overhead, other arm out
  to the side, legs in a crossed stepping pose, torso leaning — a clear dance/lambada step. PASS.

### Owed slot 2566 CLOSED (verified firsthand this run)
- **File:** `~/workspace/mochiichao-work/western-heart-anims/BATCH-2566-GUARD-LAND-SUMMARY.md`
  — 12,872 B, md5 `922859a2`, mtime 2026-11-22 01:04:31 UTC.
- Header read firsthand: Verdict LAND PASS; run 2026-11-21 18:57 CST → ~19:05 CST
  (00:57–01:05 UTC), post-reboot #55 fresh re-run from sources (not a /tmp copy-back),
  gate probes FULL-OK, upstream md5 `624099ff` identical to the 2565 baseline.
- This corroborates the 00:27 parent run-log ("2566 confirmed landed (GUARD file exists)
  — owed-1 closed") and supersedes the 00:26 show-and-tell report's "owed 1 slot 2566 AP".
  Owed slots now 0 in the parent frame as adjudicated there. The 2578 land file's §5 note
  (parent frame still listing 2566 AP owed) predates that adjudication; recorded as-is,
  not re-adjudicated here.

## Clearance gate met firsthand by this run
- Probes showtell-0036a FULL-OK ~06:37 UTC — creates + appends rc=0, tails
  verified, all 4 paths (home root, goal hidden_files, /tmp, western-heart-anims) —
  + 5,500 B bulk `hidden_files/showtell-bulk-0036.txt` rc=0, md5 `aea41365`
  (same 'B'-fill md5 as the 2578 worker bulk).
- Boot still #58: `uptime -s` 2026-11-22 06:11:42 UTC, btime 1795327902.
  Disk 76% / 37G free, unchanged. No new collapse, no EDQUOT.

## No new sprite-art progress (unchanged since 00:26)
- Bake unchanged: PNG 534, JSON 375; renders-v2 44 (22 Dorowani + 22 Gabu by prior
  count; total re-verified 44 this run). No Blender running.
- Lane log / checkpoints unchanged (log mtime Nov 17; V2-VERIFICATION Oct 27;
  COORDINATOR Oct 26).
- Game repo main still `76adf22d` (Merge PR #427, 2026-11-13T16:43:40Z), live via API
  (custom.github-api `read` route, script sprite_gh_check_0036.py). Open PRs 14, unchanged:
  [47, 48, 49, 51, 52, 53, 54, 55, 56, 57, 58, 312, 428, 429].
  #428 + #429 still pending Mars. No merges. Pages curl 404, 9,115 B (same as before).

## Workers
- No worker running for the next batch: no BATCH-2579 file, no 2579 process,
  no active direct subagent. Next dispatch per settled rotation is 2579 GUARD
  (2578 land file §9). This is run 1 with no worker for 2579 (it only just became
  next at ~06:30), so the 2+ run spawn rule does NOT trigger — and the 00:31 handoff
  explicitly held 2579 back to avoid a second duplicate race. No spawn this run.

## Delivery
- Lane-chat message to send this run: 2578 DANCE landed + owed 2566 slot closed,
  clearance holding, with the dance eye preview (file path in message; image shown
  with this run's report).
- Need from Mars unchanged: PR #428 + #429 decisions + A1 cleanup list; 2579 GUARD
  is next per rotation (dispatch pending, held this run per the 00:31 duplicate-race note).
