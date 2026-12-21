# BATCH 2731 GUARD — LAND SUMMARY

Verdict: LANDED (verification batch, no manifest change — upstream 0 changed)

- Batch: 2731 GUARD
- Run: 2026-11-28 02:10 CST animation-wiring scheduled run (worker session, firsthand only)
- Rotation: WALK -> RUN -> DANCE -> GUARD. Previous 2730 DANCE landed by the parallel 02:07 animation-wiring run (verified firsthand by this run, not re-landed); this 2731 GUARD; next 2732 WALK.
- Scope: LOCAL-STAGING-ONLY. No GitHub push, no PR, no work-clone git changes, no src/assets changes, no repo writes, no deletions, no overwrites. Every file written is new with a 2731/run0210-distinct name.

## Duplicate guard

- Checked lane home, goal hidden_files, /tmp, home root ~/ for BATCH-2731* land files before any 2731 write and re-checked immediately before writing this land file.
- Result both times: no BATCH-2731* land file existed in lane home (No such file or directory); hidden_files held only parent-bulk-2731.txt / parent-probe-2731a.txt and home root only parent-probe-2731b.txt (2026-11-22 probes, not land files, left untouched); /tmp held no 2731 file. No duplicate; land proceeded.
- Lane-home BATCH counts before this land file: BATCH-*.md 2600; *-SUMMARY.md 2596; *-LAND-SUMMARY.md 184. After: see self-verification block.

## Gate probes (this run's own series run2731)

- hidden_files run2731-gate-a.txt: create rc=0, append1 rc=0, append2 rc=0; 83 B, md5 ce9512eb9eac7235a3263ebc7aab60b5; tail verified (create/append1/append2 lines).
- /tmp run2731-gate-a.txt: create rc=0, append1 rc=0, append2 rc=0; 74 B, md5 3a32963e20b0f4e94b38d5d04449c51b; tail verified.
- hidden_files run2731-bulk.txt: 5,500 B bulk rc=0, md5 23350b3ee6f02028c2d68babc7aa78b9.
- Gate: FULL-OK (both paths writable, appends and bulk landed). All probe writes used printf with text as argument.

## Previous-batch verification (firsthand stat/md5sum, read in full, not re-landed)

- BATCH-2730-DANCE-LAND-SUMMARY.md: 10,912 B, 92 lines, md5 6e181b512830a73860a0cc69a6a1b82c, mtime 2026-11-28 08:09:44 UTC. Read in full by this run; its upstream (9,200 B md5 624099ff, 0/62 changed), loader (128 clips, 88/88 both slots, dance => cmu-dance-lambada), manifest (158,555 B md5 5fea771b), and Pages (HTTP 404, 9,115 B md5 1eb970ce) claims all match this run's independent checks.
- BATCH-2727-GUARD-LAND-SUMMARY.md (previous GUARD): 11,253 B, 94 lines, md5 e08791966b7f82cb8ad89b99504b1341, mtime 2026-11-28 07:59:06 UTC. Read in full by this run; its guard mapping and eye-check claims match this run's firsthand re-verification below.

## Upstream re-verification (fresh fetch this run)

- Proved GitHub access first with the connector helper harmless read (github_api.py me returned login mhvnsnt, rc=0).
- Created fetch_upstream_2731_run0210_land.py (2,550 B, md5 5832cbd084b19fa14ac5f43d19df1de1, lane home) adapted from fetch_upstream_2730_run0207_animw.py: same 6 candidate dirs, same custom.github-api route (dynamic_credentials add_surrogate_to_request, api.github.com only, no redirects); docstring/dest updated to 2731 GUARD, dest wh_batch2731_run0210_fresh_upstream.json in hidden_files.
- Ran it fresh, rc=0. Output wh_batch2731_run0210_fresh_upstream.json: 9,200 B, md5 624099ffcbf609e540dd7239aad7c87d.
- Per-dir counts (6 dirs, 62 entries total): AshLane-prototype/public/motion/ual 5; cape-jones/3d-assets/animation/mocap-cmu 15; cape-jones/3d-assets/animation/mocap-sit 2; western-heart/anims/show/cape-jones 13; western-heart/assets/free-pull-1/cmu-mocap/fighting 16; western-heart/game/assets/anim/oss/community 11.
- Byte-diff vs 2730 baseline (wh_batch2730_run0207_fresh_upstream.json, 9,200 B, md5 624099ffcbf609e540dd7239aad7c87d): cmp identical, cmp rc=0. Changed: 0/62 = 0 percent. No new candidate file; nothing to wire or pull this run.
- Main heads as observed by this fetch: western-heart 54cf05f4e1ecdbaf76aad15b01f2139627a2ee8a (2026-11-27T22:08:24Z, Merge PR #1868); fresh-start 2f544714362d992a42947d9c76692859148ce281 (2026-11-27T16:06:59Z, Merge PR #431).
- Pages https://mhvnsnt.github.io/Mochiichao-Diamond-Version-2d-fresh-start/ : HTTP 404, 9,115 B (GitHub Pages Site not found), curl rc=0. Saved /tmp/wh_pages2731.html md5 1eb970ce5a18bec7165f016df8238566. Pages still 404 — not a pass; recorded plainly.

## Manifest + loader (read-only except new check files)

- wiring-manifest.json: 158,555 B, md5 5fea771be977af36996052af5091355d, mtime 2026-11-24 06:12:26 UTC. NOT edited this run (upstream 0 changed, so verification batch with NO manifest change).
- INVENTORY.md: 64,015 B, md5 a34f1491b0711723af27593d4d720659, mtime 2026-11-21 19:09:55 UTC.
- wiring-loader.ts: 10,850 B, md5 e0f9940cc2ec8c0958dcc8f4378d37a9. NOT edited.
- Clips wired: 128. Distinct clip actions: 88. Action vocabulary (manifest field): 84 entries.
- Verification mix: verified-direct-preview 111, verified-joint-render 10, partial-direct-preview 5, verified-fk-stick-render 2 (111+10+5+2 = 128).
- Staged missing: 0/128. Previews missing: 0/128 (firsthand existence check).
- pending_not_wired: 3 — intro; attack-kick (from 143_24); A_TPose. All correctly resolve to null with documented reasons (no intro-distinct segment exists; 143_24 is wired as attack-knee, no clean kick apex; A_TPose is a bind pose, never an action). No segment invented.
- Retarget: 0/128 = 0 percent (all 128 clips retarget_status pending; retarget_pending_creatures: dorowani NOT wired, gabu NOT wired — humanoid clips are retarget-pending until skeleton match + creature-rig render proof).
- Wiring completeness: upstream candidates wired 62/62 = 100 percent; clips 128; actions resolving per slot 88/88 = 100 percent (both slots, see loader sweep); pending 3 held with reasons; retarget 0/128 = 0 percent (owed, not claimed).
- Loader check: created wh_batch2731_run0210_loader_check.mts (1,572 B, md5 c7c191ef4eaa856eb7607aeb7fc7717c) and ran with Node against wiring-loader.ts, rc=0. Log wh_batch2731_run0210_loader_check.log: 5,287 B, 23 lines, md5 8000f033dc059e779e45f09751abb217 (in goal hidden_files). Note: the check list repeats "guard" once (harmless duplicate line in the log); the executed filter is /guard/i and the log output is correct.
- Loader sweep: clips 128; human-player actions 88 resolve 88/88; human-npc actions 88 resolve 88/88.
- GUARD-family resolutions: guard => cmu-guard-13-17 | 13_17 (Boxing) TRIMMED guard hold | frames 3176-3296 TRIM (preview 3236) | verified-direct-preview | previews/b2-guard-1317-3236.png (loader first-resolved for guard). guard-sword => ual2-guard-sword | Sword_Block | frames 0-29 | verified-direct-preview | previews/b4-ual2-Sword_Block.png. Guard-family actions in clips: guard, guard-sword (2 actions, 3 clips total including quat-guard-enter as second guard clip).
- Pending resolutions: intro => null, attack-kick (from 143_24) => null, A_TPose => null — each with its pendingReason as documented in the manifest.

## Eye-check GUARD family (firsthand, no new previews rendered)

- previews/b2-guard-1317-3236.png: 343,278 B, md5 572dbcce1e9e95ced921fd38a9800822. Shows a grey stick/joint skeleton in a wide staggered stance, both forearms raised up in front of the upper body. Clear held boxing guard, distinct from idle/walk. Matches cmu-guard-13-17 record (TRIM 3176-3296, preview 3236). PASS.
- previews/b3-quat-Punch_Enter.png: 380,967 B, md5 6300c69db666290eca34df1d2aceaf60. Shows a gold articulated mannequin with both white-gloved fists held up tight in front of the face, elbows tucked, legs in a stepping stance. Clear guard-entry pose. Matches quat-guard-enter Punch_Enter record (frames 0-20). PASS.
- previews/b4-ual2-Sword_Block.png: 390,012 B, md5 808c2ceb8b5c385dcfcf5b7d5c44119b. Shows the gold mannequin in a low stance with knees bent, right arm reaching forward-down with a clenched fist, left arm back. Reads as a sword-block stance; no sword prop is visible, guard arm pose only. Matches ual2-guard-sword Sword_Block record (frames 0-29). PASS.
- Eye-check: 3/3 = 100 percent PASS.

## GUARD mapping (from wiring-manifest.json, verified firsthand)

- guard => cmu-guard-13-17 | 13_17 (Boxing) TRIMMED guard hold | frames 3176-3296 TRIM (preview 3236) | verified-direct-preview | previews/b2-guard-1317-3236.png (loader first-resolved for guard). WARNING: TRIM, NOT WHOLE FILE — low-motion window 3176-3296 only; the whole 13_17 file is a boxing sequence and must NOT be used as guard.
- guard => quat-guard-enter | Punch_Enter | frames 0-20 | verified-direct-preview | previews/b3-quat-Punch_Enter.png (second guard clip; guard ENTRY, not a held guard, and NOT a prefight intro).
- guard-sword => ual2-guard-sword | Sword_Block | frames 0-29 | verified-direct-preview | previews/b4-ual2-Sword_Block.png (sword prop absent; guard arm pose only).
- All three guard-family clips: retarget_status = pending.

## System state

- Boot btime (/proc/stat): 1795851032.
- Disk: /home/hatch 150G total, 113G used, 36G available (76 percent used); /tmp tmpfs 512M total, 26M used, 487M available (5 percent used).
- Live Pages https://mhvnsnt.github.io/Mochiichao-Diamond-Version-2d-fresh-start/ : HTTP 404, 9,115 B, checked firsthand this run.

## Guardrails kept

- Local-staging-only: no GitHub push, no PR, no work-clone git changes, no src/assets changes, no repo writes, no deletions, no overwrites. wiring-manifest.json, INVENTORY.md, RETARGET-NOTES.md, wiring-loader.ts untouched (upstream 0 changed, so verification-batch land with NO manifest change). sprites-bake/rigged/ not read or touched.
- No Tekken-derived or unclear-origin material pulled/wired/staged for public push; CMU/open or Quaternius CC0 motion only, local staging only. No new file pulled this run (0 new files).
- New files this run: hidden_files/run2731-gate-a.txt, /tmp/run2731-gate-a.txt, hidden_files/run2731-bulk.txt, fetch_upstream_2731_run0210_land.py, hidden_files/wh_batch2731_run0210_fresh_upstream.json, wh_batch2731_run0210_loader_check.mts, hidden_files/wh_batch2731_run0210_loader_check.log, /tmp/wh_pages2731.html, and this land file.

## Next

- Next batch: 2732 WALK (rotation WALK -> RUN -> DANCE -> GUARD).
- Owed (unchanged, with counts): retarget 0/128 = 0 percent; pending_not_wired 3 (intro, attack-kick from 143_24, A_TPose) held with documented reasons; Pages still 404 (9,115 B not-found page) — live deploy/playtest not claimed.

## Self-verification (appended after first write)

- First-write size: 10343 B
- First-write md5: 1b1c5053f652e9b986d3def650a1947e
- First-write lines: 83
- Lane-home BATCH count before: BATCH-*.md 2600; *-SUMMARY.md 2596; *-LAND-SUMMARY.md 184
- Lane-home BATCH count after (with this file): BATCH-*.md 2601; *-SUMMARY.md 2597; *-LAND-SUMMARY.md 185
- Verify: stat/md5sum on this file after append (final on-disk values reported to parent).
