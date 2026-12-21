# BATCH ANIMW-0030 SWORD — CHECK SUMMARY

- Run label: animw-0030 SWORD (scheduled mochiichao-animation-wiring-continue run,
  NOT a parent-dispatched slot run — no parent slot number is claimed here)
- Date: Sat 2026-12-05 13:37 CST scheduled run (2026-12-05 ~19:37–19:39 UTC)
- Lane home: ~/workspace/mochiichao-work/western-heart-anims/
- Verdict: CHECK PASS — no new batch to wire; state verified, SWORD family
  eye-checked firsthand.
- Next unwired batch: NONE. All 128 clips wired; the 3 pending actions are
  closed decisions (no segment exists; no segment invented). Upstream has
  no new candidate file since the animw-0029 baseline (identical bytes).
- Parallel-lane note: BATCH-2999-DANCE-LAND-SUMMARY.md present (14,590 B,
  md5 7f2d3ce164cd3010c76e84d3b72fb21e, wc+md5 this session); BATCH-3000*
  absent at write time. This run used the distinct animw-0030 label,
  claimed no land slot, wrote no BATCH-299x/3000 file, and left the land
  chain for that lane. Previous animw batch verified firsthand:
  BATCH-ANIMW-0029-FARM-SUMMARY.md, 9,654 B, md5
  014767bb165d39e2d0ec5c2f71fb6c43 (wc+md5 this session).
- Boot: btime 1796494084 (same boot as the 2999/animw-0029 runs; no reboot
  during this run). Disk: 76% used / 37G free (/home/hatch 150G, 112G used).

## 1. Gate probes (own series animw-0030a)

- Create + append rc=0 in all 4 paths, contents verified ("animw-0030 gate
  create 1" / "animw-0030 gate append 2", 50 B each, md5
  02d424133de644320e85d8aeb288ec78): /tmp/animw-0030a.txt,
  ~/animw-0030a.txt, lane-home animw-0030a.txt,
  goal hidden_files/animw-0030a.txt
- Bulk write: hidden_files/worker-bulk-animw0030.txt, 5,500 B, md5
  23350b3ee6f02028c2d68babc7aa78b9 — verified on disk.
- No EDQUOT anywhere. Gate FULL-OK.
- Duplicate guard before any animw-0030 write: BATCH-ANIMW-0030* none,
  animw0030 series files none — PASS. Re-checked before this write
  (2026-12-05T19:39:16Z): BATCH-ANIMW-0030* still absent;
  BATCH-3000* absent. Lane-home entries 4,709; BATCH-*.md 2,895;
  BATCH-*-LAND-SUMMARY.md 453.

## 2. Fresh upstream re-verification (custom.github-api connector route)

- Connector check firsthand: github_api.py me rc=0, login mhvnsnt, id
  197314870.
- Script: hidden_files/fetch_upstream_animw0030.py (3,351 B, md5
  412d9ecb7373c18947d0034061e4d59e; adapted from
  fetch_upstream_animw0029.py via sed — User-Agent
  Muse-GitHub-Api-animw0030, dest; dest verified by grep before the fetch
  ran: dest = ".../wh_animw0030_fresh_upstream.json"; 0 remaining
  animw0029 references; same 6 candidate dirs, api.github.com only, no
  redirects).
- Fetch rc=0. Fresh record: hidden_files/wh_animw0030_fresh_upstream.json
  (9,200 B, md5 624099ffcbf609e540dd7239aad7c87d — byte-identical to the
  animw-0029 record, cmp IDENTICAL).
- Per-dir counts (6 dirs, 62 entries total):
  AshLane-prototype/public/motion/ual 5;
  cape-jones/3d-assets/animation/mocap-cmu 15;
  cape-jones/3d-assets/animation/mocap-sit 2;
  western-heart/anims/show/cape-jones 13;
  western-heart/assets/free-pull-1/cmu-mocap/fighting 16;
  western-heart/game/assets/anim/oss/community 11.
- Changed: 0/62 = 0%. No new candidate file; nothing to wire or pull.
- Western-heart main head UNCHANGED: 0495720f68be0bd37c497e93eb649e40d970df5d
  (2026-12-05T16:57:56Z, Merge PR #1886). Fresh-start main head UNCHANGED:
  4d43886e6b0122c8160409a41c6a2b096ec63fed (2026-12-05T02:59:21Z, Merge
  PR #432).
- Open PRs fresh-start: 14 — [47, 48, 49, 51, 52, 53, 54, 55, 56, 57, 58,
  312, 428, 429]. PR #428 (sourcing rule) + PR #429 (pre-made parts first)
  still pending Mars; merged 0/2 = 0%.
- gh-pages branch: HTTP 404. Pages API: HTTP 404 — not a pass; recorded
  plainly. Playable/deployable NOT claimed.
- Title files on main unchanged: src/lib/titleCardEffects.ts size 13,998
  sha e7ff877d4321daf2152a374a29913bd537868f34;
  docs/title-backgrounds-layer-map.md size 13,164 sha
  436868255a28e4fc26e5801f82d2cc774d4969a6.
- Consequence: no file pulled, no manifest edit, no loader change this
  run. The next batch appears only when a candidate dir gains a file.

## 3. Manifest + staging (no edit)

- wiring-manifest.json: 158,555 B, md5 5fea771be977af36996052af5091355d.
- INVENTORY.md: 64,015 B, md5 a34f1491b0711723af27593d4d720659.
- wiring-loader.ts: 10,850 B, md5 e0f9940cc2ec8c0958dcc8f4378d37a9.
- retarget-manifest.json: 318,263 B, md5 1ed2f6bc64156d5afc676e660f85bd35.
- All 4/4 = 100% match expected, unchanged. No manifest edits made.
- Staging totals recomputed from disk (os.walk): staging/ +
  staging-ual2/ + staging-cape-jones/ = 58 files / 115,629,453 B
  (staging 41 / 69,784,272 B; staging-ual2 2 / 7,914,424 B;
  staging-cape-jones 15 / 37,930,757 B), exact match with manifest counts
  (files_pulled 58, total_bytes 115629453, clips_wired 128,
  previews_rendered 209). Previews: 209 PNG files.

## 4. Loader check (firsthand)

- Script: hidden_files/check_loader_animw0030.mts (1,963 B, md5
  b50575c93d253b3bdc4b6f77ad78ac1d). Run with bun, rc=0. Output capture
  /tmp/loader_animw0030.txt (6,992 B, md5 d5fc681a0fe4c81d493791ec771a04ec).
- Total clips: 128.
- human-player: actions 88, resolved 88 (88/88 = 100%). human-npc:
  actions 88, resolved 88 (88/88 = 100%).
- SWORD first-resolved, both slots identical:
  attack-sword → quat-attack-sword Sword_Attack frames 0-36,
  verified-direct-preview; attack-sword-idle → quat-attack-sword-idle
  Sword_Idle frames 0-40, verified-direct-preview; guard-sword →
  ual2-guard-sword Sword_Block frames 0-29, verified-direct-preview;
  attack-sword-dash → ual2-attack-sword-dash Sword_Dash frames 0-37,
  verified-direct-preview; attack-sword-heavy → ual2-attack-sword-heavy
  Sword_Heavy_Combo frames 0-104, verified-direct-preview;
  attack-sword-recover → ual2-attack-sword-a-recover Sword_Regular_A_Rec
  frames 0-23, verified-direct-preview; attack-sword-combo →
  ual2-attack-sword-combo Sword_Regular_Combo frames 0-72,
  verified-direct-preview. UAL1 paths are the staged glTF; UAL2 paths are
  staging-ual2/public/motion/ual/UAL2_Standard.glb.
- SWORD family (action/id/clip_name contains sword): 12 clips, indices 69,
  70, 71, 99, 100, 101, 102, 103, 104, 105, 106, 107.
- DANCE corroboration both slots: cmu-dance-lambada frames 1-72 (preview
  36), verified-direct-preview.
- pending_not_wired: 3 entries. intro reason_len 1687; attack-kick (from
  143_24) reason_len 1227; A_TPose reason_len 143 (pendingReason lens
  match).
- Retarget: pending 128/128 = 100% pending; retargeted 0/128 = 0%.

## 5. Eye-check (firsthand, each image viewed directly)

- SWORD family: 12 clips, 12 preview PNGs. All present on disk, all
  md5/size verified. Result: 12/12 = 100% PASS as recorded (all
  verified-direct-preview; no upgrade, no downgrade). Including dance
  corroboration: 13/13 = 100% PASS.
- previews/b3-quat-Sword_Attack.png — 378,507 B, md5
  ff8a7218df74af9ad28c81d2ecbf3a5b — PASS. Gold mannequin in a wide lunge,
  one arm raised overhead in a slash wind-up, other hand low forward with
  a sword prop visible at ground level, legs staggered. Consistent with
  quat-attack-sword (Sword_Attack, frames 0-36). Slash pose, not T-pose.
- previews/b3-quat-Sword_Attack_RM.png — 378,379 B, md5
  33d642bb95210644d0092ca5b73e757b — PASS. Same lunge/slash pose as
  Sword_Attack (root-motion variant), arm overhead, sword low forward.
  Consistent with quat-attack-sword-rm. Not T-pose.
- previews/b3-quat-Sword_Idle.png — 383,288 B, md5
  368c1a56540dd8ac5581623d1851daa9 — PASS. Gold mannequin standing in a
  ready stance, head bowed, hands low holding a sword angled down/back,
  one knee slightly bent. Consistent with quat-attack-sword-idle
  (Sword_Idle, frames 0-40). Ready pose, not T-pose.
- previews/b4-ual2-Sword_Block.png — 390,012 B, md5
  808c2ceb8b5c385dcfcf5b7d5c44119b — PASS. Gold mannequin in a guarded
  stance, knees bent, arms held out to the sides in a blocking posture,
  torso upright facing camera. Consistent with ual2-guard-sword
  (Sword_Block, frames 0-29). Guard pose, not T-pose.
- previews/b4-ual2-Sword_Dash.png — 379,200 B, md5
  05b2bd2be64fad8104eeca4f06c8a9ab — PASS. Gold mannequin lunging low
  forward, torso pitched down, one arm reaching to the ground, other arm
  raised back, rear leg trailing. Consistent with
  ual2-attack-sword-dash (Sword_Dash, frames 0-37). Dash pose, not T-pose.
- previews/b4-ual2-Sword_Heavy_Combo.png — 387,880 B, md5
  663ac75b76b0d9f9f70ab47539b3bc15 — PASS. Gold mannequin turned away in
  a twisted swing follow-through, one arm extended back, other hand at
  hip, legs in a staggered turn. Consistent with
  ual2-attack-sword-heavy (Sword_Heavy_Combo, frames 0-104). Swing pose,
  not T-pose.
- previews/b4-ual2-Sword_Regular_A.png — 384,328 B, md5
  09a10173cdc6ab20d9d971074a20d85a — PASS. Gold mannequin leaning forward
  in a strike, one hand low forward, other arm back, legs wide. Consistent
  with ual2-attack-sword-a (Sword_Regular_A, frames 0-10). Strike pose,
  not T-pose.
- previews/b4-ual2-Sword_Regular_A_Rec.png — 391,968 B, md5
  1e0f578bd6b9882d9c186408b521bf58 — PASS. Gold mannequin upright
  recovering, arms lowering to sides, one leg stepping back. Consistent
  with ual2-attack-sword-a-recover (Sword_Regular_A_Rec, frames 0-23).
  Recovery pose, not T-pose.
- previews/b4-ual2-Sword_Regular_B.png — 379,909 B, md5
  824a7735b1b2a0631c76a32d0dcaa7ab — PASS. Gold mannequin bent low in a
  sweeping strike, one arm extended far forward, other hand down, rear
  leg lifted. Consistent with ual2-attack-sword-b (Sword_Regular_B,
  frames 0-12). Sweep pose, not T-pose.
- previews/b4-ual2-Sword_Regular_B_Rec.png — 382,771 B, md5
  d3cb1f5d83d719ce70f2cbc14b63b9db — PASS. Gold mannequin crouched
  recovering, knees bent, hands low in front, torso leaning forward.
  Consistent with ual2-attack-sword-b-recover (Sword_Regular_B_Rec,
  frames 0-24). Recovery pose, not T-pose.
- previews/b4-ual2-Sword_Regular_C.png — 370,609 B, md5
  2a955ea7abe5507a6e9a7fd36b85e800 — PASS. Gold mannequin in an airborne
  spin strike, one arm extended high, other hand low, one leg lifted bent.
  Consistent with ual2-attack-sword-c (Sword_Regular_C, frames 0-48).
  Spin pose, not T-pose.
- previews/b4-ual2-Sword_Regular_Combo.png — 364,640 B, md5
  e47d80da3b39a7f29e0e04ac435a0e7e — PASS. Gold mannequin in a combo
  follow-through, one arm raised straight up, other arm extended low,
  legs in a stepping turn. Consistent with ual2-attack-sword-combo
  (Sword_Regular_Combo, frames 0-72). Combo pose, not T-pose.
- previews/b2-dance-lambada-36.png (corroboration) — 337,824 B, md5
  8605a798974b15b0f1d8233aeb517660 — PASS. Gray stick figure mid-dance,
  one arm raised bent overhead, other extended out, torso twisted.
  Dance pose, not T-pose.

## 6. Guardrails held

Local staging only. No GitHub push, no PR, no repo writes, no git
commits, no deletions, no overwrites. Manifest/INVENTORY/loader
read-only. No Tekken-derived or unclear-origin file pulled or staged;
no baked cape-jones GLBs pulled (no cape-jones file is in this family).
No payments, no Kaggle. Pages/playable NOT claimed.

## 7. Next

Next unwired batch: NONE — inventory fully wired (128/128 = 100% of
wireable clips; 3 closed pending decisions remain). Owed with counts:
this check SWORD 12/12 = 100% PASS as recorded (13/13 including dance
corroboration); upstream changed 0/62 = 0%; loader resolve 88/88 = 100%
both slots; pending 3/3 reasons present; retarget pending 128/128
(unchanged, by design). Next run: re-verify upstream vs this run's
animw-0030 baseline; eye-check the next family in rotation.

## New files created by this run (new filenames only)

- /tmp/animw-0030a.txt, ~/animw-0030a.txt, lane-home animw-0030a.txt,
  hidden_files/animw-0030a.txt (50 B each)
- hidden_files/worker-bulk-animw0030.txt (5,500 B)
- hidden_files/fetch_upstream_animw0030.py (3,351 B)
- hidden_files/wh_animw0030_fresh_upstream.json (9,200 B)
- hidden_files/check_loader_animw0030.mts (1,963 B)
- lane home BATCH-ANIMW-0030-SWORD-SUMMARY.md (this file)
- /tmp/loader_animw0030.txt, /tmp/fetch_animw0030.txt (ephemeral captures)
