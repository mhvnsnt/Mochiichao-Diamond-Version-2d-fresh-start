# Animation-wiring-continue run — 2026-11-28 00:27 CST

- **Job:** mochiichao-animation-wiring-continue (scheduled 2026-11-28 00:27:10 CST, America/Chicago)
- **Verdict for this run:** NO NEW LAND BY THIS RUN — next slot 2707 GUARD was already in-flight by the parallel autonomous-continue 00:25 CST worker and landed during this run; verified firsthand here, NOT re-landed, no duplicate written. Local staging only; no repo/PR/push/git/src-assets changes, no deletions, no overwrites of parallel files.
- **Rotation:** WALK -> RUN -> DANCE -> GUARD repeating. Chain: 2703 GUARD -> 2704 WALK -> 2705 RUN -> 2706 DANCE -> 2707 GUARD (parallel-landed) -> 2708 WALK (next).

## Parallel worker identified firsthand

- At run start, `BATCH-2707*` did not exist in lane home, but 2707 artifacts already existed in goal hidden_files (fetch script, fresh upstream JSON, probes, loader check mts+log, mtimes 06:26-06:27 UTC).
- `subagent.list` showed one active worker owned by scheduled run `mochiichao-autonomous-continue` (run_id 7140cc3e-47f0-43c1-bc4a-570ccd57b7df), prompt: animation-wiring LAND worker for batch 2707 GUARD, 2026-11-28 00:25 CST. That worker owned slot 2707; this run did not dispatch a competing 2707 worker and did not write any `BATCH-2707*`, `fetch_upstream_2707*`, or `wh_batch2707_land*` file.

## 2707 GUARD landing verified firsthand (parallel-landed, not re-landed)

- Land file appeared during this run: `~/workspace/mochiichao-work/western-heart-anims/BATCH-2707-GUARD-LAND-SUMMARY.md`
  - On-disk: 11,227 B, md5 `c3cbcab1a592d2ada22a60fb6ad5ce29`, mtime 2026-11-28 06:28:03 UTC
  - First-write per its self-verification block: 10,944 B, md5 `31568811f71e4130e21bdacbb4aeda40`
  - Read in full in this run. Cross-checks firsthand: fetch script 2,550 B md5 `fe198c55b7d1ac79a3a6a9d44d9a4375` (matches file claim), loader mts 1,071 B md5 `4d921846161d2e67a75ef0027eccf588` (matches), loader log 4,668 B md5 `ebc00698ba6017640801c198bbf4b6f1` (matches).
- Previous batches verified firsthand: 2706 DANCE 10,567 B md5 `4078371e80b460c55d5c75ae191f889c` mtime 2026-11-28 06:22:19 UTC; 2703 GUARD (previous GUARD) 10,966 B md5 `0b31796da7b05aa3b9cc4babd1c56901` mtime 2026-11-28 06:15:10 UTC. Neither re-landed.
- Lane-home BATCH totals after 2707: 2,577 `BATCH-*.md` / 2,572 `BATCH-*-SUMMARY.md` / 161 LAND summaries (before 2707: 2,576 / 2,571 / 160).

## Upstream (read-only verification; no re-fetch by this run)

- Parallel fresh JSON `wh_batch2707_worker_fresh_upstream.json`: 9,200 B, md5 `624099ffcbf609e540dd7239aad7c87d`, identical to 2706 baseline JSON (same size/md5; parsed equality True in this run).
- Result: 6 dirs, 62 entries, 0 changed (62/62 = 100% current). Per-dir: AshLane-prototype/public/motion/ual 5; cape-jones mocap-cmu 15; cape-jones mocap-sit 2; western-heart anims/show/cape-jones 13; western-heart cmu-mocap/fighting 16; western-heart oss/community 11.
- Main heads recorded in the 2707 land file from its fetch (not re-fetched here): western-heart `54cf05f4e1ecdbaf76aad15b01f2139627a2ee8a` (PR #1868, 2026-11-27T22:08:24Z); fresh-start `2f544714362d992a42947d9c76692859148ce281` (PR #431, 2026-11-27T16:06:59Z). No new candidate file to pull; no file pulled, no clip wired, no manifest change by either run.

## Manifest + loader (fresh firsthand in this run)

- `wiring-manifest.json`: 158,555 B, md5 `5fea771be977af36996052af5091355d`, mtime 2026-11-24 06:12:26 UTC (unchanged).
- Counts: 128 clips wired; 88 distinct actions resolvable per slot; action_vocabulary 84 words; pending_not_wired 3 (intro; attack-kick (from 143_24); A_TPose — all unwired by proof, no segment invented).
- Integrity (python, read-only): staged files present 128/128 = 100% (0 missing), previews present 0 missing; staged on disk 58 files, 115,629,453 bytes (staging 41 / 69,784,272 + staging-cape-jones 15 / 37,930,757 + staging-ual2 2 / 7,914,424); previews on disk 209 PNGs.
- Verification mix: verified-direct-preview 111, verified-joint-render 10, partial-direct-preview 5, verified-fk-stick-render 2. Retarget: 0/128 = 0% (all pending; not attempted).
- GUARD family: `cmu-guard-13-17` (guard, frames 3176-3296 TRIM preview 3236, verified-direct-preview, previews/b2-guard-1317-3236.png), `quat-guard-enter` (guard, Punch_Enter frames 0-20, verified-direct-preview, previews/b3-quat-Punch_Enter.png), `ual2-guard-sword` (guard-sword, Sword_Block frames 0-29, verified-direct-preview, previews/b4-ual2-Sword_Block.png).
- Independent loader re-run by this run (distinct files, no overwrite): `wh_batch2707_animw0027_loader_check.mts` (1,172 B, md5 `7467d15034342dbde4eb6d5527f3b680`, lane home) with Node v24.22.1 against `wiring-loader.ts` (10,850 B, md5 `e0f9940cc2ec8c0958dcc8f4378d37a9`), log `wh_batch2707_animw0027_loader_check.log` in goal hidden_files (4,668 B, md5 `ebc00698ba6017640801c198bbf4b6f1`), rc=0. Result: FULL SWEEP PASS 88/88 = 100% per slot (human-player and human-npc); guard => cmu-guard-13-17; guard-sword => ual2-guard-sword; pending intro / attack-kick (from 143_24) / A_TPose return null with manifest reasons. Log is byte-identical to the parallel worker's loader log (`diff` rc=0).
- Wiring completeness: pull/wire scope 128 clips wired, 3 pending unwired by proof, 62/62 = 100% upstream entries accounted for — no unwired candidate file left in the 6 watched dirs. Remaining outside this lane's local-staging limits: retarget pass 0/128 = 0% and a later PR decision.

## Eye-check — GUARD family (viewed firsthand in this run)

- `previews/b2-guard-1317-3236.png` (343,278 B, md5 `572dbcce1e9e95ced921fd38a9800822`): grey stick figure, staggered boxing stance, both forearms raised in front of head/torso in guard hold, legs braced wide. PASS.
- `previews/b3-quat-Punch_Enter.png` (380,967 B, md5 `6300c69db666290eca34df1d2aceaf60`): gold mannequin, both fists raised to chin/face height, elbows tucked, stepping into guard stance. PASS.
- `previews/b4-ual2-Sword_Block.png` (390,012 B, md5 `808c2ceb8b5c385dcfcf5b7d5c44119b`): gold mannequin, crouched braced stance, arms out to sides; no sword prop visible in this single mid-frame, reads as braced block stance. PASS as recorded.
- No new preview rendered (no new clip). No Tekken-derived or unclear-origin material pulled/wired/staged for public push; wired material remains CMU/open or Quaternius CC0 motion only, local staging only.

## Gate probes for this run (distinct animw0027 series) — FULL-OK

- Goal hidden_files `parent-probe-animw0027a.txt`: create/append/second-append rc=0, 97 B, md5 `2fb1e076782b5cdc4f94f62263d387ac`, tails verified.
- `/tmp/parent-probe-animw0027b.txt`: create/append/second-append rc=0, 97 B, md5 `0e0caa1b192b77b5d2e02700fcd481f4`, tails verified.
- Goal hidden_files `parent-bulk-animw0027.txt`: 5,500 B, md5 `23350b3ee6f02028c2d68babc7aa78b9`, rc=0.
- Boot btime 1795842768 (2026-11-27 23:12:48 CST) stable; disk /home/hatch 36G free of 150G (76% used), /tmp 498M avail. No collapse, no flap.
- Parallel worker's own probes (run2707 series) also verified read-only: both paths present with create/append/second-append lines; bulk 5,500 B md5 `aea4136523edd9484b1cd6bf5f95a022`.

## Bookkeeping / goal entry

- Goal entry for 2707 already exists from the parallel parent: `goal_update_c35cc2bdcbae` (2026-11-28T06:28:28Z, "Batch 2707 GUARD landed"), verified via read-only DB query in this run. No duplicate goal entry created by this run.
- No `BATCH-2708*` land file existed at final check. Next: **2708 WALK**. If fresh upstream again shows 0 changed, land as verification batch with no manifest change; if a new candidate appears, pull motion/index only (under 30 MB), wire into manifest + loader, eye-check one frame before landing. Left for the next scheduled run to avoid racing the 00:30 autonomous-continue dispatch.
