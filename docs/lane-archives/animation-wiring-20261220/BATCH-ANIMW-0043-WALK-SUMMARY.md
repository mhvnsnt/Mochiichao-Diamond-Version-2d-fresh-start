# BATCH ANIMW-0043 WALK — CHECK SUMMARY

- Run label: animw-0043 WALK (scheduled mochiichao-animation-wiring-continue
  run, NOT a parent-dispatched slot run — no parent slot number is claimed here)
- Date: Sat 2026-12-05 15:57 CST scheduled run (2026-12-05 ~21:57–21:59 UTC)
- Lane home: ~/workspace/mochiichao-work/western-heart-anims/
- Verdict: CHECK PASS — no new batch to wire; state verified firsthand,
  WALK family + one frame per clip family eye-checked.
- Next unwired batch: NONE. Inventory fully wired 128/128 = 100%; the 3
  pending actions are closed decisions (no segment exists; no segment
  invented). Upstream has no new candidate file vs the animw1547 baseline
  (byte-identical, cmp rc=0).
- Previous animw batch verified firsthand: BATCH-ANIMW-0042-GUARD-SUMMARY.md,
  7,980 B, md5 121cf9682054e2d0898e67cd5298c85a (wc+md5 this session).
  WALK baseline: BATCH-ANIMW-0039-WALK-SUMMARY.md, 10,144 B, md5
  ce6a7bedb13c49eb13dbbc420f20d77e (wc+md5 this session).
- Parallel-lane note: BATCH-3027* absent at start and again immediately
  before this write (2026-12-05T21:58:55Z); no land slot claimed, no
  BATCH-302x file written by this run.
- Boot: btime 1796500526 (same boot as animw-0042; no reboot during this
  run). Disk: 76% used / 37G free (/home/hatch 150G, 112G used).

## 1. Gate probes (own series animw-0043a)

- Create + append rc=0 in all 4 paths, contents verified ("animw-0043 gate
  create 1" / "animw-0043 gate append 2", 50 B each, md5
  eb8f738048e9524013965b45c4c148bb): /tmp/animw-0043a.txt,
  ~/animw-0043a.txt, lane-home animw-0043a.txt,
  goal hidden_files/animw-0043a.txt
- Bulk write: hidden_files/worker-bulk-animw0043.txt, 5,500 B, md5
  a724cd300df539fe7fa68a75cfc6f1e7 — verified on disk.
- No EDQUOT anywhere. Gate FULL-OK.
- Duplicate guard before any animw-0043 write: BATCH-ANIMW-0043* none,
  animw-0043* none (ls rc=2) — PASS. Confirmed again immediately before
  this write.

## 2. Fresh upstream re-verification (custom.github-api connector route)

- Connector check firsthand: github_api.py me rc=0, login mhvnsnt, id
  197314870.
- Script: lane-home fetch_upstream_animw1557_land.py (2,372 B, md5
  2cc2ff4527d599a3868bf05ac5287e3d; sed-adapted from
  fetch_upstream_animw1547_land.py — header, User-Agent
  Muse-GitHub-Api-animw0043-1557, dest; same 6 candidate dirs,
  api.github.com only, no redirects).
- 6 candidate dirs fetched via Contents API: AshLane-prototype
  public/motion/ual 5, cape-jones mocap-cmu 15, cape-jones mocap-sit 2,
  western-heart anims/show/cape-jones 13, western-heart
  assets/free-pull-1/cmu-mocap/fighting 16, western-heart
  game/assets/anim/oss/community 11 — 62 entries total.
- Fresh JSON: hidden_files/wh_batchanimw1557_land_fresh_upstream.json,
  9,200 B, md5 624099ffcbf609e540dd7239aad7c87d. cmp vs animw1547 baseline
  (md5 624099ffcbf609e540dd7239aad7c87d): rc=0, byte-identical. Changed
  entries 0/62 = 0%.
- Heads firsthand: western-heart main 0495720f68be0bd37c497e93eb649e40d970df5d
  (2026-12-05T16:57:56Z, PR #1886); fresh-start main
  4d43886e6b0122c8160409a41c6a2b096ec63fed (2026-12-05T02:59:21Z, PR #432).
  Both unchanged since animw-0042. No new animation GLBs/indexes to pull;
  no new wiring invented.

## 3. Manifest + staging integrity (firsthand)

- wiring-manifest.json: 158,555 B, md5 5fea771be977af36996052af5091355d.
  INVENTORY.md: 64,015 B, md5 a34f1491b0711723af27593d4d720659.
  wiring-loader.ts: 10,850 B, md5 e0f9940cc2ec8c0958dcc8f4378d37a9.
  retarget-manifest.json: 318,263 B, md5 1ed2f6bc64156d5afc676e660f85bd35.
  All 4/4 = 100% match prior measurements, unchanged before/after; no
  manifest edits made.
- Counts: files_pulled 58, total_bytes 115629453, clips_wired 128,
  verified-direct-preview 111, verified-joint-render 10,
  partial-direct-preview 5, verified-fk-stick-render 2, family-verified 0,
  not-visually-verified 0, pending_actions 3, previews_rendered 209.
- Staging walked firsthand: staging 41 files / 69,784,272 B +
  staging-ual2 2 / 7,914,424 B + staging-cape-jones 15 / 37,930,757 B =
  58 files / 115,629,453 B — matches manifest exactly.
- All 128 clips: missing staged_path 0, missing preview 0. Previews dir:
  209 files. Action vocabulary: 84.
- Retarget: 0/128 = 0% — all retarget_status pending (unchanged; retarget
  is gated on the rigging coordinator confirming Dorowani/Gabu skeleton
  match, RETARGET-NOTES.md; outside this job's wiring scope).
- Pending 3, all closed: intro (batch-8 full-frame proof: no bow/walk-in/
  taunt segment in any source), attack-kick from 143_24 (batch-8
  full-frame proof: no clean kick apex; take wired as attack-knee),
  A_TPose (bind pose). No segment invented.

## 4. Loader check (firsthand)

- Script: lane-home wh_animw1557_loader_check.mts (2,215 B, md5
  a84b9aca2d1abfba8439c4162656bb58; copy of hidden_files/
  check_loader_animw0039.mts), bun rc=0. Output capture
  /tmp/loader_animw1557.txt, 3,711 B, md5 93d4f9e1231d57c8873a29edc75787e5
  — byte-identical md5 to the animw-0039 WALK capture.
- clips 128; human-player actions 88 resolve 88/88 = 100%; human-npc
  88/88 = 100%.
- walk => quat-walk | Walk_Loop | frames 0-32 | verified-direct-preview |
  previews/walk.png (both slots). guard corroboration => cmu-guard-13-17,
  frames 3176-3296 TRIM (preview 3236). run corroboration => quat-run,
  Sprint_Loop, frames 0-16.
- Strict walk (action == walk): 3 clips — index 1 quat-walk (Walk_Loop,
  0-32, previews/walk.png); index 114 cj-walk-02-01 (02_01, 1-344,
  previews/b5-walk-0201-173-side.png); index 115 cj-walk-07-01 (07_01,
  1-317, previews/b5-walk-0701-159-side.png). All verified-direct-preview.
- Family walk (action/id/clip_name contains walk): 7 clips — indices 1,
  37, 72, 109, 113, 114, 115. Index 37 quat-crouch-walk (Crouch_Fwd_Loop,
  0-48); index 72 quat-walk-formal (Walk_Formal_Loop, 0-32); index 109
  ual2-walk-carry (Walk_Carry_Loop, 0-48); index 113 ual2-walk-zombie
  (Zombie_Walk_Fwd_Loop, 0-32). All verified-direct-preview.
- pending_not_wired: 3 entries. intro reason_len 1687; attack-kick (from
  143_24) reason_len 1227; A_TPose reason_len 143. All return null with
  documented reasons (pendingReason lens identical).
- Retarget pending 128/128 = 100%; retargeted 0/128 = 0%.
- Matches BATCH-ANIMW-0039 WALK baseline on every shared value. No
  mismatch.

## 5. Eye-checks (firsthand, muse.read on each preview)

- WALK first-resolved / Quaternius UAL1: previews/walk.png, 378,836 B,
  md5 2cadfb9aca0e68e8d3acdf7b2654cd9b. Gold mannequin mid-stride, one leg
  forward planted, other trailing lifted, arms at sides, torso upright —
  walk, not T-pose. PASS.
- WALK strict / cape-jones BVH: previews/b5-walk-0201-173-side.png,
  319,455 B, md5 c467137825e49f00278b72c3183fd784. Gray stick figure side
  view, legs in opposed stride, one foot planted / one lifted behind —
  walk. PASS.
- WALK strict / cape-jones BVH: previews/b5-walk-0701-159-side.png,
  325,027 B, md5 1f582443b0547a2d1665bd8c46e70c28. Gray stick figure side
  view, legs in opposed stride, trailing leg extended — walk. PASS.
- WALK family / UAL1 crouch-walk: previews/b3-quat-Crouch_Fwd_Loop.png,
  384,484 B, md5 0c72d1fcbe4d7c3cfc0c79ab23a69d3b. Deep crouch, torso
  leaning forward, mid-step — crouch-walk. PASS.
- WALK family / UAL1 formal: previews/b3-quat-Walk_Formal_Loop.png,
  381,257 B, md5 6ef02cea0e88d9dbce2b36c493a040b8. Upright formal walk
  stride. PASS.
- WALK family / UAL2 carry: previews/b4-ual2-Walk_Carry_Loop.png,
  386,824 B, md5 f0ca0b02c11f4e3743f06c76c4654768. Walking with both arms
  held forward at carry height. PASS.
- WALK family / UAL2 zombie: previews/b4-ual2-Zombie_Walk_Fwd_Loop.png,
  388,059 B, md5 977278482c69bf3f4994bac3624c2cf7. Slumped, head down,
  shuffling stride — zombie walk. PASS.
- CMU fighting BVH (guard corroboration): previews/b2-guard-1317-3236.png,
  343,278 B, md5 572dbcce1e9e95ced921fd38a9800822. Both forearms up in
  front of face/chest, feet planted wide — boxing guard hold. PASS.
- Community FBX: previews/b2-fbxjoint-14405-146-side.png, 334,385 B, md5
  16d2f3376e81903f791b884f3ed1f1ef. Side joint render: one leg extended
  up-forward nearly straight, foot high, standing leg planted — front
  kick. PASS.
- Eye-check totals: strict walk 3/3 = 100% PASS; family walk 7/7 = 100%
  PASS; all families checked this run 9/9 = 100% PASS.

## 6. Guardrails held

- Local staging only; no new file pulled (upstream unchanged); no GitHub
  push, no work-clone git changes, no src/assets changes, sprites-bake/
  rigged untouched; no Tekken-derived or unclear-origin material pulled or
  staged (cape-jones baked GLBs never pulled — motion BVHs only); no
  payments, no Kaggle, no paid tools. No manifest edits. No deletions.
  No overwrites (all new filenames).

## 7. Owed / blocked (with percentages, per Mars percentage rule)

- Clips wired: 128/128 = 100% (all wireable clips; 3 closed pending
  decisions remain).
- Retargeted: 0/128 = 0% (requires target-rig render, outside
  local-staging scope, coordinator-gated).
- pending_not_wired: 3 closed decisions (intro: no bow/walk-in/taunt in
  13_17; 143_24: no clean kick apex; A_TPose: bind pose) — not wired, by
  decision.
- PR #428/#429 merged: 0/2 = 0% (Mars decisions pending; carried from
  animw-0039/0042, not re-measured this run beyond unchanged main heads).
- Pages live: 0/1 = 0% (carried; not re-checked this run).
- Next unwired batch: NONE until a candidate dir gains a file.

## 8. New files created by this run (new filenames only)

- /tmp/animw-0043a.txt, ~/animw-0043a.txt, lane-home animw-0043a.txt,
  hidden_files/animw-0043a.txt (50 B each, gate probes)
- hidden_files/worker-bulk-animw0043.txt (5,500 B)
- lane-home fetch_upstream_animw1557_land.py (2,372 B)
- hidden_files/wh_batchanimw1557_land_fresh_upstream.json (9,200 B, md5 624099ff)
- lane-home wh_animw1557_loader_check.mts (2,215 B)
- lane home BATCH-ANIMW-0043-WALK-SUMMARY.md (this file)
- /tmp/loader_animw1557.txt (3,711 B, loader output capture, ephemeral)

## Next batch

NONE — inventory fully wired (128/128 = 100%). Next animw check: animw-0044
RUN (4-cycle WALK -> RUN -> DANCE -> GUARD), or sooner if upstream gains
a candidate file. Retarget 0/128 remains the open stage, gated on the
rigging coordinator (not this job).
