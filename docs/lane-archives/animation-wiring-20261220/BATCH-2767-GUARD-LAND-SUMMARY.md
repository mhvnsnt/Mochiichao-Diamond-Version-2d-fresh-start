# BATCH 2767 GUARD — LAND SUMMARY

Verdict: LANDED (verification batch, no manifest change — upstream 0 changed)

- Batch: 2767 GUARD
- Run: 2026-11-28 04:50 CST autonomous-continue animation-wiring land run (worker series run0450, firsthand only)
- Rotation: WALK -> RUN -> DANCE -> GUARD. Chain position: 2763 GUARD -> 2764 WALK -> 2765 RUN -> 2766 DANCE -> 2767 GUARD -> next 2768 WALK.
- Scope: LOCAL-STAGING-ONLY in western-heart-anims lane home and goal hidden_files. No GitHub push, no PR, no repo writes, no git commits, no deletions, no overwrites. Every file written is new with a 2767/run0450-distinct name. No repo was touched.

## Duplicate guard

- Checked lane home, goal hidden_files, /tmp, and home root ~/ for BATCH-2767* before any write and re-checked immediately before writing this land file.
- Result both times: no BATCH-2767* file existed in lane home, hidden_files, /tmp, or home root (No such file or directory each time). No duplicate; land proceeded.
- Lane-home BATCH counts before this land file: BATCH-*.md 2639; *-SUMMARY.md 2635; *-LAND-SUMMARY.md 220. After: see self-verification block.

## Gate probes (this run's own series run0450-2767)

- hidden_files probe-run0450-2767-a.txt: create rc=0, append rc=0, second-append rc=0; 65 B, md5 55bb623980dedd057d4cd401445e7711; content verified (probe-a run0450-2767 create / probe-a append / probe-a second append).
- /tmp probe-run0450-2767-b.txt: create rc=0, append rc=0, second-append rc=0; 65 B, md5 8a226ec3ba4382bb809b01a3591871fc; content verified (probe-b run0450-2767 create / probe-b append / probe-b second append).
- hidden_files bulk-run0450-2767.txt: 5,500 B bulk rc=0, md5 aea4136523edd9484b1cd6bf5f95a022 (B repeated 5,500 times).
- Gate: FULL-OK (both paths writable, creates + appends + second appends + bulk landed rc=0, sizes/md5s/content verified firsthand). No percent sign was put in a printf format string (printf with text as argument throughout).

## Previous-batch verification (firsthand stat/md5sum, read in full, not re-landed)

- BATCH-2766-DANCE-LAND-SUMMARY.md (immediate previous): 12,223 B, 93 lines, md5 79dcf26d39dad415cf3f9fd84e92e66d, mtime 2026-11-28 10:48:11 UTC. Matches parent-observed values exactly (12223 B, 93 lines, md5 79dcf26d, mtime 2026-11-28 10:48 UTC). Read in full by this run. Its upstream (9,200 B md5 624099ff, 0/62 changed), loader (128 clips, 88/88 both slots), manifest (158,555 B md5 5fea771b), and Pages (HTTP 404, 9,115 B md5 1eb970ce) claims all match this run's independent checks below. Its Next names 2767 GUARD.
- BATCH-2763-GUARD-LAND-SUMMARY.md (previous GUARD): 11,591 B, 93 lines, md5 8ee9651dca4d2d3ef275556273bc3c41, mtime 2026-11-28 10:32:28 UTC. Read in full by this run; its GUARD mapping and eye-check claims match this run's firsthand re-verification below (same 3 clips, same previews, same frames).
- Mismatches: none. All previous-batch upstream/loader/manifest/Pages claims match this run's independent checks.

## Upstream re-verification (fresh fetch this run)

- GitHub access proved firsthand: python3 ~/workspace/custom-connectors/custom.github-api/bin/github_api.py me returned login mhvnsnt, rc=0.
- Fetch script: fetch_upstream_2767_run0450_land.py (new file in lane home, adapted from fetch_upstream_2766_run0445_land.py; same 6 candidate dirs, same custom.github-api route via dynamic_credentials, api.github.com only, no redirects; docstring/dest updated to 2767 GUARD, dest wh_batch2767_run0450_fresh_upstream.json in hidden_files).
- Fresh fetch run rc=0. Per-dir counts: mhvnsnt/AshLane-prototype/public/motion/ual 5; mhvnsnt/cape-jones/3d-assets/animation/mocap-cmu 15; mhvnsnt/cape-jones/3d-assets/animation/mocap-sit 2; mhvnsnt/western-heart/anims/show/cape-jones 13; mhvnsnt/western-heart/assets/free-pull-1/cmu-mocap/fighting 16; mhvnsnt/western-heart/game/assets/anim/oss/community 11. Total 6 dirs, 62 entries.
- Fresh JSON: hidden_files/wh_batch2767_run0450_fresh_upstream.json, 9,200 B, md5 624099ffcbf609e540dd7239aad7c87d.
- Byte-diff vs 2766 baseline wh_batch2766_run0445_fresh_upstream.json (9,200 B md5 624099ffcbf609e540dd7239aad7c87d): cmp rc=0, byte-identical. Changed entries: 0/62 = 0 percent. This is a verification batch with NO manifest change.
- Main heads observed by the fetch: mhvnsnt/western-heart main 54cf05f4e1ecdbaf76aad15b01f2139627a2ee8a (2026-11-27T22:08:24Z, Merge pull request #1868); mhvnsnt/Mochiichao-Diamond-Version-2d-fresh-start main 2f544714362d992a42947d9c76692859148ce281 (2026-11-27T16:06:59Z, Merge pull request #431).
- Live Pages https://mhvnsnt.github.io/Mochiichao-Diamond-Version-2d-fresh-start/ checked firsthand this run: HTTP 404, 9,115 B, md5 1eb970ce5a18bec7165f016df8238566 (/tmp/run0450-2767-pages.html). Not playable; no playable claim.

## Manifest + loader (read-only except new check files)

- wiring-manifest.json: 158,555 B, md5 5fea771be977af36996052af5091355d, mtime 2026-11-24 06:12:26 UTC. Matches expected values exactly. Untouched this run.
- INVENTORY.md: 64,015 B, md5 a34f1491b0711723af27593d4d720659, mtime 2026-11-21 19:09:55 UTC. Untouched this run.
- wiring-loader.ts: 10,850 B, md5 e0f9940cc2ec8c0958dcc8f4378d37a9, mtime 2026-11-24 06:13:07 UTC. Untouched this run.
- Clips wired: 128. Distinct actions in clips: 88. action_vocabulary: 84. Verification mix: verified-direct-preview 111, verified-joint-render 10, partial-direct-preview 5, verified-fk-stick-render 2. staged_path missing: 0/128. preview missing: 0/128. pending_not_wired: 3 (intro; attack-kick from 143_24; A_TPose). Retarget: 0/128 = 0 percent (128/128 pending).
- Loader check: hidden_files/wh_batch2767_run0450_loader_check.mts (new file, adapted from the 2766 loader check with GUARD-family filter /guard/i), run with Bun against wiring-loader.ts rc=0, log hidden_files/wh_batch2767_run0450_loader_check.log.
- Loader sweep: clips 128; human-player actions 88 resolve 88/88; human-npc actions 88 resolve 88/88.
- GUARD resolutions exactly as printed: guard => cmu-guard-13-17 | 13_17 (Boxing) TRIMMED guard hold | frames 3176-3296 TRIM (preview 3236) | verified-direct-preview | previews/b2-guard-1317-3236.png. guard-family actions in clips: ["guard","guard-sword"]. Clips: cmu-guard-13-17 action=guard clip_name=13_17 (Boxing) TRIMMED guard hold preview=previews/b2-guard-1317-3236.png verification=verified-direct-preview frames=3176-3296 TRIM (preview 3236) retarget_status=pending; quat-guard-enter action=guard clip_name=Punch_Enter preview=previews/b3-quat-Punch_Enter.png verification=verified-direct-preview frames=0-20 retarget_status=pending; ual2-guard-sword action=guard-sword clip_name=Sword_Block preview=previews/b4-ual2-Sword_Block.png verification=verified-direct-preview frames=0-29 retarget_status=pending.
- Pending nulls with reasons (loader printed): intro => null with full intro reason (no intro-distinct segment in 13_17 across batches 2-8, no segment invented); attack-kick (from 143_24) => null with full 143_24 reason (knee raise, not a clean kick apex, full-frame proof batch 8); A_TPose => null with reason (bind pose, not a clip, never wired). sprint => null, pendingReason null (no clip, no pending record — as printed).
- Retarget counts (loader printed): retarget_status counts {"pending":128}; retarget_pending_creatures dorowani NOT wired, gabu NOT wired (same text as manifest).

## Eye-check GUARD family (viewed firsthand this run, no PASS from md5 alone)

- previews/b2-guard-1317-3236.png: 343,278 B, md5 572dbcce1e9e95ced921fd38a9800822, 640x640 RGBA. What I see: grey stick-figure skeleton on a grey floor against a dark background, both forearms raised and bent in front of the head/torso, legs in a staggered boxing stance (one leg forward bent, one trailing). CONSISTENT with cmu-guard-13-17 TRIMMED guard hold, frames 3176-3296 (preview 3236), verified-direct-preview. Verdict: PASS/CONSISTENT.
- previews/b3-quat-Punch_Enter.png: 380,967 B, md5 6300c69db666290eca34df1d2aceaf60, 640x640 RGBA. What I see: orange/brown mannequin with white joint spheres, both fists raised tight at face height in a boxing guard entry, body stepping into stance, one foot forward. CONSISTENT with quat-guard-enter Punch_Enter, frames 0-20, verified-direct-preview (guard ENTRY, not a held guard, not a prefight intro). Verdict: PASS/CONSISTENT.
- previews/b4-ual2-Sword_Block.png: 390,012 B, md5 808c2ceb8b5c385dcfcf5b7d5c44119b, 640x640 RGBA. What I see: orange/brown mannequin in a low crouched stance, arms held out to the sides at waist height with fists clenched; NO sword prop is visible in the render. CONSISTENT with ual2-guard-sword Sword_Block, frames 0-29, verified-direct-preview, with the manifest caveat that the sword prop is absent and this is a guard arm pose only. Verdict: PASS/CONSISTENT (with sword-absent caveat noted).
- Eye-check result: 3/3 PASS/CONSISTENT. No new previews rendered this run.

## GUARD mapping (this run, firsthand verified)

- guard => cmu-guard-13-17 | 13_17 (Boxing) TRIMMED guard hold | frames 3176-3296 TRIM (preview 3236) | verified-direct-preview | previews/b2-guard-1317-3236.png (loader first-resolved for guard). WARNING: TRIM, NOT WHOLE FILE — low-motion window 3176-3296 only; the whole 13_17 file is a boxing sequence and must NOT be used as guard.
- guard => quat-guard-enter | Punch_Enter | frames 0-20 | verified-direct-preview | previews/b3-quat-Punch_Enter.png (second guard clip; guard ENTRY, not a held guard, and NOT a prefight intro).
- guard-sword => ual2-guard-sword | Sword_Block | frames 0-29 | verified-direct-preview | previews/b4-ual2-Sword_Block.png (sword prop absent; guard arm pose only).
- All three guard-family clips: retarget_status = pending.

## System state

- Boot btime (/proc/stat): 1795858388.
- Disk: /home/hatch 150G total, 113G used, 36G available (76 percent used); /tmp tmpfs 512M total, 26M used, 487M available (5 percent used).
- Live Pages https://mhvnsnt.github.io/Mochiichao-Diamond-Version-2d-fresh-start/ : HTTP 404, 9,115 B, md5 1eb970ce5a18bec7165f016df8238566, checked firsthand this run. Not playable; no playable claim.

## Guardrails kept

- Local-staging-only: no GitHub push, no PR, no repo writes, no git commits, no deletions, no overwrites. wiring-manifest.json, INVENTORY.md, wiring-loader.ts untouched (upstream 0 changed, so verification-batch land with NO manifest change). No repo was touched.
- No Tekken-derived or unclear-origin material pulled/wired/staged for public push; CMU/open or Quaternius CC0 motion only, local staging only. No new file pulled this run (0 new files).
- New files this run: hidden_files/probe-run0450-2767-a.txt, /tmp/probe-run0450-2767-b.txt, hidden_files/bulk-run0450-2767.txt, /tmp/run0450-2767-pages.html, fetch_upstream_2767_run0450_land.py, hidden_files/wh_batch2767_run0450_fresh_upstream.json, hidden_files/wh_batch2767_run0450_loader_check.mts, hidden_files/wh_batch2767_run0450_loader_check.log, and this land file.

## Next

- Next batch: 2768 WALK (rotation WALK -> RUN -> DANCE -> GUARD).
- Owed (with counts): retarget 0/128 = 0 percent (firsthand verified this run: 128/128 pending); pending_not_wired 3 (intro, attack-kick from 143_24, A_TPose) held with documented reasons (firsthand verified); walk frames 15/50 = 30 percent (sprite lane owed, carried from run brief, not re-measured in this wiring lane); title second shots 0/10 = 0 percent (title lane owed, carried from run brief); Pages still 404 (9,115 B not-found page, firsthand verified this run) — live deploy/playtest not claimed; PR #428 and PR #429 still pending Mars (carried from run brief, not re-verified via API in this local-only run).

## Self-verification (appended after first write)

- First-write size: 11637 B
- First-write md5: e881e8372d56d65381c9050415903fe5
- First-write lines: 80
- Lane-home BATCH count before: BATCH-*.md 2639; *-SUMMARY.md 2635; *-LAND-SUMMARY.md 220
- Lane-home BATCH count after (with this file): BATCH-*.md 2640; *-SUMMARY.md 2636; *-LAND-SUMMARY.md 221
- Verify: stat/md5sum on this file after append (final on-disk values reported to parent).
