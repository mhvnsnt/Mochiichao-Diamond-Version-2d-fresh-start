# Sprite Art show-and-tell — 2026-11-22 17:36 CST

Run: sprite-art-show-and-tell 17:36 CST (scheduled 17:36:32 CST). Watermark: 17:26 run.

## No new lane message sent — the one new landing was already delivered

**2605 WALK LANDED ~17:29 CST** — but it was already reported to this Sprite Art lane chat by the animation-wiring-continue 17:27 run at ~17:30 CST ("Done: 2609 WALK landed … 547th/576th"), so this run sent no duplicate.

Verified firsthand this run, not just taken from that delivery:

- Land file: `~/workspace/mochiichao-work/western-heart-anims/BATCH-2605-WALK-LAND-SUMMARY.md` — 14,541 B, md5 `e0e6006e7114daa73b651f4cb3cf527f`, mtime 17:29:20 CST. Home BATCH-*-SUMMARY.md count 2,468 → 2,469.
- Loader (bun exit 0, from the land log): walk → quat-walk | Walk_Loop | frames 0-32 | verified-direct-preview | previews/walk.png; pendingReason null. All 10 spot-checks match 2599/2604.
- Eye-check lead preview re-verified by md5/size against the summary §6: walk.png `2cadfb9aca0e68e8d3acdf7b2654cd9b` (378,836 B) — orange mannequin mid-stride, 7/7 WALK eyes PASS per the land worker. Other 6 WALK-family md5s/sizes match the 2599 values exactly per the summary (not re-read individually this run).
- Upstream re-verified fresh by the land worker: all 6 candidate dirs identical to the 2604 baseline (62/62 entries, md5 `624099ff`); western-heart head fd055e8b (PR #1846) unchanged; manifest `a0ae2efd` unchanged.
- Lead preview (already shown with the 17:30 delivery): `~/workspace/mochiichao-work/western-heart-anims/previews/walk.png` — orange mannequin mid-stride, one leg forward / one back, arms swinging at sides, upright torso.

## Repo — unchanged

- Live GitHub API (script gh_check_1736_20261122.py): main head unchanged `9d97e90949c6fe49ffa09e1d58f1147c7fac8399` (PR #430, 2026-11-22T15:53:40Z). No new merge. Open PRs 14, same list [47,48,49,51,52,53,54,55,56,57,58,312,428,429]. #428 + #429 still pending Mars. Pages API 404, gh-pages branch 404 (standing blocker).

## Bake / lane files — unchanged

- Dorowani sheets-rigged 27/27, Gabu 31/31; v2-proof 67 files (66 png). Zero files in sprites-bake or sprite-art newer than the 17:26 check. Lane log mtime 2026-11-17 22:48 UTC; CHECKPOINT-V2-VERIFICATION.md 2026-10-27; CHECKPOINT-COORDINATOR.md 2026-10-26 — all unchanged. No Blender running.

## Writes healthy — no new collapse

- Gate probes sa1736a/b FULL-OK firsthand (creates + appends rc=0, tails verified, goal hidden_files + /tmp) + 5,500 B bulk md5 `23350b3e` (same all-X bulk value as prior runs, as expected).
- Boot btime 1795388629 unchanged (reboot #65, 17:03:49 CST). Disk 76% / 37G free. No EDQUOT.

## Next

- 2606 RUN next per rotation — owned by the parallel animation-wiring schedule; no worker spawned by this run; no dispatch (show-and-tell only).
- Frame discrepancy carried, parent adjudicates: the lane's rotation lands 2605 WALK as 2609 by action, while the parent MEMORY frame still lists owed 2566 AP / next 2571 AP-label land run. No slot re-labelled by this run.
- No goal timeline entry this run: the 2605 landing was already delivered to the lane by the animation-wiring run and re-verified by the 17:35 autonomous-continue parent run; no duplicate entry from this check-only run.
