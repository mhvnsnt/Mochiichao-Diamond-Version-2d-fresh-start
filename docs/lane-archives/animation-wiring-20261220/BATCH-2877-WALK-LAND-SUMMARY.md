# BATCH-2877 WALK LAND SUMMARY — worker run0427

Date: 2026-12-05 05:05 CST autonomous-continue run
Lane home: ~/workspace/mochiichao-work/western-heart-anims/
Goal hidden files: ~/workspace/goals/mochiichao-fresh-start-repo/hidden_files/

## Verdict
LANDED (local staging only). No push, no PR, no repo writes, no git commits, no deletions, no overwrites. Every new file got a new filename.

## Duplicate guard + chain
- BATCH-2877-WALK-LAND-SUMMARY.md did not exist before this run (verified firsthand: ls No such file, rechecked before write). Not a duplicate.
- Previous batch verified firsthand: BATCH-2876-GUARD-LAND-SUMMARY.md — 6,860 B, 79 lines, md5 1c6b2267a2e5f3f25d4e915d277df316. Read firsthand; it records chain 2875 DANCE -> 2876 GUARD -> next 2877 WALK.
- Chain: 2875 DANCE -> 2876 GUARD -> 2877 WALK -> next 2878 RUN.

## Gate probes (all rc=0)
- hidden_files/animw2877w0427a.txt — create + append rc=0 each, 46 B, 2 lines, md5 428784917591eb24736a54d262b5b6a4. Contents: "animw2877w0427a create" / "animw2877w0427a append".
- lane home animw2877w0427b.txt — create + append rc=0 each, 46 B, 2 lines, md5 83bbaabdd848f8981080f2d139154bd8. Contents: "animw2877w0427b create" / "animw2877w0427b append".
- hidden_files/animw2877w0427bulk.txt — 5,500 B bulk, md5 90ccf01d7a44584a408c529991f2e23e.
- All probes PASS. No BLOCKED / EDQUOT condition.

## Fresh upstream fetch
- Worker script: hidden_files/fetch_upstream_2877_run0427_worker.py — 2,693 B, 51 lines, md5 46ee7895628680a7dfff627b87b7bd68 (GitHub API via dynamic_credentials add_surrogate_to_request, custom.github-api, allowed_hosts [api.github.com], redirects disabled, User-Agent Muse-GitHub-Api-run0427-batch2877). Dir list read firsthand from parent script fetch_upstream_2877_run0505_parent.py (2,964 B, 54 lines, md5 47765ec2672619c26a3a445b4ef92393): 6 dirs (AshLane-prototype public/motion/ual, cape-jones mocap-cmu, cape-jones mocap-sit, western-heart anims/show/cape-jones, western-heart assets/free-pull-1/cmu-mocap/fighting, western-heart game/assets/anim/oss/community).
- Worker output: hidden_files/wh_batch2877_run0427_worker_upstream.json — 9,200 B, 385 lines, md5 624099ffcbf609e540dd7239aad7c87d, 6 dirs, 62 entries (5 + 15 + 2 + 13 + 16 + 11), fetch rc=0.
- Parent baseline: hidden_files/wh_batch2877_run0505_parent_fresh_upstream.json — 9,200 B, 385 lines, md5 624099ffcbf609e540dd7239aad7c87d (verified firsthand).
- Comparison firsthand: cmp identical (rc=0), changed 0/62 = 0% changed (62/62 = 100% unchanged). Nothing to pull. No new wiring invented.

## Loader check (bun, worker script check_loader_2877_run0427_worker.mts — 2,789 B, 54 lines, md5 7b6b453249bc9fb76528aff5735863fe, rc=0)
- Total clips: 128.
- human-player actions resolved: 88/88 = 100%.
- human-npc actions resolved: 88/88 = 100%.
- WALK first-resolved, both slots: quat-walk, clip_name Walk_Loop, frames 0-32, preview previews/walk.png, verification verified-direct-preview, path staging/assets/free-pull-1/quaternius/gltf-animations/glTF/AnimationLibrary_Godot_Standard.gltf.
- Strict action walk count: 3 (matches parent-derived cross-check, re-verified firsthand).
  - index 1 — quat-walk — Walk_Loop — frames 0-32 — previews/walk.png — verified-direct-preview.
  - index 114 — cj-walk-02-01 — 02_01 (cape-jones motion) — frames 1-344 — previews/b5-walk-0201-173-side.png — verified-direct-preview.
  - index 115 — cj-walk-07-01 — 07_01 (cape-jones motion) — frames 1-317 — previews/b5-walk-0701-159-side.png — verified-direct-preview.
- WALK family count (action/id/clip_name contains walk, re-derived firsthand): 7 (matches parent-derived cross-check).
  - index 1 — quat-walk — action walk — Walk_Loop — frames 0-32 — previews/walk.png — verified-direct-preview.
  - index 37 — quat-crouch-walk — action crouch-walk — Crouch_Fwd_Loop — frames 0-48 — previews/b3-quat-Crouch_Fwd_Loop.png — verified-direct-preview.
  - index 72 — quat-walk-formal — action walk-formal — Walk_Formal_Loop — frames 0-32 — previews/b3-quat-Walk_Formal_Loop.png — verified-direct-preview.
  - index 109 — ual2-walk-carry — action walk-carry — Walk_Carry_Loop — frames 0-48 — previews/b4-ual2-Walk_Carry_Loop.png — verified-direct-preview.
  - index 113 — ual2-walk-zombie — action walk-zombie — Zombie_Walk_Fwd_Loop — frames 0-32 — previews/b4-ual2-Zombie_Walk_Fwd_Loop.png — verified-direct-preview.
  - index 114 — cj-walk-02-01 — action walk — 02_01 (cape-jones motion) — frames 1-344 — previews/b5-walk-0201-173-side.png — verified-direct-preview.
  - index 115 — cj-walk-07-01 — action walk — 07_01 (cape-jones motion) — frames 1-317 — previews/b5-walk-0701-159-side.png — verified-direct-preview.
- pending_not_wired: 3 entries.
  - intro — reason_len 1687; no intro-distinct segment (no bow/walk-in/taunt in checked takes; no segment invented).
  - attack-kick (from 143_24) — reason_len 1227; wired as attack-knee, not a clean kick apex; no kick clip claimed from this take.
  - A_TPose — reason_len 143; bind pose, not a clip; never wired as an action.
- Retarget pending: 128/128.

## WALK eye-check (muse.read, firsthand)
- previews/walk.png — PASS. Orange mannequin mid-stride walk pose: legs staggered, arms swinging at sides. Not T-pose, not broken. 378,836 B, md5 2cadfb9aca0e68e8d3acdf7b2654cd9b.
- previews/b5-walk-0201-173-side.png — PASS. Grey stick skeleton side view mid-stride: one leg forward bent, one leg back. Walking pose, not T-pose, not broken. 319,455 B, md5 c467137825e49f00278b72c3183fd784.
- previews/b5-walk-0701-159-side.png — PASS. Grey stick skeleton side view mid-stride: legs split in stride. Walking pose, not T-pose, not broken. 325,027 B, md5 1f582443b0547a2d1665bd8c46e70c28.
- previews/b3-quat-Crouch_Fwd_Loop.png — PASS. Orange mannequin in deep crouch moving forward: hands near knees, legs bent. Crouch-walk pose, not T-pose, not broken. 384,484 B, md5 0c72d1fcbe4d7c3cfc0c79ab23a69d3b.
- previews/b3-quat-Walk_Formal_Loop.png — PASS. Orange mannequin upright formal walk stride. Not T-pose, not broken. 381,257 B, md5 6ef02cea0e88d9dbce2b36c493a040b8.
- previews/b4-ual2-Walk_Carry_Loop.png — PASS. Orange mannequin walking with both hands forward in carry position, legs mid-stride. Not T-pose, not broken. 386,824 B, md5 f0ca0b02c11f4e3743f06c76c4654768.
- previews/b4-ual2-Zombie_Walk_Fwd_Loop.png — PASS. Orange mannequin hunched zombie walk: head down, legs staggered. Not T-pose, not broken. 388,059 B, md5 977278482c69bf3f4994bac3624c2cf7.
- Eye-check: 7/7 PASS = 100% (3/3 strict-walk previews + 4/4 family walk previews).

## Pages / PR status (no playable or deployable claim)
- Pages https://mhvnsnt.github.io/Mochiichao-Diamond-Version-2d-fresh-start/ — HTTP 404 (curl firsthand, 9,115 B "Site not found" page).
- Fresh-start main head: 4d43886e6b0122c8160409a41c6a2b096ec63fed (2026-12-05T02:59:21Z, Merge pull request #432).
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
- hidden_files/animw2877w0427a.txt (46 B).
- animw2877w0427b.txt in lane home (46 B).
- hidden_files/animw2877w0427bulk.txt (5,500 B).
- hidden_files/fetch_upstream_2877_run0427_worker.py (2,693 B).
- hidden_files/wh_batch2877_run0427_worker_upstream.json (9,200 B).
- hidden_files/check_loader_2877_run0427_worker.mts (2,789 B).
- BATCH-2877-WALK-LAND-SUMMARY.md in lane home (this file).

Next: 2878 RUN.
