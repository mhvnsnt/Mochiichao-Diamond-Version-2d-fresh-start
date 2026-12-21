# BATCH 2719 GUARD — LAND SUMMARY

Verdict: LANDED (verification batch, no manifest change — upstream 0 changed)

- Batch: 2719 GUARD
- Run: 2026-11-28 01:27 CST scheduled run; worker verification 2026-11-28 01:28 CST (07:28 UTC)
- Lane home: ~/workspace/mochiichao-work/western-heart-anims/
- Goal hidden_files: ~/workspace/goals/mochiichao-fresh-start-repo/hidden_files/
- Rotation: WALK -> RUN -> DANCE -> GUARD repeating. Previous 2718 DANCE landed; this 2719 GUARD; next 2720 WALK.
- Scope: LOCAL-STAGING-ONLY. No GitHub push, no PR, no work-clone git changes, no src/assets changes, no repo writes, no deletions, no overwrites. Every file written is new with a 2719/guard2719-distinct name.

## Duplicate guard

- Checked lane home, goal hidden_files, /tmp, and home root ~/ for BATCH-2719* before any write and re-checked immediately before writing this land file.
- Result both times: no BATCH-2719* file existed (ls rc=2, No such file or directory, all four locations). No duplicate; land proceeded.
- Lane-home BATCH count before this land file: BATCH-*.md 2588; BATCH-*-SUMMARY.md 2583; BATCH-*-LAND-SUMMARY.md 172. After: see self-verification block.

## Gate probes (this run's own series)

- hidden_files parent-probe-2719-guard2719a.txt: create rc=0, append1 rc=0, append2 rc=0; 53 B, md5 fd0f24d65075fc804919da5fb075a2d7; tail verified (gate2719a create/append1/append2).
- /tmp parent-probe-2719-guard2719b.txt: create rc=0, append1 rc=0, append2 rc=0; 53 B, md5 d884fa37a5a046bd2e06f783e96769a2; tail verified.
- hidden_files parent-bulk-2719-guard2719.txt: 5,500 B bulk rc=0, md5 23350b3ee6f02028c2d68babc7aa78b9.
- Gate: FULL-OK (both paths writable, appends and bulk landed).

## Previous-batch verification (firsthand stat/md5sum, not re-landed)

- BATCH-2718-DANCE-LAND-SUMMARY.md: 8,671 B, md5 6fffdb16d116fce9849ea05d7cf6101d, 87 lines, mtime 2026-11-28 07:22:49 UTC.
- BATCH-2717-RUN-LAND-SUMMARY.md: 8,066 B, md5 9318bb7244d83edcd1a2092c1ce1ec55, 85 lines, mtime 2026-11-28 07:18:21 UTC.
- BATCH-2715-GUARD-LAND-SUMMARY.md (previous GUARD): 8,817 B, md5 fd7eefb46b09d900a2cb7e319f9b63fc, 89 lines, mtime 2026-11-28 07:08:10 UTC.

## Upstream re-verification (fresh fetch this run)

- Proved GitHub access first with the connector helper harmless read (github_api.py me returned login mhvnsnt).
- Created fetch_upstream_2719_land.py (2,543 B, md5 509097400677e88154c20cf65b5e40bf) adapted from fetch_upstream_2718_land.py: same 6 candidate dirs, same custom.github-api route (dynamic_credentials add_surrogate_to_request, api.github.com only, no redirects); docstring updated to 2719 GUARD, dest wh_batch2719_worker_fresh_upstream.json.
- Ran it fresh, rc=0. Output wh_batch2719_worker_fresh_upstream.json: 9,200 B, md5 624099ffcbf609e540dd7239aad7c87d, mtime 2026-11-28 07:27:48 UTC.
- Per-dir counts (6 dirs, 62 entries total): AshLane-prototype/public/motion/ual 5; cape-jones/3d-assets/animation/mocap-cmu 15; cape-jones/3d-assets/animation/mocap-sit 2; western-heart/anims/show/cape-jones 13; western-heart/assets/free-pull-1/cmu-mocap/fighting 16; western-heart/game/assets/anim/oss/community 11.
- Byte-diff vs 2718 baseline (wh_batch2718_worker_fresh_upstream.json, 9,200 B, md5 624099ffcbf609e540dd7239aad7c87d): cmp rc=0 (identical), diff empty. Changed: 0/62 = 0 percent. No new candidate file; nothing to wire or pull this run.
- Main heads as observed by this fetch: western-heart 54cf05f4e1ecdbaf76aad15b01f2139627a2ee8a (2026-11-27T22:08:24Z, Merge PR #1868); fresh-start 2f544714362d992a42947d9c76692859148ce281 (2026-11-27T16:06:59Z, Merge PR #431).
- Pages https://mhvnsnt.github.io/Mochiichao-Diamond-Version-2d-fresh-start/ : HTTP 404, 9,115 B (GitHub Pages "Site not found"), curl rc=0. Saved /tmp/pages2719-guard2719.html md5 1eb970ce5a18bec7165f016df8238566. Pages still 404 — not a pass; recorded plainly.

## Manifest + loader (read-only except new check files)

- wiring-manifest.json: 158,555 B, md5 5fea771be977af36996052af5091355d, mtime 2026-11-24 06:12:26 UTC. NOT edited this run (upstream 0 changed, so verification batch with NO manifest change).
- INVENTORY.md: 64,015 B, md5 a34f1491b0711723af27593d4d720659, mtime 2026-11-21 19:09:55 UTC.
- Clips wired: 128. Distinct actions: 88. Action vocabulary (manifest field): 84 entries.
- Verification mix: verified-direct-preview 111, verified-joint-render 10, partial-direct-preview 5, verified-fk-stick-render 2 (111+10+5+2 = 128).
- Staged missing: 0. Previews missing: 0.
- pending_not_wired: 3 — intro; attack-kick (from 143_24); A_TPose. All correctly resolve to null with documented reasons (no intro-distinct segment exists; 143_24 is wired as attack-knee, no clean kick apex; A_TPose is a bind pose, never an action).
- Retarget: 0/128 = 0 percent (retarget_pending_creatures: dorowani NOT wired, gabu NOT wired — humanoid clips are retarget-pending until skeleton match + creature-rig render proof).
- Wiring completeness: upstream candidates wired 62/62 = 100 percent; clips 128; actions resolving per slot 88/88 = 100 percent (both slots, see loader sweep); pending 3 held with reasons; retarget 0/128 = 0 percent (owed, not claimed).
- Loader check: created wh_batch2719_land_loader_check.mts (1,118 B, md5 3a7e97f105ec3ae7008e38f4ecc8a373, adapted from 2718) and ran with Node against wiring-loader.ts, rc=0. Log wh_batch2719_land_loader_check.log: 5,172 B, md5 848f6b673187b89c8b9a2726c7e13fda.
- Loader sweep: clips 128; human-player actions 88 resolve 88/88; human-npc actions 88 resolve 88/88.
- Guard resolution: guard => cmu-guard-13-17 | 13_17 (Boxing) TRIMMED guard hold | frames 3176-3296 TRIM (preview 3236) | verified-direct-preview | previews/b2-guard-1317-3236.png. Guard-sword => ual2-guard-sword | Sword_Block | frames 0-29 | verified-direct-preview | previews/b4-ual2-Sword_Block.png.
- Pending resolutions: intro => null, attack-kick (from 143_24) => null, A_TPose => null — each with its pendingReason as documented in the manifest. No segment invented.

## Eye-check GUARD family (firsthand, no new previews rendered)

- previews/b2-guard-1317-3236.png: 343,278 B, md5 572dbcce1e9e95ced921fd38a9800822, 640x640 RGBA. Shows a grey stick figure with both fists raised high in front of the face/head, feet planted in a wide staggered stance, torso upright. Matches cmu-guard-13-17 record (frame 3236). PASS.
- previews/b3-quat-Punch_Enter.png: 380,967 B, md5 6300c69db666290eca34df1d2aceaf60, 640x640 RGBA. Shows a gold mannequin with both gloved fists up at face height, elbows tucked, legs in a stepping-in stance. Matches quat-guard-enter record (guard entry, not held guard). PASS.
- previews/b4-ual2-Sword_Block.png: 390,012 B, md5 808c2ceb8b5c385dcfcf5b7d5c44119b, 640x640 RGBA. Shows a gold mannequin in a low stance, knees bent, right arm forward-down, left arm back, no sword prop visible. Matches ual2-guard-sword record (sword prop absent). PASS.
- Eye-check: 3/3 = 100 percent PASS.

## GUARD mapping (from wiring-manifest.json, verified firsthand)

- guard => cmu-guard-13-17 | 13_17 (Boxing) TRIMMED guard hold | frames 3176-3296 TRIM (preview 3236) | verified-direct-preview | previews/b2-guard-1317-3236.png. TRIM, NOT WHOLE FILE: low-motion window 3176-3296 (mean joint speed 0.10, hands ~2 units below head = face height); whole 13_17 file is a boxing sequence and must NOT be used as guard.
- guard => quat-guard-enter | Punch_Enter | frames 0-20 | verified-direct-preview | previews/b3-quat-Punch_Enter.png. Entry into a fighting guard (fists raised at face, stepping forward); guard ENTRY, not held guard, NOT a prefight intro.
- guard-sword => ual2-guard-sword | Sword_Block | frames 0-29 | verified-direct-preview | previews/b4-ual2-Sword_Block.png. Sword block stance; sword prop absent, guard arm pose only.

## System state

- Boot btime (/proc/stat): 1795842768.
- Disk: /home/hatch 150G total, 113G used, 36G available (76 percent used); /tmp tmpfs 512M total, 62M used, 451M available (12 percent used).
- Live Pages https://mhvnsnt.github.io/Mochiichao-Diamond-Version-2d-fresh-start/ : HTTP 404, checked firsthand this run.

## Guardrails kept

- Local-staging-only: no GitHub push, no PR, no work-clone git changes, no src/assets changes, no repo writes, no deletions, no overwrites. wiring-manifest.json untouched (upstream 0 changed, so verification-batch land with NO manifest change).
- Anything Tekken-derived or of unclear commercial origin stays local-only and was not staged for any public-repo push; no such file was pulled this run (0 new files pulled).
- New files this run: parent-probe-2719-guard2719a.txt, parent-probe-2719-guard2719b.txt, parent-bulk-2719-guard2719.txt, fetch_upstream_2719_land.py, wh_batch2719_worker_fresh_upstream.json, wh_batch2719_land_loader_check.mts, wh_batch2719_land_loader_check.log, /tmp/pages2719-guard2719.html, and this land file.

## Next

- Next batch: 2720 WALK (rotation WALK -> RUN -> DANCE -> GUARD).
- Owed (unchanged, with counts): retarget 0/128 = 0 percent; pending_not_wired 3 (intro, attack-kick from 143_24, A_TPose) held with documented reasons; Pages still 404 (9,115 B not-found page) — live deploy/playtest not claimed.

## Self-verification (appended after first write)

- First-write size: 9167 B
- First-write md5: 1c0d3616f8b80b75b8318deef6f03956
- First-write lines: 84
- Lane-home BATCH count before: BATCH-*.md 2588; BATCH-*-SUMMARY.md 2583; BATCH-*-LAND-SUMMARY.md 172
- Lane-home BATCH count after (with this file): BATCH-*.md 2589; BATCH-*-SUMMARY.md 2584; BATCH-*-LAND-SUMMARY.md 173
- Verify: stat/md5sum on this file after append (final on-disk values reported to parent).
