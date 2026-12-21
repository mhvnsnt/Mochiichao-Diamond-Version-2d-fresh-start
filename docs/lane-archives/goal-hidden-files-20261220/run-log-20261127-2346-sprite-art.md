# Sprite Art show-and-tell — run log 2026-11-27 23:46 CST

Verdict: REPORT — main head moved since the 2026-11-24 16:26 run (PR #431, docs-only). No new sprite art, no bake/render change, no batch closed, no new blocker, no decision staged by this run.

- Live GitHub check (custom.github-api read route, firsthand this run): main head 2f544714362d992a42947d9c76692859148ce281, 2026-11-27T16:06:59Z, Merge PR #431. Was 9d97e90949c6fe49ffa09e1d58f1147c7fac8399 (PR #430) at the 2026-11-24 16:26 run.
- PR #431 verified via API: title "Add PULL-IN-FIRST LAW to agent docs (owner order, Nov 27 2026)", state closed, merged True, merged_at 2026-11-27T16:07:00Z, merge_commit_sha 2f544714362d992a42947d9c76692859148ce281, changed_files 1, additions 3, deletions 0. File: AGENTS.md (modified, +3/-0). Docs-only — no sprite-art files, no art to show.
- Open PRs 14, identical set [47, 48, 49, 51, 52, 53, 54, 55, 56, 57, 58, 312, 428, 429]; #428 + #429 still pending Mars. Pages API 404 (not enabled, same as before).
- Lane files unchanged: sprite-art-lane-log.md (mtime 2026-11-17, 453,054 B, 1,944 lines), CHECKPOINT-V2-VERIFICATION.md (2026-10-27), CHECKPOINT-COORDINATOR.md (2026-10-26). MEMORY.md mtime 2026-11-22.
- 0 new files in sprite-art + sprites-bake since 2026-11-24 16:26 CST (find -newermt, count 0).
- Bake counts unchanged: sheets-rigged Dorowani 27 renders, Gabu 31 renders (sheets-rigged total 136 files); renders-v2 44 PNGs (22 dorowani + 22 gabu); sheets-v2 56 files (28 dorowani + 28 gabu; prior run said 57 — counting-basis difference, 0 new files proves no change); v2-proof 67 files.
- No Blender running (pgrep -x blender exit 1; pgrep -af matched only the check shell itself).
- VM rebooted since last run: btime 1795842768 (was 1795557140 on 2026-11-24), uptime 34 min at check, /tmp wiped (1 percent used). Disk /home/hatch 76 percent used, 36G free.
- Writes healthy: probes sprite-art-probe-2346a.txt (hidden_files, 84 B, md5 184d8f27) + /tmp sprite-art-probe-2346b.txt (84 B, md5 7b5d1a93) FULL-OK (creates + appends rc=0, tails verified). No EDQUOT.
- No sprite-art worker active. One running subagent is the animation-wiring 2696 WALK land worker (western-heart-anims lane, not sprite art) — no duplication.
- No continuation spawned: owed items remain gated (coordinator Still below 100 percent: distinct-walk-complete 33/51 = 65 percent, treatments wiring patch dirty-clone blocker, retarget 70/125 per creature = 56 percent, native 512px previews, Title A2/I4 Mars pick, Step 1 PR batch, Shadows/Steps 4-6/Step 3 PRs; Phase A gate definition explicitly staged for parent/Mars, not to be presumed). Same gating as the 2026-11-24 16:06 + 16:26 runs.
- No repo touched, no push, no PR, no deletions this run. No goal timeline entry (no sprite-art progress; main move already recorded by the 23:45 autonomous-continue run).
