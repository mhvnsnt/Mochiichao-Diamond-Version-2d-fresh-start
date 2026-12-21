# BATCH ANIMW-0037 DANCE — CHECK SUMMARY

- Run label: animw-0037 DANCE (scheduled mochiichao-animation-wiring-continue run,
  NOT a parent-dispatched slot run — no parent slot number is claimed here)
- Date: Sat 2026-12-05 14:47 CST scheduled run (2026-12-05 ~20:47–20:49 UTC)
- Lane home: ~/workspace/mochiichao-work/western-heart-anims/
- Verdict: CHECK PASS — no new batch to wire; state verified, DANCE family
  eye-checked firsthand.
- Next unwired batch: NONE. All 128 clips wired; the 3 pending actions are
  closed decisions (no segment exists; no segment invented). Upstream has
  no new candidate file since the animw-0036 baseline (identical bytes).
- Parallel-lane note: BATCH-3012-GUARD-LAND-SUMMARY.md present (landed by the
  parallel autonomous-continue lane; its chain next is 3013 WALK, not yet
  present at this write). This run used the distinct animw-0037 label,
  claimed no land slot, wrote no BATCH-300x/301x file, and left the land
  chain for that lane. Previous animw batch verified firsthand:
  BATCH-ANIMW-0036-RUN-SUMMARY.md, 8,984 B, md5
  5cb99089dbe3c7bcd3fcca9e3ece9abb (wc+md5 this session).
- Boot: btime 1796500526 (same boot as the animw-0036 run; no reboot
  during this run). Disk: 76% used / 37G free (/home/hatch 150G, 112G used).

## 1. Gate probes (own series animw-0037a)

- Create + append rc=0 in all 4 paths, contents verified ("animw-0037 gate
  create 1" / "animw-0037 gate append 2", 50 B each, md5
  96b9da18ea44fd1319f003e2fbebde85): /tmp/animw-0037a.txt,
  ~/animw-0037a.txt, lane-home animw-0037a.txt,
  goal hidden_files/animw-0037a.txt
- Bulk write: hidden_files/worker-bulk-animw0037.txt, 5,500 B, md5
  90ccf01d7a44584a408c529991f2e23e — verified on disk.
- No EDQUOT anywhere. Gate FULL-OK.
- Duplicate guard before any animw-0037 write: BATCH-ANIMW-0037* none,
  animw0037 series files none — PASS. Re-checked before this write
  (2026-12-05T20:48:47Z): BATCH-ANIMW-0037* still absent.

## 2. Fresh upstream re-verification (custom.github-api connector route)

- Connector check firsthand: github_api.py me rc=0, login mhvnsnt, id
  197314870.
- Script: hidden_files/fetch_upstream_animw0037.py (3,350 B, md5
  04f7aa4c81ea08dec8797260bf6c73af; adapted from
  fetch_upstream_animw0036.py via sed — User-Agent
  Muse-GitHub-Api-animw0037, dest; dest verified by grep before the fetch
  ran: dest = ".../wh_animw0037_fresh_upstream.json"; same 6 candidate
  dirs, api.github.com only, no redirects).
- Fetch rc=0. Fresh record: hidden_files/wh_animw0037_fresh_upstream.json
  (9,200 B, md5 624099ffcbf609e540dd7239aad7c87d — byte-identical to the
  animw-0036 record, cmp IDENTICAL).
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

- Script: hidden_files/check_loader_animw0037.mts (1,843 B, md5
  b4822bf2c19f0ed7733b75b98030094d). Run with bun, rc=0. Output capture
  /tmp/loader_animw0037.txt (2,653 B, md5 e6f60e707a12a593b5544a9fcc8108d8).
- Total clips: 128.
- human-player: actions 88, resolved 88 (88/88 = 100%). human-npc:
  actions 88, resolved 88 (88/88 = 100%).
- DANCE first-resolved, both slots identical:
  dance → cmu-dance-lambada cmu_55_02_lambada_loop frames 1-72 (preview
  36), verified-direct-preview. Path:
  staging/tools/anim-retarget/mocap/cmu_55_02_lambada_loop.bvh.
- Corroboration both slots: run → quat-run Sprint_Loop frames 0-16,
  verified-direct-preview; guard → cmu-guard-13-17 frames 3176-3296 TRIM
  (preview 3236), verified-direct-preview.
- DANCE family (action/id/clip_name contains dance): 3 clips, indices 28,
  39, 126 (index 39 quat-dance and index 126 cj-dance-15-04 are the dance
  alternates behind cmu-dance-lambada in first-resolved order).
- pending_not_wired: 3 entries. intro reason_len 1687; attack-kick (from
  143_24) reason_len 1227; A_TPose reason_len 143 (pendingReason lens
  match).
- Retarget: pending 128/128 = 100% pending; retargeted 0/128 = 0%.

## 5. Eye-check (firsthand, each image viewed directly)

- DANCE family: 3 clips, 3 preview PNGs. All present on disk, all
  md5/size verified. Result: 3/3 = 100% PASS as recorded (2
  verified-direct-preview + 1 verified-fk-stick-render stay as recorded;
  no upgrade, no downgrade).
- previews/b2-dance-lambada-36.png — 337,824 B, md5
  8605a798974b15b0f1d8233aeb517660 — PASS. Gray stick figure mid-dance,
  one arm extended out to the side, other arm raised and bent overhead,
  torso twisted, legs staggered with one knee bent. Consistent with
  cmu-dance-lambada (cmu_55_02_lambada_loop, frames 1-72, preview 36).
  Dance pose, not T-pose.
- previews/b3-quat-Dance_Loop.png — 382,405 B, md5
  f1500b40824357b35d2ae56fbfc26bb8 — PASS as recorded. Gold mannequin
  standing with elbows bent and fists held low, head tilted down, feet
  planted apart. Consistent with quat-dance (Dance_Loop, frames 0-24).
  Honest note: this single still frame reads as a neutral standing beat
  of the loop rather than an obviously dancing pose; a single frame
  cannot show the loop's motion, so the recorded verified-direct-preview
  stands unchanged. Not T-pose.
- previews/b1073-dance-1504-12800.png — 58,265 B, md5
  07a02d3dcc2744c334f1f20431e937db — PASS as recorded. FK stick render,
  front (x-y) + side (z-y) plots at source frame 12800, limbs spread
  with arms raised high and legs apart. Consistent with cj-dance-15-04
  (15_04 dance window, frames 12625-13100). Dance pose, not T-pose.
  Motion-only BVH; no baked GLB pulled.

## 6. Guardrails held

Local staging only. No GitHub push, no PR, no repo writes, no git
commits, no deletions, no overwrites. Manifest/INVENTORY/loader
read-only. No Tekken-derived or unclear-origin file pulled or staged;
no baked cape-jones GLBs pulled (all 3 dance clips are motion-only
CMU/Quaternius CC0 sources already staged; nothing new pulled this run).
No payments, no Kaggle. Pages/playable NOT claimed.

## 7. Next

Next unwired batch: NONE — inventory fully wired (128/128 = 100% of
wireable clips; 3 closed pending decisions remain). Owed with counts:
this check DANCE 3/3 = 100% PASS as recorded; upstream changed 0/62 =
0%; loader resolve 88/88 = 100% both slots; pending 3/3 reasons present;
retarget pending 128/128 (unchanged, by design). Next run: re-verify
upstream vs this run's animw-0037 baseline; eye-check the next family in
rotation.

## New files created by this run (new filenames only)

- /tmp/animw-0037a.txt, ~/animw-0037a.txt, lane-home animw-0037a.txt,
  hidden_files/animw-0037a.txt (50 B each)
- hidden_files/worker-bulk-animw0037.txt (5,500 B)
- hidden_files/fetch_upstream_animw0037.py (3,350 B)
- hidden_files/wh_animw0037_fresh_upstream.json (9,200 B)
- hidden_files/check_loader_animw0037.mts (1,843 B)
- lane home BATCH-ANIMW-0037-DANCE-SUMMARY.md (this file)
- /tmp/loader_animw0037.txt, /tmp/fetch_animw0037.txt (ephemeral captures)
