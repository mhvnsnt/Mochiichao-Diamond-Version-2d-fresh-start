# BATCH ANIMW-0021 SIT — CHECK SUMMARY

- Run label: animw-0021 SIT (scheduled mochiichao-animation-wiring-continue run,
  NOT a parent-dispatched slot run — no parent slot number is claimed here)
- Date: Sat 2026-12-05 11:57 CST scheduled run (2026-12-05 ~17:57 UTC)
- Lane home: ~/workspace/mochiichao-work/western-heart-anims/
- Verdict: CHECK PASS — no new batch to wire; state verified, SIT family
  eye-checked firsthand.
- Next unwired batch: NONE. All 128 clips wired; the 3 pending actions are
  closed decisions (no segment exists; no segment invented). Upstream has
  no new candidate file since the animw-0020 baseline (identical bytes).
- Parallel-lane note: the autonomous-continue lane had a 2981 WALK run in
  flight during this run (fetch_upstream_2981_run1155w.py +
  wh_batch2981_walk_run1155w_upstream.json at 17:57 UTC, byte-identical to
  this run's fetch). This run used the distinct animw-0021 label, claimed
  no land slot, and wrote no BATCH-2981 file.
- Boot: btime 1796485433 (same boot as animw-0020; no reboot). Disk: 76%
  used / 37G free (/home/hatch 150G, 112G used).

## 1. Gate probes (own series animw-0021a)

- Create + append rc=0 in all 4 paths, contents verified ("animw-0021 gate
  create 1" / "animw-0021 gate append 2", 50 B each, md5
  503d31b894bf93001bf58063fb4e501b): /tmp/animw-0021a.txt,
  ~/animw-0021a.txt, lane-home animw-0021a.txt,
  goal hidden_files/animw-0021a.txt
- Bulk write: hidden_files/worker-bulk-animw0021.txt, 5,500 B, md5
  23350b3ee6f02028c2d68babc7aa78b9 — verified on disk.
- No EDQUOT anywhere. Gate FULL-OK.
- Duplicate guard before any animw-0021 write: BATCH-ANIMW-0021* none,
  hidden_files/*animw0021* none — PASS.

## 2. Fresh upstream re-verification (custom.github-api connector route)

- Connector check firsthand: github_api.py me rc=0, login mhvnsnt, id
  197314870.
- Script: hidden_files/fetch_upstream_animw0021.py (adapted from
  fetch_upstream_animw0020.py via sed; dest verified by grep before the
  fetch ran: dest = ".../wh_animw0021_fresh_upstream.json",
  User-Agent Muse-GitHub-Api-animw0021; same 6 candidate dirs,
  api.github.com only, no redirects).
- Fetch rc=0. Fresh record: hidden_files/wh_animw0021_fresh_upstream.json
  (9,200 B, md5 624099ffcbf609e540dd7239aad7c87d — byte-identical to the
  animw-0020 record, cmp IDENTICAL).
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
- gh-pages branch: HTTP 404. Pages API: HTTP 404. Pages still 404 — not a
  pass; recorded plainly. Playable/deployable NOT claimed.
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

- Script: hidden_files/check_loader_animw0021.mts (SIT family + dance
  corroboration, pending/retarget reporting, full both-slot sweep).
  Log: /tmp/loader_animw0021.txt, bun rc=0.
- clips: 128; human-player actions 88 resolve 88/88 = 100%; human-npc
  actions 88 resolve 88/88 = 100%.
- SIT resolutions (identical for both slots):
  sit => quat-sit | Sitting_Idle_Loop | frames 0-40 |
  verified-direct-preview | previews/sit.png
  sit-enter => quat-sit-enter | Sitting_Enter | 0-31 |
  verified-direct-preview
  sit-exit => quat-sit-exit | Sitting_Exit | 0-24 |
  verified-direct-preview
  sit-couch => cj-sit-couch-113-15 | 113_15 (Sit in chair and get up) |
  1-239 (preview 106; seated hold ~71-150) | verified-joint-render
  Corroboration: dance => cmu-dance-lambada | cmu_55_02_lambada_loop |
  frames 1-72 (preview 36) | verified-direct-preview.
- Strict sit (action == sit): 3 clips — index 4 quat-sit
  (Sitting_Idle_Loop, 0-40, verified-direct-preview), index 119
  cj-sit-13-05 (13_05 cape-jones motion, 1-4404,
  verified-direct-preview), index 121 cj-sit-stand-13-29 (13_29
  cape-jones motion, 1-4593, verified-direct-preview).
- Family sit (action/id/clip_name contains sit): 8 clips, indices
  4, 60, 61, 62, 119, 120, 121, 124 — the 3 strict-sit clips plus
  quat-sit-enter (sit-enter), quat-sit-exit (sit-exit),
  quat-talk-seated (talk, Sitting_Talking_Loop), cj-sit-stand-13-01
  (sit-exit), cj-sit-couch-113-15 (sit-couch, verified-joint-render).
- First-resolved sit = quat-sit (manifest index 4) for both slots.
- pending intro / attack-kick (from 143_24) / A_TPose => null with
  reasons present (reason_lens 1687 / 1227 / 143). retarget pending=128.

## 5. Eye-check (firsthand, each image viewed directly)

- SIT family: 8 clips, 8 preview PNGs. All present on disk, all
  md5/size verified. Result: 8/8 = 100% PASS (as recorded; no upgrade).
- previews/sit.png — 391,031 B, md5 e2b5b39e92410ad78d3176a8ed98d044 —
  PASS. I see the gold mannequin seated, knees bent, hands resting on
  thighs. Consistent with quat-sit (Sitting_Idle_Loop, frames 0-40,
  verified-direct-preview, "seated, knees bent, hands on thighs").
- previews/b3-quat-Sitting_Enter.png — 392,763 B, md5
  41c1303f03d81eb2e35b836ad5e67603 — PASS (as recorded). I see the gold
  mannequin half-crouched leaning forward, hands on knees, mid-transition
  into sitting. Consistent with quat-sit-enter (Sitting_Enter, 0-31).
- previews/b3-quat-Sitting_Exit.png — 391,050 B, md5
  d871814d175dc0461d7ed4628c179c57 — PASS (as recorded). I see the gold
  mannequin leaning forward with hands on thighs, rising out of a seated
  pose. Consistent with quat-sit-exit (Sitting_Exit, 0-24).
- previews/b3-quat-Sitting_Talking_Loop.png — 390,408 B, md5
  da83037610ddfea160d4a25322257344 — PASS. I see the gold mannequin
  seated with hands raised in front, gesturing. Consistent with
  quat-talk-seated (Sitting_Talking_Loop, 0-70, action talk).
- previews/b5-sit-1305-2501-side.png — 332,815 B, md5
  0d80b1223d095039c203291bd270aa94 — PASS. I see a gray stick figure in
  profile seated, thigh horizontal, shin dropping down. Consistent with
  cj-sit-13-05 (13_05 cape-jones motion, frames 1-4404,
  verified-direct-preview).
- previews/b5-sitstand-1301-951-side.png — 336,021 B, md5
  d45fae451c07e3deb943f3d33e9ab249 — PASS (as recorded). I see a gray
  stick figure in profile near-standing, torso leaning, legs mostly
  straight — the standing end of a sit-to-stand transition. Consistent
  with cj-sit-stand-13-01 (13_01 cape-jones motion, 1-2314, action
  sit-exit).
- previews/b5-sitstand-1329-3951-side.png — 336,342 B, md5
  af57fe7f55ff8c25fc36d88d6de4acfd — PASS. I see a gray stick figure in
  profile in a reclined seated pose, legs bent. Consistent with
  cj-sit-stand-13-29 (13_29 cape-jones motion, 1-4593, action sit).
- previews/b6-sitcouch-11315-106-side.png — 335,395 B, md5
  3019183259b893c27bd6a7673acab420 — PASS (as verified-joint-render, as
  recorded). I see a gray stick figure in profile seated in a chair
  pose, hands in lap. Consistent with cj-sit-couch-113-15 (113_15 Sit
  in chair and get up, frames 1-239, preview 106, seated hold ~71-150).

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
this check SIT 8/8 = 100% PASS (strict 3/3 = 100%); upstream changed
0/62 = 0%; loader resolve 88/88 = 100% both slots; pending 3/3 reasons
present; retarget pending 128/128 (unchanged, by design). Next run:
re-verify upstream vs this run's animw-0021 baseline; eye-check the next
family in rotation (TALK family is the natural next after SIT; the
parallel land chain was at 2980 GUARD landed with 2981 WALK in flight
per the autonomous-continue lane).
