# BATCH ANIMW-2247 LOCOMOTION — CHECK SUMMARY

- Run label: animw-2247 LOCOMOTION (scheduled animation-wiring-continue run,
  NOT a parent-dispatched slot run — no parent slot number is claimed here)
- Date: Sat 2026-11-21 ~22:47–22:55 CST (2026-11-22 ~04:47–04:55 UTC)
- Lane home: ~/workspace/mochiichao-work/western-heart-anims/
- Verdict: CHECK PASS — no new batch to wire; state verified, locomotion
  family eye-checked firsthand.
- Next unwired batch: NONE. All 127 clips wired; the 4 pending actions are
  closed decisions (no segment exists; no segment invented). Upstream has no
  new candidate file since the 2571 baseline.

## 1. Gate probes (own series animw-2247a)
- Create + append rc=0 in all 4 paths, tails verified
  ("animw-2247a gate create 1" / "animw-2247a gate append 2"):
  /tmp/animw-2247a.txt, ~/animw-2247a.txt,
  lane-home animw-2247a.txt, goal hidden_files/animw-2247a.txt
- Bulk write: hidden_files/worker-bulk-animw2247.txt, 5,500 B,
  md5 842d212b — verified on disk.
- No EDQUOT (Errno 122) anywhere. Gate FULL-OK.
- Boot: Nov 22 04:42:37 UTC (btime 1795322557) — REBOOT #57, see §6.
  Disk: 76% used / 37G free. No concurrent worker at run start.

## 2. Fresh upstream re-verification (custom.github-api connector route)
- Script: wh_batch_animw2247_check_run.py (adapted from
  wh_batch_animw2107_check_run.py; baseline = 2107 fresh file).
- Fresh record: hidden_files/wh_batchanimw2247_land_fresh_upstream.json
  (md5 624099ff — identical bytes to the 2107 AND 2571 AND 2567 baselines).
- Head/PRs: hidden_files/wh_batchanimw2247_head_prs.json.
- Entry-level comparison (name/sha/size/type, normalized) vs 2107 baseline:
  ALL 6 DIRS IDENTICAL, 0 diffs, 0 errors.
  - mhvnsnt/western-heart/anims/show/cape-jones: 13 entries
  - mhvnsnt/western-heart/assets/free-pull-1/cmu-mocap/fighting: 16 entries
  - mhvnsnt/western-heart/game/assets/anim/oss/community: 11 entries
  - mhvnsnt/cape-jones/3d-assets/animation/mocap-cmu: 15 entries
  - mhvnsnt/cape-jones/3d-assets/animation/mocap-sit: 2 entries
  - mhvnsnt/AshLane-prototype/public/motion/ual: 5 entries
- Western-heart main head MOVED since 2107: 5c547fc5 (PR #1821) ->
  b05089250c544005c03c334e556816e0c6972952 (2026-11-22T04:46:44Z,
  Merge PR #1830: Canon sync 2026-11-22: Bake folds into Kevin + Kevin
  moveset wired). Open PRs: 55 -> 48.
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
  clips_wired 127, previews_rendered 205. Locomotion actions: 19.
- Pending actions still 4, all closed: intro, attack-kick (from 143_24),
  Pistol_Shoot, A_TPose — see manifest pending_not_wired reasons.

## 4. Loader check (bun, exit 0)
- Script: wh_batch_animw2247_loader_check.mts (adapted from the 2107 script;
  header fixed to LOCOMOTION; locomotion actions added to the check list).
- Log: wh_batch_animw2247_loader_check.log, exit 0.
- clips: 127, actions human-player: 87
- Locomotion resolutions (all as required, all verified-direct-preview):
  run => quat-run | Sprint_Loop | 0-16 | previews/run.png
  walk => quat-walk | Walk_Loop | 0-32 | previews/walk.png
  idle => quat-idle | Idle_Loop | 0-60 | previews/idle.png
  crouch => quat-crouch | Crouch_Idle_Loop | 0-70
  crouch-walk => quat-crouch-walk | Crouch_Fwd_Loop | 0-48
  jump => quat-jump | Jump_Loop | 0-60
  jump-start => quat-jump-start | Jump_Start | 0-32
  jump-land => quat-jump-land | Jump_Land | 0-30
  walk-formal => quat-walk-formal | Walk_Formal_Loop | 0-32
  walk-carry => ual2-walk-carry | Walk_Carry_Loop | 0-48
  walk-zombie => ual2-walk-zombie | Zombie_Walk_Fwd_Loop | 0-32
  swim-idle => quat-swim-idle | Swim_Idle_Loop | 0-80
  idle-hold => quat-idle-hold | Idle_Torch_Loop | 0-30
  idle-foldarms => ual2-idle-foldarms | Idle_FoldArms_Loop | 0-60
  idle-lean => ual2-idle-lean | Idle_Rail_Loop | 0-60
  idle-ninja => ual2-idle-ninja | NinjaJump_Idle_Loop | 0-48
  idle-shield => ual2-idle-shield | Idle_Shield_Loop | 0-60
  idle-lantern => ual2-idle-lantern | Idle_Lantern_Loop | 0-60
  idle-zombie => ual2-idle-zombie | Zombie_Idle_Loop | 0-32
- Spot-checks (all as required):
  dance => cmu-dance-lambada | 1-72 | verified-direct-preview
  guard => cmu-guard-13-17 | 3176-3296 TRIM | verified-direct-preview
  sit => quat-sit | Sitting_Idle_Loop | 0-40 | verified-direct-preview
  attack-punch => quat-attack-punch | Punch_Jab | 0-20 | verified-direct-preview
  talk => quat-talk | Idle_Talking_Loop | 0-70 | verified-direct-preview
  intro => null (long pendingReason: no bow/walk-in/taunt segment exists)
  attack-kick => null | pendingReason: null (no generic action; the
    specific kick actions above are the wired ones)

## 5. Eye-check — LOCOMOTION family, 12 previews / 12 distinct clips
Each image looked at firsthand this run (no PASS from md5 alone).
1. previews/run.png — 448f38ba, 375,270 B — PASS.
   Forward lean, one leg extended back, one driving forward: sprint stride.
2. previews/walk.png — 2cadfb9a, 378,836 B — PASS.
   Mid-stride walk, one leg forward, arms relaxed at sides.
3. previews/idle.png — 7805f8f2, 379,394 B — PASS.
   Standing upright, arms at sides, feet planted.
4. previews/b3-quat-Crouch_Idle_Loop.png — 0c05cad7, 385,127 B — PASS.
   Deep crouch, knees bent, low stance.
5. previews/b3-quat-Crouch_Fwd_Loop.png — 0c72d1fc, 384,484 B — PASS.
   Low crouched forward step, knees bent.
6. previews/b3-quat-Jump_Loop.png — d5cac3d8, 380,011 B — PASS.
   Airborne, legs tucked, arms out: mid-jump.
7. previews/b3-quat-Jump_Start.png — 6f684c45, 383,848 B — PASS.
   Crouched takeoff, arms swinging, feet leaving the ground.
8. previews/b3-quat-Jump_Land.png — 86ca3586, 386,399 B — PASS.
   Landing crouch, knees bent absorbing impact.
9. previews/b3-quat-Walk_Formal_Loop.png — 6ef02cea, 381,257 B — PASS.
   Upright formal stride, mid-step.
10. previews/b4-ual2-Walk_Carry_Loop.png — f0ca0b02, 386,824 B — PASS.
    Arms held forward together as if carrying, mid-stride.
11. previews/b4-ual2-Zombie_Walk_Fwd_Loop.png — 97727848, 388,059 B — PASS.
    Hunched, head bowed, arms hanging forward, shuffling step.
12. previews/b3-quat-Swim_Idle_Loop.png — 2ae3b868, 377,604 B — PASS.
    Arms out to sides, legs trailing: treading-water pose.

## 6. Reboot #57 — firsthand correction to the 22:40 run's "no reboot" line
- This run's firsthand boot check: btime 1795322557 = 2026-11-22 04:42:37 UTC
  (uptime -s agrees); prior boot was Nov 22 02:43:42 UTC (btime 1795315422,
  reboot #56). So a VM reboot DID occur at 04:42:37 UTC — reboot #57.
- Corroboration: /tmp was wiped by the reboot — /tmp/animw-1959a.txt
  (written 03:11 UTC, present at the 2107 run) is GONE, while its home /
  lane / hidden_files copies survive. /tmp files dated after the reboot
  exist (e4407a-d 04:44:26, COLLAPSE-EVENT58-PARENT-RECORD.md 04:45).
- The 22:40 CST autonomous-continue run's "FLAP only, NOT a collapse,
  NO reboot" verdict rested on a boot check taken at ~04:41 UTC
  ("uptime 1:58 at 04:41 UTC" — i.e. boot #56), BEFORE the 04:42:37
  reboot. Its recovery probes (4293a 04:44:06, 4407a/b/c/d 04:44:26) and
  memory-log appends (04:43, 04:44 UTC) all landed AFTER the reboot.
  Correction: the EDQUOT flap ~04:40–04:42 UTC was cleared BY reboot #57
  at 04:42:37 UTC, not by itself. Whether this re-opens the withdrawn
  "collapse event 58" label is the parent's numbering call — this run
  records only the firsthand facts (flap onset ~04:40 UTC, reboot
  04:42:37 UTC, FULL-OK writes from 04:44 UTC onward, confirmed again
  by this run's animw-2247a probes ~04:48 UTC).
- No new collapse during THIS run. Clearance holding since 04:42:37 UTC.

## 7. Guardrails kept
- Local staging only. No GitHub push, no work-clone git changes,
  no src/assets/ changes, no clobbering other lanes. No file pulled
  (upstream identical). No payments, no Kaggle, no paid tools.
- No Tekken-derived or unclear-origin file touched; the 4 pending
  actions stay unwired (closed decisions, no segment invented).

## 8. Next
- Next unwired batch: NONE — appears only when a candidate dir gains a file.
- Next run: re-verify upstream vs this run's 2247 baseline; eye-check the
  next un-checked family (e.g. reactions / talk-gesture).
- Owed-slot frame discrepancy noted by the 22:40 run (2566 AP vs 89/89)
  is NOT this lane's dispatch question and was not adjudicated here.
