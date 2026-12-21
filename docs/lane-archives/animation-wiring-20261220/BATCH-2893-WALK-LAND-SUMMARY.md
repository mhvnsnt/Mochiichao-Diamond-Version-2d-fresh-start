# BATCH-2893 WALK LAND SUMMARY — animation-wiring-continue run animw0607

Date: 2026-12-05 06:07 CST scheduled run (job mochiichao-animation-wiring-continue, series animw0607)
Lane home: ~/workspace/mochiichao-work/western-heart-anims/
Goal hidden files: ~/workspace/goals/mochiichao-fresh-start-repo/hidden_files/

## Verdict
LANDED (local staging only). No push, no PR, no repo writes, no git commits, no deletions, no overwrites. Every new file got a new filename. No GLB/index pull this run: fresh upstream is unchanged (see below), so there was nothing new to pull or wire; no new wiring invented. No src/assets/ changes. Nothing Tekken-derived or of unclear commercial origin was pulled or staged.

## Duplicate guard + chain
- BATCH-2893-WALK-LAND-SUMMARY.md did not exist before this run (verified firsthand: ls No such file at start, again before 2893 probes, and rechecked immediately before write at 12:09 UTC). Not a duplicate.
- Previous batch verified firsthand: BATCH-2892-GUARD-LAND-SUMMARY.md — 5,853 B, 83 lines, md5 173a40a8fb4696b3e42f03464d14d728. Read fully firsthand; it records chain 2891 DANCE -> 2892 GUARD -> next 2893 WALK. It was landed by autonomous-continue worker run0487 at 12:07 UTC, during this run.
- This run first did a check-only corroboration of 2892 GUARD (own probes, own fresh upstream fetch, own loader check, own eye-check of all 3 GUARD family previews — all matching the landed 2892 claims firsthand), then landed the next rotation batch 2893 WALK. No duplicate 2892 land was written.
- Chain: 2892 GUARD -> 2893 WALK -> next 2894 RUN.

## Gate probes (all rc=0)
- 2892 check-only probes: hidden_files/animw0607a.txt — create rc=0 + append rc=0, 50 B, md5 c27bcc22cf8f5ee4e736b74c7b20b68c; lane home animw0607b.txt — 50 B, md5 44db7739fb2f44d0170333dc88a622dc; hidden_files/animw0607bulk.txt — 5,500 B, md5 23350b3ee6f02028c2d68babc7aa78b9.
- 2893 land probes: hidden_files/animw2893-0607a.txt — create rc=0 + append rc=0, 60 B, md5 cc52d06a157f189ea03c95ab38ebf7fe; lane home animw2893-0607b.txt — 60 B, md5 7b5d4bb4dac9a03552f40bf7aedd040f; hidden_files/animw2893-0607bulk.txt — 5,500 B, md5 23350b3ee6f02028c2d68babc7aa78b9.
- All probes PASS. No BLOCKED / EDQUOT condition. GitHub access proved firsthand: github_api.py me returned login mhvnsnt (id 197314870), rc=0.

## Fresh upstream fetch
- 2892 check script: hidden_files/fetch_upstream_2892_animw0607.py — 2,982 B, 55 lines, md5 1257e9b4989ea1f79785632b2a87e0b8. Output: hidden_files/wh_batch2892_animw0607_upstream.json — 9,200 B, 385 lines, md5 624099ffcbf609e540dd7239aad7c87d, 6 dirs, 62 entries (5 + 15 + 2 + 13 + 16 + 11), fetch rc=0. cmp identical vs 2892 parent baseline and vs run0487 worker output (all three md5 624099ffcbf609e540dd7239aad7c87d).
- 2893 land script: hidden_files/fetch_upstream_2893_animw0607.py — 2,981 B, 55 lines, md5 8062203c7de28aa9c37fdbe711f50c75 (GitHub API via dynamic_credentials add_surrogate_to_request, custom.github-api, allowed_hosts [api.github.com], redirects disabled, User-Agent Muse-GitHub-Api-animw0607-batch2893). Dir list: 6 dirs (AshLane-prototype public/motion/ual, cape-jones mocap-cmu, cape-jones mocap-sit, western-heart anims/show/cape-jones, western-heart assets/free-pull-1/cmu-mocap/fighting, western-heart game/assets/anim/oss/community).
- 2893 output: hidden_files/wh_batch2893_animw0607_upstream.json — 9,200 B, 385 lines, md5 624099ffcbf609e540dd7239aad7c87d, 6 dirs, 62 entries (5 + 15 + 2 + 13 + 16 + 11), fetch rc=0.
- Comparison firsthand: cmp identical vs 2892 output (rc=0), changed 0/62 = 0% changed (62/62 = 100% unchanged). Nothing to pull. No new wiring invented.

## Loader check (bun, script check_loader_2893_animw0607.mts — 2,283 B, 23 lines, md5 05060d17b902f98fee7f1d71ebbc096b, rc=0)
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
- 2892 check-only loader (check_loader_2892_animw0607.mts — 2,291 B, 23 lines, md5 280efac9c59c5afd4cc83b2ce30926f5, rc=0) matched the landed 2892 claims firsthand: 128 clips, 88/88 both slots, GUARD first-resolved cmu-guard-13-17 TRIMMED guard hold 3176-3296, strict guard 2, family guard 3.

## WALK eye-check (muse.read, firsthand)
- previews/walk.png — PASS. Orange mannequin mid-stride walk: one leg forward heel-strike, opposite leg trailing, arms swinging naturally at sides, torso upright. Walk pose, not T-pose, not broken. 378,836 B, md5 2cadfb9aca0e68e8d3acdf7b2654cd9b.
- previews/b3-quat-Crouch_Fwd_Loop.png — PASS. Orange mannequin in deep crouch-walk: torso pitched forward, knees heavily bent, one leg stepping forward low, hands near knees. Crouch-walk pose, not T-pose, not broken. 384,484 B, md5 0c72d1fcbe4d7c3cfc0c79ab23a69d3b.
- previews/b3-quat-Walk_Formal_Loop.png — PASS. Orange mannequin in formal upright walk: legs in stride with one foot forward, arms held stiff at sides, posture erect. Walk pose, not T-pose, not broken. 381,257 B, md5 6ef02cea0e88d9dbce2b36c493a040b8.
- previews/b4-ual2-Walk_Carry_Loop.png — PASS. Orange mannequin walk-carry: both forearms raised forward as if carrying a load, legs mid-stride with one leg stepping. Walk pose, not T-pose, not broken. 386,824 B, md5 f0ca0b02c11f4e3743f06c76c4654768.
- previews/b4-ual2-Zombie_Walk_Fwd_Loop.png — PASS. Orange mannequin in zombie shuffle walk: head and torso slumped forward, arms hanging loose and heavy, legs dragging in a staggered shuffle stride. Walk pose, not T-pose, not broken. 388,059 B, md5 977278482c69bf3f4994bac3624c2cf7.
- previews/b5-walk-0201-173-side.png — PASS. Grey stick figure side view mid-walk: legs in clear stride with one leg forward bent and one trailing, arms swinging opposite. Walk pose, not T-pose, not broken. 319,455 B, md5 c467137825e49f00278b72c3183fd784.
- previews/b5-walk-0701-159-side.png — PASS. Grey stick figure side view mid-walk: legs scissored in stride, torso upright, arms in counter-swing. Walk pose, not T-pose, not broken. 325,027 B, md5 1f582443b0547a2d1665bd8c46e70c28.
- Eye-check: 7/7 PASS = 100% (family 7/7 = 100%; strict 3/3 = 100%).
- 2892 check-only eye-check (this run, firsthand): GUARD family 3/3 PASS — b2-guard-1317-3236.png (grey stick boxing guard, forearms up in a V, wide staggered stance), b3-quat-Punch_Enter.png (orange mannequin peek-a-boo guard, fists to face), b4-ual2-Sword_Block.png (orange mannequin block-ready guard, arms out low, deep staggered crouch). Preview md5s match the landed 2892 summary firsthand.

## Pages / PR status (no playable or deployable claim)
- Pages https://mhvnsnt.github.io/Mochiichao-Diamond-Version-2d-fresh-start/ — HTTP 404 (curl firsthand, 9,115 B "Site not found" page, title "Site not found · GitHub Pages").
- Fresh-start main head: 4d43886e6b0122c8160409a41c6a2b096ec63fed (2026-12-05T02:59:21Z, Merge pull request #432) — via API fetch firsthand.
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
- Wiring upstream: 62/62 = 100% (0 changed vs 2892 baseline; nothing new to wire).
- WALK strict: 3/3 = 100% eye-checked PASS; family 7/7 = 100% eye-checked PASS; loader resolved 88/88 = 100% both slots.

## New files this run (all new filenames, nothing overwritten)
- hidden_files/animw0607a.txt (50 B), animw0607b.txt in lane home (50 B), hidden_files/animw0607bulk.txt (5,500 B) — 2892 check-only probes.
- hidden_files/fetch_upstream_2892_animw0607.py (2,982 B), hidden_files/wh_batch2892_animw0607_upstream.json (9,200 B), hidden_files/check_loader_2892_animw0607.mts (2,291 B) — 2892 check-only.
- hidden_files/animw2893-0607a.txt (60 B), animw2893-0607b.txt in lane home (60 B), hidden_files/animw2893-0607bulk.txt (5,500 B) — 2893 land probes.
- hidden_files/fetch_upstream_2893_animw0607.py (2,981 B), hidden_files/wh_batch2893_animw0607_upstream.json (9,200 B), hidden_files/check_loader_2893_animw0607.mts (2,283 B).
- BATCH-2893-WALK-LAND-SUMMARY.md in lane home (this file).

Next: 2894 RUN.
