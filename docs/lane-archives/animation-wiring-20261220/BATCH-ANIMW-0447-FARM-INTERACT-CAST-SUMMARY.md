# BATCH ANIMW-0447 FARM-INTERACT-CAST — CHECK SUMMARY

- Run label: animw-0447 FARM-INTERACT-CAST (scheduled mochiichao-animation-wiring-continue run,
  NOT a parent-dispatched slot run — no parent slot number is claimed here)
- Date: Sat 2026-11-28 04:47 CST (2026-11-28 10:49 UTC)
- Lane home: ~/workspace/mochiichao-work/western-heart-anims/
- Verdict: CHECK PASS — no new batch to wire; state verified, farm/interact/cast
  family eye-checked firsthand.
- Next unwired batch: NONE. All 128 clips wired; the 3 pending actions are
  closed decisions (no segment exists; no segment invented). Upstream has no
  new candidate file since the 2766 run0445 baseline (identical bytes).
- Parallel-lane note: batch 2766 DANCE landed during this run
  (BATCH-2766-DANCE-LAND-SUMMARY.md, 12,223 B, mtime 2026-11-28 10:48 UTC,
  observed firsthand). This run claimed no slot and wrote no run0445 file.

## 1. Gate probes (own series animw-0447a)
- Create + append rc=0 in all 4 paths, tails verified
  ("animw-0447a gate create 1" / "animw-0447a gate append 2", 52 B each,
  md5 708a0fd77a0cb1ab9d719db1d42ce18c):
  /tmp/animw-0447a.txt, ~/animw-0447a.txt,
  lane-home animw-0447a.txt, goal hidden_files/animw-0447a.txt
- Bulk write: hidden_files/worker-bulk-animw0447.txt, 5,500 B,
  md5 aea4136523edd9484b1cd6bf5f95a022 — verified on disk.
- No EDQUOT (Errno 122) anywhere. Gate FULL-OK.
- Boot: btime 1795858388 — same boot as the 2763-2766 runs; no new reboot
  during this run. Disk: 76 percent used / 36G free.

## 2. Fresh upstream re-verification (custom.github-api connector route)
- Access proved first: github_api.py me rc=0, login mhvnsnt.
- Script: wh_batch_animw0447_check_run.py (3,793 B, md5
  d5605cd34c28986baf476496e4556d7c; adapted from the animw0437 script;
  baseline = 2766 run0445 fresh file).
- Fresh record: hidden_files/wh_batchanimw0447_land_fresh_upstream.json
  (9,200 B, md5 624099ffcbf609e540dd7239aad7c87d — byte-identical to the
  2766 run0445 baseline, same md5).
- Head/PRs: hidden_files/wh_batchanimw0447_head_prs.json (657 B, md5
  af1d3d1efa2d7c80ae1f64cff6c2b8cb).
- Entry-level comparison (name/sha/size/type, normalized) vs 2766 run0445
  baseline: ALL 6 DIRS IDENTICAL, 0 diffs, 0 errors. Changed: 0/62 =
  0 percent.
  - mhvnsnt/western-heart/anims/show/cape-jones: 13 entries
  - mhvnsnt/western-heart/assets/free-pull-1/cmu-mocap/fighting: 16 entries
  - mhvnsnt/western-heart/game/assets/anim/oss/community: 11 entries
  - mhvnsnt/cape-jones/3d-assets/animation/mocap-cmu: 15 entries
  - mhvnsnt/cape-jones/3d-assets/animation/mocap-sit: 2 entries
  - mhvnsnt/AshLane-prototype/public/motion/ual: 5 entries
- Western-heart main head UNCHANGED since 2766: 54cf05f4e1ecdbaf76aad15b01f2139627a2ee8a
  (2026-11-27T22:08:24Z, Merge PR #1868). Open PRs observed: 34.
  No candidate-dir change — no new clip exists to pull.
- Consequence: no file pulled, no manifest edit, no loader change this run.
  The next batch appears only when a candidate dir gains a file.

## 3. Manifest + staging (no edit)
- wiring-manifest.json md5 5fea771be977af36996052af5091355d (158,555 B) —
  UNCHANGED, as required. No manifest edit made.
- INVENTORY.md md5 a34f1491b0711723af27593d4d720659 (64,015 B) — untouched.
- wiring-loader.ts md5 e0f9940cc2ec8c0958dcc8f4378d37a9 (10,850 B) — untouched.
- Staging totals: 58 files / 115,629,453 B (staging 69,784,272 B;
  staging-cape-jones 37,930,757 B; staging-ual2 7,914,424 B) — match.
- Clips: 128, 0 missing staged_path, 0 missing preview. Previews: 209 present.
- Verification mix: verified-direct-preview 111, verified-joint-render 10,
  partial-direct-preview 5, verified-fk-stick-render 2 (111+10+5+2 = 128).
- Manifest counts confirm: files_pulled 58, total_bytes 115629453,
  clips_wired 128, previews_rendered 209.
- Pending actions still 3, all closed: intro, attack-kick (from 143_24),
  A_TPose — see manifest pending_not_wired reasons.
- Retarget: 0/128 = 0 percent done (all 128 clips retarget_status pending).
- Wiring completeness: upstream candidates wired 62/62 = 100 percent;
  clips 128; actions resolving per slot 88/88 = 100 percent (both slots,
  see loader sweep); pending 3 held with reasons; retarget 0/128 =
  0 percent (owed, not claimed).

## 4. Loader check (bun, exit 0)
- Script: wh_batch_animw0447_loader_check.mts (2,447 B, md5
  f32255a51fabd62fd3f0b368f5437c07; fresh for this run; farm/interact/cast
  family + spot-check set + full both-slot sweep).
- Log: wh_batch_animw0447_loader_check.log (12,066 B, md5
  5aa59bc09f25504489fe0f3f290e5c81), exit 0.
- clips: 128, actions human-player: 88, actions human-npc: 88
- Farm/interact/cast resolutions (all as required):
  farm-harvest => ual2-farm-harvest | Farm_Harvest | 0-60 | verified-direct-preview
  farm-plant => ual2-farm-plant | Farm_PlantSeed | 0-66 | verified-direct-preview
  farm-water => ual2-farm-water | Farm_Watering | 0-91 | partial-direct-preview
  farm-chop => ual2-farm-chop | TreeChopping_Loop | 0-23 | verified-direct-preview
  interact => quat-interact | Interact | 0-48 | verified-direct-preview
  interact-chest => ual2-chest-open | Chest_Open | 0-32 | verified-direct-preview
  pickup => quat-pickup | PickUp_Table | 0-20 | verified-direct-preview
  consume => ual2-consume | Consume | 0-32 | verified-direct-preview
  climb => ual2-climb | ClimbUp_1m | 0-16 | verified-direct-preview
  push => quat-push | Push_Loop | 0-64 | verified-direct-preview
  attack-spell-enter => quat-attack-spell-enter | Spell_Simple_Enter | 0-12 | verified-direct-preview
  attack-spell-idle => quat-attack-spell-idle | Spell_Simple_Idle_Loop | 0-50 | verified-direct-preview
  attack-spell-shoot => quat-attack-spell-shoot | Spell_Simple_Shoot | 0-12 | verified-direct-preview
  attack-spell-exit => quat-attack-spell-exit | Spell_Simple_Exit | 0-10 | verified-direct-preview
  call => ual2-call | Idle_Rail_Call | 0-60 | verified-direct-preview
  talk-phone => ual2-talk-phone | Idle_TalkingPhone_Loop | 0-70 | verified-direct-preview
  rise => ual2-rise | LayToIdle | 0-36 | verified-direct-preview
  throw => ual2-throw | OverhandThrow | 0-32 | verified-direct-preview
  slide => ual2-slide | Slide_Loop | 0-48 | verified-direct-preview
- Farm/interact/cast family exhaustive: 21 clips across 21 actions
  (farm x4, interact x2, pickup, consume, climb, push, spell x4, call,
  talk-phone, rise, throw, slide x3).
- Spot-checks (all as required): run, walk, idle, dance, guard resolve to
  their settled clips; intro / attack-kick (from 143_24) / A_TPose => null
  with their documented pendingReasons.
- Full sweep: human-player 88/88 = 100 percent, human-npc 88/88 =
  100 percent.

## 5. Eye-check — FARM/INTERACT/CAST family, 13 previews / 13 distinct clips
Each image looked at firsthand this run (no PASS from md5 alone).
1. previews/b4-ual2-Farm_Harvest.png — b95d5000, 405,208 B — PASS.
   Gold mannequin bent double at the waist, both hands reaching down to
   ground level: clear harvest/pick-from-ground read. Matches
   verified-direct-preview record.
2. previews/b4-ual2-Farm_PlantSeed.png — f0d824eb, 389,193 B — PASS.
   Mannequin bent forward mid-step, one hand reaching down toward the
   ground: planting/seed-drop read. Matches verified-direct-preview.
3. previews/b4-ual2-Farm_Watering.png — 9599c953, 387,099 B — CONSISTENT
   (partial stays). Upright standing pose, arms slightly out; no can/prop
   and no pour motion readable in a single frame. Record is
   partial-direct-preview and stays partial. No upgrade claimed.
4. previews/b4-ual2-TreeChopping_Loop-0_75.png — d9e55671, 373,159 B —
   PASS. Mannequin with one arm raised high overhead in a chop windup,
   other hand low at hip, weight shifted: clear axe-chop read (no axe
   prop in render, pose only). Matches verified-direct-preview.
5. previews/b3-quat-Interact.png — d450fa6c, 373,984 B — PASS.
   Standing reach/press, both hands forward at waist height as if using
   something. Matches verified-direct-preview record.
6. previews/b4-ual2-Chest_Open.png — 838f0698, 377,833 B — PASS.
   Bent forward, both hands low in front at knee height: chest-open/
   reach-in read (no chest prop in render, pose only). Matches
   verified-direct-preview.
7. previews/b3-quat-PickUp_Table.png — 2be7edca, 377,250 B — PASS.
   Leaning forward with both hands extended forward-down at table
   height: pick-up read. Matches verified-direct-preview.
8. previews/b4-ual2-Consume.png — 43382f53, 366,355 B — PASS.
   Standing, one hand raised to face/mouth height: eat/drink consume
   read (no prop in render, pose only). Matches verified-direct-preview.
9. previews/b4-ual2-ClimbUp_1m.png — fecbcc7e, 377,619 B — PASS.
   Crouched climb-up pose, one arm reaching up/back, hands and feet
   braced: clear climb-over read. Matches verified-direct-preview.
10. previews/b3-quat-Spell_Simple_Shoot.png — 8b704e0d, 369,963 B — PASS.
    Standing, both arms extended forward together in a cast/shoot pose.
    Matches verified-direct-preview record.
11. previews/b4-ual2-Idle_Rail_Call.png — 298b75a8, 380,067 B — PASS.
    Standing, one hand raised in a beckoning/call gesture, other hand at
    waist. Matches verified-direct-preview record (wired as call, not
    intro, per batch 4).
12. previews/b4-ual2-OverhandThrow.png — b38201a4, 373,514 B — PASS.
    Torso twisted, one arm high in follow-through, other arm low:
    overhand-throw read (no prop in render, pose only). Matches
    verified-direct-preview.
13. previews/b4-ual2-Slide_Loop.png — b46fbe49, 382,136 B — PASS.
    Low ground slide, body reclined on one arm, legs extended forward:
    clear slide read. Matches verified-direct-preview.
- Eye-check: 13/13 = 100 percent consistent with records (12 verified
  PASS outright; 1 partial (Farm_Watering) confirmed consistent and left
  partial — no verification upgrade claimed from a single frame).

## 6. System state
- Boot btime (/proc/stat): 1795858388.
- Disk: /home/hatch 150G total, 113G used, 36G available (76 percent used);
  /tmp tmpfs 512M total, 24M used, 489M available (5 percent used).
- Live Pages https://mhvnsnt.github.io/Mochiichao-Diamond-Version-2d-fresh-start/ :
  HTTP 404, 9,115 B (GitHub Pages Site not found), md5
  1eb970ce5a18bec7165f016df8238566, checked firsthand this run. Pages
  still 404 — not a pass; recorded plainly. Playable/deployable NOT claimed.

## 7. Guardrails kept
- Local staging only. No GitHub push, no work-clone git changes,
  no src/assets/ changes, no clobbering other lanes. No file pulled
  (upstream identical). No payments, no Kaggle, no paid tools.
- No Tekken-derived or unclear-origin file touched; the 3 pending
  actions stay unwired (closed decisions, no segment invented).
- No collapse during this run. Boot unchanged (btime 1795858388).
- New files this run: animw-0447a.txt (4 paths), hidden_files/
  worker-bulk-animw0447.txt, wh_batch_animw0447_check_run.py,
  wh_batch_animw0447_loader_check.mts, wh_batch_animw0447_loader_check.log,
  hidden_files/wh_batchanimw0447_land_fresh_upstream.json,
  hidden_files/wh_batchanimw0447_head_prs.json,
  /tmp/animw0447-pages.html, and this summary.

## 8. Next
- Next unwired batch: NONE — appears only when a candidate dir gains a file.
- Next run: re-verify upstream vs this run's animw-0447 baseline; eye-check
  the next un-checked family (e.g. sword/pistol or swim/sit variants).
- Owed: retarget 0/128 = 0 percent (all pending); pending_not_wired 3 held
  with documented reasons; Pages still 404 — live deploy/playtest not claimed.
