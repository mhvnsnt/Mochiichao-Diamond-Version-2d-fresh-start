# BATCH ANIMW-0040 RUN — CHECK SUMMARY

- Run label: animw-0040 RUN (scheduled mochiichao-animation-wiring-continue run,
  NOT a parent-dispatched slot run — no parent slot number is claimed here)
- Date: Sat 2026-12-05 15:17 CST scheduled run (2026-12-05 ~21:18–21:19 UTC)
- Lane home: ~/workspace/mochiichao-work/western-heart-anims/
- Verdict: CHECK PASS — no new batch to wire; state verified, RUN family
  eye-checked firsthand.
- Next unwired batch: NONE. All 128 clips wired; the 3 pending actions are
  closed decisions (no segment exists; no segment invented). Upstream has
  no new candidate file since the animw-0039 baseline (identical bytes).
- Parallel-lane note: BATCH-3019-DANCE-LAND-SUMMARY.md appeared during this
  run (landed by the parallel autonomous-continue lane; its chain next is
  3020 GUARD). This run used the distinct animw-0040 label, claimed no land
  slot, wrote no BATCH-301x/302x file, and left the land chain for that lane.
  Previous animw batch verified firsthand:
  BATCH-ANIMW-0039-WALK-SUMMARY.md, 10,144 B, md5
  ce6a7bedb13c49eb13dbbc420f20d77e (wc+md5 this session).
- Boot: btime 1796500526 (same boot as the animw-0039 run; no reboot
  during this run). Disk: 76% used / 37G free (/home/hatch 150G, 112G used).

## 1. Gate probes (own series animw-0040a)

- Create + append rc=0 in all 4 paths, contents verified ("animw-0040 gate
  create 1" / "animw-0040 gate append 2", 50 B each, md5
  68e09065120c59c5b1c20b60b6edb5fe): /tmp/animw-0040a.txt,
  ~/animw-0040a.txt, lane-home animw-0040a.txt,
  goal hidden_files/animw-0040a.txt
- Bulk write: hidden_files/worker-bulk-animw0040.txt, 5,500 B, md5
  23350b3ee6f02028c2d68babc7aa78b9 — verified on disk.
- No EDQUOT anywhere. Gate FULL-OK.
- Duplicate guard before any animw-0040 write: BATCH-ANIMW-0040* none,
  animw0040 series files none — PASS. Re-checked before this write
  (2026-12-05T21:19:00Z): BATCH-ANIMW-0040* still absent.

## 2. Fresh upstream re-verification (custom.github-api connector route)

- Connector check firsthand: github_api.py me rc=0, login mhvnsnt, id
  197314870.
- Script: hidden_files/fetch_upstream_animw0040.py (3,349 B, md5
  3e398e61e6941e8d31e4f1a074732834; adapted from
  fetch_upstream_animw0039.py via sed — User-Agent
  Muse-GitHub-Api-animw0040, dest; dest verified by grep before the fetch
  ran: dest = ".../wh_animw0040_fresh_upstream.json"; 0 remaining
  animw0039 references; same 6 candidate dirs, api.github.com only, no
  redirects).
- Fetch rc=0. Fresh record: hidden_files/wh_animw0040_fresh_upstream.json
  (9,200 B, md5 624099ffcbf609e540dd7239aad7c87d — byte-identical to the
  animw-0039 record, cmp IDENTICAL).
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

- Script: hidden_files/check_loader_animw0040.mts (2,631 B, md5
  288370ad67b183db2e8e8c14ca697d3b). Run with bun, rc=0. Output capture
  /tmp/loader_animw0040.txt (2,783 B, md5 785a8c41c2bdabb872b56f1c03e5bcc5).
- Total clips: 128.
- human-player: actions 88, resolved 88 (88/88 = 100%). human-npc:
  actions 88, resolved 88 (88/88 = 100%).
- RUN first-resolved, both slots identical:
  run -> quat-run, clip Sprint_Loop, frames 0-16,
  verified-direct-preview. Path:
  staging/assets/free-pull-1/quaternius/gltf-animations/glTF/AnimationLibrary_Godot_Standard.gltf.
- JOG first-resolved, both slots identical:
  jog -> quat-jog, clip Jog_Fwd_Loop, frames 0-22,
  verified-direct-preview.
- Strict run (action == run): 2 clips. Index 2 quat-run (Sprint_Loop,
  frames 0-16, preview previews/run.png); index 116 cj-run-02-03
  (02_03, frames 1-174, preview previews/b5-run-0203-88-side.png).
  Both verified-direct-preview.
- Family run (action/id/clip_name contains run): 2 clips, indices 2, 116.
  Family jog: 1 clip, index 45 quat-jog (Jog_Fwd_Loop, frames 0-22,
  preview previews/b3-quat-Jog_Fwd_Loop.png). All
  verified-direct-preview.
- DANCE corroboration both slots: cmu-dance-lambada, frames 1-72 (preview
  36), verified-direct-preview.
- pending_not_wired: 3 entries. intro reason_len 1687; attack-kick (from
  143_24) reason_len 1227; A_TPose reason_len 143 (pendingReason lens
  identical).
- Retarget: pending 128/128 = 100% pending; retargeted 0/128 = 0%.
- Comparison vs BATCH-ANIMW-0036 RUN baseline (8,984 B, md5
  5cb99089dbe3c7bcd3fcca9e3ece9abb, verified firsthand): MATCH on every
  shared value — total clips 128, resolved 88/88 both slots, strict run
  2, family run 2, jog 1, pending 3 (reason_lens 1687/1227/143), retarget
  pending 128/128. No mismatch.

## 5. Eye-checks (firsthand, muse.read on each preview)

- previews/run.png (strict + family, RUN first-resolved): 375,270 B,
  md5 448f38ba530accb837cbf80d920beece. Gold mannequin in a sprint
  stride, torso leaning forward, one leg driving down, other leg
  trailing with knee lifted, arms bent pumping. Run pose, not T-pose.
  PASS.
- previews/b5-run-0203-88-side.png (strict): 332,679 B, md5
  f181f997392b69949674b4c00ca00eec. Gray stick figure side view,
  mid-stride run: one leg forward bent, other extended back, arms bent
  in a running pump. Run pose, not T-pose. PASS. Motion-only BVH; no
  baked GLB pulled.
- previews/b3-quat-Jog_Fwd_Loop.png (jog family): 375,217 B, md5
  21f7f64b657adb00ff037103f3517723. Gold mannequin in a forward stride
  with arms bent pumping. PASS as recorded. Honest note: this single
  frame is near-identical in pose to the Sprint_Loop frame (same stride
  phase); a single frame cannot show the jog-vs-sprint speed
  difference, so the recorded verified-direct-preview stands unchanged.
- previews/b2-dance-lambada-36.png (dance corroboration): 337,824 B,
  md5 8605a798974b15b0f1d8233aeb517660. Gray stick figure mid-dance,
  one arm raised bent overhead, other extended out, torso twisted.
  Dance pose, not T-pose. PASS.
- Eye-check totals: strict run previews 2/2 = 100% PASS; run+jog family
  previews 3/3 = 100% PASS; including dance corroboration 4/4 = 100%
  PASS.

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

- /tmp/animw-0040a.txt, ~/animw-0040a.txt, lane-home animw-0040a.txt,
  hidden_files/animw-0040a.txt (50 B each, gate probes)
- hidden_files/worker-bulk-animw0040.txt (5,500 B)
- hidden_files/fetch_upstream_animw0040.py (3,349 B)
- hidden_files/wh_animw0040_fresh_upstream.json (9,200 B)
- hidden_files/check_loader_animw0040.mts (2,631 B)
- lane home BATCH-ANIMW-0040-RUN-SUMMARY.md (this file)
- /tmp/loader_animw0040.txt (2,783 B, loader output capture, ephemeral)
- /tmp/fetch_animw0040.txt (fetch output capture, ephemeral)

## Next batch

NONE — inventory fully wired (128/128 = 100%). Next animw check: animw-0041
DANCE (4-cycle WALK -> RUN -> DANCE -> GUARD), or sooner if upstream gains a
candidate file.
