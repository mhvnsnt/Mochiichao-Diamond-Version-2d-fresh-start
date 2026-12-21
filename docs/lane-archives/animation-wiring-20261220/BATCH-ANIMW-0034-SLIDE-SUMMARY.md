# BATCH ANIMW-0034 SLIDE — CHECK SUMMARY

- Run label: animw-0034 SLIDE (scheduled mochiichao-animation-wiring-continue run,
  NOT a parent-dispatched slot run — no parent slot number is claimed here)
- Date: Sat 2026-12-05 14:17 CST scheduled run (2026-12-05 ~20:17–20:19 UTC)
- Lane home: ~/workspace/mochiichao-work/western-heart-anims/
- Verdict: CHECK PASS — no new batch to wire; state verified, SLIDE family
  eye-checked firsthand.
- Next unwired batch: NONE. All 128 clips wired; the 3 pending actions are
  closed decisions (no segment exists; no segment invented). Upstream has
  no new candidate file since the animw-0033 baseline (identical bytes).
- Parallel-lane note: BATCH-3007-DANCE-LAND-SUMMARY.md present (15,459 B,
  md5 f4a0fe9eb4ffa40343af73ca04c26b50, wc+md5 this session, landed by the
  parallel autonomous-continue lane during this run). This run used the
  distinct animw-0034 label, claimed no land slot, wrote no BATCH-300x
  file, and left the land chain for that lane. Previous animw batch verified
  firsthand: BATCH-ANIMW-0033-SHIELD-SUMMARY.md, 9,658 B, md5
  229cbd06815505618e31fa47132f10a1 (wc+md5 this session).
- Boot: btime 1796500526 (same boot as the animw-0033 run; no reboot
  during this run). Disk: 76% used / 37G free (/home/hatch 150G, 112G used).

## 1. Gate probes (own series animw-0034a)

- Create + append rc=0 in all 4 paths, contents verified ("animw-0034 gate
  create 1" / "animw-0034 gate append 2", 50 B each, md5
  28f9b1bb0504a050d708698953391523): /tmp/animw-0034a.txt,
  ~/animw-0034a.txt, lane-home animw-0034a.txt,
  goal hidden_files/animw-0034a.txt
- Bulk write: hidden_files/worker-bulk-animw0034.txt, 5,500 B, md5
  23350b3ee6f02028c2d68babc7aa78b9 — verified on disk.
- No EDQUOT anywhere. Gate FULL-OK.
- Duplicate guard before any animw-0034 write: BATCH-ANIMW-0034* none,
  animw0034 series files none — PASS. Re-checked before this write
  (2026-12-05T20:18:45Z): BATCH-ANIMW-0034* still absent. Lane-home
  entries 4,732; BATCH-*.md 2,907; BATCH-*-LAND-SUMMARY.md 461.

## 2. Fresh upstream re-verification (custom.github-api connector route)

- Connector check firsthand: github_api.py me rc=0, login mhvnsnt, id
  197314870.
- Script: hidden_files/fetch_upstream_animw0034.py (3,350 B, md5
  92cd6ab2138a2993bd70d9d709e58645; adapted from
  fetch_upstream_animw0033.py via sed — User-Agent
  Muse-GitHub-Api-animw0034, dest; dest verified by grep before the fetch
  ran: dest = ".../wh_animw0034_fresh_upstream.json"; 0 remaining
  animw0033 references; same 6 candidate dirs, api.github.com only, no
  redirects).
- Fetch rc=0. Fresh record: hidden_files/wh_animw0034_fresh_upstream.json
  (9,200 B, md5 624099ffcbf609e540dd7239aad7c87d — byte-identical to the
  animw-0033 record, cmp IDENTICAL).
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

- Script: hidden_files/check_loader_animw0034.mts (1,864 B, md5
  3cd6b1d0112d311fd21b56631e714f5a). Run with bun, rc=0. Output capture
  /tmp/loader_animw0034.txt (2,816 B, md5 b21587f127df5819225a51fad3e19db2).
- Total clips: 128.
- human-player: actions 88, resolved 88 (88/88 = 100%). human-npc:
  actions 88, resolved 88 (88/88 = 100%).
- SLIDE first-resolved, both slots identical:
  slide → ual2-slide Slide_Loop frames 0-48, verified-direct-preview;
  slide-start → ual2-slide-start Slide_Start frames 0-20,
  verified-direct-preview; slide-exit → ual2-slide-exit Slide_Exit
  frames 0-12, verified-direct-preview. All paths are the staged UAL2 GLB
  staging-ual2/public/motion/ual/UAL2_Standard.glb.
- SLIDE family (action/id/clip_name contains slide): 3 clips, indices 96,
  97, 98.
- DANCE corroboration both slots: cmu-dance-lambada frames 1-72 (preview
  36), verified-direct-preview.
- pending_not_wired: 3 entries. intro reason_len 1687; attack-kick (from
  143_24) reason_len 1227; A_TPose reason_len 143 (pendingReason lens
  match).
- Retarget: pending 128/128 = 100% pending; retargeted 0/128 = 0%.

## 5. Eye-check (firsthand, each image viewed directly)

- SLIDE family: 3 clips, 3 preview PNGs. All present on disk, all
  md5/size verified. Result: 3/3 = 100% PASS as recorded (all 3
  verified-direct-preview stay as recorded; no upgrade, no downgrade).
  Including dance corroboration: 4/4 = 100% PASS.
- previews/b4-ual2-Slide_Loop.png — 382,136 B, md5
  b46fbe49e292a55f1033e6e1ac448ec6 — PASS. Gold mannequin low to the
  ground in a slide, torso leaning back, legs extended forward, one arm
  trailing back. Consistent with ual2-slide (Slide_Loop, frames 0-48).
  Slide pose, not T-pose.
- previews/b4-ual2-Slide_Start.png — 379,906 B, md5
  572f2b62981ab6dd34ac80e38dc5f4d2 — PASS as recorded. Gold mannequin
  entering a low slide, legs forward, arm thrown back. Consistent with
  ual2-slide-start (Slide_Start, frames 0-20). Honest note: this single
  frame is near-identical in pose to the Slide_Loop frame (slide entry
  into the same low position by design); a single frame cannot show the
  entry arc, so the recorded verified-direct-preview stands unchanged.
- previews/b4-ual2-Slide_Exit.png — 385,720 B, md5
  6297962bd633e0103c5f7b2dc81e128f — PASS. Gold mannequin rising from a
  low crouch/kneel, one knee up, torso upright, hands forward — a
  slide-exit recovery pose. Consistent with ual2-slide-exit (Slide_Exit,
  frames 0-12). Recovery pose, not T-pose.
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
this check SLIDE 3/3 = 100% PASS as recorded (4/4 including dance
corroboration); upstream changed 0/62 = 0%; loader resolve 88/88 = 100%
both slots; pending 3/3 reasons present; retarget pending 128/128
(unchanged, by design). Next run: re-verify upstream vs this run's
animw-0034 baseline; eye-check the next family in rotation.

## New files created by this run (new filenames only)

- /tmp/animw-0034a.txt, ~/animw-0034a.txt, lane-home animw-0034a.txt,
  hidden_files/animw-0034a.txt (50 B each)
- hidden_files/worker-bulk-animw0034.txt (5,500 B)
- hidden_files/fetch_upstream_animw0034.py (3,350 B)
- hidden_files/wh_animw0034_fresh_upstream.json (9,200 B)
- hidden_files/check_loader_animw0034.mts (1,864 B)
- lane home BATCH-ANIMW-0034-SLIDE-SUMMARY.md (this file)
- /tmp/loader_animw0034.txt, /tmp/fetch_animw0034.txt (ephemeral captures)
