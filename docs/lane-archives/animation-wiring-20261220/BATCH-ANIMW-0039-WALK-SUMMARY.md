# BATCH ANIMW-0039 WALK — CHECK SUMMARY

- Run label: animw-0039 WALK (scheduled mochiichao-animation-wiring-continue run,
  NOT a parent-dispatched slot run — no parent slot number is claimed here)
- Date: Sat 2026-12-05 15:07 CST scheduled run (2026-12-05 ~21:07–21:09 UTC)
- Lane home: ~/workspace/mochiichao-work/western-heart-anims/
- Verdict: CHECK PASS — no new batch to wire; state verified, WALK family
  eye-checked firsthand.
- Next unwired batch: NONE. All 128 clips wired; the 3 pending actions are
  closed decisions (no segment exists; no segment invented). Upstream has
  no new candidate file since the animw-0038 baseline (identical bytes).
- Parallel-lane note: BATCH-3017-WALK-LAND-SUMMARY.md appeared during this
  run (landed by the parallel autonomous-continue lane; its chain next is
  3018 RUN). This run used the distinct animw-0039 label, claimed no land
  slot, wrote no BATCH-301x file, and left the land chain for that lane.
  Previous animw batch verified firsthand:
  BATCH-ANIMW-0038-GUARD-SUMMARY.md, 9,136 B, md5
  9e0acd1655c761102d34b4f3ea7a8602 (wc+md5 this session).
- Boot: btime 1796500526 (same boot as the animw-0038 run; no reboot
  during this run). Disk: 76% used / 37G free (/home/hatch 150G, 112G used).

## 1. Gate probes (own series animw-0039a)

- Create + append rc=0 in all 4 paths, contents verified ("animw-0039 gate
  create 1" / "animw-0039 gate append 2", 50 B each, md5
  2f2ad25b3ec9dbf2d237fa8e04ecb745): /tmp/animw-0039a.txt,
  ~/animw-0039a.txt, lane-home animw-0039a.txt,
  goal hidden_files/animw-0039a.txt
- Bulk write: hidden_files/worker-bulk-animw0039.txt, 5,500 B, md5
  23350b3ee6f02028c2d68babc7aa78b9 — verified on disk.
- No EDQUOT anywhere. Gate FULL-OK.
- Duplicate guard before any animw-0039 write: BATCH-ANIMW-0039* none,
  animw0039 series files none — PASS. Re-checked before this write
  (2026-12-05T21:09:28Z): BATCH-ANIMW-0039* still absent.

## 2. Fresh upstream re-verification (custom.github-api connector route)

- Connector check firsthand: github_api.py me rc=0, login mhvnsnt, id
  197314870.
- Script: hidden_files/fetch_upstream_animw0039.py (3,349 B, md5
  859b953a5dc5eb16a97d07e1f928d2f0; adapted from
  fetch_upstream_animw0038.py via sed — User-Agent
  Muse-GitHub-Api-animw0039, dest; dest verified by grep before the fetch
  ran: dest = ".../wh_animw0039_fresh_upstream.json"; same 6 candidate
  dirs, api.github.com only, no redirects).
- Fetch rc=0. Fresh record: hidden_files/wh_animw0039_fresh_upstream.json
  (9,200 B, md5 624099ffcbf609e540dd7239aad7c87d — byte-identical to the
  animw-0038 record, cmp IDENTICAL).
- Per-dir counts (6 dirs, 62 entries total):
  AshLane-prototype/public/motion/ual 5;
  cape-jones/3d-assets/animation/mocap-cmu 15;
  cape-jones/3d-assets/animation/mocap-sit 2;
  western-heart/anims/show/cape-jones 13;
  western-heart/assets/free-pull-1/cmu-mocap/fighting 16;
  western-heart/game/assets/anim/oss/community 11.
- Changed: 0/62 = 0%. No new candidate file; nothing to wire or pull.
- Western-heart main head UNCHANGED per this fetch:
  0495720f68be0bd37c497e93eb649e40d970df5d (2026-12-05T16:57:56Z, Merge
  PR #1886). Fresh-start main head UNCHANGED:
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
- All 4/4 = 100% match expected, unchanged before/after. No manifest edits
  made.
- Staging totals recomputed from disk (os.walk): staging/ +
  staging-ual2/ + staging-cape-jones/ = 58 files / 115,629,453 B
  (staging 41 / 69,784,272 B; staging-ual2 2 / 7,914,424 B;
  staging-cape-jones 15 / 37,930,757 B), exact match with manifest counts
  (files_pulled 58, total_bytes 115629453, clips_wired 128,
  previews_rendered 209). Previews: 209 PNG files.

## 4. Loader check (firsthand)

- Script: hidden_files/check_loader_animw0039.mts (2,215 B, md5
  a84b9aca2d1abfba8439c4162656bb58). Run with bun, rc=0. Output capture
  /tmp/loader_animw0039.txt (3,711 B, md5 93d4f9e1231d57c8873a29edc75787e5).
- Total clips: 128.
- human-player: actions 88, resolved 88 (88/88 = 100%). human-npc:
  actions 88, resolved 88 (88/88 = 100%).
- WALK first-resolved, both slots identical:
  walk -> quat-walk, clip Walk_Loop, frames 0-32,
  verified-direct-preview. Path:
  staging/assets/free-pull-1/quaternius/gltf-animations/glTF/AnimationLibrary_Godot_Standard.gltf.
- Strict walk (action == walk): 3 clips. Index 1 quat-walk (Walk_Loop,
  frames 0-32, preview previews/walk.png); index 114 cj-walk-02-01
  (02_01, frames 1-344, preview previews/b5-walk-0201-173-side.png);
  index 115 cj-walk-07-01 (07_01, frames 1-317, preview
  previews/b5-walk-0701-159-side.png). All verified-direct-preview.
- Family walk (action/id/clip_name contains walk): 7 clips, indices 1,
  37, 72, 109, 113, 114, 115. Index 37 quat-crouch-walk (Crouch_Fwd_Loop,
  frames 0-48); index 72 quat-walk-formal (Walk_Formal_Loop, frames 0-32);
  index 109 ual2-walk-carry (Walk_Carry_Loop, frames 0-48); index 113
  ual2-walk-zombie (Zombie_Walk_Fwd_Loop, frames 0-32). All
  verified-direct-preview.
- GUARD corroboration both slots: cmu-guard-13-17, frames 3176-3296 TRIM
  (preview 3236), verified-direct-preview. RUN corroboration both slots:
  quat-run, Sprint_Loop, frames 0-16, verified-direct-preview.
- pending_not_wired: 3 entries. intro reason_len 1687; attack-kick (from
  143_24) reason_len 1227; A_TPose reason_len 143 (pendingReason lens
  identical).
- Retarget: pending 128/128 = 100% pending; retargeted 0/128 = 0%.
- Comparison vs BATCH-ANIMW-0035 WALK baseline (10,607 B, md5
  78c408daee4db034ade12a1783de25bb, verified firsthand): MATCH on every
  shared value — total clips 128, resolved 88/88 both slots, strict walk
  3, family walk 7, pending 3 (reason_lens 1687/1227/143), retarget
  pending 128/128. No mismatch.

## 5. Eye-checks (firsthand, muse.read on each preview)

- previews/walk.png (strict + family, WALK first-resolved): 378,836 B,
  md5 2cadfb9aca0e68e8d3acdf7b2654cd9b. Gold mannequin mid-stride, one leg
  forward / one trailing, arms at sides. Walk pose, not T-pose. PASS.
- previews/b5-walk-0201-173-side.png (strict): 319,455 B, md5
  c467137825e49f00278b72c3183fd784. Gray stick figure side view, legs in
  opposed stride, one foot planted / one lifted behind. Walk pose, not
  T-pose. PASS.
- previews/b5-walk-0701-159-side.png (strict): 325,027 B, md5
  1f582443b0547a2d1665bd8c46e70c28. Gray stick figure side view, legs in
  opposed stride, trailing leg extended. Walk pose, not T-pose. PASS.
- previews/b3-quat-Crouch_Fwd_Loop.png (family): 384,484 B, md5
  0c72d1fcbe4d7c3cfc0c79ab23a69d3b. Gold mannequin deep crouch, torso
  leaning forward, mid-step. Crouch-walk pose, not T-pose. PASS.
- previews/b3-quat-Walk_Formal_Loop.png (family): 381,257 B, md5
  6ef02cea0e88d9dbce2b36c493a040b8. Gold mannequin upright formal walk
  stride. Walk pose, not T-pose. PASS.
- previews/b4-ual2-Walk_Carry_Loop.png (family): 386,824 B, md5
  f0ca0b02c11f4e3743f06c76c4654768. Gold mannequin walking with both arms
  held forward at carry height. Carry-walk pose, not T-pose. PASS.
- previews/b4-ual2-Zombie_Walk_Fwd_Loop.png (family): 388,059 B, md5
  977278482c69bf3f4994bac3624c2cf7. Gold mannequin slumped, head down,
  shuffling stride. Zombie-walk pose, not T-pose. PASS.
- Eye-check totals: strict walk previews 3/3 = 100% PASS; family walk
  previews 7/7 = 100% PASS.

## 6. Guardrails held

- Local staging only. No GitHub push, no work-clone git changes, no
  src/assets/ changes, no clobbering other lanes. No file pulled this run
  (upstream unchanged). No baked cape-jones GLBs pulled; Tekken-derived
  baked files stay RESTRICTED local-only per INVENTORY.md, never staged
  for a public-repo push. No payments, no Kaggle notebook/dataset
  creation, no paid tools. No manifest edits. No deletions. No
  overwrites (all new filenames).

## 7. Owed / blocked (with percentages, per Mars percentage rule)

- Clips wired: 128/128 = 100% (all wireable clips; 3 closed pending
  decisions remain).
- Retargeted: 0/128 = 0% (requires target-rig render, outside
  local-staging scope, coordinator-gated).
- pending_not_wired: 3 closed decisions (intro: no bow/walk-in/taunt in
  13_17; 143_24: no clean kick apex; A_TPose: bind pose) — not wired, by
  decision.
- PR #428/#429 merged: 0/2 = 0% (Mars decisions pending).
- Pages live: 0/1 = 0% (no gh-pages branch; Pages API 404).
- Next unwired batch: NONE until a candidate dir gains a file.

## 8. New files created by this run (new filenames only)

- /tmp/animw-0039a.txt, ~/animw-0039a.txt, lane-home animw-0039a.txt,
  hidden_files/animw-0039a.txt (50 B each, gate probes)
- hidden_files/worker-bulk-animw0039.txt (5,500 B)
- hidden_files/fetch_upstream_animw0039.py (3,349 B)
- hidden_files/wh_animw0039_fresh_upstream.json (9,200 B)
- hidden_files/check_loader_animw0039.mts (2,215 B)
- lane home BATCH-ANIMW-0039-WALK-SUMMARY.md (this file)
- /tmp/loader_animw0039.txt (3,711 B, loader output capture, ephemeral)

## Next batch

NONE — inventory fully wired (128/128 = 100%). Next animw check: animw-0040
RUN (4-cycle WALK -> RUN -> DANCE -> GUARD), or sooner if upstream gains a
candidate file.
