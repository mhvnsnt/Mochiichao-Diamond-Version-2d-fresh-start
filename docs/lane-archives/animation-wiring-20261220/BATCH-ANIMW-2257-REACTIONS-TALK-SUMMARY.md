# BATCH ANIMW-2257 REACTIONS/TALK — CHECK SUMMARY

- Run label: animw-2257 REACTIONS/TALK (scheduled animation-wiring-continue run,
  NOT a parent-dispatched slot run — no parent slot number is claimed here)
- Date: Sat 2026-11-21 ~22:57–23:05 CST (2026-11-22 ~04:57–05:05 UTC)
- Lane home: ~/workspace/mochiichao-work/western-heart-anims/
- Verdict: CHECK PASS — no new batch to wire; state verified, reactions/talk
  family eye-checked firsthand.
- Next unwired batch: NONE. All 127 clips wired; the 4 pending actions are
  closed decisions (no segment exists; no segment invented). Upstream has no
  new candidate file since the 2257 baseline (identical to 2247/2107).

## 1. Gate probes (own series animw-2257a)
- Create + append rc=0 in all 4 paths, tails verified
  ("animw-2257a gate create 1" / "animw-2257a gate append 2"):
  /tmp/animw-2257a.txt, ~/animw-2257a.txt,
  lane-home animw-2257a.txt, goal hidden_files/animw-2257a.txt
- Bulk write: hidden_files/worker-bulk-animw2257.txt, 5,500 B,
  md5 23350b3e — verified on disk.
- No EDQUOT (Errno 122) anywhere. Gate FULL-OK.
- Boot: Nov 22 04:42:37 UTC (btime 1795322557) — still reboot #57, same as
  the 2247 run; no new reboot during this run.
  Disk: 76% used / 39.2G free. No concurrent worker at run start.

## 2. Fresh upstream re-verification (custom.github-api connector route)
- Script: wh_batch_animw2257_check_run.py (adapted from the 2247 script;
  baseline = 2247 fresh file).
- Fresh record: hidden_files/wh_batchanimw2257_land_fresh_upstream.json
  (md5 624099ff — identical bytes to the 2247 AND 2107 AND 2571 AND 2567
  baselines).
- Head/PRs: hidden_files/wh_batchanimw2257_head_prs.json.
- Entry-level comparison (name/sha/size/type, normalized) vs 2247 baseline:
  ALL 6 DIRS IDENTICAL, 0 diffs, 0 errors.
  - mhvnsnt/western-heart/anims/show/cape-jones: 13 entries
  - mhvnsnt/western-heart/assets/free-pull-1/cmu-mocap/fighting: 16 entries
  - mhvnsnt/western-heart/game/assets/anim/oss/community: 11 entries
  - mhvnsnt/cape-jones/3d-assets/animation/mocap-cmu: 15 entries
  - mhvnsnt/cape-jones/3d-assets/animation/mocap-sit: 2 entries
  - mhvnsnt/AshLane-prototype/public/motion/ual: 5 entries
- Western-heart main head MOVED since 2247: b05089250c544005c03c334e556816e0c6972952
  (PR #1830) -> 9f65d26a70baacf54125f8509cb3e1031eef0d9c (2026-11-22T04:49:01Z,
  Merge PR #1831: Lane 1D: DOA6 complete animation bank (GTAV06 .ifp packs ->
  wh-anim/1)). Open PRs: 48 -> 47.
  No candidate-dir change — the head move does not touch any animation
  source dir, so no new clip exists to pull.
- NOTE (not a batch, no action): PR #1831 lands a DOA6 (Dead or Alive 6)
  animation bank under wh-anim/1. It is commercial-game-derived, so it
  would be RESTRICTED by the inventory's status rules and is NOT a
  candidate for wiring; it is recorded here only so the next inventory
  pass can decide whether to list it. No file pulled, no manifest edit.
- Consequence: no file pulled, no manifest edit, no loader change this run.
  The next batch appears only when a candidate dir gains a file.

## 3. Manifest + staging (no edit)
- wiring-manifest.json md5 a0ae2efdfd3e18ffa7ce28066f7a1baf — UNCHANGED
  since 2541, as required. No manifest edit made.
- Staging totals: 58 files / 115,629,453 B (staging 41 / 69,784,272 B;
  staging-cape-jones 15 / 37,930,757 B; staging-ual2 2 / 7,914,424 B) — match.
- Clips: 127, 0 missing staged_path, 0 missing preview. Previews: 205 present.
- Manifest counts confirm: files_pulled 58, total_bytes 115629453,
  clips_wired 127, previews_rendered 205. Reactions/talk actions: 12 clips.
- Pending actions still 4, all closed: intro, attack-kick (from 143_24),
  Pistol_Shoot, A_TPose — see manifest pending_not_wired reasons.

## 4. Loader check (bun, exit 0)
- Script: wh_batch_animw2257_loader_check.mts (adapted from the 2247 script;
  header fixed to REACTIONS/TALK; reactions/talk actions added to the check
  list).
- Log: wh_batch_animw2257_loader_check.log, exit 0.
- clips: 127, actions human-player: 87
- Reactions/talk resolutions (all as required):
  reaction-anger => cj-reaction-anger-18-10 | 18_10 | 1-1806 (preview 1522) | verified-direct-preview
  reaction-laugh => cj-reaction-laugh-13-14 | 13_14 | 1-2425 (preview 1168; also 901) | verified-direct-preview
  reaction-yes => ual2-reaction-yes | Yes | 0-60 | partial-direct-preview
  reaction-no => ual2-reaction-no | Idle_No_Loop | 0-60 (shake beat ~10-30; static hold ~39-60) | partial-direct-preview
  talk => quat-talk | Idle_Talking_Loop | 0-70 | verified-direct-preview
  talk-phone => ual2-talk-phone | Idle_TalkingPhone_Loop | 0-70 | verified-direct-preview
  wave => cj-wave-13-26 | 13_26 | 1-3029 (preview 1350) | verified-direct-preview
  call => ual2-call | Idle_Rail_Call | 0-60 | verified-direct-preview
  dance => cmu-dance-lambada | cmu_55_02_lambada_loop | 1-72 (preview 36) | verified-direct-preview
  drink => cj-drink-13-09 | 13_09 | 1-1103 | verified-direct-preview
- Spot-checks (all as required):
  run => quat-run | Sprint_Loop | 0-16 | verified-direct-preview
  walk => quat-walk | Walk_Loop | 0-32 | verified-direct-preview
  idle => quat-idle | Idle_Loop | 0-60 | verified-direct-preview
  guard => cmu-guard-13-17 | 3176-3296 TRIM | verified-direct-preview
  sit => quat-sit | Sitting_Idle_Loop | 0-40 | verified-direct-preview
  attack-punch => quat-attack-punch | Punch_Jab | 0-20 | verified-direct-preview
  intro => null (long pendingReason: no bow/walk-in/taunt segment exists)
  attack-kick => null | pendingReason: null (no generic action; the
    specific kick actions are the wired ones)

## 5. Eye-check — REACTIONS/TALK family, 12 previews / 12 distinct clips
Each image looked at firsthand this run (no PASS from md5 alone).
1. previews/b2-anger-1810-1522.png — cfa7afe3, 341,767 B — PASS.
   Stick figure, one arm raised bent, other extended out: emphatic anger
   gesture.
2. previews/b2-laugh-1314-1168.png — c7badb48, 336,588 B — PASS.
   Stick figure, both arms thrown up/out, leaning back: exuberant laugh.
3. previews/b4-ual2-Yes-0_25.png — 4508ffa5, 374,202 B — PASS (as
   partial-direct-preview, as recorded). Mannequin, one fist raised to
   face height, head slightly bowed: emphatic nod beat. A nod is a head
   motion a single still reads weakly — that is why this stays partial;
   not upgraded.
4. previews/b7-ual2-Idle_No_Loop-14-front.png — 42295d71, 384,635 B —
   PASS (as partial-direct-preview, as recorded). Mannequin front view,
   head bowed, arms at sides, inside the ~10-30 shake beat. A head-shake
   is lateral motion a single front still reads weakly — stays partial;
   not upgraded.
5. previews/talk.png — d8081efc, 379,436 B — PASS.
   Mannequin, head bowed, both hands held forward together at chest:
   talking gesture.
6. previews/b4-ual2-Idle_TalkingPhone_Loop.png — 04893c3b, 382,652 B — PASS.
   Mannequin, one hand raised to the ear, other at chest: clear phone-call
   pose.
7. previews/b2-wave-1326-1350.png — b4520822, 336,440 B — PASS.
   Stick figure, one arm raised high, other out to side: clear wave.
8. previews/b4-ual2-Idle_Rail_Call.png — 298b75a8, 380,067 B — PASS.
   Mannequin, one arm raised forward/up with open hand, body leaning:
   beckoning/call gesture.
9. previews/b2-dance-lambada-36.png — 8605a798, 337,824 B — PASS.
   Stick figure mid-dance, arms out, one leg lifted.
10. previews/b5-drink-1309-851.png — 6e48abe4, 339,386 B — PASS.
    Stick figure, one hand raised to mouth/head level, other arm hanging:
    drinking pose.
11. previews/b5-talk-1808-1251.png — 1c8d64fc, 337,716 B — PASS.
    Stick figure, both arms raised wide in an open gesture: talking.
12. previews/b3-quat-Sitting_Talking_Loop.png — da830376, 390,408 B — PASS.
    Mannequin seated, hands together gesturing forward: seated talking.

## 6. Guardrails kept
- Local staging only. No GitHub push, no work-clone git changes,
  no src/assets/ changes, no clobbering other lanes. No file pulled
  (upstream identical). No payments, no Kaggle, no paid tools.
- No Tekken-derived or unclear-origin file touched; the 4 pending
  actions stay unwired (closed decisions, no segment invented).
- No collapse during this run. Clearance holding since reboot #57
  (04:42:37 UTC).

## 7. Next
- Next unwired batch: NONE — appears only when a candidate dir gains a file.
- Next run: re-verify upstream vs this run's 2257 baseline; eye-check the
  next un-checked family (e.g. farm / interact / hit-reactions).
- Open question for a future inventory pass (not this lane's dispatch):
  whether to list the new wh-anim/1 DOA6 bank (PR #1831) in INVENTORY.md
  as RESTRICTED. No wiring consequence either way.
