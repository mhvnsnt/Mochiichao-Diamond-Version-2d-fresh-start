# BATCH 2755 GUARD — LAND SUMMARY

Verdict: LANDED (verification batch, no manifest change — upstream 0 changed)

- Batch: 2755 GUARD
- Run: 2026-11-28 03:50 CST autonomous-continue animation-wiring land run (worker series run0350, firsthand only)
- Rotation: WALK -> RUN -> DANCE -> GUARD. Chain position: 2751 GUARD -> 2752 WALK -> 2753 RUN -> 2754 DANCE -> 2755 GUARD -> next 2756 WALK.
- Scope: LOCAL-STAGING-ONLY in western-heart-anims lane home and goal hidden_files. No GitHub push, no PR, no repo writes, no git commits, no deletions, no overwrites. Every file written is new with a 2755/run0350-distinct name. No repo was touched.

## Duplicate guard

- Checked lane home, goal hidden_files, /tmp, and home root ~/ for BATCH-2755* before any write and re-checked immediately before writing this land file.
- Result both times: no BATCH-2755* file existed in lane home, hidden_files, /tmp, or home root (No such file or directory each time). No duplicate; land proceeded.
- Lane-home BATCH counts before this land file: BATCH-*.md 2624; *-SUMMARY.md 2620; *-LAND-SUMMARY.md 208. After: see self-verification block.

## Gate probes (this run's own series run0350-2755)

- hidden_files run0350-2755-probe-hidden.txt: create rc=0, append rc=0, second append rc=0; 117 B, md5 be52c27aecebaecfee50e839b50169e3; tail verified (line1 / line2 append / line3 second-append).
- /tmp run0350-2755-probe-tmp.txt: create rc=0, append rc=0, second append rc=0; 108 B, md5 469535d16e0a1fdef0d423dddf496a97; tail verified.
- hidden_files run0350-2755-bulk.txt: 5,500 B bulk rc=0, md5 aea4136523edd9484b1cd6bf5f95a022.
- Gate: FULL-OK (both paths writable, creates + appends + second appends + bulk landed rc=0, sizes/md5s/tails verified firsthand). All probe writes used printf with text as argument (never a percent sign in the format string).

## Previous-batch verification (firsthand stat/md5sum, read in full, not re-landed)

- BATCH-2754-DANCE-LAND-SUMMARY.md (immediate previous): 10,970 B, 93 lines, md5 8e962dde7060ed76267b3fc08daa8107, mtime 2026-11-28 09:48:46 UTC. Read in full by this run. Its upstream (9,200 B md5 624099ff, 0/62 changed), loader (128 clips, 88/88 both slots), manifest (158,555 B md5 5fea771b), and Pages (HTTP 404, 9,115 B md5 1eb970ce) claims all match this run's independent checks below. Its Next names 2755 GUARD.
- BATCH-2751-GUARD-LAND-SUMMARY.md (previous GUARD): 11,017 B, 93 lines, md5 bcd21e3779922b2601a8baa8522b0336, mtime 2026-11-28 09:37:38 UTC. Read in full by this run; its GUARD mapping and eye-check claims match this run's firsthand re-verification below (same 3 clips, same previews, same frames).
- Mismatches: none. All previous-batch upstream/loader/manifest/Pages claims match this run's independent checks.

## Upstream re-verification (fresh fetch this run)

- Proved GitHub access first with python3 ~/workspace/custom-connectors/custom.github-api/bin/github_api.py me (returned login mhvnsnt, rc=0).
- Created fetch_upstream_2755_run0350_land.py (2,549 B, md5 03cd506a59b5dabbd82f67576ed3a460, lane home) adapted from fetch_upstream_2754_run0345_land.py: same 6 candidate dirs, same custom.github-api route (dynamic_credentials add_surrogate_to_request, api.github.com only, no redirects); docstring/dest updated to 2755 GUARD, dest wh_batch2755_run0350_fresh_upstream.json in hidden_files.
- Ran it fresh, rc=0. Output wh_batch2755_run0350_fresh_upstream.json: 9,200 B, md5 624099ffcbf609e540dd7239aad7c87d.
- Per-dir counts (6 dirs, 62 entries total): AshLane-prototype/public/motion/ual 5; cape-jones/3d-assets/animation/mocap-cmu 15; cape-jones/3d-assets/animation/mocap-sit 2; western-heart/anims/show/cape-jones 13; western-heart/assets/free-pull-1/cmu-mocap/fighting 16; western-heart/game/assets/anim/oss/community 11.
- Byte-diff vs 2754 baseline (wh_batch2754_run0345_fresh_upstream.json, 9,200 B, md5 624099ffcbf609e540dd7239aad7c87d): cmp identical, cmp rc=0. Changed: 0/62 = 0 percent. No new candidate file; nothing to wire or pull this run. No new candidate noted for parent decision.
- Main heads as observed by this fetch: western-heart 54cf05f4e1ecdbaf76aad15b01f2139627a2ee8a (2026-11-27T22:08:24Z, Merge PR #1868); fresh-start 2f544714362d992a42947d9c76692859148ce281 (2026-11-27T16:06:59Z, Merge PR #431).
- Pages https://mhvnsnt.github.io/Mochiichao-Diamond-Version-2d-fresh-start/ : HTTP 404, 9,115 B (GitHub Pages Site not found), curl rc=0. Saved /tmp/run0350-2755-pages.html md5 1eb970ce5a18bec7165f016df8238566. Pages still 404 — not a pass; recorded plainly. Playable/deployable NOT claimed.

## Manifest + loader (read-only except new check files)

- wiring-manifest.json: 158,555 B, 3,310 lines, md5 5fea771be977af36996052af5091355d, mtime 2026-11-24 06:12:26 UTC. NOT edited this run (upstream 0 changed, so verification batch with NO manifest change).
- INVENTORY.md: 64,015 B, 414 lines, md5 a34f1491b0711723af27593d4d720659, mtime 2026-11-21 19:09:55 UTC. NOT edited.
- wiring-loader.ts: 10,850 B, 258 lines, md5 e0f9940cc2ec8c0958dcc8f4378d37a9, mtime 2026-11-24 06:13:07 UTC. NOT edited.
- Clips wired: 128. Distinct clip actions: 88. Action vocabulary (manifest field): 84 entries.
- Verification mix: verified-direct-preview 111, verified-joint-render 10, partial-direct-preview 5, verified-fk-stick-render 2 (111+10+5+2 = 128).
- Staged missing: 0/128 = 0 percent. Previews missing: 0/128 = 0 percent (firsthand existence check this run).
- pending_not_wired: 3 — intro; attack-kick (from 143_24); A_TPose. All correctly resolve to null with documented reasons (no intro-distinct segment exists; 143_24 is wired as attack-knee, no clean kick apex; A_TPose is a bind pose, never an action). No segment invented.
- Retarget: 0/128 = 0 percent done (all 128 clips retarget_status pending; retarget_pending_creatures: dorowani NOT wired, gabu NOT wired — humanoid clips are retarget-pending until skeleton match + creature-rig render proof).
- Wiring completeness: upstream candidates wired 62/62 = 100 percent; clips 128; actions resolving per slot 88/88 = 100 percent (both slots, see loader sweep); pending 3 held with reasons; retarget 0/128 = 0 percent (owed, not claimed).
- Loader check: created wh_batch2755_run0350_loader_check.mts (1,692 B, md5 970645ded3f26b24412e8a0f261909ea, in goal hidden_files, adapted from wh_batch2754_run0345_loader_check.mts with GUARD-family filter /guard/i and absolute loader/manifest paths) and ran with Bun 1.4.4 against wiring-loader.ts, rc=0. Log wh_batch2755_run0350_loader_check.log: 4,759 B, 19 lines, md5 8243126a21cb1e122ba509af9126cf8d (in goal hidden_files).
- Loader sweep: clips 128; human-player actions 88 resolve 88/88 = 100 percent; human-npc actions 88 resolve 88/88 = 100 percent.
- GUARD-family resolutions (loader lines exactly as printed): guard => cmu-guard-13-17 | 13_17 (Boxing) TRIMMED guard hold | frames 3176-3296 TRIM (preview 3236) | verified-direct-preview | previews/b2-guard-1317-3236.png (loader first-resolved for guard). guard-sword => ual2-guard-sword | Sword_Block | frames 0-29 | verified-direct-preview | previews/b4-ual2-Sword_Block.png. Guard-family actions in clips: ["guard","guard-sword"] (2 actions, 3 clips total including quat-guard-enter as second guard clip).
- Pending resolutions: intro => null, attack-kick (from 143_24) => null, A_TPose => null — each with its pendingReason as documented in the manifest (full reason strings in loader log).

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

- Boot btime (/proc/stat): 1795858388.
- Disk: /home/hatch 150G total, 113G used, 36G available (76 percent used); /tmp tmpfs 512M total, 5.7M used, 507M available (2 percent used).
- Live Pages https://mhvnsnt.github.io/Mochiichao-Diamond-Version-2d-fresh-start/ : HTTP 404, 9,115 B, checked firsthand this run.

## Guardrails kept

- Local-staging-only: no GitHub push, no PR, no repo writes, no git commits, no deletions, no overwrites. wiring-manifest.json, INVENTORY.md, wiring-loader.ts untouched (upstream 0 changed, so verification-batch land with NO manifest change). No repo was touched.
- No Tekken-derived or unclear-origin material pulled/wired/staged for public push; CMU/open or Quaternius CC0 motion only, local staging only. No new file pulled this run (0 new files).
- New files this run: hidden_files/run0350-2755-probe-hidden.txt, /tmp/run0350-2755-probe-tmp.txt, hidden_files/run0350-2755-bulk.txt, /tmp/run0350-2755-pages.html, fetch_upstream_2755_run0350_land.py, hidden_files/wh_batch2755_run0350_fresh_upstream.json, hidden_files/wh_batch2755_run0350_loader_check.mts, hidden_files/wh_batch2755_run0350_loader_check.log, and this land file.

## Next

- Next batch: 2756 WALK (rotation WALK -> RUN -> DANCE -> GUARD).
- Owed (with counts): retarget 0/128 = 0 percent (firsthand verified this run: 128/128 pending); pending_not_wired 3 (intro, attack-kick from 143_24, A_TPose) held with documented reasons (firsthand verified); walk frames 15/50 = 30 percent (sprite lane owed, carried from run brief, not re-measured in this wiring lane); title second shots 0/10 = 0 percent (title lane owed, carried from run brief); Pages still 404 (9,115 B not-found page, firsthand verified this run) — live deploy/playtest not claimed; PR #428 and PR #429 still pending Mars (carried from run brief, not re-verified via API in this local-only run).

## Self-verification (appended after first write)

- First-write size: 11256 B
- First-write md5: 998ad2c81c9409caa1db247375ae0fa6
- First-write lines: 84
- Lane-home BATCH count before: BATCH-*.md 2624; *-SUMMARY.md 2620; *-LAND-SUMMARY.md 208
- Lane-home BATCH count after (with this file): BATCH-*.md 2625; *-SUMMARY.md 2621; *-LAND-SUMMARY.md 209
- Verify: stat/md5sum on this file after append (final on-disk values reported to parent).
