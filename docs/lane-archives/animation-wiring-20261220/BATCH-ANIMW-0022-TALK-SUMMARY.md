# BATCH ANIMW-0022 TALK — CHECK SUMMARY

- Run label: animw-0022 TALK (scheduled mochiichao-animation-wiring-continue run,
  NOT a parent-dispatched slot run — no parent slot number is claimed here)
- Date: Sat 2026-12-05 12:17 CST scheduled run (2026-12-05 ~18:17 UTC)
- Lane home: ~/workspace/mochiichao-work/western-heart-anims/
- Verdict: CHECK PASS — no new batch to wire; state verified, TALK family
  eye-checked firsthand.
- Next unwired batch: NONE. All 128 clips wired; the 3 pending actions are
  closed decisions (no segment exists; no segment invented). Upstream has
  no new candidate file since the animw-0021 baseline (identical bytes).
- Parallel-lane note: the autonomous-continue lane landed 2985 WALK during
  this run (BATCH-2985-WALK-LAND-SUMMARY.md, 14,575 B, md5
  f9001e8d7170be1c0fdc06ef8e088da5, verified firsthand by wc+md5 and read
  in full this session). This run used the distinct animw-0022 label,
  claimed no land slot, wrote no BATCH-2985/2986 file, and left 2986 RUN
  for that lane (absent at start and end of this run).
- Boot: btime 1796494084 (same boot as the 2984/2985 runs; VM rebooted
  ~18:08 UTC between the 12:05 and 12:10 runs; no reboot during this run).
  Disk: 76% used / 37G free (/home/hatch 150G, 112G used).

## 1. Gate probes (own series animw-0022a)

- Create + append rc=0 in all 4 paths, contents verified ("animw-0022 gate
  create 1" / "animw-0022 gate append 2", 50 B each, md5
  14b35ed605d2d5fa213f53f35e6f0a98): /tmp/animw-0022a.txt,
  ~/animw-0022a.txt, lane-home animw-0022a.txt,
  goal hidden_files/animw-0022a.txt
- Bulk write: hidden_files/worker-bulk-animw0022.txt, 5,500 B, md5
  23350b3ee6f02028c2d68babc7aa78b9 — verified on disk.
- No EDQUOT anywhere. Gate FULL-OK.
- Duplicate guard before any animw-0022 write: BATCH-ANIMW-0022* none,
  hidden_files/*animw0022* none — PASS. Re-checked before this write:
  BATCH-ANIMW-0022* still absent; BATCH-2986* absent (left for the
  autonomous-continue lane).

## 2. Fresh upstream re-verification (custom.github-api connector route)

- Connector check firsthand: github_api.py me rc=0, login mhvnsnt, id
  197314870.
- Script: hidden_files/fetch_upstream_animw0022.py (3,349 B, md5
  a3ab131e36d58f749d6c8dcc209bd95c; adapted from
  fetch_upstream_animw0021.py via sed, 3 lines changed: header comment,
  User-Agent Muse-GitHub-Api-animw0022, dest; dest verified by grep
  before the fetch ran: dest = ".../wh_animw0022_fresh_upstream.json";
  same 6 candidate dirs, api.github.com only, no redirects).
- Fetch rc=0. Fresh record: hidden_files/wh_animw0022_fresh_upstream.json
  (9,200 B, md5 624099ffcbf609e540dd7239aad7c87d — byte-identical to the
  animw-0021 record, cmp IDENTICAL; also byte-identical to the 2985
  record wh_batch2985_walk_run1215w_upstream.json, cmp IDENTICAL).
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

## 4. Loader check (bun, exit 0)

- Script: hidden_files/check_loader_animw0022.mts (2,198 B, md5
  ffeeec9cdd206ca266bd9b4a3f4899f0; TALK family + dance corroboration,
  pending/retarget reporting, full both-slot sweep; adapted from
  check_loader_animw0021.mts via sed). Log: /tmp/loader_animw0022.txt
  (3,147 B, md5 f9f14b57e0ccc767243239140488ddef), bun rc=0.
- clips: 128; human-player actions 88 resolve 88/88 = 100%; human-npc
  actions 88 resolve 88/88 = 100%.
- TALK resolutions (identical for both slots):
  talk => quat-talk | Idle_Talking_Loop | frames 0-70 |
  verified-direct-preview | previews/talk.png
  talk-phone => ual2-talk-phone | Idle_TalkingPhone_Loop | 0-70 |
  verified-direct-preview
  Corroboration: dance => cmu-dance-lambada | cmu_55_02_lambada_loop |
  frames 1-72 (preview 36) | verified-direct-preview.
- Strict talk (action == talk): 3 clips — index 3 quat-talk
  (Idle_Talking_Loop, 0-70, verified-direct-preview), index 62
  quat-talk-seated (Sitting_Talking_Loop, 0-70,
  verified-direct-preview), index 122 cj-talk-18-08 (18_08 cape-jones
  motion, 1-2087, verified-direct-preview).
- Family talk (action/id/clip_name contains talk): 4 clips, indices
  3, 62, 86, 122 — the 3 strict-talk clips plus ual2-talk-phone
  (talk-phone, Idle_TalkingPhone_Loop, 0-70).
- First-resolved talk = quat-talk (manifest index 3) for both slots.
- pending intro / attack-kick (from 143_24) / A_TPose => null with
  reasons present (reason_lens 1687 / 1227 / 143). retarget pending=128.

## 5. Eye-check (firsthand, each image viewed directly)

- TALK family: 4 clips, 4 preview PNGs. All present on disk, all
  md5/size verified. Result: 4/4 = 100% PASS (as recorded; no upgrade).
  Including dance corroboration: 5/5 = 100% PASS.
- previews/talk.png — 379,436 B, md5 d8081efc1efdff8c39b13b862d633530 —
  PASS. I see the gold mannequin standing upright, both hands raised in
  front of the torso in a conversational gesture. Consistent with
  quat-talk (Idle_Talking_Loop, frames 0-70, verified-direct-preview).
  Talk pose, not T-pose.
- previews/b3-quat-Sitting_Talking_Loop.png — 390,408 B, md5
  da83037610ddfea160d4a25322257344 — PASS. I see the gold mannequin
  seated with both hands raised in front, gesturing. Consistent with
  quat-talk-seated (Sitting_Talking_Loop, 0-70, action talk). Same
  bytes as recorded in animw-0021. Talk pose, not T-pose.
- previews/b4-ual2-Idle_TalkingPhone_Loop.png — 382,652 B, md5
  04893c3bdaaa5660b00954f40f817546 — PASS. I see the gold mannequin
  standing with one hand raised to the side of the head as if holding a
  phone, the other hand gesturing in front. Consistent with
  ual2-talk-phone (Idle_TalkingPhone_Loop, 0-70, action talk-phone).
  Talk-phone pose, not T-pose.
- previews/b5-talk-1808-1251.png — 337,716 B, md5
  1c8d64fcd5c6d5ec8f966a90d48fca79 — PASS. I see a gray stick figure
  standing with both arms raised wide in an expressive talking gesture.
  Consistent with cj-talk-18-08 (18_08 cape-jones motion, frames
  1-2087, verified-direct-preview). Talk pose, not T-pose.
- previews/b2-dance-lambada-36.png (corroboration) — 337,824 B, md5
  8605a798974b15b0f1d8233aeb517660 — PASS. Gray stick figure mid-dance,
  one arm raised bent overhead, other extended out, torso twisted.
  Dance pose, not T-pose.

## 6. Guardrails held

Local staging only. No GitHub push, no PR, no repo writes, no git
commits, no deletions, no overwrites. Manifest/INVENTORY/loader
read-only. No Tekken-derived or unclear-origin file pulled or staged;
no baked cape-jones GLBs pulled (cape-jones entries here are CMU motion
BVH/FBX only, already staged in earlier batches). No payments, no
Kaggle. Pages/playable NOT claimed.

## 7. Next

Next unwired batch: NONE — inventory fully wired (128/128 = 100% of
wireable clips; 3 closed pending decisions remain). Owed with counts:
this check TALK 4/4 = 100% PASS (strict 3/3 = 100%; 5/5 including dance
corroboration); upstream changed 0/62 = 0%; loader resolve 88/88 = 100%
both slots; pending 3/3 reasons present; retarget pending 128/128
(unchanged, by design). Next run: re-verify upstream vs this run's
animw-0022 baseline; eye-check the next family in rotation (IDLE family
is the natural next after TALK; the parallel land chain was at 2985 WALK
landed with 2986 RUN next per the autonomous-continue lane).

## New files created by this run (new filenames only)

- /tmp/animw-0022a.txt, ~/animw-0022a.txt, lane-home animw-0022a.txt,
  hidden_files/animw-0022a.txt (50 B each)
- hidden_files/worker-bulk-animw0022.txt (5,500 B)
- hidden_files/fetch_upstream_animw0022.py (3,349 B)
- hidden_files/wh_animw0022_fresh_upstream.json (9,200 B)
- hidden_files/check_loader_animw0022.mts (2,198 B)
- lane home BATCH-ANIMW-0022-TALK-SUMMARY.md (this file)
- /tmp/loader_animw0022.txt, /tmp/fetch_animw0022.txt,
  /tmp/pages_animw0022.html (ephemeral captures)
