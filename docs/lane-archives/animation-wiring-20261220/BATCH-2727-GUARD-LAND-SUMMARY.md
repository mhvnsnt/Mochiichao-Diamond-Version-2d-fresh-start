# BATCH 2727 GUARD — LAND SUMMARY

Verdict: LANDED (verification batch, no manifest change — upstream 0 changed)

- Batch: 2727 GUARD
- Run: 2026-11-28 01:57 CST animation-wiring scheduled run (worker session, firsthand only)
- Rotation: WALK -> RUN -> DANCE -> GUARD. Previous 2726 DANCE landed (parallel 01:55 worker, verified firsthand by this run, not re-landed); this 2727 GUARD; next 2728 WALK.
- Scope: LOCAL-STAGING-ONLY. No GitHub push, no PR, no work-clone git changes, no src/assets changes, no repo writes, no deletions, no overwrites. Every file written is new with a 2727/run2727-distinct name (plus animw2726chk check files for the 2726 verification).

## Duplicate guard

- Checked lane home, goal hidden_files, /tmp, home root ~/ for BATCH-2727* before any 2727 write and re-checked immediately before writing this land file.
- Result both times: no BATCH-2727* file existed (No such file or directory, all four locations). No duplicate; land proceeded.
- Lane-home BATCH counts before this land file: BATCH-*.md 2596; *-SUMMARY.md 2592; *-LAND-SUMMARY.md 180. After: see self-verification block.
- Note: BATCH-2726-DANCE-LAND-SUMMARY.md appeared in lane home during this run's opening checks (parallel 01:55 worker landed it at 07:57 UTC). This run verified it firsthand and did NOT re-land 2726; it proceeded to 2727 GUARD instead, matching the 01:47 precedent (verify parallel land + land next).

## Gate probes (this run's own series)

- hidden_files animw2727-run2727a.txt: create rc=0, append1 rc=0, append2 rc=0; 50 B, md5 06f74edeec58236adeeb5c8c3dd00268; tail verified (create/append1/append2 lines).
- /tmp animw2727-run2727b.txt: create rc=0, append1 rc=0, append2 rc=0; 50 B, md5 547f6ffe2772c4a393484641084e0436; tail verified.
- hidden_files animw2727-bulk-run2727.txt: 5,500 B bulk rc=0, md5 23350b3ee6f02028c2d68babc7aa78b9.
- Gate: FULL-OK (both paths writable, appends and bulk landed). All probe writes used printf with text as argument.
- 2726-verification probes (separate series, same run): hidden_files animw2726chk-0157a.txt 50 B md5 97a8969d83b2065116aef420cf4d0604; /tmp animw2726chk-0157b.txt 50 B md5 aa283687359a9bccfaac81efa1b96c86; hidden_files animw2726chk-bulk-0157.txt 5,500 B md5 23350b3ee6f02028c2d68babc7aa78b9; all creates/appends rc=0, tails verified.

## Previous-batch verification (firsthand stat/md5sum, not re-landed)

- BATCH-2726-DANCE-LAND-SUMMARY.md: 9,977 B, 91 lines, md5 d2c5771b56dba415f08a2b3697c7b982, mtime 2026-11-28 07:57 UTC. Read in full by this run; its upstream (9,200 B md5 624099ff, 0/62 changed), loader (128 clips, 88/88 both slots, dance => cmu-dance-lambada), and manifest (158,555 B md5 5fea771b) claims all match this run's independent checks.
- BATCH-2723-GUARD-LAND-SUMMARY.md (previous GUARD): 12,820 B, 103 lines, md5 a03a50e3f71ea5eb9a3cf8452528bed7, mtime 2026-11-28 07:47 UTC.

## Upstream re-verification (fresh fetch this run)

- Proved GitHub access first with the connector helper harmless read (github_api.py me returned login mhvnsnt, rc=0).
- Created fetch_upstream_2727_run2727_land.py (2,549 B, md5 cdc7306a564b1b5f868fcca4a5dc4ef3, lane home) adapted from fetch_upstream_2726_run2726_land.py: same 6 candidate dirs, same custom.github-api route (dynamic_credentials add_surrogate_to_request, api.github.com only, no redirects); docstring/dest updated to 2727 GUARD, dest wh_batch2727_run2727_fresh_upstream.json in hidden_files.
- Ran it fresh, rc=0. Output wh_batch2727_run2727_fresh_upstream.json: 9,200 B, md5 624099ffcbf609e540dd7239aad7c87d.
- Per-dir counts (6 dirs, 62 entries total): AshLane-prototype/public/motion/ual 5; cape-jones/3d-assets/animation/mocap-cmu 15; cape-jones/3d-assets/animation/mocap-sit 2; western-heart/anims/show/cape-jones 13; western-heart/assets/free-pull-1/cmu-mocap/fighting 16; western-heart/game/assets/anim/oss/community 11.
- Byte-diff vs 2726 baseline (wh_batch2726_run2726_fresh_upstream.json, 9,200 B, md5 624099ffcbf609e540dd7239aad7c87d): cmp identical, cmp rc=0. Changed: 0/62 = 0 percent. No new candidate file; nothing to wire or pull this run.
- Main heads as observed by this fetch: western-heart 54cf05f4e1ecdbaf76aad15b01f2139627a2ee8a (2026-11-27T22:08:24Z, Merge PR #1868); fresh-start 2f544714362d992a42947d9c76692859148ce281 (2026-11-27T16:06:59Z, Merge PR #431).
- Pages https://mhvnsnt.github.io/Mochiichao-Diamond-Version-2d-fresh-start/ : HTTP 404, 9,115 B (GitHub Pages Site not found), curl rc=0. Saved /tmp/wh_pages2727.html md5 1eb970ce5a18bec7165f016df8238566. Pages still 404 — not a pass; recorded plainly.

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
- Loader check: created wh_batch2727_run2727_loader_check.mts (1,563 B, md5 118cb4dd186c4b9c0da2ddf9675de16e) and ran with Node against wiring-loader.ts, rc=0. Log wh_batch2727_run2727_loader_check.log: 5,250 B, md5 7599eda6318a72337abb1aef60c3c4e4. Note: the check list repeats "guard" once (harmless duplicate line in the log) and the family-exhaustive comment still reads DANCE from the copied template; the executed filter is /guard/i and the log output is correct.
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
- Disk: /home/hatch 150G total, 113G used, 36G available (76 percent used); /tmp tmpfs 512M total, 21M used, 492M available (5 percent used).
- Live Pages https://mhvnsnt.github.io/Mochiichao-Diamond-Version-2d-fresh-start/ : HTTP 404, 9,115 B, checked firsthand this run.

## Guardrails kept

- Local-staging-only: no GitHub push, no PR, no work-clone git changes, no src/assets changes, no repo writes, no deletions, no overwrites. wiring-manifest.json, INVENTORY.md, RETARGET-NOTES.md, wiring-loader.ts untouched (upstream 0 changed, so verification-batch land with NO manifest change). sprites-bake/rigged/ not read or touched.
- No Tekken-derived or unclear-origin material pulled/wired/staged for public push; CMU/open or Quaternius CC0 motion only, local staging only. No new file pulled this run (0 new files).
- New files this run: hidden_files/animw2726chk-0157a.txt, /tmp/animw2726chk-0157b.txt, hidden_files/animw2726chk-bulk-0157.txt, hidden_files/animw2727-run2727a.txt, /tmp/animw2727-run2727b.txt, hidden_files/animw2727-bulk-run2727.txt, fetch_upstream_2727_run2727_land.py, hidden_files/wh_batch2727_run2727_fresh_upstream.json, wh_batch2727_run2727_loader_check.mts, wh_batch2727_run2727_loader_check.log, /tmp/wh_pages2727.html, and this land file.

## Next

- Next batch: 2728 WALK (rotation WALK -> RUN -> DANCE -> GUARD).
- Owed (unchanged, with counts): retarget 0/128 = 0 percent; pending_not_wired 3 (intro, attack-kick from 143_24, A_TPose) held with documented reasons; Pages still 404 (9,115 B not-found page) — live deploy/playtest not claimed.

## Self-verification (appended after first write)

- First-write size: 10861 B
- First-write md5: 46bfa71d5099acb516b31a445cc80cfa
- First-write lines: 87
- Lane-home BATCH count before: BATCH-*.md 2596; *-SUMMARY.md 2592; *-LAND-SUMMARY.md 180
- Lane-home BATCH count after (with this file): BATCH-*.md 2597; *-SUMMARY.md 2593; *-LAND-SUMMARY.md 181
- Verify: stat/md5sum on this file after append (final on-disk values reported to parent).
