# BATCH 2791 GUARD — LAND SUMMARY

Verdict: LANDED (verification batch, no manifest change — upstream 0 changed)

- Batch: 2791 GUARD
- Run: 2026-11-28 07:10 CST scheduled animation-wiring run (worker series run0710, firsthand only)
- Rotation: WALK -> RUN -> DANCE -> GUARD. Chain position: 2788 WALK -> 2789 RUN -> 2790 DANCE -> 2791 GUARD (this batch) -> next 2792 WALK. Landing stands by ACTION (GUARD).
- Scope: LOCAL-STAGING-ONLY in western-heart-anims lane home and goal hidden_files plus /tmp. No GitHub push, no PR, no repo writes, no git commits, no deletions, no overwrites. Every file written is new with a 2791/run0710-distinct name. No repo was touched. Manifest/INVENTORY/loader are READ-ONLY this run (upstream 0 changed, so verification batch with NO manifest change — verified fresh this run, not assumed).

## Duplicate guard

- Checked lane home, goal hidden_files, /tmp, and home root ~/ for BATCH-2791* before any 2791 write and re-checked immediately before writing this land file.
- Result both times: no BATCH-2791* land file existed in any of the four locations (No such file or directory each time). The only *2791* names before this run's own writes were parent-probe-run0710-2791chk-a.txt and parent-bulk-run0710-2791chk.txt in hidden_files and parent-probe-run0710-2791chk.txt in /tmp — parent gate probes from this run's dispatch, not land files and not a live duplicate dispatch. No collision; land proceeded. At re-check, the only run0710 *2791* names were this run's own files (worker-probe-run0710-2791a.txt, worker-bulk-run0710-2791.txt, wh_batch2791_run0710_fresh_upstream.json, wh_batch2791_run0710_loader_check.mts, wh_batch2791_run0710_loader_check.log in hidden_files; fetch_upstream_2791_run0710_land.py in lane home; worker-probe-run0710-2791.txt, run0710-2791-pages.html, run0710-2791-prs.json, run0710-2791-prs.err in /tmp) — none is a BATCH land file.
- Lane-home BATCH counts before this land file (firsthand recount this run, glob method ls BATCH-*.md / *-SUMMARY.md / *-LAND-SUMMARY.md in lane home): BATCH-*.md 2664; *-SUMMARY.md 2660; *-LAND-SUMMARY.md 244. After: see self-verification block.

## Gate probes (this run's own series run0710-2791)

- hidden_files worker-probe-run0710-2791a.txt: create rc=0, append rc=0; 70 B, md5 f6791e50f4051fd1c91aa1050f354996; content verified (worker probe run0710 2791 a create / append lines).
- /tmp worker-probe-run0710-2791.txt: create rc=0, append rc=0; 74 B, md5 e72afdb3aad4fd5c7b6116402034773f; content verified (worker probe run0710 2791 tmp create / append lines).
- hidden_files worker-bulk-run0710-2791.txt: 5,500 B bulk rc=0, md5 aea4136523edd9484b1cd6bf5f95a022 (B repeated 5,500 times).
- Gate: FULL-OK (both paths writable, creates + appends + bulk landed rc=0, sizes/md5s/content verified firsthand). All probe writes used printf with text as argument (never a percent sign in the format string).
- Boot btime (/proc/stat): 1795865491.

## Previous-batch verification (firsthand stat/md5sum, read in full, not re-landed)

- BATCH-2790-DANCE-LAND-SUMMARY.md (immediate previous): 13,886 B, 95 lines, md5 4d5fc11eadfd7733ed21fe3c1e1c4831, mtime 2026-11-28 13:13:18 UTC. Read in full by this run. Its upstream (9,200 B md5 624099ff, 0/62 changed), loader (128 clips, 88/88 both slots), manifest (158,555 B md5 5fea771b), and Pages (HTTP 404, 9,115 B md5 1eb970ce) claims all match this run's independent checks below. Its Next names 2791 GUARD.
- Mismatches: none on previous-batch upstream/loader/manifest/Pages claims.

## Upstream re-verification (fresh fetch this run)

- Proved GitHub access first with python3 ~/workspace/custom-connectors/custom.github-api/bin/github_api.py me (returned login mhvnsnt, rc=0).
- Created fetch_upstream_2791_run0710_land.py (2,549 B, md5 5329bcd087e5d3cf1bb61cf3291f58a2, lane home) adapted from fetch_upstream_2790_run0707_land.py: same 6 candidate dirs, same custom.github-api route (dynamic_credentials add_surrogate_to_request, api.github.com only, no redirects); docstring/dest updated to 2791 GUARD, dest wh_batch2791_run0710_fresh_upstream.json in hidden_files. Dest verified by grep before the fetch ran.
- Ran it fresh, rc=0. Output wh_batch2791_run0710_fresh_upstream.json: 9,200 B, md5 624099ffcbf609e540dd7239aad7c87d.
- Per-dir counts (6 dirs, 62 entries total): AshLane-prototype/public/motion/ual 5; cape-jones/3d-assets/animation/mocap-cmu 15; cape-jones/3d-assets/animation/mocap-sit 2; western-heart/anims/show/cape-jones 13; western-heart/assets/free-pull-1/cmu-mocap/fighting 16; western-heart/game/assets/anim/oss/community 11.
- Byte-diff vs 2790 baseline (wh_batch2790_run0707_fresh_upstream.json, 9,200 B, md5 624099ffcbf609e540dd7239aad7c87d): cmp identical, cmp rc=0. Changed: 0/62 = 0 pct. No new candidate file; nothing to wire or pull this run. Verification batch with NO manifest change.
- Main heads as observed by this fetch: western-heart 54cf05f4e1ecdbaf76aad15b01f2139627a2ee8a (2026-11-27T22:08:24Z, Merge PR #1868); fresh-start 2f544714362d992a42947d9c76692859148ce281 (2026-11-27T16:06:59Z, Merge PR #431).
- Pages https://mhvnsnt.github.io/Mochiichao-Diamond-Version-2d-fresh-start/ : HTTP 404, 9,115 B (GitHub Pages Site not found), curl rc=0. Saved /tmp/run0710-2791-pages.html md5 1eb970ce5a18bec7165f016df8238566, title "Site not found - GitHub Pages". Pages still 404 — not a pass; recorded plainly. Playable/deployable NOT claimed.
- Open PRs re-verified firsthand this run via github_api.py read --path /repos/mhvnsnt/Mochiichao-Diamond-Version-2d-fresh-start/pulls: 14 open PRs [47, 48, 49, 51, 52, 53, 54, 55, 56, 57, 58, 312, 428, 429], including #428 and #429, both open.

## Manifest + loader (read-only except new check files)

- wiring-manifest.json: 158,555 B, 3,310 lines, md5 5fea771be977af36996052af5091355d, mtime 2026-11-24 06:12:26 UTC. NOT edited this run (upstream 0 changed, so verification batch with NO manifest change).
- INVENTORY.md: 64,015 B, 414 lines, md5 a34f1491b0711723af27593d4d720659, mtime 2026-11-21 19:09:55 UTC. NOT edited.
- wiring-loader.ts: 10,850 B, 258 lines, md5 e0f9940cc2ec8c0958dcc8f4378d37a9, mtime 2026-11-24 06:13:07 UTC. NOT edited.
- Clips wired: 128. Distinct clip actions: 88. Action vocabulary (manifest field action_vocabulary): 84 entries.
- Counts (manifest field counts): files_pulled 58; clips_wired 128; previews_rendered 209; pending_actions 3.
- Verification mix: verified-direct-preview 111, verified-joint-render 10, partial-direct-preview 5, verified-fk-stick-render 2 (111+10+5+2 = 128).
- Staged missing: 0/128 = 0 pct. Previews missing: 0/128 = 0 pct (firsthand existence check this run over all 128 clips staged_path and preview fields).
- pending_not_wired: 3 — intro; attack-kick (from 143_24); A_TPose. All correctly resolve to null with documented reasons (no intro-distinct segment exists; 143_24 is wired as attack-knee, no clean kick apex; A_TPose is a bind pose, never an action). No segment invented.
- Retarget: 0/128 = 0 pct done (all 128 clips retarget_status pending; retarget_pending_creatures: dorowani NOT wired, gabu NOT wired — humanoid clips are retarget-pending until skeleton match + creature-rig render proof).
- Wiring completeness: upstream candidates wired 62/62 = 100 pct; clips 128; actions resolving per slot 88/88 = 100 pct (both slots, see loader sweep); pending 3 held with reasons; retarget 0/128 = 0 pct (owed, not claimed).
- Loader check: created wh_batch2791_run0710_loader_check.mts (2,226 B, md5 a0df7a2115db1a27be97dbe0b25f4de2, in goal hidden_files, adapted from wh_batch2790_run0707_loader_check.mts with GUARD-family filter /guard/i and absolute loader/manifest paths, plus pending/retarget reporting) and ran with Bun (/opt/hatch-image/bin/bun run) against wiring-loader.ts, rc=0. Log wh_batch2791_run0710_loader_check.log: 9,032 B, 22 lines, md5 6f4c3205c324162a1a84c94d094d9b12 (in goal hidden_files).
- Loader sweep: clips 128; human-player actions 88 resolve 88/88 = 100 pct; human-npc actions 88 resolve 88/88 = 100 pct.
- GUARD-family resolutions (loader lines exactly as printed): guard => cmu-guard-13-17 | 13_17 (Boxing) TRIMMED guard hold | frames 3176-3296 TRIM (preview 3236) | verified-direct-preview | previews/b2-guard-1317-3236.png (loader first-resolved for guard); guard-sword => ual2-guard-sword | Sword_Block | frames 0-29 | verified-direct-preview | previews/b4-ual2-Sword_Block.png. Guard-family actions in clips: ["guard","guard-sword"] (2 actions, 3 clips total; exhaustive clip lines in loader log).
- Pending resolutions: intro => null, attack-kick (from 143_24) => null, A_TPose => null — each with its pendingReason as documented in the manifest (full reason strings in loader log). Retarget_status counts from loader: {"pending":128}.

## Eye-check GUARD family (firsthand, no new previews rendered)

- previews/b2-guard-1317-3236.png: 343,278 B, md5 572dbcce1e9e95ced921fd38a9800822, 640x640. What I see: the pale stick skeleton in three-quarter view with both arms raised and bent at the elbows, forearms held up in front of the face and chest in a boxing guard, and the legs in a staggered stance with feet apart — a held defensive guard, not locomotion and not a strike. CONSISTENT with cmu-guard-13-17 13_17 (Boxing) TRIMMED guard hold, frames 3176-3296 TRIM (preview 3236), verified-direct-preview. Verdict: PASS/CONSISTENT.
- previews/b3-quat-Punch_Enter.png: 380,967 B, md5 6300c69db666290eca34df1d2aceaf60, 640x640. What I see: the gold mannequin stepping in with knees bent, both fists raised tight in front of the face, elbows tucked in close to the body — entering a guard stance, fists up before any punch. CONSISTENT with quat-guard-enter Punch_Enter, frames 0-20, verified-direct-preview. Verdict: PASS/CONSISTENT.
- previews/b4-ual2-Sword_Block.png: 390,012 B, md5 808c2ceb8b5c385dcfcf5b7d5c44119b, 640x640. What I see: the gold mannequin in a braced stance with knees bent and weight settled, arms extended out to the sides with fists clenched at hip height — a block/guard brace caught mid-motion; no sword prop is visible in this preview frame. CONSISTENT with ual2-guard-sword Sword_Block, frames 0-29, verified-direct-preview, as a braced block pose. Verdict: PASS/CONSISTENT.
- Eye-check: 3/3 = 100 pct PASS (3 preview files viewed firsthand).

## GUARD mapping (from wiring-manifest.json, verified firsthand)

- guard => cmu-guard-13-17 | 13_17 (Boxing) TRIMMED guard hold | frames 3176-3296 TRIM (preview 3236) | verified-direct-preview | previews/b2-guard-1317-3236.png (loader first-resolved for guard; source assets/free-pull-1/cmu-mocap/fighting/13_17.bvh; staged staging/assets/free-pull-1/cmu-mocap/fighting/13_17.bvh).
- guard => quat-guard-enter | Punch_Enter | frames 0-20 | verified-direct-preview | previews/b3-quat-Punch_Enter.png (second guard clip; source assets/free-pull-1/quaternius/gltf-animations/glTF/AnimationLibrary_Godot_Standard.gltf; staged staging/assets/free-pull-1/quaternius/gltf-animations/glTF/AnimationLibrary_Godot_Standard.gltf).
- guard-sword => ual2-guard-sword | Sword_Block | frames 0-29 | verified-direct-preview | previews/b4-ual2-Sword_Block.png (source public/motion/ual/UAL2_Standard.glb; staged staging-ual2/public/motion/ual/UAL2_Standard.glb).
- All three guard-family clips: retarget_status = pending.

## System state

- Boot btime (/proc/stat): 1795865491.
- Disk: /home/hatch 150G total, 113G used, 36G available (76 pct used); /tmp tmpfs 512M total, 56M used, 457M available (11 pct used).
- Live Pages https://mhvnsnt.github.io/Mochiichao-Diamond-Version-2d-fresh-start/ : HTTP 404, 9,115 B, md5 1eb970ce5a18bec7165f016df8238566, title "Site not found - GitHub Pages", checked firsthand this run.

## Guardrails kept

- Local-staging-only: no GitHub push, no PR, no repo writes, no git commits, no deletions, no overwrites. wiring-manifest.json, INVENTORY.md, wiring-loader.ts untouched (upstream 0 changed, so verification-batch land with NO manifest change). No repo was touched.
- No Tekken-derived or unclear-origin material pulled/wired/staged for public push; CMU/open or Quaternius CC0 motion only, local staging only. No new file pulled this run (0 new files).
- New files this run: hidden_files/worker-probe-run0710-2791a.txt, /tmp/worker-probe-run0710-2791.txt, hidden_files/worker-bulk-run0710-2791.txt, /tmp/run0710-2791-pages.html, /tmp/run0710-2791-prs.json, /tmp/run0710-2791-prs.err, fetch_upstream_2791_run0710_land.py, hidden_files/wh_batch2791_run0710_fresh_upstream.json, hidden_files/wh_batch2791_run0710_loader_check.mts, hidden_files/wh_batch2791_run0710_loader_check.log, and this land file.

## Next

- Next batch: 2792 WALK (rotation WALK -> RUN -> DANCE -> GUARD).
- Owed (with counts): retarget 0/128 = 0 pct (firsthand verified this run: 128/128 pending); pending_not_wired 3 (intro, attack-kick from 143_24, A_TPose) held with documented reasons (firsthand verified); walk frames 15/50 = 30 pct (sprite lane owed, carried from run brief, not re-measured in this wiring lane); title second shots 0/10 = 0 pct (title lane owed, carried from run brief); Pages still 404 (9,115 B not-found page, firsthand verified this run) — live deploy/playtest not claimed; PR #428 and PR #429 still pending Mars (firsthand re-verified this run via API: 14 open PRs, #428 and #429 open).

## Self-verification (appended after first write)

- First-write size: 13331 B
- First-write md5: 3403d4c8d349aaa50e55b88c5bb70397
- First-write lines: 86
- Lane-home BATCH count before: BATCH-*.md 2664; *-SUMMARY.md 2660; *-LAND-SUMMARY.md 244
- Lane-home BATCH count after (with this file): BATCH-*.md 2665; *-SUMMARY.md 2661; *-LAND-SUMMARY.md 245
- Verify: stat/md5sum on this file after append (final on-disk values reported to parent).
