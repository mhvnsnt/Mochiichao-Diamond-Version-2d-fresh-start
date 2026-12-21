# BATCH ANIMW-0041 DANCE — CHECK SUMMARY

- Run label: animw-0041 DANCE (scheduled mochiichao-animation-wiring-continue
  run, NOT a parent-dispatched slot run — no parent slot number is claimed here)
- Date: Sat 2026-12-05 15:37 CST scheduled run (2026-12-05 ~21:37 UTC)
- Lane home: ~/workspace/mochiichao-work/western-heart-anims/
- Verdict: CHECK PASS — no new batch to wire; state verified firsthand,
  DANCE family + one frame per clip family eye-checked.
- Next unwired batch: NONE. Inventory fully wired 128/128 = 100%; the 3
  pending actions are closed decisions (no segment exists; no segment
  invented). Upstream has no new candidate file vs the animw1017 baseline
  (identical bytes).
- Parallel-lane note: BATCH-3023-DANCE-LAND-SUMMARY.md appeared during this
  run (landed by the parallel autonomous-continue lane). This run used the
  distinct animw-0041 label, claimed no land slot, wrote no BATCH-302x file,
  and left the land chain for that lane. Previous animw batch verified
  firsthand: BATCH-ANIMW-0040-RUN-SUMMARY.md, 9,857 B, md5
  9e164dd18c8182527107f43dfaf1b331 (wc+md5 this session).
- Boot: Dec 5 19:55 (btime 1796500526, same boot as animw-0040; no reboot
  during this run). Disk: 76% used / 37G free (/home/hatch 150G, 112G used).

## 1. Gate probes (own series animw-0041a)

- Create + append rc=0 in all 4 paths, contents verified ("animw-0041 gate
  create 1" / "animw-0041 gate append 2", 50 B each, md5
  64b1c2c9f6f63a1aa38290ecb5d57e4e): /tmp/animw-0041a.txt,
  ~/animw-0041a.txt, lane-home animw-0041a.txt,
  goal hidden_files/animw-0041a.txt
- Bulk write: hidden_files/worker-bulk-animw0041.txt, 5,500 B, md5
  f8104a7061ef4ed333e79d3b7247f85c — verified on disk.
- No EDQUOT anywhere. Gate FULL-OK.
- Duplicate guard before any animw-0041 write: BATCH-ANIMW-0041* none,
  animw-0041* none (ls rc=2) — PASS.

## 2. Fresh upstream re-verification (custom.github-api connector route)

- Connector check firsthand: github_api.py me rc=0, login mhvnsnt, id
  197314870.
- Script: lane-home fetch_upstream_animw1537_land.py (sed-adapted from
  fetch_upstream_2637_land.py; baseline wh_batchanimw1017_land_fresh_upstream.json).
- 6 candidate dirs fetched via Contents API: AshLane-prototype
  public/motion/ual 5, cape-jones mocap-cmu 15, cape-jones mocap-sit 2,
  western-heart anims/show/cape-jones 13, western-heart
  assets/free-pull-1/cmu-mocap/fighting 16, western-heart
  game/assets/anim/oss/community 11 — 62 entries total.
- Fresh JSON: hidden_files/wh_batchanimw1537_land_fresh_upstream.json,
  md5 624099ffcbf609e540dd7239aad7c87d. Entry-level diff vs animw1017
  baseline: changed entries 0/62, identical True.
- Heads firsthand: western-heart main 0495720f68be0bd37c497e93eb649e40d970df5d
  (2026-12-05T16:57:56Z, PR #1886); fresh-start main
  4d43886e6b0122c8160409a41c6a2b096ec63fed (2026-12-05T02:59:21Z, PR #432).
  No candidate-dir change under either head move.

## 3. Manifest + staging integrity (firsthand)

- wiring-manifest.json md5 5fea771be977af36996052af5091355d.
- Counts: files_pulled 58, total_bytes 115629453, clips_wired 128,
  verified-direct-preview 111, verified-joint-render 10,
  partial-direct-preview 5, verified-fk-stick-render 2, family-verified 0,
  not-visually-verified 0, pending_actions 3, previews_rendered 209.
- Staging walked firsthand: staging 41 files / 69,784,272 B +
  staging-ual2 2 / 7,914,424 B + staging-cape-jones 15 / 37,930,757 B =
  58 files / 115,629,453 B — matches manifest exactly.
- All 128 clips: missing staged_path 0, missing preview 0, byte mismatch 0.
  Previews dir: 209 files. Action vocabulary: 84.
- Library enumeration firsthand: UAL1 glTF 46 animations, 45 wired
  (A_TPose only unwired — bind pose, never wired by design); UAL2 GLB 43
  animations, 42 wired (A_TPose only). Every staged BVH/FBX source is
  referenced by a wired clip; unreferenced staged files are indexes,
  licenses, skeleton/bone-maps, the glTF .bin companion, and the UAL1 FBX
  library (enumerated via its glTF mirror).
- Retarget: 0/128 = 0% — all retarget_status pending (unchanged; retarget
  is gated on the rigging coordinator confirming Dorowani/Gabu skeleton
  match, RETARGET-NOTES.md; outside this job's wiring scope).
- Pending 3, all closed: intro (batch-8 full-frame proof: no bow/walk-in/
  taunt segment in any source), attack-kick from 143_24 (batch-8
  full-frame proof: no clean kick apex; take wired as attack-knee),
  A_TPose (bind pose). No segment invented.

## 4. Loader check (firsthand)

- Script: lane-home wh_animw1537_loader_check.mts (copy of
  wh_animw0047_loader_check.mts), bun EXIT 0.
- clips 128; human-player actions 88 resolve 88/88; human-npc 88/88.
- dance => cmu-dance-lambada | cmu_55_02_lambada_loop | frames 1-72
  (preview 36) | verified-direct-preview | previews/b2-dance-lambada-36.png
- Spot checks: run => quat-run Sprint_Loop 0-16; walk => quat-walk
  Walk_Loop 0-32; guard => cmu-guard-13-17 TRIM 3176-3296; idle =>
  quat-idle Idle_Loop 0-60; sit => quat-sit Sitting_Idle_Loop 0-40;
  attack-punch => quat-attack-punch Punch_Jab 0-20; attack-pistol-shoot =>
  quat-attack-pistol-shoot Pistol_Shoot 0-15; intro / attack-kick (from
  143_24) / A_TPose => null with documented pending reasons.

## 5. Eye-checks (firsthand, one frame per clip family + DANCE)

- DANCE (loader-resolved): previews/b2-dance-lambada-36.png, md5
  8605a798974b15b0f1d8233aeb517660. Seen: stick figure mid-dance-step,
  arms wide (one raised up-forward, one out to the side), legs stepping
  with one foot lifted, hips in a dance step. Matches the lambada loop
  label — not idle (dynamic arm flourish, stepping), not walk/run (arms
  raised wide, no stride lean), not guard (no fists at face). PASS.
- Quaternius UAL1: previews/idle.png, md5 7805f8f2dfd9ce1098ca8c436e633457.
  Standing upright, both feet planted flat, arms relaxed at sides, head
  slightly bowed — idle. PASS.
- Quaternius UAL2: previews/b4-ual2-Sword_Block.png, md5
  808c2ceb8b5c385dcfcf5b7d5c44119b. Crouched stance, knees bent, one arm
  forward in a blocking position, other back — sword-block stance (prop
  not in render, hand pose only). PASS.
- CMU fighting BVH: previews/b2-guard-1317-3236.png, md5
  572dbcce1e9e95ced921fd38a9800822. Feet planted wide, both forearms up in
  front of face/chest — guard hold. PASS.
- Community FBX: previews/b2-fbxjoint-14405-146-side.png, md5
  16d2f3376e81903f791b884f3ed1f1ef. Side joint render: one leg extended
  up-forward nearly straight, foot high, standing leg planted — front
  kick. PASS.
- Cape-jones BVH motion: previews/b2-wave-1326-1350.png, md5
  b4520822a1caf10d0107964c7f782bb4. Standing, one arm raised high above
  head, other extended — wave/greeting. PASS.

## 6. Guardrails held

- Local staging only; no new file pulled (upstream unchanged); no GitHub
  push, no work-clone git changes, no src/assets changes, sprites-bake/
  rigged untouched; no Tekken-derived or unclear-origin material pulled or
  staged (cape-jones baked GLBs never pulled — motion BVHs only); no
  payments, no Kaggle, no paid tools.

## 7. New files created by this run (new filenames only)

- /tmp/animw-0041a.txt, ~/animw-0041a.txt, lane-home animw-0041a.txt,
  hidden_files/animw-0041a.txt (50 B each, gate probes)
- hidden_files/worker-bulk-animw0041.txt (5,500 B)
- lane-home fetch_upstream_animw1537_land.py
- hidden_files/wh_batchanimw1537_land_fresh_upstream.json (md5 624099ff)
- lane-home wh_animw1537_loader_check.mts
- lane home BATCH-ANIMW-0041-DANCE-SUMMARY.md (this file)

## Next batch

NONE — inventory fully wired (128/128 = 100%). Next animw check: animw-0042
GUARD (4-cycle WALK -> RUN -> DANCE -> GUARD), or sooner if upstream gains
a candidate file. Retarget 0/128 remains the open stage, gated on the
rigging coordinator (not this job).
