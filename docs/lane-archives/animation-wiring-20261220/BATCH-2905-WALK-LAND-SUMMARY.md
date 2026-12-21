# BATCH-2905 WALK LAND SUMMARY — animation-wiring worker run0657

Date: 2026-12-05 06:57 CST scheduled run (job mochiichao-animation-wiring-continue, worker series run0657)
Lane home: ~/workspace/mochiichao-work/western-heart-anims/
Goal hidden files: ~/workspace/goals/mochiichao-fresh-start-repo/hidden_files/

## Verdict
LANDED (local staging only). No push, no PR, no repo writes, no git commits, no deletions, no overwrites. Every new file got a new filename. No GLB/index pull this run: fresh upstream is unchanged (see below), so there was nothing new to pull or wire; no new wiring invented. No manifest/INVENTORY/loader edits. Nothing Tekken-derived or of unclear commercial origin was pulled or staged. No playable/deployable claim.

## Duplicate guard + chain
- BATCH-2905* did not exist before this run's write (verified firsthand: ls No such file at start, rc=2; rechecked immediately before write, still absent, rc=2). Not a duplicate; no BLOCKED-duplicate.
- Previous batch verified firsthand: BATCH-2904-GUARD-LAND-SUMMARY.md — 8,637 B, 83 lines, md5 2c6249dd777d8f8b301cffe1d975793c (read fully firsthand). It records chain 2903 DANCE -> 2904 GUARD -> next 2905 WALK.
- Chain: 2904 GUARD -> 2905 WALK -> next 2906 RUN.

## Gate probes (all rc=0)
- hidden_files/worker-probe-run0657-a.txt — create rc=0 + append rc=0, 76 B, md5 27819e1f3771a8896e7247522982a146.
- lane home worker-probe-run0657-b.txt — create rc=0 + append rc=0, 76 B, md5 b10e77bcffc054344e051810cc65114c.
- hidden_files/worker-bulk-run0657.txt — 5,750 B, md5 37288f878a516a90c080d735322b6cb9, rc=0; hidden_files/worker-bulk-run0657b.txt — 5,500 B, md5 cd35345ec9027441d417b2e60b1d63c9, rc=0.
- All probes PASS. No BLOCKED / EDQUOT condition. GitHub access proved firsthand: github_api.py me returned login mhvnsnt (id 197314870), rc=0, and fetch /user returned the same, rc=0.

## Fresh upstream fetch
- Script: hidden_files/fetch_upstream_2905_run0657_worker.py — 3,050 B, 57 lines, md5 a18ae49355f23c157d9cd16ed28f683e (GitHub API via dynamic_credentials add_surrogate_to_request, custom.github-api, allowed_hosts [api.github.com], redirects disabled, User-Agent Muse-GitHub-Api-run0657-batch2905). Dir list: 6 dirs (AshLane-prototype public/motion/ual, cape-jones mocap-cmu, cape-jones mocap-sit, western-heart anims/show/cape-jones, western-heart assets/free-pull-1/cmu-mocap/fighting, western-heart game/assets/anim/oss/community).
- Output: hidden_files/wh_batch2905_run0657_upstream.json — 9,200 B, 385 lines, md5 624099ffcbf609e540dd7239aad7c87d, 6 dirs, 62 entries (5 + 15 + 2 + 13 + 16 + 11), fetch rc=0.
- Parent baseline re-verified firsthand: wh_batch2905_walk0655parent_upstream.json md5 624099ffcbf609e540dd7239aad7c87d, 9,200 B.
- Comparison firsthand: cmp identical vs wh_batch2905_walk0655parent_upstream.json (rc=0, same md5). Changed 0/62 = 0% changed (62/62 = 100% unchanged). Nothing to pull. No new wiring invented.
- Western-heart main (from fetch): 39c142e5add6e38fc4afa3833681181f5ea13155, 2026-12-05T03:07:36Z, "Merge pull request #1889 from mhvnsnt/docs/workshop-studio-system".
- Fresh-start main (from fetch): 4d43886e6b0122c8160409a41c6a2b096ec63fed, 2026-12-05T02:59:21Z, "Merge pull request #432 from mhvnsnt/docs/workshop-studio-system — Docs: workshop/studio system (7 docs)".
- Open PRs: 14 — [47, 48, 49, 51, 52, 53, 54, 55, 56, 57, 58, 312, 428, 429]. PR #428 and PR #429 pending Mars.
- gh-pages branch: HTTP 404 Not Found (via API, firsthand).
- Title lane files on fresh-start main (via API): src/lib/titleCardEffects.ts 13,998 B sha e7ff877d4321daf2152a374a29913bd537868f34; docs/title-backgrounds-layer-map.md 13,164 B sha 436868255a28e4fc26e5801f82d2cc774d4969a6.

## Loader check (bun, script check_loader_2905_run0657_worker.mts — 2,570 B, 26 lines, md5 c4e1d64d462da332c50e9af17e8ef668, rc=0)
- Total clips: 128.
- human-player actions resolved: 88/88 = 100%.
- human-npc actions resolved: 88/88 = 100%.
- WALK first-resolved, both slots: quat-walk, clip_name Walk_Loop, frames 0-32, preview previews/walk.png, verification verified-direct-preview, path staging/assets/free-pull-1/quaternius/gltf-animations/glTF/AnimationLibrary_Godot_Standard.gltf.
- GUARD first-resolved (corroborates 2904), both slots: cmu-guard-13-17, clip_name 13_17 (Boxing) TRIMMED guard hold, frames 3176-3296 TRIM (preview 3236), preview previews/b2-guard-1317-3236.png, verification verified-direct-preview, path staging/assets/free-pull-1/cmu-mocap/fighting/13_17.bvh.
- Strict action walk count: 3.
  - index 1 — quat-walk — Walk_Loop — frames 0-32 — previews/walk.png — verified-direct-preview.
  - index 114 — cj-walk-02-01 — 02_01 (cape-jones motion) — frames 1-344 — previews/b5-walk-0201-173-side.png — verified-direct-preview.
  - index 115 — cj-walk-07-01 — 07_01 (cape-jones motion) — frames 1-317 — previews/b5-walk-0701-159-side.png — verified-direct-preview.
- WALK family count (action/id/clip_name contains walk): 7.
  - index 1 — quat-walk — action walk (same as strict).
  - index 37 — quat-crouch-walk — action crouch-walk — Crouch_Fwd_Loop — frames 0-48 — previews/b3-quat-Crouch_Fwd_Loop.png — verified-direct-preview.
  - index 72 — quat-walk-formal — action walk-formal — Walk_Formal_Loop — frames 0-32 — previews/b3-quat-Walk_Formal_Loop.png — verified-direct-preview.
  - index 109 — ual2-walk-carry — action walk-carry — Walk_Carry_Loop — frames 0-48 — previews/b4-ual2-Walk_Carry_Loop.png — verified-direct-preview.
  - index 113 — ual2-walk-zombie — action walk-zombie — Zombie_Walk_Fwd_Loop — frames 0-32 — previews/b4-ual2-Zombie_Walk_Fwd_Loop.png — verified-direct-preview.
  - index 114 — cj-walk-02-01 — action walk (same as strict).
  - index 115 — cj-walk-07-01 — action walk (same as strict).
- pending_not_wired: 3 entries.
  - intro — reason_len 1687.
  - attack-kick (from 143_24) — reason_len 1227.
  - A_TPose — reason_len 143.
- Retarget pending: 128/128.
- Parent-derived figures re-derived firsthand with NO mismatch (strict 3, family 7, first-resolved quat-walk both slots, total 128, resolved 88/88 both slots, pending 3 with matching reason_lens, retarget 128/128 — all confirmed by my own loader run).

## WALK eye-check (muse.read, firsthand)
- previews/walk.png — PASS. Orange/gold mannequin mid-stride: one leg forward planted, other trailing in toe-off, arms relaxed at sides, torso upright. Walk pose, not T-pose, not broken. 378,836 B, md5 2cadfb9aca0e68e8d3acdf7b2654cd9b.
- previews/b5-walk-0201-173-side.png — PASS. Grey stick figure side view mid-stride: legs split with one forward bent and one back, torso upright. Walk pose, not T-pose, not broken. 319,455 B, md5 c467137825e49f00278b72c3183fd784.
- previews/b5-walk-0701-159-side.png — PASS. Grey stick figure side view mid-stride: legs split in a stepping pose, torso upright. Walk pose, not T-pose, not broken. 325,027 B, md5 1f582443b0547a2d1665bd8c46e70c28.
- previews/b3-quat-Crouch_Fwd_Loop.png — PASS. Orange/gold mannequin in crouched forward move: knees deeply bent, torso leaning forward, hands low. Crouch-walk pose, not T-pose, not broken. 384,484 B, md5 0c72d1fcbe4d7c3cfc0c79ab23a69d3b.
- previews/b3-quat-Walk_Formal_Loop.png — PASS. Orange/gold mannequin in upright formal stride: one leg forward, arms stiff at sides, torso straight. Walk-formal pose, not T-pose, not broken. 381,257 B, md5 6ef02cea0e88d9dbce2b36c493a040b8.
- previews/b4-ual2-Walk_Carry_Loop.png — PASS. Orange/gold mannequin walking while carrying: mid-stride legs, both hands forward cupped at waist height. Walk-carry pose, not T-pose, not broken. 386,824 B, md5 f0ca0b02c11f4e3743f06c76c4654768.
- previews/b4-ual2-Zombie_Walk_Fwd_Loop.png — PASS. Orange/gold mannequin in hunched shambling stride: head down, torso bent, arms hanging, legs in a dragging step. Walk-zombie pose, not T-pose, not broken. 388,059 B, md5 977278482c69bf3f4994bac3624c2cf7.
- previews/b2-guard-1317-3236.png (corroborates 2904) — PASS. Grey stick figure in boxing guard hold: both forearms raised with hands up near face height, elbows tucked, legs in staggered stance. Guard pose, not T-pose, not broken. 343,278 B, md5 572dbcce1e9e95ced921fd38a9800822.
- Eye-check: strict 3/3 PASS = 100%; family 7/7 PASS = 100%.

## Pages / PR status (no playable or deployable claim)
- Pages https://mhvnsnt.github.io/Mochiichao-Diamond-Version-2d-fresh-start/ — HTTP 404 (curl firsthand, 9,115 B, title "Site not found · GitHub Pages").
- Fresh-start main head: 4d43886e6b0122c8160409a41c6a2b096ec63fed (2026-12-05T02:59:21Z, Merge pull request #432) — via API fetch firsthand.
- Open PRs: 14 — [47, 48, 49, 51, 52, 53, 54, 55, 56, 57, 58, 312, 428, 429]. PR #428 and PR #429 pending Mars.
- Western-heart main head (for reference): 39c142e5add6e38fc4afa3833681181f5ea13155 (2026-12-05T03:07:36Z).
- gh-pages branch: HTTP 404 Not Found (via API, firsthand).

## Manifest integrity (unchanged at start and end, firsthand md5sum both times)
- wiring-manifest.json — 5fea771be977af36996052af5091355d.
- INVENTORY.md — a34f1491b0711723af27593d4d720659.
- wiring-loader.ts — e0f9940cc2ec8c0958dcc8f4378d37a9.
- retarget-manifest.json — 1ed2f6bc64156d5afc676e660f85bd35.

## Owed counts
- Retarget: 0/128 = 0% (128 pending).
- pending_not_wired: 3 (intro, attack-kick from 143_24, A_TPose).
- Wiring upstream: 62/62 = 100% (0 changed vs parent baseline; nothing new to wire).
- WALK strict: 3/3 = 100% eye-checked PASS; family 7/7 = 100% eye-checked PASS; loader resolved 88/88 = 100% both slots.

## New files this run (all new filenames, nothing overwritten)
- hidden_files/worker-probe-run0657-a.txt (76 B), worker-probe-run0657-b.txt in lane home (76 B), hidden_files/worker-bulk-run0657.txt (5,750 B), hidden_files/worker-bulk-run0657b.txt (5,500 B).
- hidden_files/fetch_upstream_2905_run0657_worker.py (3,050 B), hidden_files/wh_batch2905_run0657_upstream.json (9,200 B), hidden_files/check_loader_2905_run0657_worker.mts (2,570 B).
- BATCH-2905-WALK-LAND-SUMMARY.md in lane home (this file).

Next: 2906 RUN.
