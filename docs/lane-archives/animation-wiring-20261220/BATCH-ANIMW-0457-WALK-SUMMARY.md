# BATCH ANIMW-0457 WALK — CHECK SUMMARY

- Run label: animw-0457 WALK (scheduled mochiichao-animation-wiring-continue run,
  NOT a parent-dispatched slot run — no parent slot number is claimed here)
- Date: Sat 2026-11-28 04:57 CST (2026-11-28 10:57 UTC)
- Lane home: ~/workspace/mochiichao-work/western-heart-anims/
- Verdict: CHECK PASS — no new batch to wire; state verified, walk family
  eye-checked firsthand.
- Next unwired batch: NONE. All 128 clips wired; the 3 pending actions are
  closed decisions (no segment exists; no segment invented). Upstream has no
  new candidate file since the 2767 run0450 baseline (identical bytes).
- Parallel-lane note: batch 2767 GUARD landed before this run
  (BATCH-2767-GUARD-LAND-SUMMARY.md, 12,080 B, mtime 2026-11-28 10:52 UTC,
  observed firsthand). This run claimed no slot and wrote no run0450 file.

## 1. Gate probes (own series animw-0457a)
- Create + append rc=0 in all 4 paths, tails verified
  ("animw-0457 gate create 1" / "animw-0457 gate append 2", 50 B each,
  md5 f90f51df39a3356e154b935020d6dd93):
  /tmp/animw-0457a.txt, ~/animw-0457a.txt,
  lane-home animw-0457a.txt, goal hidden_files/animw-0457a.txt
- Bulk write: hidden_files/worker-bulk-animw0457.txt, 5,500 B,
  md5 aea4136523edd9484b1cd6bf5f95a022 — verified on disk.
- No EDQUOT (Errno 122) anywhere. Gate FULL-OK.
- Boot: btime 1795858388 — same boot as the 2763-2767 runs; no new reboot
  during this run. Disk: 76 percent used / 36G free (/home/hatch 150G,
  113G used); /tmp 6 percent used.

## 2. Fresh upstream re-verification (custom.github-api connector route)
- Access proved first: github_api.py me rc=0, login mhvnsnt.
- Script: wh_batch_animw0457_check_run.py (3,701 B; adapted from the
  animw0447 script; baseline = 2767 run0450 fresh file).
- Fresh record: hidden_files/wh_batchanimw0457_land_fresh_upstream.json
  (9,200 B, md5 624099ffcbf609e540dd7239aad7c87d — byte-identical to the
  2767 run0450 baseline, same md5, cmp identical).
- Head/PRs: hidden_files/wh_batchanimw0457_head_prs.json (657 B, md5
  af1d3d1efa2d7c80ae1f64cff6c2b8cb).
- Entry-level comparison (name/sha/size/type, normalized) vs 2767 run0450
  baseline: ALL 6 DIRS IDENTICAL, 0 diffs, 0 errors. Changed: 0/62 =
  0 percent.
  - mhvnsnt/western-heart/anims/show/cape-jones: 13 entries
  - mhvnsnt/western-heart/assets/free-pull-1/cmu-mocap/fighting: 16 entries
  - mhvnsnt/western-heart/game/assets/anim/oss/community: 11 entries
  - mhvnsnt/cape-jones/3d-assets/animation/mocap-cmu: 15 entries
  - mhvnsnt/cape-jones/3d-assets/animation/mocap-sit: 2 entries
  - mhvnsnt/AshLane-prototype/public/motion/ual: 5 entries
- Western-heart main head UNCHANGED since 2767: 54cf05f4e1ecdbaf76aad15b01f2139627a2ee8a
  (2026-11-27T22:08:24Z, Merge PR #1868). Open PRs observed: 34.
  No candidate-dir change — no new clip exists to pull.
- Consequence: no file pulled, no manifest edit, no loader change this run.
  The next batch appears only when a candidate dir gains a file.

## 3. Manifest + staging (no edit)
- wiring-manifest.json md5 5fea771be977af36996052af5091355d (158,555 B) —
  UNCHANGED, as required. No manifest edit made.
- INVENTORY.md md5 a34f1491b0711723af27593d4d720659 (64,015 B) — untouched.
- wiring-loader.ts md5 e0f9940cc2ec8c0958dcc8f4378d37a9 (10,850 B) — untouched.
- Staging totals: 58 files / 115,629,453 B (manifest counts) — match.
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
- Script: wh_batch_animw0457_loader_check.mts (2,178 B, md5
  5e72058ad065403a38cb8b86b88d6e20; fresh for this run; walk family +
  spot-check set + full both-slot sweep).
- Log: wh_batch_animw0457_loader_check.log (10,690 B, md5
  704e3b297c988c044eb4e2e3bd86dd05), exit 0.
- clips: 128, actions human-player: 88, actions human-npc: 88
- Walk-family resolutions (all as required):
  walk => quat-walk | Walk_Loop | 0-32 | verified-direct-preview
  walk-formal => quat-walk-formal | Walk_Formal_Loop | 0-32 | verified-direct-preview
  walk-carry => ual2-walk-carry | Walk_Carry_Loop | 0-48 | verified-direct-preview
  walk-zombie => ual2-walk-zombie | Zombie_Walk_Fwd_Loop | 0-32 | verified-direct-preview
  crouch-walk => quat-crouch-walk | Crouch_Fwd_Loop | 0-48 | verified-direct-preview
  run => quat-run | Sprint_Loop | 0-16 | verified-direct-preview
  jog => quat-jog | Jog_Fwd_Loop | 0-22 | verified-direct-preview
  sprint => null, pendingReason null (no clip, no pending record — as printed)
- Walk family exhaustive: 10 clips across 7 actions
  (walk x3, run x2, crouch-walk, jog, walk-carry, walk-formal, walk-zombie).
- Spot-checks (all as required): guard, dance, idle, sit resolve to their
  settled clips; intro / attack-kick (from 143_24) / A_TPose => null
  with their documented pendingReasons.
- Full sweep: human-player 88/88 = 100 percent, human-npc 88/88 =
  100 percent.

## 5. Eye-check — WALK family, 10 previews / 10 distinct clips
Each image looked at firsthand this run (no PASS from md5 alone).
1. previews/walk.png — 2cadfb9a, 378,836 B — PASS.
   Gold mannequin mid-stride, one foot forward planted, other trailing,
   arms at sides: clear walk read. Matches verified-direct-preview record.
2. previews/run.png — 448f38ba, 375,270 B — PASS.
   Mannequin leaning forward in sprint, one knee lifted high, opposite
   arm pumped forward: clear sprint read. Matches verified-direct-preview.
3. previews/b3-quat-Crouch_Fwd_Loop.png — 0c72d1fc, 384,484 B — PASS.
   Mannequin in deep crouch, knees bent, torso hunched forward, hands
   low: clear crouch-walk read. Matches verified-direct-preview.
4. previews/b3-quat-Walk_Formal_Loop.png — 6ef02cea, 381,257 B — PASS.
   Upright formal walk stride, straight posture, arms controlled:
   formal walk read. Matches verified-direct-preview.
5. previews/b3-quat-Jog_Fwd_Loop.png — 21f7f64b, 375,217 B — PASS.
   Jogging stride with bent-arm pump, less lean than sprint: clear jog
   read, distinct from run. Matches verified-direct-preview.
6. previews/b4-ual2-Walk_Carry_Loop.png — f0ca0b02, 386,824 B — PASS.
   Both hands forward at waist height holding an invisible box while
   walking: clear carry read (prop absent, pose carries it).
   Matches verified-direct-preview.
7. previews/b4-ual2-Zombie_Walk_Fwd_Loop.png — 97727848, 388,059 B — PASS.
   Slumped mannequin, head bowed, stiff arms hanging, shuffling stride:
   clear zombie-walk read. Matches verified-direct-preview.
8. previews/b5-walk-0201-173-side.png — c4671378, 319,455 B — PASS/CONSISTENT.
   Grey stick figure side view mid-stride, legs split front/back, arms
   swinging: walking read. Matches verified-direct-preview (CMU 02_01).
9. previews/b5-walk-0701-159-side.png — 1f582443, 325,027 B — PASS/CONSISTENT.
   Grey stick figure side view walking stride, upright torso: walking
   read. Matches verified-direct-preview (CMU 07_01).
10. previews/b5-run-0203-88-side.png — f181f997, 332,679 B — PASS.
    Grey stick figure wide running stride, elbows bent pumping: clear
    run read. Matches verified-direct-preview (CMU 02_03).
- Eye-check result: 10/10 PASS/CONSISTENT. No new previews rendered this run.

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
- New files this run: /tmp/animw-0457a.txt, ~/animw-0457a.txt,
  lane-home animw-0457a.txt, hidden_files/animw-0457a.txt,
  hidden_files/worker-bulk-animw0457.txt,
  wh_batch_animw0457_check_run.py,
  hidden_files/wh_batchanimw0457_land_fresh_upstream.json,
  hidden_files/wh_batchanimw0457_head_prs.json,
  hidden_files/wh_batch_animw0457_loader_check.mts,
  hidden_files/wh_batch_animw0457_loader_check.log, and this summary.

## 7. Next
- Next batch: NONE until a candidate dir gains a file. Rotation next
  family after WALK would be RUN in the 276x land series (2768 WALK is
  the land-series next; this animw check covered WALK firsthand).
- Owed (with counts): retarget 0/128 = 0 percent (firsthand verified this
  run: 128/128 pending); pending_not_wired 3 (intro, attack-kick from
  143_24, A_TPose) held with documented reasons (firsthand verified).
