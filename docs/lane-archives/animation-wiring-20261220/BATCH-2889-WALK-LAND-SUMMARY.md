# BATCH-2889 WALK LAND SUMMARY — autonomous-continue run run0477

Date: 2026-12-05 05:55 CST autonomous-continue run (job mochiichao-autonomous-continue, worker series run0477)
Lane home: ~/workspace/mochiichao-work/western-heart-anims/
Goal hidden files: ~/workspace/goals/mochiichao-fresh-start-repo/hidden_files/

## Verdict
LANDED (local staging only). No push, no PR, no repo writes, no git commits, no deletions, no overwrites. Every new file got a new filename. No GLB/index pull this run: fresh upstream is unchanged (see below), so there was nothing new to pull or wire; no new wiring invented. No src/assets/ changes. Nothing Tekken-derived or of unclear commercial origin was pulled or staged.

## Duplicate guard + chain
- BATCH-2889-WALK-LAND-SUMMARY.md did not exist before this run (verified firsthand: ls No such file at start and rechecked immediately before write). Not a duplicate.
- Previous batch verified firsthand: BATCH-2888-GUARD-LAND-SUMMARY.md — 7,542 B, 80 lines, md5 b209a0a68eed957f42902876a9d08c6e. Read fully firsthand; it records chain 2887 DANCE -> 2888 GUARD -> next 2889 WALK.
- Chain: 2888 GUARD -> 2889 WALK -> next 2890 RUN.

## Gate probes (all rc=0)
- hidden_files/animw2889w0477a.txt — create rc=0 + append rc=0, 50 B, md5 0c59109edcac13a2b936a4841f85f9a6.
- lane home animw2889w0477b.txt — create rc=0 + append rc=0, 50 B, md5 5e3501aacd02f03eea4b82eefee7c5cc.
- hidden_files/animw2889w0477bulk.txt — 5,500 B bulk, md5 4d7369bf5176fd1ae39bb78d2f56c7e7, rc=0.
- All probes PASS. No BLOCKED / EDQUOT condition.

## Fresh upstream fetch
- Worker script: hidden_files/fetch_upstream_2889_run0477_worker.py — 2,968 B, 54 lines, md5 ae204661ecdc95397749126fa94257ce (GitHub API via dynamic_credentials add_surrogate_to_request, custom.github-api, allowed_hosts [api.github.com], redirects disabled, User-Agent Muse-GitHub-Api-run0477-batch2889). Dir list: 6 dirs (AshLane-prototype public/motion/ual, cape-jones mocap-cmu, cape-jones mocap-sit, western-heart anims/show/cape-jones, western-heart assets/free-pull-1/cmu-mocap/fighting, western-heart game/assets/anim/oss/community) — same 6-dir set as parent baseline, read firsthand.
- Worker output: hidden_files/wh_batch2889_run0477_worker_upstream.json — 9,200 B, 385 lines, md5 624099ffcbf609e540dd7239aad7c87d, 6 dirs, 62 entries (5 + 15 + 2 + 13 + 16 + 11), fetch rc=0.
- Parent baseline: hidden_files/wh_batch2889_run0555_parent_fresh_upstream.json — 9,200 B, 385 lines, md5 624099ffcbf609e540dd7239aad7c87d (verified firsthand).
- Comparison firsthand: cmp identical (rc=0), changed 0/62 = 0% changed (62/62 = 100% unchanged). Nothing to pull. No new wiring invented.

## Loader check (bun, worker script check_loader_2889_run0477_worker.mts — 2,280 B, 23 lines, md5 dd60b2c903ff2643f2bfa494ce19fb8c, rc=0)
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
- previews/walk.png — PASS. Orange mannequin mid-stride walk: one leg forward heel-strike, opposite leg trailing, arms swinging naturally at sides, torso upright. Walk pose, not T-pose, not broken. 378,836 B, md5 2cadfb9aca0e68e8d3acdf7b2654cd9b.
- previews/b3-quat-Crouch_Fwd_Loop.png — PASS. Orange mannequin in deep crouch-walk: torso pitched forward, knees heavily bent, one leg stepping forward low, hands near knees. Crouch-walk pose, not T-pose, not broken. 384,484 B, md5 0c72d1fcbe4d7c3cfc0c79ab23a69d3b.
- previews/b3-quat-Walk_Formal_Loop.png — PASS. Orange mannequin in formal upright walk: legs in stride with one foot forward, arms held stiff at sides, posture erect. Walk pose, not T-pose, not broken. 381,257 B, md5 6ef02cea0e88d9dbce2b36c493a040b8.
- previews/b4-ual2-Walk_Carry_Loop.png — PASS. Orange mannequin walk-carry: both forearms raised forward as if carrying a load, legs mid-stride with one leg stepping. Walk pose, not T-pose, not broken. 386,824 B, md5 f0ca0b02c11f4e3743f06c76c4654768.
- previews/b4-ual2-Zombie_Walk_Fwd_Loop.png — PASS. Orange mannequin in zombie shuffle walk: head and torso slumped forward, arms hanging loose and heavy, legs dragging in a staggered shuffle stride. Walk pose, not T-pose, not broken. 388,059 B, md5 977278482c69bf3f4994bac3624c2cf7.
- previews/b5-walk-0201-173-side.png — PASS. Grey stick figure side view mid-walk: legs in clear stride with one leg forward bent and one trailing, arms swinging opposite. Walk pose, not T-pose, not broken. 319,455 B, md5 c467137825e49f00278b72c3183fd784.
- previews/b5-walk-0701-159-side.png — PASS. Grey stick figure side view mid-walk: legs scissored in stride, torso upright, arms in counter-swing. Walk pose, not T-pose, not broken. 325,027 B, md5 1f582443b0547a2d1665bd8c46e70c28.
- Eye-check: 7/7 PASS = 100% (family 7/7 = 100%; strict 3/3 = 100%).

## Pages / PR status (no playable or deployable claim)
- Pages https://mhvnsnt.github.io/Mochiichao-Diamond-Version-2d-fresh-start/ — HTTP 404 (curl firsthand, 9,115 B "Site not found" page, title "Site not found · GitHub Pages").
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
- Wiring upstream: 62/62 = 100% (0 changed vs parent baseline; nothing new to wire).
- WALK strict: 3/3 = 100% eye-checked PASS; family 7/7 = 100% eye-checked PASS; loader resolved 88/88 = 100% both slots.

## New files this run (all new filenames, nothing overwritten)
- hidden_files/animw2889w0477a.txt (50 B).
- animw2889w0477b.txt in lane home (50 B).
- hidden_files/animw2889w0477bulk.txt (5,500 B).
- hidden_files/fetch_upstream_2889_run0477_worker.py (2,968 B).
- hidden_files/wh_batch2889_run0477_worker_upstream.json (9,200 B).
- hidden_files/check_loader_2889_run0477_worker.mts (2,280 B).
- BATCH-2889-WALK-LAND-SUMMARY.md in lane home (this file).

Next: 2890 RUN.
