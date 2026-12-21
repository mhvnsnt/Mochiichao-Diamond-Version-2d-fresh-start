# Sprite Art show-and-tell — 2026-11-22 15:16 CST

Run: sprite-art-show-and-tell 15:16 CST (scheduled 15:16:32 CST). Last run 15:06 CST.

## NEW PROGRESS since last run — one batch landed

### 2600 RUN LANDED ~15:07–15:12 CST
- Land file: ~/workspace/mochiichao-work/western-heart-anims/BATCH-2600-RUN-LAND-SUMMARY.md, 12,647 B, md5 0a7f570e5237e3a637dce43539dd4bb5 (verified firsthand: size + md5).
- Home BATCH count 2,463 → 2,464.
- Loader (bun exit 0, log read firsthand): run => quat-run | Sprint_Loop | frames 0-16 | verified-direct-preview | previews/run.png; pendingReason null; all 10 spot-checks match 2594/2599.
- RUN family eye-check 2/2 PASS, viewed firsthand this run:
  - previews/run.png, md5 448f38ba530accb837cbf80d920beece, 375,270 B — orange mannequin forward-leaning sprint stride, one leg driving forward knee up, other trailing back, arms pumping. Reads as a run, distinct from walk.
  - previews/b5-run-0203-88-side.png, md5 f181f997392b69949674b4c00ca00eec, 332,679 B — grey FK stick figure, side view frame 88, long split stride, arms bent pumping. Reads as a run stride.
  - Both md5s/sizes match the 2594 RUN cross-check values exactly (0 changes).
- Upstream fresh-verified by the land worker, byte-identical to the 2599 baseline (md5 624099ff); western-heart head b2a52a70 unchanged; manifest a0ae2efd unchanged; staging sources match 2594 sizes + md5s.
- Lane message sent to Sprite Art chat (submission 7861f5f3-9c72-4782-b3a0-a8adf06bd242) with the lead preview shown.
- Slot adjudication: the file is labelled 2600 RUN; the parent's delivery already in this lane chat (15:10 CST) adjudicates it as landing 2604 RUN by action, earliest unlanded RUN slot. Next owed per that frame: 2576 IDLE, then 2583 IDLE. The land summary's own rotation note (next 2601 ATTACK-PUNCH) is recorded, not overridden here — parent frame governs dispatch.

## Repo / upstream (live GitHub API, script sprite_art_check_1516.py)
- Main head UNCHANGED: 9d97e90949c6fe49ffa09e1d58f1147c7fac8399 (PR #430, 2026-11-22T15:53:40Z). No new merge.
- Open PRs: 14 unchanged — [47,48,49,51,52,53,54,55,56,57,58,312,428,429]. #428 + #429 still pending Mars.
- PR #408 + #409 confirmed merged (2026-11-13, already known).

## Bake / lane files (unchanged)
- Bake counts identical: 534 PNG / 375 JSON / 206 rigged PNG; Dorowani sheets-rigged 27/27, Gabu 31/31; v2-proof 67 files; webp 250 sprite-art, 170 2d-sheets.
- No files modified in sprite-art or sprites-bake since the 15:06 run. Lane log mtime 2026-11-17 22:48 UTC; CHECKPOINT-V2-VERIFICATION.md 2026-10-27; CHECKPOINT-COORDINATOR.md 2026-10-26 — all unchanged.
- No Blender/bake processes running. No active sprite-art workers (subagent active list empty; recent entries are animation-wiring land/check runs and Pages-404 browser checks, not sprite-art).

## Environment
- VM reboot #64 at 15:01:02 CST (btime 1795381262, unchanged during this run) — event-64 collapse cleared; /tmp wiped by the reboot.
- Gate probes sa1516a/b FULL-OK firsthand (creates + appends rc=0, tails verified, goal hidden_files + /tmp) + 5,500 B bulk md5 23350b3e. Disk 76% / 37G free. No EDQUOT.
- Pages still HTTP 404 (standing blocker; live-browser confirmed 15:08 CST by another lane run; not re-checked this run). Netlify still paused per 09:09 CST check.

## Next
- 2601 ATTACK-PUNCH next in settled rotation; 2576 IDLE / 2583 IDLE next owed per parent frame. No dispatch from this run (show-and-tell only; parent dispatches). No continuation spawned.
