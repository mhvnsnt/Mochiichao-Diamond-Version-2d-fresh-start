# BATCH ANIMW-0028 CROUCH — CHECK SUMMARY

- Run label: animw-0028 CROUCH (scheduled mochiichao-animation-wiring-continue run,
  NOT a parent-dispatched slot run — no parent slot number is claimed here)
- Date: Sat 2026-12-05 13:17 CST scheduled run (2026-12-05 ~19:17–19:20 UTC)
- Lane home: ~/workspace/mochiichao-work/western-heart-anims/
- Verdict: CHECK PASS — no new batch to wire; state verified, CROUCH family
  eye-checked firsthand.
- Next unwired batch: NONE. All 128 clips wired; the 3 pending actions are
  closed decisions (no segment exists; no segment invented). Upstream has
  no new candidate file since the animw-0027 baseline (identical bytes).
- Parallel-lane note: the autonomous-continue lane landed 2996 GUARD before
  this run (BATCH-2996-GUARD-LAND-SUMMARY.md, 13,674 B, md5
  cf21e04d6ffaceae937ade9d3741e031, verified firsthand by wc+md5; next in
  its chain 2997 WALK, absent at start and end of this run). This run used
  the distinct animw-0028 label, claimed no land slot, wrote no
  BATCH-2996/2997 file, and left 2997 WALK for that lane. A parallel-lane
  probe (parent-probe-1315w-b.txt) appeared in the lane home during this
  run and was not touched. Previous animw batch verified firsthand:
  BATCH-ANIMW-0027-SWIM-SUMMARY.md, 10,404 B, md5
  5dbe0fe84cfe118b1ca0bf40b8aa91e9 (wc+md5 this session, read in full).
- Boot: btime 1796494084 (same boot as the 2996 run; no reboot during
  this run). Disk: 76% used / 37G free (/home/hatch 150G, 112G used).

## 1. Gate probes (own series animw-0028a)

- Create + append rc=0 in all 4 paths, contents verified ("animw-0028 gate
  create 1" / "animw-0028 gate append 2", 50 B each, md5
  dbb105da496083d933e2edf9ec03218e): /tmp/animw-0028a.txt,
  ~/animw-0028a.txt, lane-home animw-0028a.txt,
  goal hidden_files/animw-0028a.txt
- Bulk write: hidden_files/worker-bulk-animw0028.txt, 5,500 B, md5
  b213ecb1a712572078256672f2ea3992 — verified on disk (this run's own
  filler bytes; not claimed identical to the animw-0027 bulk).
- No EDQUOT anywhere. Gate FULL-OK.
- Duplicate guard before any animw-0028 write: BATCH-ANIMW-0028* none,
  animw-0028 series files none — PASS. Re-checked before this write
  (2026-12-05T19:20:39Z): BATCH-ANIMW-0028* still absent;
  BATCH-2997* absent (left for the autonomous-continue lane). No workers
  in flight at start and before this write (subagent.list active [] both
  times).

## 2. Fresh upstream re-verification (custom.github-api connector route)

- Connector check firsthand: github_api.py me rc=0, login mhvnsnt, id
  197314870.
- Script: hidden_files/fetch_upstream_animw0028.py (3,351 B, md5
  f7a61c69b0dabe1ac953526767dfabe0; adapted from
  fetch_upstream_animw0027.py via sed — header comment, User-Agent
  Muse-GitHub-Api-animw0028, dest; dest verified by grep before the fetch
  ran: dest = ".../wh_animw0028_fresh_upstream.json"; 0 remaining
  animw0027 references; same 6 candidate dirs, api.github.com only, no
  redirects).
- Fetch rc=0. Fresh record: hidden_files/wh_animw0028_fresh_upstream.json
  (9,200 B, md5 624099ffcbf609e540dd7239aad7c87d — byte-identical to the
  animw-0027 record, cmp IDENTICAL; also byte-identical to the 2996
  record wh_batch2996_guard_run1310w_upstream.json, cmp IDENTICAL).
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
- Lane-home counts before this file (ls -1, measured this run): total
  entries 4,698; BATCH-*.md 2,890; BATCH-*-LAND-SUMMARY.md 450. (The
  BATCH counts step +3 / +2 from the animw-0027 record — BATCH-2995,
  BATCH-2996, BATCH-ANIMW-0027 — as expected; the total-entry figure uses
  this run's ls -1 method and is not claimed comparable to the
  animw-0027 total.)

## 4. Loader check (bun, exit 0)

- Script: hidden_files/check_loader_animw0028.mts (2,261 B, md5
  37dcc510931b626b6dcfeaf712455574; CROUCH family crouch / crouch-walk
  plus dance corroboration, pending/retarget reporting, full both-slot
  sweep; adapted from check_loader_animw0027.mts, swim→crouch, 0
  remaining swim references). Log: /tmp/loader_animw0028.txt (2,807 B,
  md5 0d94d8064b5346c656befd6dccbe49f2), bun rc=0.
- clips: 128; human-player actions 88 resolve 88/88 = 100%; human-npc
  actions 88 resolve 88/88 = 100%.
- CROUCH-family resolutions (identical for both slots):
  crouch => quat-crouch | Crouch_Idle_Loop | 0-70 |
  verified-direct-preview | previews/b3-quat-Crouch_Idle_Loop.png
  crouch-walk => quat-crouch-walk | Crouch_Fwd_Loop | 0-48 |
  verified-direct-preview | previews/b3-quat-Crouch_Fwd_Loop.png
  Corroboration: dance => cmu-dance-lambada | cmu_55_02_lambada_loop |
  frames 1-72 (preview 36) | verified-direct-preview.
- Strict crouch (action starts with "crouch"): 2 clips — indices 37
  quat-crouch-walk (verified-direct-preview), 38 quat-crouch
  (verified-direct-preview).
- Family crouch (action contains "crouch", or id/clip_name containing
  "crouch"): 2 clips, indices 37, 38 — identical to strict; no other clip
  carries crouch in its action, id, or clip_name.
- pending intro / attack-kick (from 143_24) / A_TPose => null with
  reasons present (reason_lens 1687 / 1227 / 143). retarget pending=128.

## 5. Eye-check (firsthand, each image viewed directly)

- CROUCH family: 2 clips, 2 preview PNGs. All present on disk, all
  md5/size verified. Result: 2/2 = 100% PASS (as recorded; no upgrade —
  2 verified-direct-preview stay as recorded). Strict crouch subset:
  2/2 = 100% PASS as recorded. Including dance corroboration: 3/3 =
  100% PASS.
- previews/b3-quat-Crouch_Idle_Loop.png — 385,127 B, md5
  0c05cad7801c7c79ebc25e26f13e6471 — PASS. I see the gold mannequin in a
  deep static crouch: torso bent forward, knees deeply bent with one knee
  forward, hands low near the knees. Consistent with quat-crouch
  (Crouch_Idle_Loop, frames 0-70, verified-direct-preview; distinct from
  kneel — no knee on the ground). Crouch pose, not T-pose.
- previews/b3-quat-Crouch_Fwd_Loop.png — 384,484 B, md5
  0c72d1fcbe4d7c3cfc0c79ab23a69d3b — PASS. I see the gold mannequin
  crouched and leaning forward mid-stride: knees bent, one leg forward,
  the other trailing, hands low. Consistent with quat-crouch-walk
  (Crouch_Fwd_Loop, frames 0-48, verified-direct-preview; crouched
  forward-moving pose, distinct from the static crouch idle). Crouch-walk
  pose, not T-pose.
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
this check CROUCH 2/2 = 100% PASS as recorded (strict 2/2 = 100%; 3/3
including dance corroboration); upstream changed 0/62 = 0%; loader
resolve 88/88 = 100% both slots; pending 3/3 reasons present; retarget
pending 128/128 (unchanged, by design). Next run: re-verify upstream vs
this run's animw-0028 baseline; eye-check the next family in rotation
(FARM family — farm-chop / farm-harvest / farm-plant / farm-water — is
the natural next after CROUCH; the parallel land chain was at 2996 GUARD
landed with 2997 WALK next per the autonomous-continue lane).

## New files created by this run (new filenames only)

- /tmp/animw-0028a.txt, ~/animw-0028a.txt, lane-home animw-0028a.txt,
  hidden_files/animw-0028a.txt (50 B each)
- hidden_files/worker-bulk-animw0028.txt (5,500 B)
- hidden_files/fetch_upstream_animw0028.py (3,351 B)
- hidden_files/wh_animw0028_fresh_upstream.json (9,200 B)
- hidden_files/check_loader_animw0028.mts (2,261 B)
- lane home BATCH-ANIMW-0028-CROUCH-SUMMARY.md (this file)
- /tmp/loader_animw0028.txt, /tmp/fetch_animw0028.txt (ephemeral captures)
