# BATCH ANIMW-0032 SPELL — CHECK SUMMARY

- Run label: animw-0032 SPELL (scheduled mochiichao-animation-wiring-continue run,
  NOT a parent-dispatched slot run — no parent slot number is claimed here)
- Date: Sat 2026-12-05 13:57 CST scheduled run (2026-12-05 ~19:58–19:59 UTC)
- Lane home: ~/workspace/mochiichao-work/western-heart-anims/
- Verdict: CHECK PASS — no new batch to wire; state verified, SPELL family
  eye-checked firsthand.
- Next unwired batch: NONE. All 128 clips wired; the 3 pending actions are
  closed decisions (no segment exists; no segment invented). Upstream has
  no new candidate file since the animw-0031 baseline (identical bytes).
- Parallel-lane note: BATCH-3003-DANCE-LAND-SUMMARY.md present (14,813 B,
  md5 85a8750576d01f0bae65af81585f3cd6, wc+md5 this session); BATCH-3004*
  absent at write time. This run used the distinct animw-0032 label,
  claimed no land slot, wrote no BATCH-300x file, and left the land
  chain for that lane. Previous animw batch verified firsthand:
  BATCH-ANIMW-0031-PISTOL-SUMMARY.md, 10,587 B, md5
  f7d833625c0b6308a391412045d5e72d (wc+md5 this session).
- Boot: btime 1796500526 (changed since the 3003 run's 1796494084 — a VM
  reboot occurred between runs; no reboot during this run). Disk: 76%
  used / 37G free (/home/hatch 150G, 112G used).

## 1. Gate probes (own series animw-0032a)

- Create + append rc=0 in all 4 paths, contents verified ("animw-0032 gate
  create 1" / "animw-0032 gate append 2", 50 B each, md5
  8082e06e1bbb7cbfc967974de1e14b4b): /tmp/animw-0032a.txt,
  ~/animw-0032a.txt, lane-home animw-0032a.txt,
  goal hidden_files/animw-0032a.txt
- Bulk write: hidden_files/worker-bulk-animw0032.txt, 5,500 B, md5
  23350b3ee6f02028c2d68babc7aa78b9 — verified on disk.
- No EDQUOT anywhere. Gate FULL-OK.
- Duplicate guard before any animw-0032 write: BATCH-ANIMW-0032* none,
  animw0032 series files none — PASS. Re-checked before this write
  (2026-12-05T19:59:06Z): BATCH-ANIMW-0032* still absent;
  BATCH-3004* absent. Lane-home entries 4,719; BATCH-*.md 2,901;
  BATCH-*-LAND-SUMMARY.md 457.

## 2. Fresh upstream re-verification (custom.github-api connector route)

- Connector check firsthand: github_api.py me rc=0, login mhvnsnt, id
  197314870.
- Script: hidden_files/fetch_upstream_animw0032.py (3,350 B, md5
  7797d468ee4dd58dd3b59828141bd9de; adapted from
  fetch_upstream_animw0031.py via sed — User-Agent
  Muse-GitHub-Api-animw0032, dest; dest verified by grep before the fetch
  ran: dest = ".../wh_animw0032_fresh_upstream.json"; 0 remaining
  animw0031 references; same 6 candidate dirs, api.github.com only, no
  redirects).
- Fetch rc=0. Fresh record: hidden_files/wh_animw0032_fresh_upstream.json
  (9,200 B, md5 624099ffcbf609e540dd7239aad7c87d — byte-identical to the
  animw-0031 record, cmp IDENTICAL).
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

- Script: hidden_files/check_loader_animw0032.mts (1,911 B, md5
  11cbb621eb8bd13063da3a04a2aa060a). Run with bun, rc=0. Output capture
  /tmp/loader_animw0032.txt (4,280 B, md5 77e3d76f38661a6e2c846097accba6b6).
- Total clips: 128.
- human-player: actions 88, resolved 88 (88/88 = 100%). human-npc:
  actions 88, resolved 88 (88/88 = 100%).
- SPELL first-resolved, both slots identical:
  attack-spell-enter → quat-attack-spell-enter Spell_Simple_Enter frames
  0-12, verified-direct-preview; attack-spell-exit →
  quat-attack-spell-exit Spell_Simple_Exit frames 0-10,
  verified-direct-preview; attack-spell-idle →
  quat-attack-spell-idle Spell_Simple_Idle_Loop frames 0-50,
  verified-direct-preview; attack-spell-shoot →
  quat-attack-spell-shoot Spell_Simple_Shoot frames 0-12,
  verified-direct-preview. All paths are the staged glTF
  staging/assets/free-pull-1/quaternius/gltf-animations/glTF/AnimationLibrary_Godot_Standard.gltf.
- SPELL family (action/id/clip_name contains spell): 4 clips, indices 63,
  64, 65, 66.
- DANCE corroboration both slots: cmu-dance-lambada frames 1-72 (preview
  36), verified-direct-preview.
- pending_not_wired: 3 entries. intro reason_len 1687; attack-kick (from
  143_24) reason_len 1227; A_TPose reason_len 143 (pendingReason lens
  match).
- Retarget: pending 128/128 = 100% pending; retargeted 0/128 = 0%.

## 5. Eye-check (firsthand, each image viewed directly)

- SPELL family: 4 clips, 4 preview PNGs. All present on disk, all
  md5/size verified. Result: 4/4 = 100% PASS as recorded (all 4
  verified-direct-preview stay as recorded; no upgrade, no downgrade).
  Including dance corroboration: 5/5 = 100% PASS.
- previews/b3-quat2-Spell_Simple_Enter-0_75.png — 369,763 B, md5
  b4d58a5a47ba1a595ddc594a8b7ad78f — PASS. Gold mannequin both hands
  together forward at waist height in a cast-gather pose, feet staggered,
  head slightly bowed. Consistent with quat-attack-spell-enter
  (Spell_Simple_Enter, frames 0-12, verified on the 0.75 arrival frame per
  manifest note). Cast pose, not T-pose. No effect in render (per
  manifest note).
- previews/b3-quat2-Spell_Simple_Exit-0_25.png — 368,538 B, md5
  b9d3f0857bc3583690c687fa3d401bdc — PASS as recorded. Gold mannequin
  still in the channelling pose, hands together forward. Consistent with
  quat-attack-spell-exit (Spell_Simple_Exit, frames 0-10; manifest note
  verifies on the full arc cast pose -> neutral, preview is the departure
  pose). Honest note: this single frame reads near-identical to the
  Enter 0.75 frame (both are the channelling pose by design); a single
  frame cannot show the exit arc, so the recorded verified-direct-preview
  stands unchanged — no upgrade, no downgrade from one frame.
- previews/b3-quat-Spell_Simple_Idle_Loop.png — 368,039 B, md5
  16ba3d0e162477582ab2a9f25bba6bf4 — PASS. Gold mannequin both hands held
  forward cupped at chest height as if channelling, standing. Consistent
  with quat-attack-spell-idle (Spell_Simple_Idle_Loop, frames 0-50).
  Cast-hold pose, not T-pose.
- previews/b3-quat-Spell_Simple_Shoot.png — 369,963 B, md5
  8b704e0dc2c48b1a4f22a8611954eec2 — PASS. Gold mannequin both hands
  thrust forward in a casting release, fingers together. Consistent with
  quat-attack-spell-shoot (Spell_Simple_Shoot, frames 0-12). Cast-release
  pose, not T-pose. No projectile in render (per manifest note).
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
this check SPELL 4/4 = 100% PASS as recorded (5/5 including dance
corroboration); upstream changed 0/62 = 0%; loader resolve 88/88 = 100%
both slots; pending 3/3 reasons present; retarget pending 128/128
(unchanged, by design). Next run: re-verify upstream vs this run's
animw-0032 baseline; eye-check the next family in rotation.

## New files created by this run (new filenames only)

- /tmp/animw-0032a.txt, ~/animw-0032a.txt, lane-home animw-0032a.txt,
  hidden_files/animw-0032a.txt (50 B each)
- hidden_files/worker-bulk-animw0032.txt (5,500 B)
- hidden_files/fetch_upstream_animw0032.py (3,350 B)
- hidden_files/wh_animw0032_fresh_upstream.json (9,200 B)
- hidden_files/check_loader_animw0032.mts (1,911 B)
- lane home BATCH-ANIMW-0032-SPELL-SUMMARY.md (this file)
- /tmp/loader_animw0032.txt, /tmp/fetch_animw0032.txt (ephemeral captures)
