# BATCH 2743 GUARD — LAND SUMMARY

Verdict: LANDED (verification batch, no manifest change — upstream 0 changed)

- Batch: 2743 GUARD
- Run: 2026-11-28 02:55 CST autonomous-continue animation-wiring land run (worker session run0255, firsthand only)
- Rotation: WALK -> RUN -> DANCE -> GUARD. Chain position: 2739 GUARD -> 2740 WALK -> 2741 RUN -> 2742 DANCE -> 2743 GUARD -> next 2744 WALK.
- Scope: LOCAL-STAGING-ONLY. No GitHub push, no PR, no work-clone git changes, no src/assets changes, no repo writes, no deletions, no overwrites. Every file written is new with a 2743/run0255-distinct name.

## Duplicate guard

- Checked lane home, goal hidden_files, /tmp, home root ~/ for BATCH-2743* land files before any write and re-checked immediately before writing this land file.
- Result both times: no BATCH-2743* land file existed in lane home, hidden_files, /tmp, or home root (No such file or directory each time). hidden_files held only this run's run0255 check files (probe, bulk, fresh upstream, loader check/log) plus parent-probe files, no land file. No duplicate; land proceeded.
- Lane-home BATCH counts before this land file: BATCH-*.md 2612; *-SUMMARY.md 2608; *-LAND-SUMMARY.md 196. After: see self-verification block.

## Gate probes (this run's own series run0255-2743)

- hidden_files worker-probe-2743guard-land-run0255a.txt: create rc=0, append rc=0; 88 B, md5 ceb308b3a70fd3739c168911525fb4b3; tail verified (create/append lines).
- /tmp worker-probe-2743guard-land-run0255b.txt: create rc=0, append rc=0; 88 B, md5 c553cfff143c1d122ba9399470efcc55; tail verified.
- hidden_files worker-bulk-2743guard-land-run0255.txt: 5,500 B bulk rc=0, md5 4d7369bf5176fd1ae39bb78d2f56c7e7.
- Gate: FULL-OK (both paths writable, appends and bulk landed). All probe writes used printf with text as argument (never a percent sign in the format string).

## Previous-batch verification (firsthand stat/md5sum, read in full, not re-landed)

- BATCH-2742-DANCE-LAND-SUMMARY.md (immediate previous): 11,190 B, 94 lines, md5 69c68e0a7a0d31c179ed9d3dcc8e173f, mtime 2026-11-28 08:54:23 UTC. Read in full by this run. Its upstream (9,200 B md5 624099ff, 0/62 changed), loader (128 clips, 88/88 both slots, dance => cmu-dance-lambada), manifest (158,555 B md5 5fea771b), and Pages (HTTP 404, 9,115 B md5 1eb970ce) claims all match this run's independent checks below. Its Next names 2743 GUARD.
- BATCH-2739-GUARD-LAND-SUMMARY.md (previous GUARD, actual filename verified firsthand): 11,120 B, 93 lines, md5 c3c3b9793e6963ff7ef6d0274113fdb1, mtime 2026-11-28 08:39:00 UTC. Read in full by this run; its GUARD mapping and eye-check claims match this run's firsthand re-verification below.
- Mismatches: none. All previous-batch upstream/loader/manifest/Pages claims match this run's independent checks.

## Upstream re-verification (fresh fetch this run)

- Proved GitHub access first with python3 ~/workspace/custom-connectors/custom.github-api/bin/github_api.py me (returned login mhvnsnt, rc=0).
- Created fetch_upstream_2743_run0255_land.py (2,549 B, md5 572894c11726908b26fd63b4823db819, lane home) adapted from fetch_upstream_2742_run0250_land.py: same 6 candidate dirs, same custom.github-api route (dynamic_credentials add_surrogate_to_request, api.github.com only, no redirects); docstring/dest updated to 2743 GUARD, dest wh_batch2743_run0255_fresh_upstream.json in hidden_files.
- Ran it fresh, rc=0. Output wh_batch2743_run0255_fresh_upstream.json: 9,200 B, md5 624099ffcbf609e540dd7239aad7c87d.
- Per-dir counts (6 dirs, 62 entries total): AshLane-prototype/public/motion/ual 5; cape-jones/3d-assets/animation/mocap-cmu 15; cape-jones/3d-assets/animation/mocap-sit 2; western-heart/anims/show/cape-jones 13; western-heart/assets/free-pull-1/cmu-mocap/fighting 16; western-heart/game/assets/anim/oss/community 11.
- Byte-diff vs 2742 baseline (wh_batch2742_run0250_fresh_upstream.json, 9,200 B, md5 624099ffcbf609e540dd7239aad7c87d): cmp identical, cmp rc=0. Changed: 0/62 = 0 percent. No new candidate file; nothing to wire or pull this run.
- Main heads as observed by this fetch: western-heart 54cf05f4e1ecdbaf76aad15b01f2139627a2ee8a (2026-11-27T22:08:24Z, Merge PR #1868); fresh-start 2f544714362d992a42947d9c76692859148ce281 (2026-11-27T16:06:59Z, Merge PR #431).
- Pages https://mhvnsnt.github.io/Mochiichao-Diamond-Version-2d-fresh-start/ : HTTP 404, 9,115 B (GitHub Pages Site not found), curl rc=0. Saved /tmp/wh_pages2743.html md5 1eb970ce5a18bec7165f016df8238566. Pages still 404 — not a pass; recorded plainly.

## Manifest + loader (read-only except new check files)

- wiring-manifest.json: 158,555 B, md5 5fea771be977af36996052af5091355d, mtime 2026-11-24 06:12:26 UTC. NOT edited this run (upstream 0 changed, so verification batch with NO manifest change).
- INVENTORY.md: 64,015 B, md5 a34f1491b0711723af27593d4d720659, mtime 2026-11-21 19:09:55 UTC.
- wiring-loader.ts: 10,850 B, md5 e0f9940cc2ec8c0958dcc8f4378d37a9. NOT edited.
- Clips wired: 128. Distinct clip actions: 88. Action vocabulary (manifest field): 84 entries.
- Verification mix: verified-direct-preview 111, verified-joint-render 10, partial-direct-preview 5, verified-fk-stick-render 2 (111+10+5+2 = 128).
- Staged missing: 0/128 = 0 percent. Previews missing: 0/128 = 0 percent (firsthand existence check).
- pending_not_wired: 3 — intro; attack-kick (from 143_24); A_TPose. All correctly resolve to null with documented reasons (no intro-distinct segment exists; 143_24 is wired as attack-knee, no clean kick apex; A_TPose is a bind pose, never an action). No segment invented.
- Retarget: 0/128 = 0 percent (all 128 clips retarget_status pending; retarget_pending_creatures: dorowani NOT wired, gabu NOT wired — humanoid clips are retarget-pending until skeleton match + creature-rig render proof).
- Wiring completeness: upstream candidates wired 62/62 = 100 percent; clips 128; actions resolving per slot 88/88 = 100 percent (both slots, see loader sweep); pending 3 held with reasons; retarget 0/128 = 0 percent (owed, not claimed).
- Loader check: created wh_batch2743_run0255_loader_check.mts (1,675 B, md5 37c82f5daa17503369dfc43e5785f623, in goal hidden_files, adapted from the 2742 loader check with GUARD-family filter /guard/i and absolute loader/manifest paths for the hidden_files location) and ran with Bun against wiring-loader.ts, rc=0. Log wh_batch2743_run0255_loader_check.log: 4,722 B, 18 lines, md5 5115a7965d2ed445033e097f7d87e50b (in goal hidden_files).
- Loader sweep: clips 128; human-player actions 88 resolve 88/88 = 100 percent; human-npc actions 88 resolve 88/88 = 100 percent.
- GUARD-family resolutions: guard => cmu-guard-13-17 | 13_17 (Boxing) TRIMMED guard hold | frames 3176-3296 TRIM (preview 3236) | verified-direct-preview | previews/b2-guard-1317-3236.png (loader first-resolved for guard). guard-sword => ual2-guard-sword | Sword_Block | frames 0-29 | verified-direct-preview | previews/b4-ual2-Sword_Block.png. Guard-family actions in clips: guard, guard-sword (2 actions, 3 clips total including quat-guard-enter as second guard clip).
- Pending resolutions: intro => null, attack-kick (from 143_24) => null, A_TPose => null — each with its pendingReason as documented in the manifest.

## Eye-check GUARD family (firsthand, no new previews rendered)

- previews/b2-guard-1317-3236.png: 343,278 B, md5 572dbcce1e9e95ced921fd38a9800822, 640x640. Shows a grey stick skeleton in a wide staggered stance, both forearms raised up in front of the upper body. Clear held boxing guard, distinct from idle/walk. Matches cmu-guard-13-17 record (TRIM 3176-3296, preview 3236). PASS.
- previews/b3-quat-Punch_Enter.png: 380,967 B, md5 6300c69db666290eca34df1d2aceaf60, 640x640. Shows the gold articulated mannequin with both white-gloved fists held up tight in front of the face, elbows tucked, legs in a stepping stance. Clear guard-entry pose. Matches quat-guard-enter Punch_Enter record (frames 0-20). PASS.
- previews/b4-ual2-Sword_Block.png: 390,012 B, md5 808c2ceb8b5c385dcfcf5b7d5c44119b, 640x640. Shows the gold mannequin in a low stance with knees bent, right arm reaching forward-down with a clenched fist, left arm back. Reads as a sword-block stance; no sword prop is visible, guard arm pose only. Matches ual2-guard-sword Sword_Block record (frames 0-29). PASS.
- Eye-check: 3/3 = 100 percent PASS.

## GUARD mapping (from wiring-manifest.json, verified firsthand)

- guard => cmu-guard-13-17 | 13_17 (Boxing) TRIMMED guard hold | frames 3176-3296 TRIM (preview 3236) | verified-direct-preview | previews/b2-guard-1317-3236.png (loader first-resolved for guard). WARNING: TRIM, NOT WHOLE FILE — low-motion window 3176-3296 only; the whole 13_17 file is a boxing sequence and must NOT be used as guard.
- guard => quat-guard-enter | Punch_Enter | frames 0-20 | verified-direct-preview | previews/b3-quat-Punch_Enter.png (second guard clip; guard ENTRY, not a held guard, and NOT a prefight intro).
- guard-sword => ual2-guard-sword | Sword_Block | frames 0-29 | verified-direct-preview | previews/b4-ual2-Sword_Block.png (sword prop absent; guard arm pose only).
- All three guard-family clips: retarget_status = pending.

## System state

- Boot btime (/proc/stat): 1795851032.
- Disk: /home/hatch 150G total, 113G used, 36G available (76 percent used); /tmp tmpfs 512M total, 49M used, 464M available (10 percent used).
- Live Pages https://mhvnsnt.github.io/Mochiichao-Diamond-Version-2d-fresh-start/ : HTTP 404, 9,115 B, checked firsthand this run.

## Guardrails kept

- Local-staging-only: no GitHub push, no PR, no work-clone git changes, no src/assets changes, no repo writes, no deletions, no overwrites. wiring-manifest.json, INVENTORY.md, wiring-loader.ts untouched (upstream 0 changed, so verification-batch land with NO manifest change).
- No Tekken-derived or unclear-origin material pulled/wired/staged for public push; CMU/open or Quaternius CC0 motion only, local staging only. No new file pulled this run (0 new files).
- New files this run: hidden_files/worker-probe-2743guard-land-run0255a.txt, /tmp/worker-probe-2743guard-land-run0255b.txt, hidden_files/worker-bulk-2743guard-land-run0255.txt, fetch_upstream_2743_run0255_land.py, hidden_files/wh_batch2743_run0255_fresh_upstream.json, hidden_files/wh_batch2743_run0255_loader_check.mts, hidden_files/wh_batch2743_run0255_loader_check.log, /tmp/wh_pages2743.html, and this land file.

## Next

- Next batch: 2744 WALK (rotation WALK -> RUN -> DANCE -> GUARD).
- Owed (unchanged, with counts): retarget 0/128 = 0 percent; pending_not_wired 3 (intro, attack-kick from 143_24, A_TPose) held with documented reasons; Pages still 404 (9,115 B not-found page) — live deploy/playtest not claimed.

## Self-verification (appended after first write)

- First-write size: 10716 B
- First-write md5: 4a8f263463fc9c0505c3bb088c1b948a
- First-write lines: 84
- Lane-home BATCH count before: BATCH-*.md 2612; *-SUMMARY.md 2608; *-LAND-SUMMARY.md 196
- Lane-home BATCH count after (with this file): BATCH-*.md 2613; *-SUMMARY.md 2609; *-LAND-SUMMARY.md 197
- Verify: stat/md5sum on this file after append (final on-disk values reported to parent).
