# BATCH-2885 WALK LAND SUMMARY — scheduled run sched0537

Date: 2026-12-05 05:37 CST scheduled animation-wiring-continue run (job mochiichao-animation-wiring-continue, attempt 1)
Lane home: ~/workspace/mochiichao-work/western-heart-anims/
Goal hidden files: ~/workspace/goals/mochiichao-fresh-start-repo/hidden_files/

## Verdict
LANDED (local staging only). No push, no PR, no repo writes, no git commits, no deletions, no overwrites. Every new file got a new filename. No GLB/index pull this run: fresh upstream is unchanged (see below), so there was nothing new to pull or wire; no new wiring invented. No src/assets/ changes. Nothing Tekken-derived or of unclear commercial origin was pulled or staged.

## Duplicate guard + chain
- BATCH-2885-WALK-LAND-SUMMARY.md did not exist before this run (verified firsthand: ls No such file at probe time and rechecked immediately before write). Not a duplicate.
- Previous batch verified firsthand: BATCH-2884-GUARD-LAND-SUMMARY.md — 7,606 B, 80 lines, md5 0e63e472e99c605e2e8eb5f6750be6e5. Read firsthand; it records chain 2883 DANCE -> 2884 GUARD -> next 2885 WALK. Note: 2884 was landed by worker run0457 (autonomous-continue dispatch) while this scheduled run was starting; this run did not duplicate it and continued to the next slot in chain.
- BATCH-2883-DANCE-LAND-SUMMARY.md verified firsthand: 7,986 B, 81 lines, md5 dac44095bf1a7598614020ddb07e629b.
- Chain: 2883 DANCE -> 2884 GUARD -> 2885 WALK -> next 2886 RUN.

## Gate probes (all rc=0)
- hidden_files/animw2885s0537a.txt — create + append rc=0 each, 46 B, 2 lines, md5 48d1040f8fb9025c9533b2d0c59f046f. Contents: "gate probe animw2885s0537a create" / "append line".
- lane home animw2885s0537b.txt — create + append rc=0 each, 46 B, 2 lines, md5 a3824e5598b847d690b903b81c8cfcf5. Contents: "gate probe animw2885s0537b create" / "append line".
- hidden_files/animw2885s0537bulk.txt — 5,500 B bulk, md5 23350b3ee6f02028c2d68babc7aa78b9.
- All probes PASS. No BLOCKED / EDQUOT condition.

## Fresh upstream fetch
- Worker script: hidden_files/fetch_upstream_2885_sched0537_worker.py — 2,969 B, 54 lines, md5 0efcb5cf40c89cf0a63ba1e87c99c42e (GitHub API via dynamic_credentials add_surrogate_to_request, custom.github-api, allowed_hosts [api.github.com], redirects disabled, User-Agent Muse-GitHub-Api-sched0537-batch2885). Dir list: 6 dirs (AshLane-prototype public/motion/ual, cape-jones mocap-cmu, cape-jones mocap-sit, western-heart anims/show/cape-jones, western-heart assets/free-pull-1/cmu-mocap/fighting, western-heart game/assets/anim/oss/community) — same 6-dir set as the parent/worker scripts for batches 2878-2884, read firsthand from fetch_upstream_2884_run0457_worker.py and fetch_upstream_2884_run0535_parent.py.
- Worker output: hidden_files/wh_batch2885_sched0537_worker_upstream.json — 9,200 B, 385 lines, md5 624099ffcbf609e540dd7239aad7c87d, 6 dirs, 62 entries (5 + 15 + 2 + 13 + 16 + 11), fetch rc=0.
- Parent baseline note (stated plainly): no same-batch 2885 parent baseline exists yet at write time (the parent autonomous dispatch for 2885 had not run; ls *2885*parent* in hidden_files showed No such file). Comparison was therefore made against the latest parent baseline, hidden_files/wh_batch2884_run0535_parent_fresh_upstream.json — 9,200 B, 385 lines, md5 624099ffcbf609e540dd7239aad7c87d (verified firsthand).
- Comparison firsthand: cmp identical (rc=0), changed 0/62 = 0% changed (62/62 = 100% unchanged). Nothing to pull. No new wiring invented.

## Loader check (bun, worker script check_loader_2885_sched0537_worker.mts — 2,798 B, 54 lines, md5 8cddc01da4709181e0468fc5d4d1fb99, rc=0)
- Total clips: 128.
- human-player actions resolved: 88/88 = 100%.
- human-npc actions resolved: 88/88 = 100%.
- WALK first-resolved, both slots: quat-walk, clip_name Walk_Loop, frames 0-32, preview previews/walk.png, verification verified-direct-preview, path staging/assets/free-pull-1/quaternius/gltf-animations/glTF/AnimationLibrary_Godot_Standard.gltf.
- Strict action walk count: 3.
  - index 1 — quat-walk — Walk_Loop — frames 0-32 — previews/walk.png — verified-direct-preview.
  - index 114 — cj-walk-02-01 — 02_01 (cape-jones motion) — frames 1-344 — previews/b5-walk-0201-173-side.png — verified-direct-preview.
  - index 115 — cj-walk-07-01 — 07_01 (cape-jones motion) — frames 1-317 — previews/b5-walk-0701-159-side.png — verified-direct-preview.
- WALK family count (action/id/clip_name contains walk, re-derived firsthand): 7.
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
- previews/walk.png — PASS. Orange mannequin mid-stride walk: one leg forward planted, other trailing toe-off, arms swinging low at sides, torso upright. Walk pose, not T-pose, not broken. 378,836 B, md5 2cadfb9aca0e68e8d3acdf7b2654cd9b.
- previews/b5-walk-0201-173-side.png — PASS. Grey stick figure side view mid-stride: legs split fore/aft with knees bent, torso upright, arms hanging in swing. Walk pose, not T-pose, not broken. 319,455 B, md5 c467137825e49f00278b72c3183fd784.
- previews/b5-walk-0701-159-side.png — PASS. Grey stick figure side view mid-stride: one leg reaching forward, other trailing, arms hanging alongside torso. Walk pose, not T-pose, not broken. 325,027 B, md5 1f582443b0547a2d1665bd8c46e70c28.
- previews/b3-quat-Crouch_Fwd_Loop.png — PASS. Orange mannequin crouched low mid crouch-walk step: knees deeply bent, torso hunched forward, hands near knees, one foot forward. Crouch-walk pose, not T-pose, not broken. 384,484 B, md5 0c72d1fcbe4d7c3cfc0c79ab23a69d3b.
- previews/b3-quat-Walk_Formal_Loop.png — PASS. Orange mannequin upright formal walk mid-stride: legs split fore/aft, arms straight at sides, torso erect. Walk pose, not T-pose, not broken. 381,257 B, md5 6ef02cea0e88d9dbce2b36c493a040b8.
- previews/b4-ual2-Walk_Carry_Loop.png — PASS. Orange mannequin walk-carry mid-step: both arms bent forward holding at chest height, legs in stride. Carry-walk pose, not T-pose, not broken. 386,824 B, md5 f0ca0b02c11f4e3743f06c76c4654768.
- previews/b4-ual2-Zombie_Walk_Fwd_Loop.png — PASS. Orange mannequin zombie shamble: torso hunched and twisted, head drooped, legs staggering with one dragging, arms hanging limp. Zombie-walk pose, not T-pose, not broken. 388,059 B, md5 977278482c69bf3f4994bac3624c2cf7.
- Eye-check: 7/7 PASS = 100% (3/3 strict-walk previews = 100%; family 7/7 = 100%).

## Pages / PR status (no playable or deployable claim)
- Pages https://mhvnsnt.github.io/Mochiichao-Diamond-Version-2d-fresh-start/ — HTTP 404 (curl firsthand, 9,115 B "Site not found" page).
- Fresh-start main head: 4d43886e6b0122c8160409a41c6a2b096ec63fed (2026-12-05T02:59:21Z, Merge pull request #432) — via worker API fetch firsthand.
- Open PRs: 14 — [47, 48, 49, 51, 52, 53, 54, 55, 56, 57, 58, 312, 428, 429]. PR #428 and PR #429 pending Mars.
- Western-heart main head (for reference): 39c142e5add6e38fc4afa3833681181f5ea13155 (2026-12-05T03:07:36Z).
- gh-pages branch: HTTP 404 Not Found (via API, firsthand).
- Title lane files on fresh-start main (via API): src/lib/titleCardEffects.ts 13,998 B sha e7ff877d4321daf2152a374a29913bd537868f34; docs/title-backgrounds-layer-map.md 13,164 B sha 436868255a28e4fc26e5801f82d2cc774d4969a6.

## Manifest integrity (unchanged at start and end, firsthand md5sum both times)
- wiring-manifest.json — 5fea771be977af36996052af5091355d.
- INVENTORY.md — a34f1491b0711723af27593d4d720659.
- wiring-loader.ts — e0f9940cc2ec8c0958dcc8f4378d37a9.
- retarget-manifest.json — 1ed2f6bc64156d5afc676e660f85bd35.

## Owed counts
- Retarget: 0/128 = 0% (128 pending).
- pending_not_wired: 3 (intro, attack-kick from 143_24, A_TPose).
- Wiring upstream: 62/62 = 100% (0 changed vs latest parent baseline; nothing new to wire).
- WALK strict: 3/3 = 100% eye-checked PASS; family 7/7 = 100% eye-checked PASS; loader resolved 88/88 = 100% both slots.

## New files this run (all new filenames, nothing overwritten)
- hidden_files/animw2885s0537a.txt (46 B).
- animw2885s0537b.txt in lane home (46 B).
- hidden_files/animw2885s0537bulk.txt (5,500 B).
- hidden_files/fetch_upstream_2885_sched0537_worker.py (2,969 B).
- hidden_files/wh_batch2885_sched0537_worker_upstream.json (9,200 B).
- hidden_files/check_loader_2885_sched0537_worker.mts (2,798 B).
- BATCH-2885-WALK-LAND-SUMMARY.md in lane home (this file).

Next: 2886 RUN.
