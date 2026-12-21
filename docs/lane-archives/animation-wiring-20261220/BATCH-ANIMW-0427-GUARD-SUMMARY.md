# BATCH ANIMW-0427 GUARD — CHECK SUMMARY

- Run label: animw-0427 GUARD (scheduled mochiichao-animation-wiring-continue run,
  NOT a parent-dispatched slot run — no parent slot number is claimed here)
- Date: Sat 2026-11-28 ~04:27 CST (2026-11-28 ~10:27 UTC)
- Lane home: ~/workspace/mochiichao-work/western-heart-anims/
- Verdict: CHECK PASS — no new batch to wire; state verified, guard/block
  family eye-checked firsthand.
- Next unwired batch: NONE. All 128 clips wired; the 3 pending actions are
  closed decisions (no segment exists; no segment invented). Upstream has no
  new candidate file since the 2762 baseline (identical bytes).

## 1. Gate probes (own series animw-0427a)
- Create + append rc=0 in all 4 paths, tails verified
  ("animw-0427a gate create 1" / "animw-0427a gate append 2", 52 B each,
  md5 8140987ce6deed909b4f56a8db67f78f):
  /tmp/animw-0427a.txt, ~/animw-0427a.txt,
  lane-home animw-0427a.txt, goal hidden_files/animw-0427a.txt
- Bulk write: hidden_files/worker-bulk-animw0427.txt, 5,500 B,
  md5 4d7369bf5176fd1ae39bb78d2f56c7e7 — verified on disk.
- No EDQUOT (Errno 122) anywhere. Gate FULL-OK.
- Boot: btime 1795858388 — same boot as the 2762 run; no new reboot
  during this run. Disk: 76% used / 36G free.

## 2. Fresh upstream re-verification (custom.github-api connector route)
- Access proved first: github_api.py me rc=0, login mhvnsnt.
- Script: wh_batch_animw0427_check_run.py (adapted from the 2257 script;
  baseline = 2762 run0425 fresh file).
- Fresh record: hidden_files/wh_batchanimw0427_land_fresh_upstream.json.
- Head/PRs: hidden_files/wh_batchanimw0427_head_prs.json.
- Entry-level comparison (name/sha/size/type, normalized) vs 2762 baseline:
  ALL 6 DIRS IDENTICAL, 0 diffs, 0 errors.
  - mhvnsnt/western-heart/anims/show/cape-jones: 13 entries
  - mhvnsnt/western-heart/assets/free-pull-1/cmu-mocap/fighting: 16 entries
  - mhvnsnt/western-heart/game/assets/anim/oss/community: 11 entries
  - mhvnsnt/cape-jones/3d-assets/animation/mocap-cmu: 15 entries
  - mhvnsnt/cape-jones/3d-assets/animation/mocap-sit: 2 entries
  - mhvnsnt/AshLane-prototype/public/motion/ual: 5 entries
- Western-heart main head UNCHANGED since 2762: 54cf05f4e1ecdbaf76aad15b01f2139627a2ee8a
  (2026-11-27T22:08:24Z, Merge PR #1868). Open PRs observed: 34.
  No candidate-dir change — no new clip exists to pull.
- Consequence: no file pulled, no manifest edit, no loader change this run.
  The next batch appears only when a candidate dir gains a file.

## 3. Manifest + staging (no edit)
- wiring-manifest.json md5 5fea771be977af36996052af5091355d (158,555 B) —
  UNCHANGED, as required. No manifest edit made.
- INVENTORY.md md5 a34f1491b0711723af27593d4d720659 (64,015 B) — untouched.
- wiring-loader.ts md5 e0f9940cc2ec8c0958dcc8f4378d37a9 (10,850 B) — untouched.
- Staging totals: 58 files / 115,629,453 B (staging 69,784,272 B;
  staging-cape-jones 37,930,757 B; staging-ual2 7,914,424 B) — match.
- Clips: 128, 0 missing staged_path, 0 missing preview. Previews: 209 present.
- Manifest counts confirm: files_pulled 58, total_bytes 115629453,
  clips_wired 128, previews_rendered 209. Guard/block actions: 5 clips
  (guard x2, guard-sword, attack-block x2).
- Pending actions still 3, all closed: intro, attack-kick (from 143_24),
  A_TPose — see manifest pending_not_wired reasons. (Pistol_Shoot, pending
  in the 2257 run at 127 clips, is now wired as quat-attack-pistol-shoot;
  clips 127 -> 128, pending 4 -> 3 since 2257.)
- Retarget: 0/128 = 0% done (all 128 clips retarget_status pending).

## 4. Loader check (bun, exit 0)
- Script: wh_batch_animw0427_loader_check.mts (fresh for this run;
  guard family + spot-check set + full both-slot sweep).
- Log: wh_batch_animw0427_loader_check.log, exit 0.
- clips: 128, actions human-player: 88, actions human-npc: 88
- Guard-family resolutions (all as required):
  guard => cmu-guard-13-17 | 13_17 (Boxing) TRIMMED guard hold | 3176-3296 TRIM (preview 3236) | verified-direct-preview
  guard-sword => ual2-guard-sword | Sword_Block | 0-29 | verified-direct-preview
  attack-block => cmu-attack-block-144-26 | 144_26 (Block) | 1-3348 | verified-direct-preview
- Spot-checks (all as required):
  run => quat-run | Sprint_Loop | 0-16 | verified-direct-preview
  walk => quat-walk | Walk_Loop | 0-32 | verified-direct-preview
  idle => quat-idle | Idle_Loop | 0-60 | verified-direct-preview
  dance => cmu-dance-lambada | cmu_55_02_lambada_loop | 1-72 (preview 36) | verified-direct-preview
  sit => quat-sit | Sitting_Idle_Loop | 0-40 | verified-direct-preview
  attack-punch => quat-attack-punch | Punch_Jab | 0-20 | verified-direct-preview
  intro => null (long pendingReason: no bow/walk-in/taunt segment exists)
  attack-kick => null | pendingReason: null (no generic action; the
    specific kick actions attack-front-kick / attack-jump-kick /
    attack-karate-kick / attack-roundhouse-kick / attack-spin-kick
    are the wired ones)
- Full sweep: human-player 88/88 = 100%, human-npc 88/88 = 100%.

## 5. Eye-check — GUARD/BLOCK family, 5 previews / 5 distinct clips
Each image looked at firsthand this run (no PASS from md5 alone).
1. previews/b2-guard-1317-3236.png — 572dbcce, 343,278 B — PASS.
   Stick figure, both forearms raised vertical in front of the head,
   wide staggered stance: clear boxing guard.
2. previews/b3-quat-Punch_Enter.png — 6300c69d, 380,967 B — PASS.
   Gold mannequin, both fists up at face height, stepping in: guard entry.
3. previews/b4-ual2-Sword_Block.png — 808c2ceb, 390,012 B — PASS.
   Gold mannequin leaning into a braced stance, arms out and down.
   Reads as a block-ready stance; no weapon prop is visible in the
   render, consistent with the clip record.
4. previews/attack-block-14426.png — 261bf7c9, 347,844 B — PASS.
   Stick figure, one forearm raised bent, other tucked across, wide
   stance: block/guard pose.
5. previews/attack-block-14407b.png — 157b8242, 346,590 B — PASS.
   Stick figure, both arms bent in front of the torso, staggered
   stance: block pose.
- Eye-check: 5/5 = 100% PASS.

## 6. Guardrails kept
- Local staging only. No GitHub push, no work-clone git changes,
  no src/assets/ changes, no clobbering other lanes. No file pulled
  (upstream identical). No payments, no Kaggle, no paid tools.
- No Tekken-derived or unclear-origin file touched; the 3 pending
  actions stay unwired (closed decisions, no segment invented).
- No collapse during this run. Boot unchanged (btime 1795858388).

## 7. Next
- Next unwired batch: NONE — appears only when a candidate dir gains a file.
- Next run: re-verify upstream vs this run's animw-0427 baseline; eye-check
  the next un-checked family (e.g. farm / interact / hit-reactions).
- Owed: retarget 0/128 = 0% (all pending); pending_not_wired 3 held
  with documented reasons.
