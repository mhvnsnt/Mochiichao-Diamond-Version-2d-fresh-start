# BATCH ANIMW-0031 PISTOL — CHECK SUMMARY

- Run label: animw-0031 PISTOL (scheduled mochiichao-animation-wiring-continue run,
  NOT a parent-dispatched slot run — no parent slot number is claimed here)
- Date: Sat 2026-12-05 13:47 CST scheduled run (2026-12-05 ~19:48–19:50 UTC)
- Lane home: ~/workspace/mochiichao-work/western-heart-anims/
- Verdict: CHECK PASS — no new batch to wire; state verified, PISTOL family
  eye-checked firsthand.
- Next unwired batch: NONE. All 128 clips wired; the 3 pending actions are
  closed decisions (no segment exists; no segment invented). Upstream has
  no new candidate file since the animw-0030 baseline (identical bytes).
- Parallel-lane note: BATCH-3001-WALK-LAND-SUMMARY.md present (16,180 B,
  md5 633adb8238e3df40216395835c5747cf, wc+md5 this session); BATCH-3002*
  absent at write time. This run used the distinct animw-0031 label,
  claimed no land slot, wrote no BATCH-300x file, and left the land
  chain for that lane. Previous animw batch verified firsthand:
  BATCH-ANIMW-0030-SWORD-SUMMARY.md, 12,166 B, md5
  26e3cda62b388cee2a0b307a88314c33 (wc+md5 this session).
- Boot: btime 1796494084 (same boot as the 3001/animw-0030 runs; no reboot
  during this run). Disk: 76% used / 37G free (/home/hatch 150G, 112G used).

## 1. Gate probes (own series animw-0031a)

- Create + append rc=0 in all 4 paths, contents verified ("animw-0031 gate
  create 1" / "animw-0031 gate append 2", 50 B each, md5
  41f589f4e8bb5b61cf57a874130839ee): /tmp/animw-0031a.txt,
  ~/animw-0031a.txt, lane-home animw-0031a.txt,
  goal hidden_files/animw-0031a.txt
- Bulk write: hidden_files/worker-bulk-animw0031.txt, 5,500 B, md5
  23350b3ee6f02028c2d68babc7aa78b9 — verified on disk.
- No EDQUOT anywhere. Gate FULL-OK.
- Duplicate guard before any animw-0031 write: BATCH-ANIMW-0031* none,
  animw0031 series files none — PASS. Re-checked before this write
  (2026-12-05T19:49:52Z): BATCH-ANIMW-0031* still absent;
  BATCH-3002* absent. Lane-home entries 4,715; BATCH-*.md 2,898;
  BATCH-*-LAND-SUMMARY.md 455.

## 2. Fresh upstream re-verification (custom.github-api connector route)

- Connector check firsthand: github_api.py me rc=0, login mhvnsnt, id
  197314870.
- Script: hidden_files/fetch_upstream_animw0031.py (3,351 B, md5
  0aed1e3f062c1113eec3022eeea9eb1c; adapted from
  fetch_upstream_animw0030.py via sed — User-Agent
  Muse-GitHub-Api-animw0031, dest; dest verified by grep before the fetch
  ran: dest = ".../wh_animw0031_fresh_upstream.json"; 0 remaining
  animw0030 references; same 6 candidate dirs, api.github.com only, no
  redirects).
- Fetch rc=0. Fresh record: hidden_files/wh_animw0031_fresh_upstream.json
  (9,200 B, md5 624099ffcbf609e540dd7239aad7c87d — byte-identical to the
  animw-0030 record, cmp IDENTICAL).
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

- Script: hidden_files/check_loader_animw0031.mts (1,918 B, md5
  ee15419aa0fd2a43fc679b7144da9636). Run with bun, rc=0. Output capture
  /tmp/loader_animw0031.txt (4,607 B, md5 c97ab9a1905f3f91d5354129a7323c5c).
- Total clips: 128.
- human-player: actions 88, resolved 88 (88/88 = 100%). human-npc:
  actions 88, resolved 88 (88/88 = 100%).
- PISTOL first-resolved, both slots identical:
  attack-pistol-aim → quat-attack-pistol-aim-down Pistol_Aim_Down frames
  0-4, verified-direct-preview; attack-pistol-idle →
  quat-attack-pistol-idle Pistol_Idle_Loop frames 0-40,
  verified-direct-preview; attack-pistol-reload →
  quat-attack-pistol-reload Pistol_Reload frames 0-40,
  verified-direct-preview; attack-pistol-shoot →
  quat-attack-pistol-shoot Pistol_Shoot frames 0-15,
  verified-fk-stick-render. All paths are the staged glTF
  staging/assets/free-pull-1/quaternius/gltf-animations/glTF/AnimationLibrary_Godot_Standard.gltf.
- PISTOL family (action/id/clip_name contains pistol): 6 clips, indices 50,
  51, 52, 53, 54, 127.
- DANCE corroboration both slots: cmu-dance-lambada frames 1-72 (preview
  36), verified-direct-preview.
- pending_not_wired: 3 entries. intro reason_len 1687; attack-kick (from
  143_24) reason_len 1227; A_TPose reason_len 143 (pendingReason lens
  match).
- Retarget: pending 128/128 = 100% pending; retargeted 0/128 = 0%.

## 5. Eye-check (firsthand, each image viewed directly)

- PISTOL family: 6 clips, 6 preview PNGs. All present on disk, all
  md5/size verified. Result: 6/6 = 100% PASS as recorded (5
  verified-direct-preview + 1 verified-fk-stick-render stay as recorded;
  no upgrade, no downgrade). Including dance corroboration: 7/7 = 100% PASS.
- previews/b3-quat-Pistol_Aim_Down.png — 381,803 B, md5
  24c0313a19bc7450f212e81e1c35aa59 — PASS. Gold mannequin head bowed down,
  torso bent forward, both hands together low in a two-handed grip,
  legs staggered. Consistent with quat-attack-pistol-aim-down
  (Pistol_Aim_Down, frames 0-4). Down-aim pose, not T-pose. Pistol prop
  not in render (per manifest note).
- previews/b3-quat-Pistol_Aim_Neutral.png — 381,087 B, md5
  d9cd66cfe91989737ce132a53e17abfd — PASS. Gold mannequin upright, both
  arms extended forward at chest height, hands together in a two-handed
  aim, head up. Consistent with quat-attack-pistol-aim-neutral
  (Pistol_Aim_Neutral, frames 0-4). Forward-aim pose, not T-pose.
- previews/b3-quat-Pistol_Aim_Up.png — 369,461 B, md5
  01c4f68e5e23d92ac41bd35c7aec8b61 — PASS. Gold mannequin both arms
  raised overhead, hands together above the head in a two-handed upward
  aim, head tilted back. Consistent with quat-attack-pistol-aim-up
  (Pistol_Aim_Up, frames 0-4). Up-aim pose, not T-pose.
- previews/b3-quat-Pistol_Idle_Loop.png — 381,248 B, md5
  b9932ee40742a5b50854e8673afff3e5 — PASS as recorded. Gold mannequin
  two-handed hold with arms forward at chest height, head slightly down.
  Honest note: this single preview frame reads close to Aim_Neutral
  (forward extension), while the manifest note describes the loop as a
  lower hold distinct from the aim poses; a single mid-loop frame cannot
  settle that distinction, so the recorded verified-direct-preview
  stands unchanged — no upgrade, no downgrade from one frame.
- previews/b3-quat2-Pistol_Reload-0_25.png — 387,071 B, md5
  d8004926af98c03afb45bfb07ed968e1 — PASS. Gold mannequin hands
  separated in a reload beat: one hand raised near chest, other hand low
  at hip, torso upright. Consistent with quat-attack-pistol-reload
  (Pistol_Reload, frames 0-40, verified on the 0.25 frame per manifest
  note). Reload pose, not T-pose.
- previews/b9-quat-Pistol_Shoot-0042.png — 52,863 B, md5
  3321249a3ac1d6b3baf8d5eb7bffac38 — PASS as recorded
  (verified-fk-stick-render, lowest rank, not upgraded). Pure-Python FK
  stick plot (front X-Y + side Z-Y) at t=0.0417 peak recoil: standing
  stick figure, arms up near head/chest height. Consistent with
  quat-attack-pistol-shoot (Pistol_Shoot, frames 0-15). Not a 3D render;
  the batch-9 sampler proof in the manifest is the recoil evidence.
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
this check PISTOL 6/6 = 100% PASS as recorded (7/7 including dance
corroboration); upstream changed 0/62 = 0%; loader resolve 88/88 = 100%
both slots; pending 3/3 reasons present; retarget pending 128/128
(unchanged, by design). Next run: re-verify upstream vs this run's
animw-0031 baseline; eye-check the next family in rotation.

## New files created by this run (new filenames only)

- /tmp/animw-0031a.txt, ~/animw-0031a.txt, lane-home animw-0031a.txt,
  hidden_files/animw-0031a.txt (50 B each)
- hidden_files/worker-bulk-animw0031.txt (5,500 B)
- hidden_files/fetch_upstream_animw0031.py (3,351 B)
- hidden_files/wh_animw0031_fresh_upstream.json (9,200 B)
- hidden_files/check_loader_animw0031.mts (1,918 B)
- lane home BATCH-ANIMW-0031-PISTOL-SUMMARY.md (this file)
- /tmp/loader_animw0031.txt, /tmp/fetch_animw0031.txt (ephemeral captures)
