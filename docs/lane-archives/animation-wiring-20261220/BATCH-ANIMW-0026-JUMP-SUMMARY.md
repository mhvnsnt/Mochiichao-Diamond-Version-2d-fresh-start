# BATCH ANIMW-0026 JUMP — CHECK SUMMARY

- Run label: animw-0026 JUMP (scheduled mochiichao-animation-wiring-continue run,
  NOT a parent-dispatched slot run — no parent slot number is claimed here)
- Date: Sat 2026-12-05 12:57 CST scheduled run (2026-12-05 ~18:57 UTC)
- Lane home: ~/workspace/mochiichao-work/western-heart-anims/
- Verdict: CHECK PASS — no new batch to wire; state verified, JUMP family
  eye-checked firsthand.
- Next unwired batch: NONE. All 128 clips wired; the 3 pending actions are
  closed decisions (no segment exists; no segment invented). Upstream has
  no new candidate file since the animw-0025 baseline (identical bytes).
- Parallel-lane note: the autonomous-continue lane landed 2992 GUARD before
  this run (BATCH-2992-GUARD-LAND-SUMMARY.md, 13,588 B, md5
  76bdd73641559455ba3fe376ecbd9507, verified firsthand by wc+md5) and
  landed 2993 WALK during this run (BATCH-2993-WALK-LAND-SUMMARY.md,
  14,648 B, md5 59542bccfa675408f79388fdec42d22d, verified firsthand by
  wc+md5 and header read; run tag run1255w, next in its chain 2994 RUN).
  This run used the distinct animw-0026 label, claimed no land slot, wrote
  no BATCH-2992/2993 file, and left 2994 RUN for that lane (absent at start
  and end of this run). Previous animw batch verified firsthand:
  BATCH-ANIMW-0025-REACTION-SUMMARY.md, 13,378 B, md5
  aa1e133977f32be20b6231b427f22049 (wc+md5 this session, read in full).
- Boot: btime 1796494084 (same boot as the 2992/2993 runs; no reboot during
  this run). Disk: 76% used / 37G free (/home/hatch 150G, 112G used).

## 1. Gate probes (own series animw-0026a)

- Create + append rc=0 in all 4 paths, contents verified ("animw-0026 gate
  create 1" / "animw-0026 gate append 2", 50 B each, md5
  9a098958158a3f86fda145667d81856a): /tmp/animw-0026a.txt,
  ~/animw-0026a.txt, lane-home animw-0026a.txt,
  goal hidden_files/animw-0026a.txt
- Bulk write: hidden_files/worker-bulk-animw0026.txt, 5,500 B, md5
  23350b3ee6f02028c2d68babc7aa78b9 — verified on disk (same bytes as the
  animw-0025 bulk).
- No EDQUOT anywhere. Gate FULL-OK.
- Duplicate guard before any animw-0026 write: BATCH-ANIMW-0026* none,
  hidden_files/*animw0026* none — PASS. Re-checked before this write
  (2026-12-05T19:00:10Z): BATCH-ANIMW-0026* still absent; BATCH-2994*
  absent (left for the autonomous-continue lane); BATCH-2993* now present
  (landed by the parallel lane during this run, see note above).

## 2. Fresh upstream re-verification (custom.github-api connector route)

- Connector check firsthand: github_api.py me rc=0, login mhvnsnt, id
  197314870.
- Script: hidden_files/fetch_upstream_animw0026.py (3,349 B, md5
  e4210553e779b2028d9391e77f13d93f; adapted from
  fetch_upstream_animw0025.py via sed, header comment, User-Agent
  Muse-GitHub-Api-animw0026, dest; dest verified by grep before the fetch
  ran: dest = ".../wh_animw0026_fresh_upstream.json"; 0 remaining
  animw0025 references; same 6 candidate dirs, api.github.com only, no
  redirects).
- Fetch rc=0. Fresh record: hidden_files/wh_animw0026_fresh_upstream.json
  (9,200 B, md5 624099ffcbf609e540dd7239aad7c87d — byte-identical to the
  animw-0025 record, cmp IDENTICAL).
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
- gh-pages branch: HTTP 404. Pages API: HTTP 404. Pages curl HTTP 404
  (9,115 B, md5 1eb970ce5a18bec7165f016df8238566, "Site not found") —
  not a pass; recorded plainly. Playable/deployable NOT claimed.
- Title files on main unchanged: src/lib/titleCardEffects.ts size 13,998
  sha e7ff877d4321daf2152a374a29913bd537868f34;
  docs/title-backgrounds-layer-map.md size 13,164 sha
  436868255a28e4fc26e5801f82d2cc774d4969a6.
- Consequence: no file pulled, no manifest edit, no loader change this
  run. The next batch appears only when a candidate dir gains a file.

## 3. Manifest + staging (no edit)

- wiring-manifest.json md5 5fea771be977af36996052af5091355d (158,555 B)
  — UNCHANGED before/after, as required. No manifest edit made.
- INVENTORY.md md5 a34f1491b0711723af27593d4d720659 (64,015 B) —
  untouched.
- wiring-loader.ts md5 e0f9940cc2ec8c0958dcc8f4378d37a9 (10,850 B) —
  untouched.
- retarget-manifest.json md5 1ed2f6bc64156d5afc676e660f85bd35
  (318,263 B) — untouched. Manifest integrity 4/4 = 100% match.
- Clips: 128. Verification mix: verified-direct-preview 111,
  verified-joint-render 10, partial-direct-preview 5,
  verified-fk-stick-render 2 (111+10+5+2 = 128).
- Manifest counts: files_pulled 58, total_bytes 115629453,
  clips_wired 128, previews_rendered 209, pending_actions 3.
- All 128 clips' staged files + verification previews exist on disk
  (0 missing, checked firsthand this run).
- Staging totals recomputed from disk this run (os.walk, nested dirs):
  staging 41 files / 69,784,272 B; staging-ual2 2 / 7,914,424 B;
  staging-cape-jones 15 / 37,930,757 B; TOTAL 58 / 115,629,453 B — exact
  match with manifest counts. Previews on disk: 209 PNGs — match.
- Distinct clip actions: 88. Pending actions still 3, all closed: intro,
  attack-kick (from 143_24), A_TPose — reasons present 3/3 = 100%. No
  segment invented.
- Retarget: 0/128 = 0% done (all 128 clips retarget_status pending,
  unchanged, by design).
- Wiring completeness: upstream candidates wired 62/62 = 100%; clips 128;
  actions resolving per slot 88/88 = 100% (both slots, see loader sweep);
  pending 3 held with reasons; retarget 0/128 = 0% (owed, not claimed).
- Lane-home counts before this file (measured this run): BATCH-*.md
  2,885; BATCH-*-LAND-SUMMARY.md 447; total entries 4,717.

## 4. Loader check (bun, exit 0)

- Script: hidden_files/check_loader_animw0026.mts (2,291 B, md5
  9ad1866ef3e9eb7b59e75203818931ab; JUMP family jump / jump-start /
  jump-land plus attack-jump-kick and idle-ninja companions, dance
  corroboration, pending/retarget reporting, full both-slot sweep). Log:
  /tmp/loader_animw0026.txt (5,746 B, md5
  8ea5110d5d8feaf77d069fa2d721f13c), bun rc=0.
- clips: 128; human-player actions 88 resolve 88/88 = 100%; human-npc
  actions 88 resolve 88/88 = 100%.
- JUMP-family resolutions (identical for both slots):
  jump => quat-jump | Jump_Loop | 0-60 | verified-direct-preview |
  previews/b3-quat-Jump_Loop.png
  jump-start => quat-jump-start | Jump_Start | 0-32 |
  verified-direct-preview | previews/b3-quat-Jump_Start.png
  jump-land => quat-jump-land | Jump_Land | 0-30 |
  verified-direct-preview | previews/b3-quat-Jump_Land.png
  attack-jump-kick => fbx-attack-jump-kick-90-05 | 90_05.fbx |
  1-129 (preview 71; also 66) | verified-joint-render |
  previews/b2-fbxjoint-9005-71.png
  idle-ninja => ual2-idle-ninja | NinjaJump_Idle_Loop | 0-48 |
  verified-direct-preview | previews/b4-ual2-NinjaJump_Idle_Loop.png
  Corroboration: dance => cmu-dance-lambada | cmu_55_02_lambada_loop |
  frames 1-72 (preview 36) | verified-direct-preview.
- Strict jump (action starts with "jump"): 5 clips — indices 46
  quat-jump-land (verified-direct-preview), 47 quat-jump
  (verified-direct-preview), 48 quat-jump-start
  (verified-direct-preview), 91 ual2-jump-land-ninja
  (verified-direct-preview), 92 ual2-jump-start-ninja
  (verified-direct-preview). The plain Quaternius clips are first-resolved
  for jump / jump-start / jump-land for both slots; the ninja variants
  are second clips for jump-start / jump-land, distinguished by clip_name.
- Family jump (action contains "jump", or id/clip_name containing
  "jump"): 7 clips, indices 36, 46, 47, 48, 90, 91, 92 — the 5 strict
  jump clips plus fbx-attack-jump-kick-90-05 (attack-jump-kick,
  verified-joint-render) and ual2-idle-ninja (idle-ninja, NinjaJump idle,
  verified-direct-preview). The idle-ninja clip is a crouched ready
  stance, not a jump motion; it is in the family by clip_name only and is
  not claimed as a jump clip.
- pending intro / attack-kick (from 143_24) / A_TPose => null with
  reasons present (reason_lens 1687 / 1227 / 143). retarget pending=128.

## 5. Eye-check (firsthand, each image viewed directly)

- JUMP family: 7 clips, 7 preview PNGs. All present on disk, all
  md5/size verified. Result: 7/7 = 100% PASS (as recorded; no upgrade —
  6 verified-direct-preview + 1 verified-joint-render stay as recorded).
  Strict jump subset: 5/5 = 100% PASS as recorded. Including dance
  corroboration: 8/8 = 100% PASS.
- previews/b3-quat-Jump_Loop.png — 380,011 B, md5
  d5cac3d8b0ce41d01e8aab4f00daec0a — PASS. I see the gold mannequin
  leaning forward with knees bent and arms out/down, feet just above the
  ground plane in a tucked airborne/falling pose. Consistent with
  quat-jump (Jump_Loop, frames 0-60, verified-direct-preview). Jump
  pose, not T-pose.
- previews/b3-quat-Jump_Start.png — 383,848 B, md5
  6f684c45f8ee94c1782ee7dfd3a06203 — PASS. I see the gold mannequin in a
  launch crouch, one leg bent back, one arm swung back, torso leaning
  forward. Consistent with quat-jump-start (Jump_Start, frames 0-32,
  verified-direct-preview). Takeoff beat, not T-pose.
- previews/b3-quat-Jump_Land.png — 386,399 B, md5
  86ca3586b3d3821295b5d781c231c30d — PASS. I see the gold mannequin in a
  deep landing crouch, head down, knees bent, one foot flat forward and
  the other back on its toe, arms down. Consistent with quat-jump-land
  (Jump_Land, frames 0-30, verified-direct-preview). Landing absorption,
  not T-pose.
- previews/b4-ual2-NinjaJump_Start.png — 375,790 B, md5
  70ead0413965eb1853d7742a3e5dabdf — PASS. I see the gold mannequin in a
  deep ninja crouch, one leg extended out to the side bent, the other
  tucked under, arms spread. Consistent with ual2-jump-start-ninja
  (NinjaJump_Start, frames 0-23, verified-direct-preview). Ninja launch
  crouch, not T-pose.
- previews/b4-ual2-NinjaJump_Land.png — 391,516 B, md5
  9ba7e0d2e26ffbda7b19c67f6cb1b771 — PASS. I see the gold mannequin in a
  landing crouch, head down, knees bent, arms down — a pose very close
  to the plain Jump_Land preview (different file and md5, same landing
  read). Consistent with ual2-jump-land-ninja (NinjaJump_Land, frames
  0-30, verified-direct-preview). Landing pose, not T-pose.
- previews/b4-ual2-NinjaJump_Idle_Loop.png — 376,085 B, md5
  1ea9099a4791f3a19d1043f1e89ee177a77d17e904d4260023bbae9c83976a94 — PASS
  as recorded (idle-ninja; family by clip_name only). I see the gold
  mannequin in the same deep crouched ninja ready stance as
  NinjaJump_Start, one arm extended sideways. Consistent with
  ual2-idle-ninja (NinjaJump_Idle_Loop, frames 0-48,
  verified-direct-preview). Crouched idle, not a jump in this still and
  not T-pose.
- previews/b2-fbxjoint-9005-71.png — 343,936 B, md5
  df3958053beb27dcfb4acf89a7464840 — PASS. I see a grey joint-rendered
  skeleton with one leg extended straight down and the other bent up
  high, torso twisted, arms raised — an airborne kick pose. Consistent
  with fbx-attack-jump-kick-90-05 (90_05.fbx, frames 1-129, preview 71,
  verified-joint-render). Airborne jump-kick, not T-pose.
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
this check JUMP 7/7 = 100% PASS as recorded (strict 5/5 = 100%; 8/8
including dance corroboration); upstream changed 0/62 = 0%; loader
resolve 88/88 = 100% both slots; pending 3/3 reasons present; retarget
pending 128/128 (unchanged, by design). Next run: re-verify upstream vs
this run's animw-0026 baseline; eye-check the next family in rotation
(SWIM family — swim / swim-idle — is the natural next after JUMP; the
parallel land chain was at 2993 WALK landed with 2994 RUN next per the
autonomous-continue lane).

## New files created by this run (new filenames only)

- /tmp/animw-0026a.txt, ~/animw-0026a.txt, lane-home animw-0026a.txt,
  hidden_files/animw-0026a.txt (50 B each)
- hidden_files/worker-bulk-animw0026.txt (5,500 B)
- hidden_files/fetch_upstream_animw0026.py (3,349 B)
- hidden_files/wh_animw0026_fresh_upstream.json (9,200 B)
- hidden_files/check_loader_animw0026.mts (2,291 B)
- lane home BATCH-ANIMW-0026-JUMP-SUMMARY.md (this file)
- /tmp/loader_animw0026.txt, /tmp/fetch_animw0026.txt,
  /tmp/pages_animw0026.html (ephemeral captures)
