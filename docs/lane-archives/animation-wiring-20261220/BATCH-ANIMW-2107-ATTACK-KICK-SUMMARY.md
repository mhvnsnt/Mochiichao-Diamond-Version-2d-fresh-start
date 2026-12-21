# BATCH ANIMW-2107 ATTACK-KICK — CHECK SUMMARY

- Run label: animw-2107 ATTACK-KICK (scheduled animation-wiring-continue run,
  NOT a parent-dispatched slot run — no parent slot number is claimed here)
- Date: Sat 2026-11-21 ~21:07–21:11 CST (2026-11-22 ~03:07–03:11 UTC)
- Lane home: ~/workspace/mochiichao-work/western-heart-anims/
- Verdict: CHECK PASS — no new batch to wire; state verified, kick family
  eye-checked firsthand.
- Next unwired batch: NONE. All 127 clips wired; the 4 pending actions are
  closed decisions (no segment exists; no segment invented). Upstream has no
  new candidate file since the 2571 baseline.

## 1. Gate probes (own series animw-1959a)
- Create + append rc=0 in all 4 paths, tails verified
  ("animw-1959a gate append 1" / "animw-1959a end append 2"):
  /tmp/animw-1959a.txt, ~/animw-1959a.txt,
  lane-home animw-1959a.txt, goal hidden_files/animw-1959a.txt
- Bulk write: hidden_files/worker-bulk-animw2107.txt, 5,500 B,
  md5 23350b3e — verified on disk.
- No EDQUOT (Errno 122) anywhere. Gate FULL-OK.
- Boot: still Nov 22 02:43:42 UTC (reboot #56, unchanged). Disk: 76% used /
  37G free. No new collapse during this run. No concurrent worker at run start.

## 2. Fresh upstream re-verification (custom.github-api connector route)
- Script: wh_batch_animw2107_check_run.py (adapted from
  wh_batch2571_check_run.py; baseline = 2571 fresh file).
- Fresh record: hidden_files/wh_batchanimw2107_land_fresh_upstream.json
  (9,200 B, md5 624099ff — identical bytes to the 2571 AND 2567 baselines).
- Head/PRs: hidden_files/wh_batchanimw2107_head_prs.json (967 B).
- Entry-level comparison (name/sha/size/type, normalized) vs 2571 baseline:
  ALL 6 DIRS IDENTICAL, 0 diffs, 0 errors.
  - mhvnsnt/western-heart/anims/show/cape-jones: 13 entries
  - mhvnsnt/western-heart/assets/free-pull-1/cmu-mocap/fighting: 16 entries
  - mhvnsnt/western-heart/game/assets/anim/oss/community: 11 entries
  - mhvnsnt/cape-jones/3d-assets/animation/mocap-cmu: 15 entries
  - mhvnsnt/cape-jones/3d-assets/animation/mocap-sit: 2 entries
  - mhvnsnt/AshLane-prototype/public/motion/ual: 5 entries
- Western-heart main head MOVED since 2571: 9c3461db (PR #1819) ->
  5c547fc5f16d40dd2ad6a6d3ef49ec03cce35e08 (2026-11-22T01:59:16Z,
  Merge PR #1821: no hit data or pills over normal fights (practice panel)
  + lag fixes for hits and inputs). Open PRs: 46 -> 55.
  No candidate-dir change — the head move does not touch any animation
  source dir, so no new clip exists to pull.
- Consequence: no file pulled, no manifest edit, no loader change this run.
  The next batch appears only when a candidate dir gains a file.

## 3. Manifest + staging (no edit)
- wiring-manifest.json md5 a0ae2efdfd3e18ffa7ce28066f7a1baf — UNCHANGED
  since 2541, as required. No manifest edit made.
- Staging totals: 58 files / 115,629,453 B (staging 41 / 69,784,272 B;
  staging-cape-jones 15 / 37,930,757 B; staging-ual2 2 / 7,914,424 B) — match.
- Clips: 127, 0 missing staged_path, 0 missing preview. Previews: 205 present.
- Manifest counts confirm: files_pulled 58, total_bytes 115629453,
  clips_wired 127, previews_rendered 205. Kick clips: 10.
- Pending actions still 4, all closed: intro, attack-kick (from 143_24),
  Pistol_Shoot, A_TPose — see manifest pending_not_wired reasons.

## 4. Loader check (bun, exit 0)
- Script: wh_batch_animw2107_loader_check.mts (adapted from the 2571 script;
  header fixed to ATTACK-KICK; kick actions added to the check list).
- Log: wh_batch_animw2107_loader_check.log, exit 0.
- clips: 127, actions human-player: 87
- Kick resolutions (all as required):
  attack-front-kick => cmu-attack-front-kick-144-05 | 144_05 (Front kick) |
    1-2787 (preview 802) | verified-direct-preview
  attack-roundhouse-kick => cmu-attack-roundhouse-kick-135-07 |
    135_07 (Karate, mawashi-geri) | 1-1473 (preview 443) |
    verified-direct-preview
  attack-karate-kick => cmu-attack-karate-kick-135-11 |
    135_11 (Karate, yoko-geri) | 1-2447 | verified-direct-preview
  attack-spin-kick => fbx-attack-spin-kick-88-06 | 88_06.fbx | 1-58
    (preview 21) | verified-joint-render
  attack-jump-kick => fbx-attack-jump-kick-90-05 | 90_05.fbx | 1-129
    (preview 71) | verified-joint-render
  attack-knee => cmu-attack-knee-143-24 | 143_24 (Punching / kicking) |
    1-1006 (preview 295) | verified-direct-preview
- Spot-checks (all as required):
  run => quat-run | Sprint_Loop | 0-16 | verified-direct-preview
  walk => quat-walk | Walk_Loop | 0-32 | verified-direct-preview
  idle => quat-idle | Idle_Loop | 0-60 | verified-direct-preview
  dance => cmu-dance-lambada | cmu_55_02_lambada_loop | 1-72 |
    verified-direct-preview
  guard => cmu-guard-13-17 | 13_17 (Boxing) TRIMMED guard hold |
    3176-3296 TRIM | verified-direct-preview
  attack-punch => quat-attack-punch | Punch_Jab | 0-20 |
    verified-direct-preview
  sit => quat-sit | Sitting_Idle_Loop | 0-40 | verified-direct-preview
  sit-enter => quat-sit-enter | Sitting_Enter | 0-31 | verified-direct-preview
  sit-exit => quat-sit-exit | Sitting_Exit | 0-24 | verified-direct-preview
  talk => quat-talk | Idle_Talking_Loop | 0-70 | verified-direct-preview
  intro => null (long pendingReason: no bow/walk-in/taunt segment exists)
  attack-kick => null | pendingReason: null (no generic action; the
    specific kick actions above are the wired ones)

## 5. Eye-check — ATTACK-KICK family, 10 clips / 10 distinct previews
Each image looked at firsthand this run (no PASS from md5 alone).
1. previews/attack-karate-kick.png — b597ac9e, 347,468 B — PASS.
   Stick figure, one leg raised high and extended sideways (yoko-geri).
2. previews/b2-fk-14405-802-side.png — f119611e, 330,774 B — PASS.
   Side view, one leg extended high forward, other leg planted: front-kick apex.
3. previews/b2-fk-14409-1960-side.png — d66ae3d1, 331,632 B — PASS.
   Side view, leg extended high forward, near-straight: front-kick apex.
4. previews/b2-kick-13504-582-side.png — efb11063, 329,434 B — PASS.
   Side view, leg extended horizontally forward, foot flexed (mae-geri).
5. previews/b2-kick-13507-443-side.png — 8158632d, 328,212 B — PASS.
   Side view, leg extended sideways/up, torso twisted (mawashi-geri roundhouse).
6. previews/b2-kick-14324-295-side.png — a6fa6e44, 330,658 B — HONEST NOTE
   (confirms the manifest): bent-knee raise, foot low, knee ~85 deg — this
   is attack-knee, NOT a clean kick. Wired as attack-knee, correctly; the
   generic attack-kick action stays unwired for this take. Does not block.
7. previews/b2-fbxjoint-14405-146-side.png — 16d2f337, 334,385 B — PASS.
   Joint render, leg extended forward/up: front-kick apex.
8. previews/b2-fbxjoint-14409-491-side.png — c27ac80e, 330,573 B — PASS.
   Joint render, leg extended forward/up, foot high: front-kick apex.
9. previews/b2-fbxjoint-8806-21.png — f6a5f337, 341,250 B — PASS.
   Spin-kick: figure mid-spin, one leg extended up/back, torso rotated.
10. previews/b2-fbxjoint-9005-71.png — df395805, 343,936 B — PASS with note:
    jump-kick chamber frame — one leg tucked up bent, other leg extended
    down; reads as the tucked/chambered moment of the jump kick, not a full
    extension. Consistent with the clip's wiring (verified-joint-render).
- Eye-check: 10/10 viewed firsthand.
- Contrast check vs walk/idle/run: every kick frame shows a leg raised high
  and extended (or the knee chamber), distinct from walk (mid-stride, arms at
  sides), idle (standing still), and run (forward-leaning sprint stride).
  Contrast confirmed.

## 6. Sprite-run record
- grep "animw-2107" ~/workspace/mochiichao-work/sprite-art-lane-log.md:
  0 matches (grep exit 1, absence inspected explicitly, not assumed).

## 7. Live Pages (curl firsthand)
- https://mhvnsnt.github.io/western-heart/ — HTTP 200, 303 B (unchanged
  vs 2571: live redirect page).
- https://mhvnsnt.github.io/western-heart/game/ — HTTP 200, 39,921 B
  (unchanged vs 2571: real game HTML).
- Pages is LIVE as of this run. No republish attempted (not this run's job).

## 8. Duplicate check + land
- Pre-land: no BATCH-ANIMW-2107* file on lane home or /tmp; home
  BATCH-*-SUMMARY.md count before land: 2,432.
- Landed file: BATCH-ANIMW-2107-ATTACK-KICK-SUMMARY.md (this file) in the
  lane home. Home count after land: 2,433.
- No other batch worked on; no parent slot number claimed (this is a
  scheduled-run label, not a parent dispatch).

## Files produced / touched this run (lane home, unless noted)
- wh_batch_animw2107_check_run.py (new, adapted from 2571 script)
- wh_batch_animw2107_loader_check.mts (new, adapted from 2571 script)
- wh_batch_animw2107_loader_check.log (new, bun exit 0)
- BATCH-ANIMW-2107-ATTACK-KICK-SUMMARY.md (this file — landed)
- Goal hidden_files/wh_batchanimw2107_land_fresh_upstream.json (new, 9,200 B)
- Goal hidden_files/wh_batchanimw2107_head_prs.json (new, 967 B)
- Goal hidden_files/worker-bulk-animw2107.txt (new, 5,500 B)
- Gate probe files: /tmp/animw-1959a.txt, ~/animw-1959a.txt,
  lane-home animw-1959a.txt, hidden_files/animw-1959a.txt

## Hard limits honored
Local staging only. No GitHub push, no work-clone git changes, no
src/assets/ changes, no clobbering other lanes. Nothing Tekken-derived or of
unclear commercial origin staged for a public-repo push. No payments, no
Kaggle notebook/dataset creation, no paid tools.
