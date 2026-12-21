# BATCH-2918 RUN LAND SUMMARY — animation-wiring run animw0747

Date: 2026-12-05 07:47 CST scheduled run (job mochiichao-animation-wiring-continue, tag animw0747)
Lane home: ~/workspace/mochiichao-work/western-heart-anims/
Goal hidden files: ~/workspace/goals/mochiichao-fresh-start-repo/hidden_files/

## Verdict
LANDED (local staging only). No push, no PR, no repo writes, no git commits, no deletions, no overwrites. Every new file got a new filename. Fresh upstream is unchanged (see below), so there was nothing new to pull or wire; no new wiring invented. No edits to wiring-manifest.json / INVENTORY.md / wiring-loader.ts / retarget-manifest.json. No playable/deployable claim.

## Duplicate guard + chain
- BATCH-2918-RUN-LAND-SUMMARY.md did not exist before this run's write (verified firsthand: ls No such file at start check for 2918, rc=2; rechecked immediately before write, still absent, rc=2). Not a duplicate; no BLOCKED-duplicate.
- This run started as 2917 WALK (chain after 2916 GUARD). BATCH-2917-WALK-LAND-SUMMARY.md was absent at this run's start (rc=2) and at gate/fetch/loader/eye steps, then landed by the parallel worker run0745w at 13:48 UTC during this run (file appeared between this run's 13:48:47 UTC check and its 13:48:50 UTC recheck). This run verified 2917 firsthand (10,512 B, 89 lines, md5 986d44b74731c39e8853e9a03abad924) and advanced to 2918 RUN rather than duplicating 2917. This run's own 2917 verification (gate, fetch, loader, eye-checks) corroborates 2917 exactly; see corroboration note below.
- Previous batch verified firsthand: BATCH-2917-WALK-LAND-SUMMARY.md — 10,512 B, 89 lines, md5 986d44b74731c39e8853e9a03abad924.
- Parent baseline re-verified firsthand: wh_batch2917_walk_run0745w_upstream.json — 9,200 B, 385 lines, md5 624099ffcbf609e540dd7239aad7c87d (also wh_batch2917_walk0745parent_upstream.json, same md5/size).
- Chain: 2917 WALK -> 2918 RUN -> next 2919 DANCE.

## Gate probes (all rc=0)
- hidden_files/probe-2918-animw0747-hidden.txt — create rc=0 + append rc=0, 70 B, md5 f195d5c871f1eb6526a32f0070cb89da. Contents verified with cat: two lines.
- lane home probe-2918-animw0747-lane.txt — create rc=0 + append rc=0, 66 B, md5 c61a21ae29e24f1a89d8431c8e68fdae. Contents verified with cat: two lines.
- hidden_files/bulk-2918-animw0747.txt — exactly 5,500 B, md5 aea4136523edd9484b1cd6bf5f95a022, rc=0.
- All probes PASS. No BLOCKED condition. Disk /home/hatch 76% used (37G avail); btime 1796478303 (VM reboot since 2916 run, which recorded btime 1796471031).
- Connector check firsthand: github_api.py me returned mhvnsnt id 197314870.
- 2917 corroboration gate (this run, before advance): hidden_files/probe-2917-animw0747-hidden.txt 70 B md5 8d698ecb3e4748426fea2d883f6f0d24; lane home probe-2917-animw0747-lane.txt 66 B md5 1bec76af3e9cd9b7dfabaa28140dcc1a; hidden_files/bulk-2917-animw0747.txt 5,500 B md5 aea4136523edd9484b1cd6bf5f95a022. All PASS.

## Fresh upstream fetch
- Script: hidden_files/fetch_upstream_2918_animw0747.py — 3,266 B, 67 lines, md5 390411d04a36cf16c7ed6064ef42b8d8 (GitHub API via dynamic_credentials add_surrogate_to_request, custom.github-api, allowed_hosts [api.github.com], NoRedirect handler). Dir list: 6 dirs (mhvnsnt/AshLane-prototype public/motion/ual, mhvnsnt/cape-jones 3d-assets/animation/mocap-cmu, mhvnsnt/cape-jones 3d-assets/animation/mocap-sit, mhvnsnt/western-heart anims/show/cape-jones, mhvnsnt/western-heart assets/free-pull-1/cmu-mocap/fighting, mhvnsnt/western-heart game/assets/anim/oss/community).
- Output: hidden_files/wh_batch2918_animw0747_upstream.json — 9,200 B, 385 lines, md5 624099ffcbf609e540dd7239aad7c87d, 6 dirs, 62 entries (5 + 15 + 2 + 13 + 16 + 11), fetch rc=0.
- Comparison firsthand: cmp identical vs parent baseline wh_batch2917_walk_run0745w_upstream.json (cmp_rc=0, same md5 624099ffcbf609e540dd7239aad7c87d, 9,200 B). Changed 0/62 = 0% changed (62/62 = 100% unchanged). Nothing to pull. No new wiring invented.
- /user (from fetch): mhvnsnt id 197314870.
- Western-heart main: 39c142e5add6e38fc4afa3833681181f5ea13155, 2026-12-05T03:07:36Z, "Merge pull request #1889 from mhvnsnt/docs/workshop-studio-system".
- Fresh-start main: 4d43886e6b0122c8160409a41c6a2b096ec63fed, 2026-12-05T02:59:21Z, "Merge pull request #432 from mhvnsnt/docs/workshop-studio-system".
- Open PRs: 14 — [47, 48, 49, 51, 52, 53, 54, 55, 56, 57, 58, 312, 428, 429]. PR #428 and PR #429 pending Mars.
- gh-pages branch: HTTP 404 Not Found (via API, firsthand). Pages API /pages: HTTP 404 Not Found (firsthand).
- Title lane files on fresh-start main (via API): src/lib/titleCardEffects.ts 13,998 B sha e7ff877d4321daf2152a374a29913bd537868f34; docs/title-backgrounds-layer-map.md 13,164 B sha 436868255a28e4fc26e5801f82d2cc774d4969a6.
- 2917 corroboration fetch (this run): hidden_files/fetch_upstream_2917_animw0747.py 3,267 B, 67 lines, md5 40dd693824e47d0cc47392383556941a; output hidden_files/wh_batch2917_animw0747_upstream.json 9,200 B, 385 lines, md5 624099ffcbf609e540dd7239aad7c87d, cmp identical vs parent baseline (cmp_rc=0), 0/62 changed. Same mains/PRs/Pages/title values as above.

## Loader check (bun, firsthand)
- Script: hidden_files/wh_batch2918_animw0747_loader_check.mts — 2,380 B, 25 lines, md5 c4c392ace8e5e4270c6b3adddd7e7ade (imports loadManifest/playClip/listActions/pendingReason from lane home wiring-loader.ts), bun 1.4.4, run rc=0.
- Total clips: 128.
- human-player: 88 actions / 88 resolved. human-npc: 88 actions / 88 resolved.
- RUN first-resolved both slots: quat-run, clip_name Sprint_Loop, frames 0-16, preview previews/run.png, verified-direct-preview, path staging/assets/free-pull-1/quaternius/gltf-animations/glTF/AnimationLibrary_Godot_Standard.gltf.
- Strict run count: 2 — index 2 quat-run (above), index 116 cj-run-02-03 clip_name 02_03 (cape-jones motion) frames 1-174 preview previews/b5-run-0203-88-side.png verified-direct-preview.
- Family run count: 2 — index 2 quat-run action=run (above), index 116 cj-run-02-03 action=run (above). Same set as strict.
- pending_not_wired: 3 — intro (reason_len 1687, pendingReason_len 1687), attack-kick (from 143_24) (reason_len 1227, pendingReason_len 1227), A_TPose (reason_len 143, pendingReason_len 143). pendingReason lengths match manifest reasons exactly.
- Retarget: pending 128/128 = 100% pending (0/128 = 0% retargeted).
- WALK corroboration of 2917: WALK first-resolved both slots = quat-walk, clip_name Walk_Loop, frames 0-32, preview previews/walk.png, verified-direct-preview, path staging/assets/free-pull-1/quaternius/gltf-animations/glTF/AnimationLibrary_Godot_Standard.gltf.
- 2917 corroboration loader (this run): hidden_files/wh_batch2917_animw0747_loader_check.mts 2,390 B, 25 lines, md5 4bd3a08bac087ad01add4d5d20826415, bun rc=0; total 128, 88/88 both slots, WALK first quat-walk as above, strict walk 3 (indices 1, 114, 115), family walk 7 (indices 1, 37, 72, 109, 113, 114, 115), pending 3 as above, retarget 128/128, GUARD first cmu-guard-13-17 frames 3176-3296 TRIM (preview 3236) preview previews/b2-guard-1317-3236.png. Matches 2917 worker values exactly.

## Eye-checks (muse.read firsthand, size+md5 verified)
- previews/run.png — 375,270 B, md5 448f38ba530accb837cbf80d920beece. Gold mannequin sprinting: torso leaning forward, arms pumped with elbows bent, legs in sprint stride with front leg driving and rear leg kicked back. Not T-pose. PASS run (strict).
- previews/b5-run-0203-88-side.png — 332,679 B, md5 f181f997392b69949674b4c00ca00eec. Gray side-view stick figure mid-run stride: legs split wide (front leg reaching down, back leg trailing bent), arms bent pumping. Not T-pose. PASS run (strict).
- previews/walk.png — 378,836 B, md5 2cadfb9aca0e68e8d3acdf7b2654cd9b. Gold mannequin mid-stride walk: one leg forward with foot planted, trailing leg bent behind, arms hanging at sides. Not T-pose. PASS walk (corroborates 2917).
- Eye-check: strict 2/2 = 100% PASS; family 2/2 = 100% PASS; walk corroboration 1/1 = 100% PASS.
- 2917 corroboration eye-checks (this run, firsthand): previews/walk.png PASS walk as above; previews/b5-walk-0201-173-side.png 319,455 B md5 c467137825e49f00278b72c3183fd784 PASS walk (side split stride); previews/b5-walk-0701-159-side.png 325,027 B md5 1f582443b0547a2d1665bd8c46e70c28 PASS walk (side mid-stride); previews/b2-guard-1317-3236.png 343,278 B md5 572dbcce1e9e95ced921fd38a9800822 PASS guard (boxing guard, corroborates 2916). Strict walk 3/3 PASS.

## Manifest integrity (unchanged, firsthand md5sum)
- wiring-manifest.json — 5fea771be977af36996052af5091355d (158,555 B).
- INVENTORY.md — a34f1491b0711723af27593d4d720659 (64,015 B).
- wiring-loader.ts — e0f9940cc2ec8c0958dcc8f4378d37a9 (10,850 B).
- retarget-manifest.json — 1ed2f6bc64156d5afc676e660f85bd35 (318,263 B).
- All four match expected values exactly. No mismatch.

## Pages / PR status (no playable or deployable claim)
- Pages curl https://mhvnsnt.github.io/Mochiichao-Diamond-Version-2d-fresh-start/ — HTTP 404 (firsthand, 9,115 B, md5 1eb970ce5a18bec7165f016df8238566, title "Site not found · GitHub Pages").
- Pages API /pages: HTTP 404 Not Found (firsthand). gh-pages branch: HTTP 404 Not Found (via API).
- Fresh-start main head: 4d43886e6b0122c8160409a41c6a2b096ec63fed.
- Western-heart main head: 39c142e5add6e38fc4afa3833681181f5ea13155.
- Open PRs: 14 — [47, 48, 49, 51, 52, 53, 54, 55, 56, 57, 58, 312, 428, 429]. PR #428 and PR #429 pending Mars.

## Counts (my measured, before this land write)
- Lane-home entries: 4,495.
- BATCH-*.md: 2,803.
- BATCH-*-LAND-SUMMARY.md: 371 (before this write; 372 after).

## Owed counts
- Retarget: 0/128 = 0% retargeted (128/128 = 100% pending).
- pending_not_wired: 3 items owed — intro, attack-kick (from 143_24), A_TPose (3 unresolved actions; loader resolves 88/88 = 100% of wired actions per slot).
- Upstream wiring: 62/62 = 100% unchanged (0/62 = 0% changed; nothing new to wire).
- Pages: 404 — 0/1 = 0% published (no gh-pages branch, no playable claim).
- PR #428 / PR #429: 0/2 = 0% merged, pending Mars.
- RUN eye-checks: strict 2/2 = 100% PASS; family 2/2 = 100% PASS; walk corroboration 1/1 = 100% PASS.

## New files this run (all new filenames, nothing overwritten)
- hidden_files/probe-2918-animw0747-hidden.txt (70 B), lane home probe-2918-animw0747-lane.txt (66 B), hidden_files/bulk-2918-animw0747.txt (5,500 B).
- hidden_files/fetch_upstream_2918_animw0747.py (3,266 B), hidden_files/wh_batch2918_animw0747_upstream.json (9,200 B).
- hidden_files/wh_batch2918_animw0747_loader_check.mts (2,380 B).
- BATCH-2918-RUN-LAND-SUMMARY.md in lane home (this file).
- 2917 corroboration files (this run, not a duplicate land): hidden_files/probe-2917-animw0747-hidden.txt (70 B), lane home probe-2917-animw0747-lane.txt (66 B), hidden_files/bulk-2917-animw0747.txt (5,500 B), hidden_files/fetch_upstream_2917_animw0747.py (3,267 B), hidden_files/wh_batch2917_animw0747_upstream.json (9,200 B), hidden_files/wh_batch2917_animw0747_loader_check.mts (2,390 B).

Next: 2919 DANCE.
