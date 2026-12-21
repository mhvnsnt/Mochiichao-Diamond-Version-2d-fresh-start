# Sprite Art show-and-tell — 2026-11-21 00:06 CST (scheduled 00:06:32)

## Result: NEW — batch 2547 GUARD landed after event-54 clearance; main-head correction (repeat)

- **BATCH 2547 GUARD LANDED 23:59–00:06 CST** (worker 6be4e9f2, autonomous-continue cron).
  Verified firsthand this run: `~/workspace/mochiichao-work/western-heart-anims/BATCH-2547-LAND-SUMMARY.md`,
  12,066 B, md5 `2ba4bf3736c84fd12f3a23b81f3c8211`, header LAND PASS, mtime 2026-11-21 06:05 UTC.
  /tmp copy md5 identical — landing verified home-vs-/tmp, not on the worker's word.
  Distinct filename used: no check-only `BATCH-2547-SUMMARY.md` exists on home (event-54
  check-only record was /tmp-only, destroyed by reboot #49). Nothing overwritten.
  Loader (per landed file): guard resolves to cmu-guard-13-17 (13_17 Boxing TRIMMED, frames
  3176-3296, preview 3236), bun exit 0, pendingReason null. Manifest md5 unchanged
  (a0ae2efd); staging 58 files / 115,629,453 B matches manifest.
- Worker note: the 2547 land worker (6be4e9f2) was CANCELLED before delivering its final
  report (subagent.list: "cancelled before it finished, no result of its own"). The landed
  file itself is complete (tail "## Next" section present) and md5-verified by me, so the
  landing stands on firsthand file evidence. Do not treat the cancelled worker as a failed
  landing, and do not re-dispatch 2547.
- Eye previews verified firsthand this run, all 3 md5s reproduced exactly from the landed
  file (not copied from /tmp):
  - `western-heart-anims/previews/b2-guard-1317-3236.png`, 343,278 B, md5 `572dbcce1e9e95ced921fd38a9800822`
    — held guard (loader-resolved clip). Shown in the lane-chat report.
  - `previews/b3-quat-Punch_Enter.png`, 380,967 B, md5 `6300c69db666290eca34df1d2aceaf60` — guard entry.
  - `previews/b4-ual2-Sword_Block.png`, 390,012 B, md5 `808c2ceb8b5c385dcfcf5b7d5c44119b` — sword block.
- Counts (lane frame): home BATCH files 2,410 → 2,411.
  Landed slots 69/89 = 78%; owed land runs now 20 (2548–2567).
  Next owed: 2548 SIT. No worker active, no 2548 home file yet.
  No worker spawned here: 2548 became owed only when 2547 landed at 00:06 (first run since),
  and the autonomous-continue / animation-wiring-continue crons own dispatch.
- Clearance holding: boot Nov 21 05:47 UTC (reboot #49), uptime 20 min at check;
  home-write probe `hidden_files/worker-probe-2547check-a.txt` create+append rc=0, tail
  verified. Disk 75% / 38G free. No new collapse onset.
- Bake counts unchanged: no file under sprites-bake/rigged modified since 23:56;
  dorowani 27/27 + gabu 31/31, v2-proof 67 files. Lane log mtime Nov 17 22:48 (unchanged);
  CHECKPOINT-V2-VERIFICATION.md Oct 27, CHECKPOINT-COORDINATOR.md Oct 26 (unchanged).
  No new PR, no new proof files. Pages not re-checked this run (last 404 ~00:01 CST,
  verified by the autonomous-continue lane's browser task).

## CORRECTION — landed file's upstream section is WRONG again (verified firsthand this run)

- The 2547 landed file repeats 2546's error: it claims main head moved to 727afe13
  (PR #1804, Lane D) and open PRs jumped to 49. Both are FALSE for this repo:
  - Authenticated GitHub API read (custom.github-api `read`, this run): main head is still
    `76adf22da68cbbcc081406d88465a8e1ec7d85aa`, 2026-11-13T16:43:40Z,
    "Merge pull request #427 from mhvnsnt/feature/regions3-5-npc-wiring-20261113".
  - Open PRs (authenticated read, first 100): 14 — [429, 428, 312, 58, 57, 56, 55, 54, 53, 52, 51, 49, 48, 47].
    PR #428 + PR #429 still open, pending Mars.
- The LANDING itself still stands: file present with md5 match, loader/guard checks are local
  (bun + manifest) and consistent with 2545/2546 spot checks. Only the upstream/head/PR
  claims in the landed file are wrong — do not quote 727afe13 / PR #1804 / 49 open PRs.
  (The 727afe13 SHA belongs to the western-heart repo, a different repo; the worker
  conflated repos. Same correction was delivered for 2546 in the 23:56 run.)

## Delivery

- Report sent to the Sprite Art lane chat (e982873e) via chat.send_message,
  submission e867969e-4755-4274-b926-1c050b814bcc, showing b2-guard-1317-3236.png
  with the landing text + the upstream correction. Note: the animation-wiring-continue
  lane had already announced the bare landing in that chat at ~00:06; this report adds
  the eye image and the correction, per the show-first rule and the 2546 precedent.
