# BATCH ANIMW-0038 GUARD — CHECK SUMMARY

- Run label: animw-0038 GUARD (scheduled mochiichao-animation-wiring-continue run,
  NOT a parent-dispatched slot run — no parent slot number is claimed here)
- Date: Sat 2026-12-05 14:57 CST scheduled run (2026-12-05 ~20:58–21:00 UTC)
- Lane home: ~/workspace/mochiichao-work/western-heart-anims/
- Verdict: CHECK PASS — no new batch to wire; state verified, GUARD family
  eye-checked firsthand.
- Next unwired batch: NONE. All 128 clips wired; the 3 pending actions are
  closed decisions (no segment exists; no segment invented). Upstream has
  no new candidate file since the animw-0037 baseline (identical bytes).
- Parallel-lane note: BATCH-3015-DANCE-LAND-SUMMARY.md appeared during this
  run (landed by the parallel autonomous-continue lane; its chain next is
  3016 GUARD). This run used the distinct animw-0038 label, claimed no land
  slot, wrote no BATCH-300x/301x file, and left the land chain for that
  lane. Previous animw batch verified firsthand:
  BATCH-ANIMW-0037-DANCE-SUMMARY.md, 8,875 B, md5
  b320a4642005e86fe4239679ed2b4ddb (wc+md5 this session).
- Boot: btime 1796500526 (same boot as the animw-0037 run; no reboot
  during this run). Disk: 76% used / 37G free (/home/hatch 150G, 112G used).

## 1. Gate probes (own series animw-0038a)

- Create + append rc=0 in all 4 paths, contents verified ("animw-0038 gate
  create 1" / "animw-0038 gate append 2", 50 B each, md5
  9ac8ec7d0e0613486fb160e5aefcd090): /tmp/animw-0038a.txt,
  ~/animw-0038a.txt, lane-home animw-0038a.txt,
  goal hidden_files/animw-0038a.txt
- Bulk write: hidden_files/worker-bulk-animw0038.txt, 5,500 B, md5
  23350b3ee6f02028c2d68babc7aa78b9 — verified on disk.
- No EDQUOT anywhere. Gate FULL-OK.
- Duplicate guard before any animw-0038 write: BATCH-ANIMW-0038* none,
  animw0038 series files none — PASS. Re-checked before this write
  (2026-12-05T21:00:01Z): BATCH-ANIMW-0038* still absent.

## 2. Fresh upstream re-verification (custom.github-api connector route)

- Connector check firsthand: github_api.py me rc=0, login mhvnsnt, id
  197314870.
- Script: hidden_files/fetch_upstream_animw0038.py (3,350 B, md5
  a4d8d3874cb81ff0e91a92b049317c81; adapted from
  fetch_upstream_animw0037.py via sed — User-Agent
  Muse-GitHub-Api-animw0038, dest; dest verified by grep before the fetch
  ran: dest = ".../wh_animw0038_fresh_upstream.json"; same 6 candidate
  dirs, api.github.com only, no redirects).
- Fetch rc=0. Fresh record: hidden_files/wh_animw0038_fresh_upstream.json
  (9,200 B, md5 624099ffcbf609e540dd7239aad7c87d — byte-identical to the
  animw-0037 record, cmp IDENTICAL).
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
- All 4/4 = 100% match expected, unchanged before/after. No manifest edits
  made.
- Staging totals recomputed from disk (os.walk): staging/ +
  staging-ual2/ + staging-cape-jones/ = 58 files / 115,629,453 B
  (staging 41 / 69,784,272 B; staging-ual2 2 / 7,914,424 B;
  staging-cape-jones 15 / 37,930,757 B), exact match with manifest counts
  (files_pulled 58, total_bytes 115629453, clips_wired 128,
  previews_rendered 209). Previews: 209 PNG files.

## 4. Loader check (firsthand)

- Script: hidden_files/check_loader_animw0038.mts (2,223 B, md5
  ca9a3bb039c743b3c3828c95760f3224). Run with bun, rc=0. Output capture
  /tmp/loader_animw0038.txt (2,944 B, md5 e3a04fd4e3c49789a4ab995840aa0368).
- Total clips: 128.
- human-player: actions 88, resolved 88 (88/88 = 100%). human-npc:
  actions 88, resolved 88 (88/88 = 100%).
- GUARD first-resolved, both slots identical:
  guard → cmu-guard-13-17, clip 13_17 (Boxing) TRIMMED guard hold, frames
  3176-3296 TRIM (preview 3236), verified-direct-preview. Path:
  staging/assets/free-pull-1/cmu-mocap/fighting/13_17.bvh.
- Corroboration both slots: dance → cmu-dance-lambada cmu_55_02_lambada_loop
  frames 1-72 (preview 36), verified-direct-preview; walk → quat-walk
  Walk_Loop frames 0-32, verified-direct-preview.
- Strict guard (action == guard): 2 clips, indices 21, 56. GUARD family
  (action/id/clip_name contains guard): 3 clips, indices 21, 56, 99
  (index 99 ual2-guard-sword, action guard-sword, is the family alternate
  behind the two strict-guard clips).
- pending_not_wired: 3 entries. intro reason_len 1687; attack-kick (from
  143_24) reason_len 1227; A_TPose reason_len 143 (pendingReason lens
  match).
- Retarget: pending 128/128 = 100% pending; retargeted 0/128 = 0%.

## 5. Eye-check (firsthand, each image viewed directly)

- GUARD family: 3 clips, 3 preview PNGs. All present on disk, all
  md5/size verified. Result: 3/3 = 100% PASS as recorded (all 3
  verified-direct-preview stay as recorded; no upgrade, no downgrade).
- previews/b2-guard-1317-3236.png — 343,278 B, md5
  572dbcce1e9e95ced921fd38a9800822 — PASS. Gray stick figure in boxing
  guard, both forearms raised in front of the face, legs staggered.
  Consistent with cmu-guard-13-17 (13_17 TRIMMED guard hold, frames
  3176-3296, preview 3236). Guard pose, not T-pose.
- previews/b3-quat-Punch_Enter.png — 380,967 B, md5
  6300c69db666290eca34df1d2aceaf60 — PASS. Gold mannequin with both fists
  raised guarding the face, knees bent, feet staggered. Consistent with
  quat-guard-enter (Punch_Enter, frames 0-20). Guard-enter pose, not
  T-pose.
- previews/b4-ual2-Sword_Block.png — 390,012 B, md5
  808c2ceb8b5c385dcfcf5b7d5c44119b — PASS as recorded. Gold mannequin
  crouched with knees bent and arms held out low to the sides. Consistent
  with ual2-guard-sword (Sword_Block, frames 0-29). Honest note: this
  single still frame reads as a crouched ready stance rather than an
  obviously blocking pose (no sword prop in the preview, arms not crossed
  in front); a single frame cannot show the block motion, so the recorded
  verified-direct-preview stands unchanged. Not T-pose.
- Corroborations viewed directly: previews/b2-dance-lambada-36.png
  (337,824 B, md5 8605a798974b15b0f1d8233aeb517660 — dance pose, PASS);
  previews/walk.png (378,836 B, md5 2cadfb9aca0e68e8d3acdf7b2654cd9b —
  mid-walk stride, PASS). Including corroborations: 5/5 = 100% PASS.

## 6. Guardrails held

Local staging only. No GitHub push, no PR, no repo writes, no git
commits, no deletions, no overwrites. Manifest/INVENTORY/loader
read-only. No Tekken-derived or unclear-origin file pulled or staged;
no baked cape-jones GLBs pulled (all 3 guard clips are motion-only
CMU/Quaternius CC0 sources already staged; nothing new pulled this run).
No payments, no Kaggle. Pages/playable NOT claimed.

## 7. Next

Next unwired batch: NONE — inventory fully wired (128/128 = 100% of
wireable clips; 3 closed pending decisions remain). Owed with counts:
this check GUARD 3/3 = 100% PASS as recorded (5/5 including dance/walk
corroborations); upstream changed 0/62 = 0%; loader resolve 88/88 = 100%
both slots; pending 3/3 reasons present; retarget pending 128/128
(unchanged, by design). Next run: re-verify upstream vs this run's
animw-0038 baseline; eye-check the next family in rotation.

## New files created by this run (new filenames only)

- /tmp/animw-0038a.txt, ~/animw-0038a.txt, lane-home animw-0038a.txt,
  hidden_files/animw-0038a.txt (50 B each)
- hidden_files/worker-bulk-animw0038.txt (5,500 B)
- hidden_files/fetch_upstream_animw0038.py (3,350 B)
- hidden_files/wh_animw0038_fresh_upstream.json (9,200 B)
- hidden_files/check_loader_animw0038.mts (2,223 B)
- lane home BATCH-ANIMW-0038-GUARD-SUMMARY.md (this file)
- /tmp/loader_animw0038.txt, /tmp/fetch_animw0038.txt (ephemeral captures)
