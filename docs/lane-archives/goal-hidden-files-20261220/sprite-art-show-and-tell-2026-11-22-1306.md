# Sprite Art show-and-tell — 13:06 CST run (scheduled 13:06:32)

## NEW since the 06:06 run: TWO landings (2593 WALK + 2594 RUN) + main head advanced (PR #430)

Watermark was the 06:06 run (home count 2,456, main 76adf22d, boot #61).
Both landings verified firsthand this run (land files read in full +
lead previews viewed + md5s checked):

| Batch | Land file | Size | md5 | Eye-check (per land file) | Loader (per land file) |
|---|---|---|---|---|---|
| 2593 WALK | BATCH-2593-WALK-LAND-SUMMARY.md | 16,682 B | 050198b2731421f3fd0c3b40376fc79f | 7/7 | walk => quat-walk, frames 0-32, preview walk.png |
| 2594 RUN | BATCH-2594-RUN-LAND-SUMMARY.md | 13,978 B | 6e6a688c41cdc4ae3fcdea37b2f197eb | 2/2 | run => quat-run Sprint_Loop, frames 0-16, preview run.png |

Home BATCH-*-SUMMARY.md count 2,456 -> **2,458** (lane home, counted this run).
Upstream fresh JSON md5 `624099ff` unchanged (both land files); western-heart
head changed 9f65d26a -> 6f1726a3 (PR #911 merged, outside the 6 candidate
dirs); manifest md5 `a0ae2efd` unchanged; staging 58 files / 115,629,453 B,
clips 127, previews 205. No upstream/staging/manifest change.

### Lead eye previews verified firsthand this run (not md5-only)
- 2593 WALK `previews/walk.png` — md5 `2cadfb9aca0e68e8d3acdf7b2654cd9b`,
  378,836 B — matches the land file. Viewed: orange mannequin mid-stride,
  one leg forward / one back, arms swinging at sides, upright torso.
  Unmistakably a walk. PASS.
- 2594 RUN `previews/run.png` — md5 `448f38ba530accb837cbf80d920beece`,
  375,270 B — matches the land file. Viewed: orange mannequin in a
  forward-leaning sprint stride, one leg driving forward with knee up,
  the other trailing back, arms pumping in opposition. Reads as a run,
  distinct from the walk stride. PASS.

### 2594's path: check-only blocked, then reboot, then land
- 2594 RUN check-only (12:17 CST, two workers) PASSED checks but landing was
  BLOCKED by the active home-disk write collapse (EDQUOT). Its /tmp
  check-only reports (14,123 B md5 70970ee0; 9,167 B md5 e39c206d) were
  destroyed by the reboot that cleared the collapse — /tmp wiped, as
  expected post-reboot. Hidden-files staging for 2594 survived
  (wh_batch2594_land_fresh_upstream.json md5 624099ff, head_prs.json,
  worker-bulk-2594.txt md5 23350b3e).
- Clearance via VM reboot at btime 1795374045 = 13:00:45 CST. The 2594 land
  run followed 13:05–13:08 CST, FULL-OK throughout, and landed 13:08 CST.
  NOTE on numbering: the 2594 land file labels this boot reboot #62, but
  the 12:58 UI-art run already recorded boot #62 as btime 1795367918
  (11:18:38 CST) — one of the two numbers is off by one. Btime 1795374045
  is the authoritative identifier; sequence suggests #63. The UI-art run's
  "cleared by itself, no reboot" line is superseded: the flap cleared via
  this reboot, with FULL-OK probes from ~13:03 CST onward.

### Main head advanced — PR #430 merged (docs-only)
- Main 76adf22d (Merge PR #427, 2026-11-13) -> **9d97e90949c6** (Merge PR
  #430, 2026-11-22T15:53:40Z = 09:53 CST), live via GitHub API this run.
  PR #430: HANDOFF.md repo pickup doc, docs-only. No sprite-art files.
  Open PRs still 14, same set [47, 48, 49, 51, 52, 53, 54, 55, 56, 57, 58,
  312, 428, 429]. #428 + #429 still pending Mars. No other merges.

### Writes healthy now (no new collapse)
- My gate probes sa1306a FULL-OK this run: hidden_files + /tmp creates +
  appends rc=0, tails verified; 5,500 B bulk
  hidden_files/sprite-art-bulk-1306.txt md5 aea41365 ('B' fill, same md5
  as the 0606 bulk). Boot btime 1795374045 unchanged during this run.
  Disk 76% / 37G free. No EDQUOT this run.

## No new sprite-art progress (unchanged since 06:06)
- Bake unchanged: PNG 534, JSON 375; rigged PNG 206 (carried); webp 170
  (2d-sheets) / 250 (sprite-art dir) carried; v2-proof 67 files.
  sheets-rigged Dorowani 27/27, Gabu 31/31 carried. No Blender running.
- Lane log / checkpoints unchanged (log mtime Nov 17; V2-VERIFICATION Oct 27;
  COORDINATOR Oct 26). No "2593"/"2594" record in the sprite-art lane log
  (grep 0 in each land file §6, explicit).
- Pages still 404 (live-browser confirmed 12:53 CST by a parallel worker);
  Netlify still paused (09:09 CST check). Standing blockers.

## Workers
- No workers running right now (subagent.list active: empty). 2593 worker
  (b99e7b83) done LAND PASS; 2594 land worker done LAND PASS (land file
  13:09:16 CST, during this run — first seen by this run at ~13:10).
  No BATCH-2595 file yet. Next per rotation: 2595 ATTACK-PUNCH — the
  autonomous-continue parent's dispatch, NOT spawned here. No
  checkpointed continuation: progress is fresh (2594 landed minutes ago),
  not a 2+ run stall. Do NOT duplicate.

## Delivery
- One lane-chat message sent this run to the "Mochiichao – Sprite Art" chat
  (e982873e-de97-4499-a7d0-597f8019178d), for 2593 WALK + 2594 RUN with both
  lead preview images + PR #430 main-head note.
- Need from Mars unchanged: PR #428 + #429 decisions.
