# BATCH 2724 WALK — LAND SUMMARY

Verdict: LANDED (verification batch, no manifest change — upstream 0 changed)

- Batch: 2724 WALK
- Run: 2026-11-28 01:47 CST scheduled run (mochiichao-animation-wiring-continue, worker session, firsthand only)
- Rotation: WALK -> RUN -> DANCE -> GUARD. Previous 2723 GUARD landed; this 2724 WALK; next 2725 RUN.
- Scope: LOCAL-STAGING-ONLY. No GitHub push, no PR, no work-clone git changes, no src/assets changes, no repo writes, no deletions, no overwrites. Every file written is new with a 2724/walk2724w0147-distinct name.
- Note on 2723: BATCH-2723-GUARD-LAND-SUMMARY.md (12,820 B, md5 a03a50e3f71ea5eb9a3cf8452528bed7, mtime 2026-11-28 07:47:53 UTC) was landed by the parallel 01:45 CST worker during this run and was verified firsthand by this session (gate, upstream, manifest, loader, GUARD eye-check all corroborated) — not re-landed, not overwritten.

## Duplicate guard

- Checked lane home, goal hidden_files, /tmp, home root ~/ for BATCH-2724* before any 2724 write and re-checked immediately before writing this land file.
- Result both times: no BATCH-2724* file existed (No such file or directory, all four locations). No duplicate; land proceeded.
- Lane-home BATCH counts before this land file: BATCH-*.md 2593; BATCH-*-SUMMARY.md 2588; BATCH-*-LAND-SUMMARY.md 177. After: see self-verification block.

## Gate probes (this run's own series)

- hidden_files animw2724-walk2724w0147a.txt: create rc=0, append1 rc=0, append2 rc=0; 116 B, md5 659062123e6ad7862bce122eb02a51c4; tail verified (create/append1/append2 lines).
- /tmp animw2724-walk2724w0147b.txt: create rc=0, append1 rc=0, append2 rc=0; 116 B, md5 8e4e48c5a785555e285a5f60ab88e4a7; tail verified.
- hidden_files animw2724-bulk-walk2724w0147.txt: 5,500 B bulk rc=0, md5 ec367ebc6c3731878afb1fc1ddd5051a.
- Gate: FULL-OK (both paths writable, appends and bulk landed). All writes used printf with text as argument.
- This run also ran 2723 gate probes animw2723-guard2723w0147a/b (119 B each, md5 82ed7d61b3f71c1fdf1d516f5a282a4d / a0189215ce033959c87c7f761ada3f34) + bulk 5,500 B md5 95a17d22ee815da1cf67d18d3439f116 — FULL-OK.

## Previous-batch verification (firsthand stat/md5sum, not re-landed)

- BATCH-2723-GUARD-LAND-SUMMARY.md: 12,820 B, md5 a03a50e3f71ea5eb9a3cf8452528bed7, 103 lines, mtime 2026-11-28 07:47:53 UTC.
- BATCH-2722-DANCE-LAND-SUMMARY.md: 9,057 B, md5 67f5b3d60a3db02f17448762b2303a00, mtime 2026-11-28 07:43:14 UTC.
- BATCH-2720-WALK-LAND-SUMMARY.md (previous WALK): 7,798 B, md5 b362d97cf6645aa5a8cb48cd9aef08d6, mtime 2026-11-28 07:34:48 UTC.

## Upstream re-verification (fresh fetch this run)

- Proved GitHub access first with the connector helper harmless read (github_api.py me returned login mhvnsnt, rc=0).
- Created fetch_upstream_2724_w0147_land.py (2,540 B, md5 51295fa2a4317cc3093f9bc45ba573f4, lane home) adapted from fetch_upstream_2723_w0147_land.py: same 6 candidate dirs, same custom.github-api route (dynamic_credentials add_surrogate_to_request, api.github.com only, no redirects); docstring updated to 2724 WALK, dest wh_batch2724_w0147_fresh_upstream.json in hidden_files.
- Ran it fresh, rc=0. Output wh_batch2724_w0147_fresh_upstream.json: 9,200 B, md5 624099ffcbf609e540dd7239aad7c87d.
- Per-dir counts (6 dirs, 62 entries total): AshLane-prototype/public/motion/ual 5; cape-jones/3d-assets/animation/mocap-cmu 15; cape-jones/3d-assets/animation/mocap-sit 2; western-heart/anims/show/cape-jones 13; western-heart/assets/free-pull-1/cmu-mocap/fighting 16; western-heart/game/assets/anim/oss/community 11.
- Byte-diff vs 2723 baseline (wh_batch2723_w0147_fresh_upstream.json, 9,200 B, md5 624099ffcbf609e540dd7239aad7c87d): cmp identical. Changed: 0/62 = 0 percent. No new candidate file; nothing to wire or pull this run.
- Main heads as observed by this fetch: western-heart 54cf05f4e1ecdbaf76aad15b01f2139627a2ee8a (2026-11-27T22:08:24Z, Merge PR #1868); fresh-start 2f544714362d992a42947d9c76692859148ce281 (2026-11-27T16:06:59Z, Merge PR #431).
- Pages https://mhvnsnt.github.io/Mochiichao-Diamond-Version-2d-fresh-start/ : HTTP 404, 9,115 B (GitHub Pages Site not found), curl rc=0. Saved /tmp/pages2724-walk2724w0147.html md5 1eb970ce5a18bec7165f016df8238566. Pages still 404 — not a pass; recorded plainly.

## Manifest + loader (read-only except new check files)

- wiring-manifest.json: 158,555 B, md5 5fea771be977af36996052af5091355d, mtime 2026-11-24 06:12:26 UTC. NOT edited this run (upstream 0 changed, so verification batch with NO manifest change).
- INVENTORY.md: 64,015 B, md5 a34f1491b0711723af27593d4d720659, mtime 2026-11-21 19:09:55 UTC.
- Clips wired: 128. Distinct actions: 88. Action vocabulary (manifest field): 84 entries.
- Verification mix: verified-direct-preview 111, verified-joint-render 10, partial-direct-preview 5, verified-fk-stick-render 2 (111+10+5+2 = 128).
- Staged missing: 0. Previews missing: 0.
- pending_not_wired: 3 — intro; attack-kick (from 143_24); A_TPose. All correctly resolve to null with documented reasons (no intro-distinct segment exists; 143_24 is wired as attack-knee, no clean kick apex; A_TPose is a bind pose, never an action).
- Retarget: 0/128 = 0 percent (retarget_pending_creatures: dorowani NOT wired, gabu NOT wired — humanoid clips are retarget-pending until skeleton match + creature-rig render proof).
- Wiring completeness: upstream candidates wired 62/62 = 100 percent; clips 128; actions resolving per slot 88/88 = 100 percent (both slots, see loader sweep); pending 3 held with reasons; retarget 0/128 = 0 percent (owed, not claimed).
- Loader check: created wh_batch2724_w0147_loader_check.mts (1,118 B, md5 8cd77d439f8edab6cf11dd9bd2608c78, adapted from 2723 w0147) and ran with Node against wiring-loader.ts, rc=0. Log wh_batch2724_w0147_loader_check.log: 5,172 B, md5 848f6b673187b89c8b9a2726c7e13fda.
- Loader sweep: clips 128; human-player actions 88 resolve 88/88; human-npc actions 88 resolve 88/88.
- Walk resolution: walk => quat-walk | Walk_Loop | frames 0-32 | verified-direct-preview | previews/walk.png. Walk-formal => quat-walk-formal | Walk_Formal_Loop | frames 0-32 | previews/b3-quat-Walk_Formal_Loop.png. Walk-carry => ual2-walk-carry | Walk_Carry_Loop | frames 0-48 | previews/b4-ual2-Walk_Carry_Loop.png. Walk-zombie => ual2-walk-zombie | Zombie_Walk_Fwd_Loop | frames 0-32 | previews/b4-ual2-Zombie_Walk_Fwd_Loop.png.
- Pending resolutions: intro => null, attack-kick (from 143_24) => null, A_TPose => null — each with its pendingReason as documented in the manifest. No segment invented.

## Eye-check WALK family (firsthand, no new previews rendered)

- previews/b5-walk-0201-173-side.png: 319,455 B, md5 c467137825e49f00278b72c3183fd784, 640x640 RGBA. Shows a grey side-view stick figure mid-stride, one leg forward bent and the other trailing, on a grey floor against a dark background. Matches cj-walk-02-01 record (frames 1-344). PASS.
- previews/b5-walk-0701-159-side.png: 325,027 B, md5 1f582443b0547a2d1665bd8c46e70c28, 640x640 RGBA. Shows a grey side-view stick figure mid-stride, front leg extended forward-down and rear leg back. Matches cj-walk-07-01 record (frames 1-317). PASS.
- previews/walk.png: 378,836 B, md5 2cadfb9aca0e68e8d3acdf7b2654cd9b, 640x640 RGBA. Shows a gold mannequin mid-walk, left leg forward, right leg trailing, arms at sides. Matches quat-walk Walk_Loop record (frames 0-32). PASS.
- Eye-check: 3/3 = 100 percent PASS.
- This run also eye-checked the GUARD family for the 2723 verification: b2-guard-1317-3236.png (343,278 B, md5 572dbcce1e9e95ced921fd38a9800822), b3-quat-Punch_Enter.png (380,967 B, md5 6300c69db666290eca34df1d2aceaf60), b4-ual2-Sword_Block.png (390,012 B, md5 808c2ceb8b5c385dcfcf5b7d5c44119b) — 3/3 PASS, corroborating the 2723 land file.

## WALK mapping (from wiring-manifest.json, verified firsthand)

- walk => quat-walk | Walk_Loop | frames 0-32 | verified-direct-preview | previews/walk.png.
- walk => cj-walk-02-01 | 02_01 (cape-jones motion) | frames 1-344 | verified-direct-preview | previews/b5-walk-0201-173-side.png.
- walk => cj-walk-07-01 | 07_01 (cape-jones motion) | frames 1-317 | verified-direct-preview | previews/b5-walk-0701-159-side.png.
- walk-formal => quat-walk-formal | Walk_Formal_Loop | frames 0-32 | verified-direct-preview | previews/b3-quat-Walk_Formal_Loop.png.
- walk-carry => ual2-walk-carry | Walk_Carry_Loop | frames 0-48 | verified-direct-preview | previews/b4-ual2-Walk_Carry_Loop.png.
- walk-zombie => ual2-walk-zombie | Zombie_Walk_Fwd_Loop | frames 0-32 | verified-direct-preview | previews/b4-ual2-Zombie_Walk_Fwd_Loop.png.
- crouch-walk => quat-crouch-walk | Crouch_Fwd_Loop | frames 0-48 | verified-direct-preview | previews/b3-quat-Crouch_Fwd_Loop.png.

## System state

- Boot btime (/proc/stat): 1795851032.
- Disk: /home/hatch 150G total, 113G used, 36G available (76 percent used); /tmp tmpfs 512M total, 8.9M used, 504M available (2 percent used).
- Live Pages https://mhvnsnt.github.io/Mochiichao-Diamond-Version-2d-fresh-start/ : HTTP 404, checked firsthand this run.

## Guardrails kept

- Local-staging-only: no GitHub push, no PR, no work-clone git changes, no src/assets changes, no repo writes, no deletions, no overwrites. wiring-manifest.json untouched (upstream 0 changed, so verification-batch land with NO manifest change).
- Anything Tekken-derived or of unclear commercial origin stays local-only and was not staged for any public-repo push; no such file was pulled this run (0 new files pulled).
- New files this run: animw2723-guard2723w0147a.txt, animw2723-guard2723w0147b.txt, animw2723-bulk-guard2723w0147.txt, fetch_upstream_2723_w0147_land.py, wh_batch2723_w0147_fresh_upstream.json, wh_batch2723_w0147_loader_check.mts, wh_batch2723_w0147_loader_check.log, /tmp/pages2723-guard2723w0147.html, animw2724-walk2724w0147a.txt, animw2724-walk2724w0147b.txt, animw2724-bulk-walk2724w0147.txt, fetch_upstream_2724_w0147_land.py, wh_batch2724_w0147_fresh_upstream.json, wh_batch2724_w0147_loader_check.mts, wh_batch2724_w0147_loader_check.log, /tmp/pages2724-walk2724w0147.html, and this land file.

## Next

- Next batch: 2725 RUN (rotation WALK -> RUN -> DANCE -> GUARD).
- Owed (unchanged, with counts): retarget 0/128 = 0 percent; pending_not_wired 3 (intro, attack-kick from 143_24, A_TPose) held with documented reasons; Pages still 404 (9,115 B not-found page) — live deploy/playtest not claimed.

## Self-verification (appended after first write)

- First-write size: 10406 B
- First-write md5: ac258faafcc3009248dce523e0982b00
- First-write lines: 90
- Lane-home BATCH count before: BATCH-*.md 2593; BATCH-*-SUMMARY.md 2588; BATCH-*-LAND-SUMMARY.md 177
- Lane-home BATCH count after (with this file): BATCH-*.md 2594; BATCH-*-SUMMARY.md 2589; BATCH-*-LAND-SUMMARY.md 178
- Verify: stat/md5sum on this file after append (final on-disk values reported to parent).
