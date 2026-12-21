# BATCH ANIMW-0035 WALK — CHECK SUMMARY

- Run label: animw-0035 WALK (scheduled mochiichao-animation-wiring-continue run,
  NOT a parent-dispatched slot run — no parent slot number is claimed here)
- Date: Sat 2026-12-05 14:27 CST scheduled run (2026-12-05 ~20:27–20:29 UTC)
- Lane home: ~/workspace/mochiichao-work/western-heart-anims/
- Verdict: CHECK PASS — no new batch to wire; state verified, WALK family
  eye-checked firsthand.
- Next unwired batch: NONE. All 128 clips wired; the 3 pending actions are
  closed decisions (no segment exists; no segment invented). Upstream has
  no new candidate file since the animw-0034 baseline (identical bytes).
- Parallel-lane note: BATCH-3009-WALK-LAND-SUMMARY.md present (15,896 B,
  md5 935231a42b743707f6a946d48b989555, wc+md5 this session, landed by the
  parallel autonomous-continue lane). This run used the distinct animw-0035
  label, claimed no land slot, wrote no BATCH-300x file, and left the land
  chain for that lane. Previous animw batch verified firsthand:
  BATCH-ANIMW-0034-SLIDE-SUMMARY.md, 9,008 B, md5
  b2c512f4f9fd471d9ba177fb52486f8d (wc+md5 this session).
- Boot: btime 1796500526 (same boot as the animw-0034 run; no reboot
  during this run). Disk: 76% used / 37G free (/home/hatch 150G, 112G used).

## 1. Gate probes (own series animw-0035a)

- Create + append rc=0 in all 4 paths, contents verified ("animw-0035 gate
  create 1" / "animw-0035 gate append 2", 50 B each, md5
  0ae0a847f0d62eac38ed1d7c56ed5892): /tmp/animw-0035a.txt,
  ~/animw-0035a.txt, lane-home animw-0035a.txt,
  goal hidden_files/animw-0035a.txt
- Bulk write: hidden_files/worker-bulk-animw0035.txt, 5,500 B, md5
  23350b3ee6f02028c2d68babc7aa78b9 — verified on disk.
- No EDQUOT anywhere. Gate FULL-OK.
- Duplicate guard before any animw-0035 write: BATCH-ANIMW-0035* none,
  animw0035 series files none — PASS. Re-checked before this write
  (2026-12-05T20:29:43Z): BATCH-ANIMW-0035* still absent. Lane-home
  entries 4,739; BATCH-*.md 2,910; BATCH-*-LAND-SUMMARY.md 463.

## 2. Fresh upstream re-verification (custom.github-api connector route)

- Connector check firsthand: github_api.py me rc=0, login mhvnsnt, id
  197314870.
- Script: hidden_files/fetch_upstream_animw0035.py (3,349 B, md5
  0357743b203096f1103f443981f07268; adapted from
  fetch_upstream_animw0034.py via sed — User-Agent
  Muse-GitHub-Api-animw0035, dest; dest verified by grep before the fetch
  ran: dest = ".../wh_animw0035_fresh_upstream.json"; 0 remaining
  animw0034 references; same 6 candidate dirs, api.github.com only, no
  redirects).
- Fetch rc=0. Fresh record: hidden_files/wh_animw0035_fresh_upstream.json
  (9,200 B, md5 624099ffcbf609e540dd7239aad7c87d — byte-identical to the
  animw-0034 record, cmp IDENTICAL).
- Per-dir counts (6 dirs, 62 entries total):
  AshLane-prototype/public/motion/ual 5;
  cape-jones/3d-assets/animation/mocap-cmu 15;
  cape-jones/3d-assets/animation/mocap-sit 2;
  western-heart/anims/show/cape-jones 13;
  western-heart/assets/free-pull-1/cmu-mocap/fighting 16;
  western-heart/game/assets/anim/oss/community 11.
- Changed: 0/62 = 0%. No new candidate file; nothing to wire or pull.
- Western-heart main head UNCHANGED per this fetch:
  0495720f68be0bd37c497e93eb649e40d970df5d (2026-12-05T16:57:56Z, Merge
  PR #1886). Fresh-start main head UNCHANGED:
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

- Script: hidden_files/check_loader_animw0035.mts (1,888 B, md5
  fd6bb8c4ad0350d11f14d537e47da02d). Run with bun, rc=0. Output capture
  /tmp/loader_animw0035.txt (4,852 B, md5 d505484d4225e0fdeb0f2887b6800c92).
- Total clips: 128.
- human-player: actions 88, resolved 88 (88/88 = 100%). human-npc:
  actions 88, resolved 88 (88/88 = 100%).
- WALK first-resolved, both slots identical:
  walk → quat-walk Walk_Loop frames 0-32, verified-direct-preview;
  crouch-walk → quat-crouch-walk Crouch_Fwd_Loop frames 0-48,
  verified-direct-preview; walk-formal → quat-walk-formal
  Walk_Formal_Loop frames 0-32, verified-direct-preview; walk-carry →
  ual2-walk-carry Walk_Carry_Loop frames 0-48, verified-direct-preview;
  walk-zombie → ual2-walk-zombie Zombie_Walk_Fwd_Loop frames 0-32,
  verified-direct-preview. Paths: Quaternius glTF staging mirror for the
  first three; staged UAL2 GLB
  staging-ual2/public/motion/ual/UAL2_Standard.glb for carry/zombie.
- WALK family (action/id/clip_name contains walk): 7 clips, indices 1,
  37, 72, 109, 113, 114, 115 (the 7th/6th, cj-walk-02-01 / cj-walk-07-01,
  are walk alternates behind quat-walk in first-resolved order).
- DANCE corroboration both slots: cmu-dance-lambada frames 1-72 (preview
  36), verified-direct-preview.
- pending_not_wired: 3 entries. intro reason_len 1687; attack-kick (from
  143_24) reason_len 1227; A_TPose reason_len 143 (pendingReason lens
  match).
- Retarget: pending 128/128 = 100% pending; retargeted 0/128 = 0%.

## 5. Eye-check (firsthand, each image viewed directly)

- WALK family: 7 clips, 7 preview PNGs. All present on disk, all
  md5/size verified. Result: 7/7 = 100% PASS as recorded (all 7
  verified-direct-preview stay as recorded; no upgrade, no downgrade).
  Including dance corroboration: 8/8 = 100% PASS.
- previews/walk.png — 378,836 B, md5
  2cadfb9aca0e68e8d3acdf7b2654cd9b — PASS. Gold mannequin mid-stride,
  one leg forward planted, other trailing toe-off, arms relaxed at
  sides. Consistent with quat-walk (Walk_Loop, frames 0-32). Walk pose,
  not T-pose.
- previews/b3-quat-Crouch_Fwd_Loop.png — 384,484 B, md5
  0c72d1fcbe4d7c3cfc0c79ab23a69d3b — PASS. Gold mannequin in a deep
  crouch, torso bent forward, knees bent, hands low near the ground.
  Consistent with quat-crouch-walk (Crouch_Fwd_Loop, frames 0-48).
  Crouched-forward pose, distinct from upright walk.
- previews/b3-quat-Walk_Formal_Loop.png — 381,257 B, md5
  6ef02cea0e88d9dbce2b36c493a040b8 — PASS as recorded. Gold mannequin
  mid-stride, one leg forward, other trailing. Consistent with
  quat-walk-formal (Walk_Formal_Loop, frames 0-32). Honest note: this
  single frame is near-identical in pose to the Walk_Loop frame (same
  stride phase); a single frame cannot show the formal-gait difference,
  so the recorded verified-direct-preview stands unchanged.
- previews/b4-ual2-Walk_Carry_Loop.png — 386,824 B, md5
  f0ca0b02c11f4e3743f06c76c4654768 — PASS. Gold mannequin mid-stride
  with both hands forward at waist height in a carry hold. Consistent
  with ual2-walk-carry (Walk_Carry_Loop, frames 0-48). Carry-walk pose,
  not T-pose.
- previews/b4-ual2-Zombie_Walk_Fwd_Loop.png — 388,059 B, md5
  977278482c69bf3f4994bac3624c2cf7 — PASS. Gold mannequin hunched,
  head down, dragging stride, arms hanging low. Consistent with
  ual2-walk-zombie (Zombie_Walk_Fwd_Loop, frames 0-32). Zombie-shamble
  pose, distinct from upright walk.
- previews/b5-walk-0201-173-side.png — 319,455 B, md5
  c467137825e49f00278b72c3183fd784 — PASS. Gray stick figure, side
  view, mid-stride: one leg forward bent, other extended back, torso
  upright. Consistent with cj-walk-02-01 (02_01, frames 1-344, preview
  173). Walk pose, not T-pose. Motion-only BVH; no baked GLB pulled.
- previews/b5-walk-0701-159-side.png — 325,027 B, md5
  1f582443b0547a2d1665bd8c46e70c28 — PASS. Gray stick figure, side
  view, mid-stride with the opposite leg forward. Consistent with
  cj-walk-07-01 (07_01, frames 1-317, preview 159). Walk pose, not
  T-pose. Motion-only BVH; no baked GLB pulled.
- previews/b2-dance-lambada-36.png (corroboration) — 337,824 B, md5
  8605a798974b15b0f1d8233aeb517660 — PASS. Gray stick figure mid-dance,
  one arm raised bent overhead, other extended out, torso twisted.
  Dance pose, not T-pose.

## 6. Guardrails held

Local staging only. No GitHub push, no PR, no repo writes, no git
commits, no deletions, no overwrites. Manifest/INVENTORY/loader
read-only. No Tekken-derived or unclear-origin file pulled or staged;
no baked cape-jones GLBs pulled (the two cape-jones walk clips are
motion-only BVHs already staged; nothing new pulled this run).
No payments, no Kaggle. Pages/playable NOT claimed.

## 7. Next

Next unwired batch: NONE — inventory fully wired (128/128 = 100% of
wireable clips; 3 closed pending decisions remain). Owed with counts:
this check WALK 7/7 = 100% PASS as recorded (8/8 including dance
corroboration); upstream changed 0/62 = 0%; loader resolve 88/88 = 100%
both slots; pending 3/3 reasons present; retarget pending 128/128
(unchanged, by design). Next run: re-verify upstream vs this run's
animw-0035 baseline; eye-check the next family in rotation.

## New files created by this run (new filenames only)

- /tmp/animw-0035a.txt, ~/animw-0035a.txt, lane-home animw-0035a.txt,
  hidden_files/animw-0035a.txt (50 B each)
- hidden_files/worker-bulk-animw0035.txt (5,500 B)
- hidden_files/fetch_upstream_animw0035.py (3,349 B)
- hidden_files/wh_animw0035_fresh_upstream.json (9,200 B)
- hidden_files/check_loader_animw0035.mts (1,888 B)
- lane home BATCH-ANIMW-0035-WALK-SUMMARY.md (this file)
- /tmp/loader_animw0035.txt, /tmp/fetch_animw0035.txt (ephemeral captures)
