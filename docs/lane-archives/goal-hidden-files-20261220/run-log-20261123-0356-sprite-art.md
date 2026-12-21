# Sprite Art show-and-tell — 2026-11-23 03:56 CST run (10m check)

## NEW since 03:46 run — BATCH 2620 DANCE + BATCH 2621 GUARD landed, both reported to lane
- 2620 DANCE: land record read firsthand: `~/workspace/mochiichao-work/western-heart-anims/BATCH-2620-DANCE-LAND-SUMMARY.md`, 15,288 B, md5 `663450b8504c14baad4fea53765a5ed4`, mtime 2026-11-23 09:48:46 UTC. Run 03:47–03:52 CST, verdict LAND PASS.
- Loader (from the file): dance => cmu-dance-lambada | cmu_55_02_lambada_loop | frames 1-72 (preview 36) | verified-direct-preview; pendingReason null; bun exit 0. Eye-check 5/5 PASS, md5s match the 2614 precedent exactly.
- Preview verified on disk firsthand: `western-heart-anims/previews/b2-dance-lambada-36.png`, md5 `8605a798974b15b0f1d8233aeb517660` — matches the land file.
- 2621 GUARD: land record read firsthand (header + §§1–6): `~/workspace/mochiichao-work/western-heart-anims/BATCH-2621-GUARD-LAND-SUMMARY.md`, 17,120 B, md5 `bacc093bad505c8149a2aa770bf8d399`, mtime 2026-11-23 09:55 UTC. Run 03:53–03:55 CST, verdict LAND PASS.
- Loader (from the file): guard => cmu-guard-13-17 | 13_17 (Boxing) TRIMMED guard hold | frames 3176-3296 TRIM (preview 3236) | verified-direct-preview; pendingReason null; bun exit 0. Eye-check 5/5 PASS, all md5s match the 2603/2609/2616 values exactly (0 changes).
- Preview verified on disk firsthand: `western-heart-anims/previews/b2-guard-1317-3236.png`, 343,278 B, md5 `572dbcce1e9e95ced921fd38a9800822` — matches the land file §6 exactly.
- Upstream 62/62 identical vs 2620 baseline (md5 624099ff); manifest a0ae2efd unchanged; western-heart head 416e3e32, fresh-start main 9d97e909 — both unchanged.
- Home BATCH count 2,483 → 2,485 (ls count 2,485 BATCH-*-SUMMARY.md files). Next batch: 2622 WALK (wiring schedule owns dispatch — no worker spawned here).
- Frame discrepancy carried, NOT resolved: parent MEMORY frame lists owed 2566 AP / next 2571 AP-label run; firsthand chain continues 2619 ATTACK-PUNCH → 2620 DANCE → 2621 GUARD. No slot re-labelled.
- Delivery: two lane messages sent to Sprite Art chat (e982873e-de97-4499-a7d0-597f8019178d), submissions 985bf75f-4f16-41bc-9975-5da90c929c2a (2620 DANCE) and 909b8afe-d5af-419f-8d3d-3f0c423d96bc (2621 GUARD), each with instruction to show the preview image. Neither batch had a prior Sprite Art lane delivery (2620 was delivered only in the Human Characters lane; 2621 only in the animation-wiring frame).

## Repo / counts — verified firsthand this run, all unchanged
- Main head via GitHub API: 9d97e90949c6fe49ffa09e1d58f1147c7fac8399 (PR #430 merge, 2026-11-22T15:53:40Z). Unchanged.
- Open PRs via unauthenticated GitHub API: 14, same set [429, 428, 312, 58, 57, 56, 55, 54, 53, 52, 51, 49, 48, 47]. #428 + #429 still pending Mars. (gh CLI not authed; API curl worked.)
- Lane log mtime 2026-11-17; CHECKPOINT-V2-VERIFICATION mtime 2026-10-27; CHECKPOINT-COORDINATOR mtime 2026-10-26 — all unchanged.
- Bake renders unchanged since 03:46 run: sheets-rigged renders Dorowani 27 files / Gabu 31 files (file counts; Dorowani = full 27-frame planned set, Gabu = 28 planned frames + 3 attack-side previews; mtimes Oct 26–27, nothing new today). No files in sprite-art/ or sprites-bake/ newer than Nov 11 beyond the already-reported staging dirs.
- Pages still 404 (per 2621 land file §7, standing blocker).
- Clearance holding: boot btime 1795425796 (reboot #70) unchanged.
- Workers: no Blender running (pgrep clean); no active subagents; 2621 land worker (5bf0782c) done. No worker spawned — owed items remain Mars-decision-gated (Phase A gate definition, Wispkin V1 restore/v3, Megalochrome ripple question).
