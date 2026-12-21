# BATCH 2771 GUARD — LAND SUMMARY

Verdict: LANDED (verification batch, no manifest change — upstream 0 changed)

- Batch: 2771 GUARD
- Run: 2026-11-28 05:10 CST autonomous-continue animation-wiring land run (worker series run0510, firsthand only)
- Rotation: WALK -> RUN -> DANCE -> GUARD. Chain position: 2767 GUARD -> 2768 WALK -> 2769 RUN -> 2770 DANCE -> 2771 GUARD (this batch) -> next 2772 WALK.
- Scope: LOCAL-STAGING-ONLY in western-heart-anims lane home and goal hidden_files. No GitHub push, no PR, no repo writes, no git commits, no deletions, no overwrites. Every file written is new with a 2771/run0510-distinct name. No repo was touched.

## Duplicate guard

- Checked lane home, goal hidden_files, /tmp, and home root ~/ for BATCH-2771* before any write and re-checked immediately before writing this land file.
- Result both times: no BATCH-2771* file existed in lane home, /tmp, or home root (No such file or directory each time). No duplicate; land proceeded. The only *2771* names in hidden_files at re-check were this run's own files (probe-run0510-2771-hidden.txt, bulk-run0510-2771-5500.txt, wh_batch2771_run0510_fresh_upstream.json, wh_batch2771_run0510_loader_check.mts, wh_batch2771_run0510_loader_check.log) plus parent-probe-2771.txt from 2026-11-18 — none is a BATCH land file. In /tmp at re-check: this run's probe-run0510-2771-tmp.txt and run0510-2771-pages.html only.
- hidden_files/parent-probe-2771.txt verified firsthand: 75 B, mtime 2026-11-18 10:33 UTC — an old probe, NOT a land file. No conflict.
- Lane-home BATCH counts before this land file (firsthand recount this run, glob method ls BATCH-*.md / *-SUMMARY.md / *-LAND-SUMMARY.md in lane home): BATCH-*.md 2644; *-SUMMARY.md 2640; *-LAND-SUMMARY.md 224. After: see self-verification block.

## Gate probes (this run's own series run0510-2771)

- hidden_files probe-run0510-2771-hidden.txt: create rc=0, append rc=0, second-append rc=0; 127 B, 3 lines, md5 5a1e42e141f33eab5b287229ffdea7a5; content verified (probe-run0510-2771-hidden create line 1 / append line 2 / second append line 3).
- /tmp probe-run0510-2771-tmp.txt: create rc=0, append rc=0, second-append rc=0; 118 B, 3 lines, md5 d1e6f2a8c4adc496deffa3e507eb4ef9; content verified (probe-run0510-2771-tmp create line 1 / append line 2 / second append line 3).
- hidden_files bulk-run0510-2771-5500.txt: 5,500 B bulk rc=0, md5 aea4136523edd9484b1cd6bf5f95a022 (B repeated 5,500 times).
- Gate: FULL-OK (both paths writable, creates + appends + second appends + bulk landed rc=0, sizes/md5s/content verified firsthand). All probe writes used printf with text as argument (never a percent sign in the format string).

## Previous-batch verification (firsthand stat/md5sum, read in full, not re-landed)

- BATCH-2770-DANCE-LAND-SUMMARY.md (immediate previous): 13,157 B, 94 lines, md5 1b52dbab0c251adfdde56c2e73f0d8ee, mtime 2026-11-28 11:08:08 UTC. Matches parent-observed values exactly (13157 B, 94 lines, md5 1b52dbab0c251adfdde56c2e73f0d8ee). Read in full by this run. Its upstream (9,200 B md5 624099ff, 0/62 changed), loader (128 clips, 88/88 both slots), manifest (158,555 B md5 5fea771b), and Pages (HTTP 404, 9,115 B md5 1eb970ce) claims all match this run's independent checks below. Its Next names 2771 GUARD.
- BATCH-2767-GUARD-LAND-SUMMARY.md (previous GUARD): 12,080 B, 89 lines, md5 124f539cb2989f6ba3dd752a3eb27761, mtime 2026-11-28 10:52:53 UTC. Matches parent-observed values exactly (12080 B, 89 lines, md5 124f539cb2989f6ba3dd752a3eb27761). Read in full by this run. Its GUARD mapping and eye-check claims match this run's firsthand re-verification below (same 3 clips, same previews, same frames).
- Mismatches: none. All previous-batch upstream/loader/manifest/Pages claims match this run's independent checks.

## Upstream re-verification (fresh fetch this run)

- Proved GitHub access first with python3 ~/workspace/custom-connectors/custom.github-api/bin/github_api.py me (returned login mhvnsnt, rc=0).
- Created fetch_upstream_2771_run0510_land.py (2,549 B, md5 68fabdaed0a854b12fc0ca85fe00c3dc, lane home) adapted from fetch_upstream_2770_run0505_land.py: same 6 candidate dirs, same custom.github-api route (dynamic_credentials add_surrogate_to_request, api.github.com only, no redirects); docstring/dest updated to 2771 GUARD, dest wh_batch2771_run0510_fresh_upstream.json in hidden_files.
- Ran it fresh, rc=0. Output wh_batch2771_run0510_fresh_upstream.json: 9,200 B, md5 624099ffcbf609e540dd7239aad7c87d.
- Per-dir counts (6 dirs, 62 entries total): AshLane-prototype/public/motion/ual 5; cape-jones/3d-assets/animation/mocap-cmu 15; cape-jones/3d-assets/animation/mocap-sit 2; western-heart/anims/show/cape-jones 13; western-heart/assets/free-pull-1/cmu-mocap/fighting 16; western-heart/game/assets/anim/oss/community 11.
- Byte-diff vs 2770 baseline (wh_batch2770_run0505_fresh_upstream.json, 9,200 B, md5 624099ffcbf609e540dd7239aad7c87d): cmp identical, cmp rc=0. Changed: 0/62 = 0 pct. No new candidate file; nothing to wire or pull this run. No new candidate noted for parent decision. Verification batch with NO manifest change.
- Main heads as observed by this fetch: western-heart 54cf05f4e1ecdbaf76aad15b01f2139627a2ee8a (2026-11-27T22:08:24Z, Merge PR #1868); fresh-start 2f544714362d992a42947d9c76692859148ce281 (2026-11-27T16:06:59Z, Merge PR #431).
- Pages https://mhvnsnt.github.io/Mochiichao-Diamond-Version-2d-fresh-start/ : HTTP 404, 9,115 B (GitHub Pages Site not found), curl rc=0. Saved /tmp/run0510-2771-pages.html md5 1eb970ce5a18bec7165f016df8238566, title "Site not found · GitHub Pages". Pages still 404 — not a pass; recorded plainly. Playable/deployable NOT claimed.

## Manifest + loader (read-only except new check files)

- wiring-manifest.json: 158,555 B, 3,310 lines, md5 5fea771be977af36996052af5091355d, mtime 2026-11-24 06:12:26 UTC. Matches expected values exactly. NOT edited this run (upstream 0 changed, so verification batch with NO manifest change).
- INVENTORY.md: 64,015 B, 414 lines, md5 a34f1491b0711723af27593d4d720659, mtime 2026-11-21 19:09:55 UTC. Matches expected values exactly. NOT edited.
- wiring-loader.ts: 10,850 B, 258 lines, md5 e0f9940cc2ec8c0958dcc8f4378d37a9, mtime 2026-11-24 06:13:07 UTC. Matches expected values exactly. NOT edited.
- Clips wired: 128. Distinct clip actions: 88. Action vocabulary (manifest field action_vocabulary): 84 entries.
- Verification mix: verified-direct-preview 111, verified-joint-render 10, partial-direct-preview 5, verified-fk-stick-render 2 (111+10+5+2 = 128).
- Staged missing: 0/128 = 0 pct. Previews missing: 0/128 = 0 pct (firsthand existence check this run).
- pending_not_wired: 3 — intro; attack-kick (from 143_24); A_TPose. All correctly resolve to null with documented reasons (no intro-distinct segment exists; 143_24 is wired as attack-knee, no clean kick apex; A_TPose is a bind pose, never an action). No segment invented.
- Retarget: 0/128 = 0 pct done (all 128 clips retarget_status pending; retarget_pending_creatures: dorowani NOT wired, gabu NOT wired — humanoid clips are retarget-pending until skeleton match + creature-rig render proof).
- Wiring completeness: upstream candidates wired 62/62 = 100 pct; clips 128; actions resolving per slot 88/88 = 100 pct (both slots, see loader sweep); pending 3 held with reasons; retarget 0/128 = 0 pct (owed, not claimed).
- Loader check: created wh_batch2771_run0510_loader_check.mts (2,212 B, md5 750a4ae7bb3f79e54fecebdcaebb1e92, in goal hidden_files, adapted from wh_batch2767_run0450_loader_check.mts with GUARD-family filter /guard/i and absolute loader/manifest paths, plus pending/retarget reporting) and ran with Bun (/opt/hatch-image/bin/bun run) against wiring-loader.ts, rc=0. Log wh_batch2771_run0510_loader_check.log: 8,911 B, 21 lines, md5 b688abbc191c67c957ed29fb8fd0faca (in goal hidden_files).
- Loader sweep: clips 128; human-player actions 88 resolve 88/88 = 100 pct; human-npc actions 88 resolve 88/88 = 100 pct.
- GUARD-family resolutions (loader lines exactly as printed): guard => cmu-guard-13-17 | 13_17 (Boxing) TRIMMED guard hold | frames 3176-3296 TRIM (preview 3236) | verified-direct-preview | previews/b2-guard-1317-3236.png (loader first-resolved for guard). Guard-family actions in clips: ["guard","guard-sword"] (2 actions, 3 clips total including quat-guard-enter as second guard clip and ual2-guard-sword for guard-sword; exhaustive clip lines in loader log).
- Pending resolutions: intro => null, attack-kick (from 143_24) => null, A_TPose => null — each with its pendingReason as documented in the manifest (full reason strings in loader log). Retarget_status counts from loader: {"pending":128}.

## Eye-check GUARD family (firsthand, no new previews rendered)

- previews/b2-guard-1317-3236.png: 343,278 B, md5 572dbcce1e9e95ced921fd38a9800822, 640x640 RGBA. What I see: grey stick-figure skeleton on a grey floor against a dark background, both forearms raised and bent in front of the head/torso, legs in a staggered boxing stance (one leg forward bent, one trailing). CONSISTENT with cmu-guard-13-17 TRIMMED guard hold, frames 3176-3296 (preview 3236), verified-direct-preview. Verdict: PASS/CONSISTENT.
- previews/b3-quat-Punch_Enter.png: 380,967 B, md5 6300c69db666290eca34df1d2aceaf60, 640x640 RGBA. What I see: orange/brown mannequin with white joint spheres, both fists raised tight at face height in a boxing guard entry, body stepping into stance, one foot forward. CONSISTENT with quat-guard-enter Punch_Enter, frames 0-20, verified-direct-preview (guard ENTRY, not a held guard, not a prefight intro). Verdict: PASS/CONSISTENT.
- previews/b4-ual2-Sword_Block.png: 390,012 B, md5 808c2ceb8b5c385dcfcf5b7d5c44119b, 640x640 RGBA. What I see: orange/brown mannequin in a low crouched stance, arms held out to the sides at waist height with fists clenched; NO sword prop is visible in the render. CONSISTENT with ual2-guard-sword Sword_Block, frames 0-29, verified-direct-preview, with the manifest caveat that the sword prop is absent and this is a guard arm pose only. Verdict: PASS/CONSISTENT (with sword-absent caveat noted).
- previews/guard.png (extra file, not a manifest clip preview): 352,000 B, md5 ab7673031fbbbc7f8fc3bc7414975662, 640x640 RGBA. What I see: grey stick skeleton in a wide staggered stance with one arm extended forward-down and the other bent across the torso — a guard-like pose, but not referenced as any clip preview in the loader output. Noted for completeness; no clip verdict attaches to it.
- Eye-check: 3/3 = 100 pct PASS (4 preview files viewed firsthand).

## GUARD mapping (from wiring-manifest.json, verified firsthand)

- guard => cmu-guard-13-17 | 13_17 (Boxing) TRIMMED guard hold | frames 3176-3296 TRIM (preview 3236) | verified-direct-preview | previews/b2-guard-1317-3236.png (loader first-resolved for guard). WARNING: TRIM, NOT WHOLE FILE — low-motion window 3176-3296 only; the whole 13_17 file is a boxing sequence and must NOT be used as guard.
- guard => quat-guard-enter | Punch_Enter | frames 0-20 | verified-direct-preview | previews/b3-quat-Punch_Enter.png (second guard clip; guard ENTRY, not a held guard, and NOT a prefight intro).
- guard-sword => ual2-guard-sword | Sword_Block | frames 0-29 | verified-direct-preview | previews/b4-ual2-Sword_Block.png (sword prop absent; guard arm pose only).
- All three guard-family clips: retarget_status = pending.

## System state

- Boot btime (/proc/stat): 1795858388.
- Disk: /home/hatch 150G total, 113G used, 36G available (76 pct used); /tmp tmpfs 512M total, 35M used, 478M available (7 pct used).
- Live Pages https://mhvnsnt.github.io/Mochiichao-Diamond-Version-2d-fresh-start/ : HTTP 404, 9,115 B, md5 1eb970ce5a18bec7165f016df8238566, checked firsthand this run.

## Guardrails kept

- Local-staging-only: no GitHub push, no PR, no repo writes, no git commits, no deletions, no overwrites. wiring-manifest.json, INVENTORY.md, wiring-loader.ts untouched (upstream 0 changed, so verification-batch land with NO manifest change). No repo was touched.
- No Tekken-derived or unclear-origin material pulled/wired/staged for public push; CMU/open or Quaternius CC0 motion only, local staging only. No new file pulled this run (0 new files).
- New files this run: hidden_files/probe-run0510-2771-hidden.txt, /tmp/probe-run0510-2771-tmp.txt, hidden_files/bulk-run0510-2771-5500.txt, /tmp/run0510-2771-pages.html, fetch_upstream_2771_run0510_land.py, hidden_files/wh_batch2771_run0510_fresh_upstream.json, hidden_files/wh_batch2771_run0510_loader_check.mts, hidden_files/wh_batch2771_run0510_loader_check.log, and this land file.

## Next

- Next batch: 2772 WALK (rotation WALK -> RUN -> DANCE -> GUARD).
- Owed (with counts): retarget 0/128 = 0 pct (firsthand verified this run: 128/128 pending); pending_not_wired 3 (intro, attack-kick from 143_24, A_TPose) held with documented reasons (firsthand verified); walk frames 15/50 = 30 pct (sprite lane owed, carried from run brief, not re-measured in this wiring lane); title second shots 0/10 = 0 pct (title lane owed, carried from run brief); Pages still 404 (9,115 B not-found page, firsthand verified this run) — live deploy/playtest not claimed; PR #428 and PR #429 still pending Mars (carried from run brief, not re-verified via API in this local-only run).

## Self-verification (appended after first write)

- First-write size: 13329 B
- First-write md5: f2dbc2b2d4539d38bcebbf8c4b15d422
- First-write lines: 86
- Lane-home BATCH count before: BATCH-*.md 2644; *-SUMMARY.md 2640; *-LAND-SUMMARY.md 224
- Lane-home BATCH count after (with this file): BATCH-*.md 2645; *-SUMMARY.md 2641; *-LAND-SUMMARY.md 225
- Verify: stat/md5sum on this file after append (final on-disk values reported to parent).
