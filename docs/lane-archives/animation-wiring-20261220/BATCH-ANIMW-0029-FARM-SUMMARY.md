# BATCH ANIMW-0029 FARM — CHECK SUMMARY

- Run label: animw-0029 FARM (scheduled mochiichao-animation-wiring-continue run,
  NOT a parent-dispatched slot run — no parent slot number is claimed here)
- Date: Sat 2026-12-05 13:27 CST scheduled run (2026-12-05 ~19:27–19:29 UTC)
- Lane home: ~/workspace/mochiichao-work/western-heart-anims/
- Verdict: CHECK PASS — no new batch to wire; state verified, FARM family
  eye-checked firsthand.
- Next unwired batch: NONE. All 128 clips wired; the 3 pending actions are
  closed decisions (no segment exists; no segment invented). Upstream has
  no new candidate file since the animw-0028 baseline (identical bytes).
- Parallel-lane note: the autonomous-continue lane landed 2997 WALK and
  2998 RUN around this run (BATCH-2998-RUN-LAND-SUMMARY.md, 13,147 B, md5
  2bb39df8845ffe38ae70b04e20307649, verified firsthand by wc+md5; its
  upstream record wh_batch2998_run_run1320w_upstream.json is byte-identical
  to this run's fresh record). This run used the distinct animw-0029 label,
  claimed no land slot, wrote no BATCH-299x file, and left the land chain
  for that lane. Previous animw batch verified firsthand:
  BATCH-ANIMW-0028-CROUCH-SUMMARY.md, 11,011 B, md5
  6ea28391a35ade39e18188ade2e71a4d (wc+md5 this session).
- Boot: btime 1796494084 (same boot as the 2997/2998 runs; no reboot during
  this run). Disk: 76% used / 37G free (/home/hatch 150G, 112G used).

## 1. Gate probes (own series animw-0029a)

- Create + append rc=0 in all 4 paths, contents verified ("animw-0029 gate
  create 1" / "animw-0029 gate append 2", 50 B each, md5
  5dbd0c198ed024c49a4de0308c293b88): /tmp/animw-0029a.txt,
  ~/animw-0029a.txt, lane-home animw-0029a.txt,
  goal hidden_files/animw-0029a.txt
- Bulk write: hidden_files/worker-bulk-animw0029.txt, 5,500 B, md5
  23350b3ee6f02028c2d68babc7aa78b9 — verified on disk.
- No EDQUOT anywhere. Gate FULL-OK.
- Duplicate guard before any animw-0029 write: BATCH-ANIMW-0029* none,
  animw0029 series files none — PASS. Re-checked before this write
  (2026-12-05T19:28:52Z): BATCH-ANIMW-0029* still absent;
  BATCH-2998-RUN-LAND-SUMMARY.md present (parallel lane, not touched).
  Lane-home entries 4,704; BATCH-*.md 2,893; BATCH-*-LAND-SUMMARY.md 452.

## 2. Fresh upstream re-verification (custom.github-api connector route)

- Connector check firsthand: github_api.py me rc=0, login mhvnsnt, id
  197314870.
- Script: hidden_files/fetch_upstream_animw0029.py (3,351 B, md5
  e74aa47ace88baa16b48cff5d5ffd8c7; adapted from
  fetch_upstream_animw0028.py via sed — User-Agent
  Muse-GitHub-Api-animw0029, dest; dest verified by grep before the fetch
  ran: dest = ".../wh_animw0029_fresh_upstream.json"; 0 remaining
  animw0028 references; same 6 candidate dirs, api.github.com only, no
  redirects).
- Fetch rc=0. Fresh record: hidden_files/wh_animw0029_fresh_upstream.json
  (9,200 B, md5 624099ffcbf609e540dd7239aad7c87d — byte-identical to the
  animw-0028 record, cmp IDENTICAL; also byte-identical to the 2998
  record wh_batch2998_run_run1320w_upstream.json, cmp IDENTICAL).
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

- Script: hidden_files/check_loader_animw0029.mts (1,879 B, md5
  ea948487be1eaad02aeb395065a1c34e). Run with bun, rc=0. Output capture
  /tmp/loader_animw0029.txt (3,588 B, md5 6b20e4883fb710aabf802561b4dbaf8c).
- Total clips: 128.
- human-player: actions 88, resolved 88 (88/88 = 100%). human-npc:
  actions 88, resolved 88 (88/88 = 100%).
- FARM first-resolved, both slots identical:
  farm-chop → ual2-farm-chop TreeChopping_Loop frames 0-23,
  verified-direct-preview; farm-harvest → ual2-farm-harvest Farm_Harvest
  frames 0-60, verified-direct-preview; farm-plant → ual2-farm-plant
  Farm_PlantSeed frames 0-66, verified-direct-preview; farm-water →
  ual2-farm-water Farm_Watering frames 0-91, partial-direct-preview.
  All path staging-ual2/public/motion/ual/UAL2_Standard.glb.
- FARM family (action/id/clip_name contains farm): 4 clips, indices 76,
  77, 78, 108.
- DANCE corroboration both slots: cmu-dance-lambada frames 1-72 (preview
  36), verified-direct-preview.
- pending_not_wired: 3 entries. intro reason_len 1687; attack-kick (from
  143_24) reason_len 1227; A_TPose reason_len 143 (pendingReason lens
  match).
- Retarget: pending 128/128 = 100% pending; retargeted 0/128 = 0%.

## 5. Eye-check (firsthand, each image viewed directly)

- FARM family: 4 clips, 4 preview PNGs. All present on disk, all
  md5/size verified. Result: 4/4 = 100% PASS as recorded (3
  verified-direct-preview + 1 partial-direct-preview stay as recorded;
  no upgrade). Including dance corroboration: 5/5 = 100% PASS.
- previews/b4-ual2-Farm_Harvest.png — 405,208 B, md5
  b95d5000b258ef44195b5639b43b375d — PASS. Gold mannequin bent deep
  forward at the waist, head down, one arm reaching to the ground, other
  arm back, legs staggered. Consistent with ual2-farm-harvest
  (Farm_Harvest, frames 0-60, verified-direct-preview). Harvest bend
  pose, not T-pose.
- previews/b4-ual2-Farm_PlantSeed.png — 389,193 B, md5
  f0d824eb6dbfe11827b4aca8bf7a52fa — PASS. Gold mannequin leaning forward
  mid-step, head down toward the ground, arms low at sides, one leg
  forward. Consistent with ual2-farm-plant (Farm_PlantSeed, frames 0-66,
  verified-direct-preview). Planting lean pose, not T-pose.
- previews/b4-ual2-Farm_Watering.png — 387,099 B, md5
  9599c953b6c67e7a0d97231a7e3ac4d0 — PASS as recorded
  (partial-direct-preview, not upgraded). Gold mannequin standing
  upright, head bowed looking down, arms slightly forward/down as if
  holding a watering can (no prop in render), legs in a short step.
  Watering pose, not T-pose.
- previews/b4-ual2-TreeChopping_Loop-0_75.png — 373,159 B, md5
  d9e5567190ef1f5367a69583aa3d16ad — PASS. Gold mannequin mid-chop swing,
  one arm raised high overhead, other arm low across body, torso twisted,
  legs staggered. Consistent with ual2-farm-chop (TreeChopping_Loop,
  frames 0-23, verified-direct-preview). Chop pose, not T-pose.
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
this check FARM 4/4 = 100% PASS as recorded (5/5 including dance
corroboration); upstream changed 0/62 = 0%; loader resolve 88/88 = 100%
both slots; pending 3/3 reasons present; retarget pending 128/128
(unchanged, by design). Next run: re-verify upstream vs this run's
animw-0029 baseline; eye-check the next family in rotation.

## New files created by this run (new filenames only)

- /tmp/animw-0029a.txt, ~/animw-0029a.txt, lane-home animw-0029a.txt,
  hidden_files/animw-0029a.txt (50 B each)
- hidden_files/worker-bulk-animw0029.txt (5,500 B)
- hidden_files/fetch_upstream_animw0029.py (3,351 B)
- hidden_files/wh_animw0029_fresh_upstream.json (9,200 B)
- hidden_files/check_loader_animw0029.mts (1,879 B)
- lane home BATCH-ANIMW-0029-FARM-SUMMARY.md (this file)
- /tmp/loader_animw0029.txt, /tmp/fetch_animw0029.txt (ephemeral captures)
