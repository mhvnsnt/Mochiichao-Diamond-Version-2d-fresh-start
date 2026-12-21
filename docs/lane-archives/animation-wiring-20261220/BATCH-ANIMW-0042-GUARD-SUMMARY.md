# BATCH ANIMW-0042 GUARD — CHECK SUMMARY

- Run label: animw-0042 GUARD (scheduled mochiichao-animation-wiring-continue
  run, NOT a parent-dispatched slot run — no parent slot number is claimed here)
- Date: Sat 2026-12-05 15:47 CST scheduled run (2026-12-05 ~21:47 UTC)
- Lane home: ~/workspace/mochiichao-work/western-heart-anims/
- Verdict: CHECK PASS — no new batch to wire; state verified firsthand,
  GUARD family + one frame per clip family eye-checked.
- Next unwired batch: NONE. Inventory fully wired 128/128 = 100%; the 3
  pending actions are closed decisions (no segment exists; no segment
  invented). Upstream has no new candidate file vs the animw1537 baseline
  (byte-identical, cmp rc=0).
- Previous animw batch verified firsthand: BATCH-ANIMW-0041-DANCE-SUMMARY.md,
  7,819 B, md5 f0d1096b12293c45b66dca72d163a80a (wc+md5 this session).
- Boot: btime 1796500526 (same boot as animw-0041; no reboot during this
  run). Disk: 76% used / 37G free (/home/hatch 150G, 112G used).

## 1. Gate probes (own series animw-0042a)

- Create + append rc=0 in all 4 paths, contents verified ("animw-0042 gate
  create 1" / "animw-0042 gate append 2", 50 B each, md5
  93154b29c66e605faf7fb374ce87f536): /tmp/animw-0042a.txt,
  ~/animw-0042a.txt, lane-home animw-0042a.txt,
  goal hidden_files/animw-0042a.txt
- Bulk write: hidden_files/worker-bulk-animw0042.txt, 5,500 B, md5
  90ccf01d7a44584a408c529991f2e23e — verified on disk.
- No EDQUOT anywhere. Gate FULL-OK.
- Duplicate guard before any animw-0042 write: BATCH-ANIMW-0042* none,
  animw-0042* none (ls rc=2) — PASS. Confirmed again immediately before
  this write.

## 2. Fresh upstream re-verification (custom.github-api connector route)

- Connector check firsthand: github_api.py me rc=0, login mhvnsnt, id
  197314870.
- Script: lane-home fetch_upstream_animw1547_land.py (own script, same 6
  candidate dirs as the animw1537/3025 fetches; baseline
  wh_batchanimw1537_land_fresh_upstream.json).
- 6 candidate dirs fetched via Contents API: AshLane-prototype
  public/motion/ual 5, cape-jones mocap-cmu 15, cape-jones mocap-sit 2,
  western-heart anims/show/cape-jones 13, western-heart
  assets/free-pull-1/cmu-mocap/fighting 16, western-heart
  game/assets/anim/oss/community 11 — 62 entries total.
- Fresh JSON: hidden_files/wh_batchanimw1547_land_fresh_upstream.json,
  md5 624099ffcbf609e540dd7239aad7c87d. cmp vs animw1537 baseline
  (md5 624099ffcbf609e540dd7239aad7c87d): rc=0, byte-identical. Changed
  entries 0/62 = 0%.
- Heads firsthand: western-heart main 0495720f68be0bd37c497e93eb649e40d970df5d
  (2026-12-05T16:57:56Z, PR #1886); fresh-start main
  4d43886e6b0122c8160409a41c6a2b096ec63fed (2026-12-05T02:59:21Z, PR #432).
  Both unchanged since animw-0041. No new animation GLBs/indexes to pull;
  no new wiring invented.

## 3. Manifest + staging integrity (firsthand)

- wiring-manifest.json: 158,555 B, md5 5fea771be977af36996052af5091355d.
  INVENTORY.md: 64,015 B, md5 a34f1491b0711723af27593d4d720659.
  wiring-loader.ts: 10,850 B, md5 e0f9940cc2ec8c0958dcc8f4378d37a9.
  retarget-manifest.json: 318,263 B, md5 1ed2f6bc64156d5afc676e660f85bd35.
  All match prior measurements; no manifest edits made.
- Counts: files_pulled 58, total_bytes 115629453, clips_wired 128,
  verified-direct-preview 111, verified-joint-render 10,
  partial-direct-preview 5, verified-fk-stick-render 2, family-verified 0,
  not-visually-verified 0, pending_actions 3, previews_rendered 209.
- Staging walked firsthand: staging 41 files / 69,784,272 B +
  staging-ual2 2 / 7,914,424 B + staging-cape-jones 15 / 37,930,757 B =
  58 files / 115,629,453 B — matches manifest exactly.
- All 128 clips: missing staged_path 0, missing preview 0. Previews dir:
  209 files. Action vocabulary: 84.
- Retarget: 0/128 = 0% — all retarget_status pending (unchanged; retarget
  is gated on the rigging coordinator confirming Dorowani/Gabu skeleton
  match, RETARGET-NOTES.md; outside this job's wiring scope).
- Pending 3, all closed: intro (batch-8 full-frame proof: no bow/walk-in/
  taunt segment in any source), attack-kick from 143_24 (batch-8
  full-frame proof: no clean kick apex; take wired as attack-knee),
  A_TPose (bind pose). No segment invented.

## 4. Loader check (firsthand)

- Script: lane-home wh_animw1547_loader_check.mts, bun EXIT 0.
- clips 128; human-player actions 88 resolve 88/88 = 100%; human-npc
  88/88 = 100%.
- guard => cmu-guard-13-17 | 13_17 (Boxing) TRIMMED guard hold | frames
  3176-3296 TRIM (preview 3236) | verified-direct-preview |
  previews/b2-guard-1317-3236.png (both slots).
- Strict guard (action == guard): 2 clips — index 21 cmu-guard-13-17
  (frames 3176-3296 TRIM, preview b2-guard-1317-3236.png); index 56
  quat-guard-enter, clip Punch_Enter, frames 0-20 (preview
  b3-quat-Punch_Enter.png).
- Family guard (action/id/clip_name contains guard): 3 clips — indices
  21, 56, 99. Index 99 ual2-guard-sword, action guard-sword, clip
  Sword_Block, frames 0-29 (preview b4-ual2-Sword_Block.png).
- dance corroboration both slots: cmu-dance-lambada, frames 1-72
  (preview 36), previews/b2-dance-lambada-36.png.
- pending_not_wired: 3 entries. intro reason_len 1687; attack-kick (from
  143_24) reason_len 1227; A_TPose reason_len 143. All return null with
  documented reasons.
- Retarget pending 128/128 = 100%; retargeted 0/128 = 0%.
- Matches BATCH-3024 GUARD baseline and animw-0041 loader results exactly.

## 5. Eye-checks (firsthand, one frame per clip family + GUARD)

- GUARD first-resolved / CMU fighting BVH: previews/b2-guard-1317-3236.png,
  md5 572dbcce1e9e95ced921fd38a9800822. Gray stick figure, both forearms
  up in front of face/chest, feet planted wide in a staggered stance —
  boxing guard hold, not T-pose. PASS.
- GUARD strict / Quaternius UAL1: previews/b3-quat-Punch_Enter.png, md5
  6300c69db666290eca34df1d2aceaf60. Gold mannequin, fists raised to chin
  height, elbows tucked, knees bent, feet staggered — guard entry. PASS.
- GUARD family / Quaternius UAL2: previews/b4-ual2-Sword_Block.png, md5
  808c2ceb8b5c385dcfcf5b7d5c44119b. Crouched stance, knees bent, arms out
  at guard height — sword-block stance (prop not in render, hand pose
  only). PASS.
- Quaternius UAL1 idle: previews/idle.png, md5
  7805f8f2dfd9ce1098ca8c436e633457. Standing upright, both feet planted,
  arms relaxed at sides — idle. PASS.
- Community FBX: previews/b2-fbxjoint-14405-146-side.png, md5
  16d2f3376e81903f791b884f3ed1f1ef. Side joint render: one leg extended
  up-forward nearly straight, foot high, standing leg planted — front
  kick. PASS.
- Cape-jones BVH motion: previews/b2-wave-1326-1350.png, md5
  b4520822a1caf10d0107964c7f782bb4. Standing, one arm raised high above
  head, other extended — wave/greeting. PASS.
- Eye-check totals: guard family 3/3 = 100% PASS (strict 2/2 = 100%);
  all families 6/6 = 100% PASS.

## 6. Guardrails held

- Local staging only; no new file pulled (upstream unchanged); no GitHub
  push, no work-clone git changes, no src/assets changes, sprites-bake/
  rigged untouched; no Tekken-derived or unclear-origin material pulled or
  staged (cape-jones baked GLBs never pulled — motion BVHs only); no
  payments, no Kaggle, no paid tools. No manifest edits.

## 7. New files created by this run (new filenames only)

- /tmp/animw-0042a.txt, ~/animw-0042a.txt, lane-home animw-0042a.txt,
  hidden_files/animw-0042a.txt (50 B each, gate probes)
- hidden_files/worker-bulk-animw0042.txt (5,500 B)
- lane-home fetch_upstream_animw1547_land.py
- hidden_files/wh_batchanimw1547_land_fresh_upstream.json (md5 624099ff)
- lane-home wh_animw1547_loader_check.mts
- lane home BATCH-ANIMW-0042-GUARD-SUMMARY.md (this file)

## Next batch

NONE — inventory fully wired (128/128 = 100%). Next animw check: animw-0043
WALK (4-cycle WALK -> RUN -> DANCE -> GUARD), or sooner if upstream gains
a candidate file. Retarget 0/128 remains the open stage, gated on the
rigging coordinator (not this job).
