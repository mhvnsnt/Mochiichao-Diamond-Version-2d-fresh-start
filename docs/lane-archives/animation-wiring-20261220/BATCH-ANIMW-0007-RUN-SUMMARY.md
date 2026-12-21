# BATCH ANIMW-0007 RUN — CHECK SUMMARY

- Run label: animw-0007 RUN (scheduled mochiichao-animation-wiring-continue run,
  NOT a parent-dispatched slot run — no parent slot number is claimed here)
- Date: Sat 2026-12-05 00:07 CST (2026-12-05 06:07 UTC)
- Lane home: ~/workspace/mochiichao-work/western-heart-anims/
- Verdict: CHECK PASS — no new batch to wire; state verified, run family
  eye-checked firsthand.
- Next unwired batch: NONE. All 128 clips wired; the 3 pending actions are
  closed decisions (no segment exists; no segment invented). Upstream has no
  new candidate file since the 2812 baseline (identical bytes).
- Parallel-lane note: batch 2813 RUN landed during this run by a parallel
  worker (BATCH-2813-RUN-LAND-SUMMARY.md, 10,947 B, md5
  a4994392ee50edc481567fdf9bd1ad63, mtime 2026-12-05 06:08 UTC, observed
  firsthand). This run claimed no slot and wrote no 2813/run0005 file.

## 1. Gate probes (own series animw-0007a)
- Create + append rc=0 in all 4 paths, tails verified
  ("animw-0007 gate create 1" / "animw-0007 gate append 2", 50 B each,
  md5 ac7cb2d9f6870b9415e62b8bd3d13a2c):
  /tmp/animw-0007a.txt, ~/animw-0007a.txt,
  lane-home animw-0007a.txt, goal hidden_files/animw-0007a.txt
- Bulk write: hidden_files/worker-bulk-animw0007b.txt, 5,500 B,
  md5 90ccf01d7a44584a408c529991f2e23e — verified on disk.
  (First bulk attempt worker-bulk-animw0007.txt was 5,514 B, md5
  d485eb6c20649a67326aa50cb30e75c8, kept as-is, not overwritten.)
- No EDQUOT anywhere. Gate FULL-OK.
- Boot: btime 1796448500 — same boot as the 2812/2813 runs; no new reboot
  during this run. Disk: 76 percent used / 37G free (/home/hatch 150G,
  112G used); /tmp 6 percent used.

## 2. Fresh upstream re-verification (custom.github-api connector route)
- Access proved first: github_api.py me rc=0, login mhvnsnt.
- Script: wh_batch_animw0007_check_run.py (2,596 B, md5
  20d3d1b764e4c737ccad94a374b70ba7; baseline = 2812 run0000 fresh file).
- Fresh record: hidden_files/wh_batchanimw0007_land_fresh_upstream.json
  (9,200 B, md5 624099ffcbf609e540dd7239aad7c87d — byte-identical to the
  2812 run0000 baseline, same md5, cmp identical).
- Head/PRs: hidden_files/wh_batchanimw0007_head_prs.json (490 B, md5
  0a5b9839cebec00cbda952bc44ec4725).
- Entry-level comparison (name/sha/size/type, normalized) vs 2812 baseline:
  ALL 6 DIRS IDENTICAL, 0 diffs, 0 errors. Changed: 0/62 = 0 percent.
  - mhvnsnt/western-heart/anims/show/cape-jones: 13 entries
  - mhvnsnt/western-heart/assets/free-pull-1/cmu-mocap/fighting: 16 entries
  - mhvnsnt/western-heart/game/assets/anim/oss/community: 11 entries
  - mhvnsnt/cape-jones/3d-assets/animation/mocap-cmu: 15 entries
  - mhvnsnt/cape-jones/3d-assets/animation/mocap-sit: 2 entries
  - mhvnsnt/AshLane-prototype/public/motion/ual: 5 entries
- Western-heart main head UNCHANGED since 2812:
  39c142e5add6e38fc4afa3833681181f5ea13155 (2026-12-05T03:07:36Z, Merge
  PR #1889). Fresh-start main head UNCHANGED:
  4d43886e6b0122c8160409a41c6a2b096ec63fed (2026-12-05T02:59:21Z, Merge
  PR #432). No candidate-dir change — no new clip exists to pull.
- Consequence: no file pulled, no manifest edit, no loader change this run.
  The next batch appears only when a candidate dir gains a file.

## 3. Manifest + staging (no edit)
- wiring-manifest.json md5 5fea771be977af36996052af5091355d (158,555 B) —
  UNCHANGED, as required. No manifest edit made.
- INVENTORY.md md5 a34f1491b0711723af27593d4d720659 (64,015 B) — untouched.
- wiring-loader.ts md5 e0f9940cc2ec8c0958dcc8f4378d37a9 (10,850 B) — untouched.
- Staging totals: 58 files / 115,629,453 B (staging 41 / 69,784,272 B;
  staging-cape-jones 15 / 37,930,757 B; staging-ual2 2 / 7,914,424 B) — match.
- Clips: 128, 0 missing staged_path, 0 missing preview. Previews: 209 present.
- Verification mix: verified-direct-preview 111, verified-joint-render 10,
  partial-direct-preview 5, verified-fk-stick-render 2 (111+10+5+2 = 128).
- Manifest counts confirm: files_pulled 58, total_bytes 115629453,
  clips_wired 128, previews_rendered 209.
- Pending actions still 3, all closed: intro, attack-kick (from 143_24),
  A_TPose — see manifest pending_not_wired reasons.
- Retarget: 0/128 = 0 percent done (all 128 clips retarget_status pending).
- Wiring completeness: upstream candidates wired 62/62 = 100 percent;
  clips 128; actions resolving per slot 88/88 = 100 percent (both slots,
  see loader sweep); pending 3 held with reasons; retarget 0/128 =
  0 percent (owed, not claimed).

## 4. Loader check (bun, exit 0)
- Script: hidden_files/wh_batch_animw0007_loader_check.mts (1,900 B, md5
  bc59efdcfaef911d6517664ffc83e4fb; fresh for this run; run family +
  spot-check set + full both-slot sweep).
- Log: hidden_files/wh_batch_animw0007_loader_check.log (4,689 B, md5
  98569e4f2c1e7eb1319a6cd1f0ad94a8), exit 0.
- clips: 128, actions human-player: 88, actions human-npc: 88
- Run-family resolutions (all as required):
  run => quat-run | Sprint_Loop | 0-16 | verified-direct-preview
  jog => quat-jog | Jog_Fwd_Loop | 0-22 | verified-direct-preview
  sprint => null, pendingReason null (no clip, no pending record — as printed)
- Run family exhaustive: 3 clips across 2 actions (run x2, jog).
- Spot-checks (all as required): walk, guard, dance, idle, sit resolve to
  their settled clips; intro / attack-kick (from 143_24) / A_TPose => null
  with their documented pendingReasons.
- Full sweep: human-player 88/88 = 100 percent, human-npc 88/88 =
  100 percent.

## 5. Eye-check — RUN family, 3 previews / 3 distinct clips
Each image looked at firsthand this run (no PASS from md5 alone).
1. previews/run.png — 448f38ba, 375,270 B — PASS.
   Gold mannequin leaning forward in sprint, one knee lifted, opposite
   arm pumped forward, trailing leg extended: clear sprint read.
   Matches verified-direct-preview record.
2. previews/b3-quat-Jog_Fwd_Loop.png — 21f7f64b, 375,217 B — PASS.
   Mannequin in jogging stride with bent-arm pump, torso more upright
   than the sprint frame: clear jog read, distinct from run.
   Matches verified-direct-preview record.
3. previews/b5-run-0203-88-side.png — f181f997, 332,679 B — PASS.
   Grey stick figure side view, wide running stride, elbows bent
   pumping: clear run read. Matches verified-direct-preview (CMU 02_03).
- Eye-check result: 3/3 PASS. No new previews rendered this run.

## 6. Guardrails kept
- Local-staging-only: no GitHub push, no PR, no repo writes, no git commits,
  no deletions, no overwrites. wiring-manifest.json, INVENTORY.md,
  wiring-loader.ts untouched (upstream 0 changed, so check-only run with
  NO manifest change). No repo was touched. No work-clone git changes,
  no src/assets/ changes.
- No Tekken-derived or unclear-origin material pulled/wired/staged for
  public push; CMU/open or Quaternius CC0 motion only, local staging only.
  No new file pulled this run (0 new files). No payments, no Kaggle
  notebook/dataset creation, no paid tools.
- New files this run: /tmp/animw-0007a.txt, ~/animw-0007a.txt,
  lane-home animw-0007a.txt, hidden_files/animw-0007a.txt,
  hidden_files/worker-bulk-animw0007.txt,
  hidden_files/worker-bulk-animw0007b.txt,
  wh_batch_animw0007_check_run.py,
  hidden_files/wh_batchanimw0007_land_fresh_upstream.json,
  hidden_files/wh_batchanimw0007_head_prs.json,
  hidden_files/wh_batch_animw0007_loader_check.mts,
  hidden_files/wh_batch_animw0007_loader_check.log, and this summary.

## 7. Next
- Next batch: NONE until a candidate dir gains a file. Land-series next
  after 2813 RUN is 2814 DANCE (parallel lane, not claimed here).
- Owed (with counts): retarget 0/128 = 0 percent (firsthand verified this
  run: 128/128 pending); pending_not_wired 3 (intro, attack-kick from
  143_24, A_TPose) held with documented reasons (firsthand verified).

## Self-verification (appended after first write)
- Lane-home BATCH count before this file: BATCH-*.md 2687; *-SUMMARY.md 2683; *-LAND-SUMMARY.md 267
- Lane-home BATCH count after (with this file): see final recount in run log
animw-0007 final recount: BATCH-*.md 2688; *-SUMMARY.md 2684; *-LAND-SUMMARY.md 267
