# BATCH-2890 RUN LAND SUMMARY — animation-wiring-continue run animwcont0557

Date: 2026-12-05 05:57 CST scheduled run (job mochiichao-animation-wiring-continue, series animwcont0557)
Lane home: ~/workspace/mochiichao-work/western-heart-anims/
Goal hidden files: ~/workspace/goals/mochiichao-fresh-start-repo/hidden_files/

## Verdict
LANDED (local staging only). No push, no PR, no repo writes, no git commits, no deletions, no overwrites. Every new file got a new filename. No GLB/index pull this run: fresh upstream is unchanged (see below), so there was nothing new to pull or wire; no new wiring invented. No src/assets/ changes. Nothing Tekken-derived or of unclear commercial origin was pulled or staged.

## Duplicate guard + chain
- BATCH-2890-RUN-LAND-SUMMARY.md did not exist before this run (verified firsthand: ls No such file at start, again before probes, and rechecked immediately before write at 11:59 UTC). Not a duplicate. No other 2890 claim files existed (only this run's animwcont0557 files; the Nov 23 parent-probe-2890b.txt is an old unrelated probe).
- Previous batch verified firsthand: BATCH-2889-WALK-LAND-SUMMARY.md — 9,117 B, 89 lines, md5 03b602dcbf91267e25531b52d234b861. Read fully firsthand; it records chain 2888 GUARD -> 2889 WALK -> next 2890 RUN. It was landed by autonomous-continue worker run0477 at 11:58 UTC, during this run.
- This run first did a check-only corroboration of 2889 WALK (own probes, own fresh upstream fetch, own loader check, own eye-check of all 7 WALK family previews — all matching the landed 2889 claims firsthand), then landed the next rotation batch 2890 RUN. No duplicate 2889 land was written.
- Chain: 2889 WALK -> 2890 RUN -> next 2891 DANCE.

## Gate probes (all rc=0)
- 2889 check-only probes: hidden_files/animwcont0557a.txt — create rc=0 + append rc=0, 49 B, md5 70373edb892bc7bd5b2ab380546d8aa7; lane home animwcont0557b.txt — 49 B, md5 b7ba42f28f94849149e2d28acdee203a; hidden_files/animwcont0557bulk.txt — 5,500 B, md5 23350b3ee6f02028c2d68babc7aa78b9.
- 2890 land probes: hidden_files/animw2890cont0557a.txt — create rc=0 + append rc=0, 53 B, md5 107d855fd92f61242c550f8eec0d2a84; lane home animw2890cont0557b.txt — 53 B, md5 ef9d6ff6f6e6bd2583b30fe378e8ebf6; hidden_files/animw2890cont0557bulk.txt — 5,500 B, md5 23350b3ee6f02028c2d68babc7aa78b9.
- All probes PASS. No BLOCKED / EDQUOT condition. GitHub access proved firsthand: github_api.py me returned login mhvnsnt, rc=0.

## Fresh upstream fetch
- 2889 check script: hidden_files/fetch_upstream_2889_animwcont0557.py — 3,024 B, 55 lines, md5 321ed3e6c1d6322462bcfc9a8a3d52e9. Output: hidden_files/wh_batch2889_animwcont0557_upstream.json — 9,200 B, 385 lines, md5 624099ffcbf609e540dd7239aad7c87d, 6 dirs, 62 entries (5 + 15 + 2 + 13 + 16 + 11), fetch rc=0. cmp identical vs 2889 parent baseline and vs run0477 worker output (all three md5 624099ffcbf609e540dd7239aad7c87d).
- 2890 land script: hidden_files/fetch_upstream_2890_animwcont0557.py — 2,992 B, 55 lines, md5 9ccebb30eeeefcbaadc4b29a776f29e2 (GitHub API via dynamic_credentials add_surrogate_to_request, custom.github-api, allowed_hosts [api.github.com], redirects disabled, User-Agent Muse-GitHub-Api-animwcont0557-batch2890). Dir list: 6 dirs (AshLane-prototype public/motion/ual, cape-jones mocap-cmu, cape-jones mocap-sit, western-heart anims/show/cape-jones, western-heart assets/free-pull-1/cmu-mocap/fighting, western-heart game/assets/anim/oss/community).
- 2890 output: hidden_files/wh_batch2890_animwcont0557_upstream.json — 9,200 B, 385 lines, md5 624099ffcbf609e540dd7239aad7c87d, 6 dirs, 62 entries (5 + 15 + 2 + 13 + 16 + 11), fetch rc=0.
- Comparison firsthand: cmp identical vs 2889 parent baseline (rc=0), changed 0/62 = 0% changed (62/62 = 100% unchanged). Nothing to pull. No new wiring invented.

## Loader check (bun, script check_loader_2890_animwcont0557.mts — 2,279 B, 23 lines, md5 081e3cb1577344fb86724ed4b68366c2, rc=0)
- Total clips: 128.
- human-player actions resolved: 88/88 = 100%.
- human-npc actions resolved: 88/88 = 100%.
- RUN first-resolved, both slots: quat-run, clip_name Sprint_Loop, frames 0-16, preview previews/run.png, verification verified-direct-preview, path staging/assets/free-pull-1/quaternius/gltf-animations/glTF/AnimationLibrary_Godot_Standard.gltf.
- Strict action run count: 2.
  - index 2 — quat-run — Sprint_Loop — frames 0-16 — previews/run.png — verified-direct-preview.
  - index 116 — cj-run-02-03 — 02_03 (cape-jones motion) — frames 1-174 — previews/b5-run-0203-88-side.png — verified-direct-preview.
- RUN family count (action/id/clip_name contains run, re-derived firsthand): 2 (same 2 as strict).
- pending_not_wired: 3 entries.
  - intro — reason_len 1687; no intro-distinct segment (no bow/walk-in/taunt in checked takes; no segment invented).
  - attack-kick (from 143_24) — reason_len 1227; wired as attack-knee, not a clean kick apex; no kick clip claimed from this take.
  - A_TPose — reason_len 143; bind pose, not a clip; never wired as an action.
- Retarget pending: 128/128.
- 2889 check-only loader (check_loader_2889_animwcont0557.mts — 2,313 B, 23 lines, md5 abc3ff7c4ce5bbc66cf530d9024bee19, rc=0) matched the landed 2889 claims firsthand: 128 clips, 88/88 both slots, WALK first-resolved quat-walk Walk_Loop 0-32, strict walk 3, family walk 7.

## RUN eye-check (muse.read, firsthand)
- previews/run.png — PASS. Orange mannequin in sprint stride: torso leaning forward, one leg driving forward with foot planted, opposite leg trailing bent behind, arms bent and pumping at sides. Run pose, not T-pose, not broken. 375,270 B, md5 448f38ba530accb837cbf80d920beece.
- previews/b5-run-0203-88-side.png — PASS. Grey stick figure side view mid-run: legs in wide scissored stride, arms bent in counter-swing pump, torso upright-leaning. Run pose, not T-pose, not broken. 332,679 B, md5 f181f997392b69949674b4c00ca00eec.
- Eye-check: 2/2 PASS = 100% (family 2/2 = 100%; strict 2/2 = 100%).
- 2889 check-only eye-check (this run, firsthand): WALK family 7/7 PASS — walk.png (orange mannequin mid-stride), b3-quat-Crouch_Fwd_Loop.png (deep crouch-walk), b3-quat-Walk_Formal_Loop.png (formal upright stride), b4-ual2-Walk_Carry_Loop.png (forearms forward carry stride), b4-ual2-Zombie_Walk_Fwd_Loop.png (slumped shuffle), b5-walk-0201-173-side.png and b5-walk-0701-159-side.png (grey stick side strides). Preview md5s match the landed 2889 summary firsthand.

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
- Wiring upstream: 62/62 = 100% (0 changed vs parent baseline; nothing new to wire).
- RUN strict: 2/2 = 100% eye-checked PASS; family 2/2 = 100% eye-checked PASS; loader resolved 88/88 = 100% both slots.

## New files this run (all new filenames, nothing overwritten)
- hidden_files/animwcont0557a.txt (49 B), animwcont0557b.txt in lane home (49 B), hidden_files/animwcont0557bulk.txt (5,500 B) — 2889 check-only probes.
- hidden_files/fetch_upstream_2889_animwcont0557.py (3,024 B), hidden_files/wh_batch2889_animwcont0557_upstream.json (9,200 B), hidden_files/check_loader_2889_animwcont0557.mts (2,313 B) — 2889 check-only.
- hidden_files/animw2890cont0557a.txt (53 B), animw2890cont0557b.txt in lane home (53 B), hidden_files/animw2890cont0557bulk.txt (5,500 B) — 2890 land probes.
- hidden_files/fetch_upstream_2890_animwcont0557.py (2,992 B), hidden_files/wh_batch2890_animwcont0557_upstream.json (9,200 B), hidden_files/check_loader_2890_animwcont0557.mts (2,279 B).
- BATCH-2890-RUN-LAND-SUMMARY.md in lane home (this file).

Next: 2891 DANCE.
