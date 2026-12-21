# BATCH 2768 WALK — LAND SUMMARY

Verdict: LANDED (verification batch, no manifest change — upstream 0 changed)

- Batch: 2768 WALK
- Run: 2026-11-28 04:55 CST autonomous-continue animation-wiring land run (worker series run0455, firsthand only)
- Rotation: WALK -> RUN -> DANCE -> GUARD. Chain position: 2764 WALK -> 2765 RUN -> 2766 DANCE -> 2767 GUARD -> 2768 WALK -> next 2769 RUN.
- Scope: LOCAL-STAGING-ONLY in western-heart-anims lane home and goal hidden_files. No GitHub push, no PR, no repo writes, no git commits, no deletions, no overwrites. Every file written is new with a 2768/run0455-distinct name. No repo was touched.

## Duplicate guard

- Checked lane home, goal hidden_files, /tmp, and home root ~/ for BATCH-2768* before any write and re-checked immediately before writing this land file.
- Result both times: no BATCH-2768* file existed in lane home, hidden_files, /tmp, or home root (No such file or directory each time). No duplicate; land proceeded.
- Lane-home BATCH counts before this land file (firsthand recount this run, glob method ls BATCH-*.md / *-SUMMARY.md / *-LAND-SUMMARY.md in lane home): BATCH-*.md 2641; *-SUMMARY.md 2637; *-LAND-SUMMARY.md 221. After: see self-verification block.

## Gate probes (this run's own series run0455-2768)

- hidden_files probe-run0455-2768-a.txt: create rc=0, append rc=0, second-append rc=0; 86 B, md5 650ed032d78a39cf06b4d91ef58c8a3d; content verified (probe-run0455-2768-a create / probe-run0455-2768-a append1 / probe-run0455-2768-a append2).
- /tmp probe-run0455-2768-b.txt: create rc=0, append rc=0, second-append rc=0; 86 B, md5 98a3b17f3fc4f07af14d08d3d3c039e6; content verified (probe-run0455-2768-b create / probe-run0455-2768-b append1 / probe-run0455-2768-b append2).
- hidden_files bulk-run0455-2768.txt: 5,500 B bulk rc=0, md5 aea4136523edd9484b1cd6bf5f95a022 (B repeated 5,500 times).
- Gate: FULL-OK (both paths writable, creates + appends + second appends + bulk landed rc=0, sizes/md5s/content verified firsthand). No percent sign was put in a printf format string (printf with text as argument throughout).

## Previous-batch verification (firsthand stat/md5sum, read in full, not re-landed)

- BATCH-2767-GUARD-LAND-SUMMARY.md (immediate previous): 12,080 B, 89 lines, md5 124f539cb2989f6ba3dd752a3eb27761, mtime 2026-11-28 10:52:53 UTC. Matches parent-observed values exactly (12080 B, 89 lines, md5 124f539c). Read in full by this run. Its upstream (9,200 B md5 624099ff, 0/62 changed), loader (128 clips, 88/88 both slots), manifest (158,555 B md5 5fea771b), and Pages (HTTP 404, 9,115 B md5 1eb970ce) claims all match this run's independent checks below. Its Next names 2768 WALK.
- BATCH-2764-WALK-LAND-SUMMARY.md (previous WALK): 13,120 B, 101 lines, md5 3b334d3c0098f5d22b58bcfe835bedad, mtime 2026-11-28 10:37:59 UTC. Matches parent-observed values exactly (13120 B, md5 3b334d3c). Read in full by this run; its WALK mapping and eye-check claims match this run's firsthand re-verification below (same 7 clips, same previews, same frames).
- Mismatches: none. All previous-batch upstream/loader/manifest/Pages claims match this run's independent checks.

## Upstream re-verification (fresh fetch this run)

- GitHub access proved firsthand: python3 ~/workspace/custom-connectors/custom.github-api/bin/github_api.py me returned login mhvnsnt, rc=0.
- Fetch script: fetch_upstream_2768_run0455_land.py (2,548 B, md5 1b3a31f08a0235caf88ffa8ca0156c60, new file in lane home, adapted from fetch_upstream_2767_run0450_land.py; same 6 candidate dirs, same custom.github-api route via dynamic_credentials, api.github.com only, no redirects; docstring/dest updated to 2768 WALK, dest wh_batch2768_run0455_fresh_upstream.json in hidden_files).
- Fresh fetch run rc=0. Per-dir counts: mhvnsnt/AshLane-prototype/public/motion/ual 5; mhvnsnt/cape-jones/3d-assets/animation/mocap-cmu 15; mhvnsnt/cape-jones/3d-assets/animation/mocap-sit 2; mhvnsnt/western-heart/anims/show/cape-jones 13; mhvnsnt/western-heart/assets/free-pull-1/cmu-mocap/fighting 16; mhvnsnt/western-heart/game/assets/anim/oss/community 11. Total 6 dirs, 62 entries.
- Fresh JSON: hidden_files/wh_batch2768_run0455_fresh_upstream.json, 9,200 B, md5 624099ffcbf609e540dd7239aad7c87d.
- Byte-diff vs 2767 baseline wh_batch2767_run0450_fresh_upstream.json (9,200 B md5 624099ffcbf609e540dd7239aad7c87d): cmp rc=0, byte-identical. Changed entries: 0/62 = 0 pct. This is a verification batch with NO manifest change.
- Main heads observed by the fetch: mhvnsnt/western-heart main 54cf05f4e1ecdbaf76aad15b01f2139627a2ee8a (2026-11-27T22:08:24Z, Merge pull request #1868); mhvnsnt/Mochiichao-Diamond-Version-2d-fresh-start main 2f544714362d992a42947d9c76692859148ce281 (2026-11-27T16:06:59Z, Merge pull request #431).
- Live Pages https://mhvnsnt.github.io/Mochiichao-Diamond-Version-2d-fresh-start/ checked firsthand this run: HTTP 404, 9,115 B, md5 1eb970ce5a18bec7165f016df8238566 (/tmp/run0455-2768-pages.html). Not playable; no playable claim.

## Manifest + loader (read-only except new check files)

- wiring-manifest.json: 158,555 B, 3,310 lines, md5 5fea771be977af36996052af5091355d, mtime 2026-11-24 06:12:26 UTC. Matches expected values exactly. Untouched this run.
- INVENTORY.md: 64,015 B, 414 lines, md5 a34f1491b0711723af27593d4d720659, mtime 2026-11-21 19:09:55 UTC. Untouched this run.
- wiring-loader.ts: 10,850 B, 258 lines, md5 e0f9940cc2ec8c0958dcc8f4378d37a9, mtime 2026-11-24 06:13:07 UTC. Untouched this run.
- Clips wired: 128. Distinct actions in clips: 88. action_vocabulary: 84. Verification mix: verified-direct-preview 111, verified-joint-render 10, partial-direct-preview 5, verified-fk-stick-render 2. staged_path missing: 0/128. preview missing: 0/128. pending_not_wired: 3 (intro; attack-kick from 143_24; A_TPose). Retarget: 0/128 = 0 pct (128/128 pending).
- Loader check: hidden_files/wh_batch2768_run0455_loader_check.mts (2,204 B, md5 7fa44a64cf781b21209d63654555f757, new file, adapted from wh_batch2767_run0450_loader_check.mts with WALK-family filter /walk/i), run with Bun 1.4.4 (/opt/hatch-image/bin/bun run) against wiring-loader.ts rc=0, log hidden_files/wh_batch2768_run0455_loader_check.log (9,658 B, 25 lines, md5 481483ab7e1728f219476d19ab08c8ac). Runtime stated plainly: same Bun route as the 2767 and 2764 checks; no new harness invented.
- Loader sweep: clips 128; human-player actions 88 resolve 88/88; human-npc actions 88 resolve 88/88.
- WALK resolutions exactly as printed: walk => quat-walk | Walk_Loop | frames 0-32 | verified-direct-preview | previews/walk.png (loader first-resolved for walk). walk-family actions in clips: ["crouch-walk","walk","walk-carry","walk-formal","walk-zombie"]. Clips: quat-crouch-walk action=crouch-walk clip_name=Crouch_Fwd_Loop preview=previews/b3-quat-Crouch_Fwd_Loop.png verification=verified-direct-preview frames=0-48 retarget_status=pending; quat-walk action=walk clip_name=Walk_Loop preview=previews/walk.png verification=verified-direct-preview frames=0-32 retarget_status=pending; cj-walk-02-01 action=walk clip_name=02_01 (cape-jones motion) preview=previews/b5-walk-0201-173-side.png verification=verified-direct-preview frames=1-344 retarget_status=pending; cj-walk-07-01 action=walk clip_name=07_01 (cape-jones motion) preview=previews/b5-walk-0701-159-side.png verification=verified-direct-preview frames=1-317 retarget_status=pending; ual2-walk-carry action=walk-carry clip_name=Walk_Carry_Loop preview=previews/b4-ual2-Walk_Carry_Loop.png verification=verified-direct-preview frames=0-48 retarget_status=pending; quat-walk-formal action=walk-formal clip_name=Walk_Formal_Loop preview=previews/b3-quat-Walk_Formal_Loop.png verification=verified-direct-preview frames=0-32 retarget_status=pending; ual2-walk-zombie action=walk-zombie clip_name=Zombie_Walk_Fwd_Loop preview=previews/b4-ual2-Zombie_Walk_Fwd_Loop.png verification=verified-direct-preview frames=0-32 retarget_status=pending.
- Pending nulls with reasons (loader printed): intro => null with full intro reason (no intro-distinct segment in 13_17 across batches 2-8, no segment invented); attack-kick (from 143_24) => null with full 143_24 reason (knee raise, not a clean kick apex, full-frame proof batch 8); A_TPose => null with reason (bind pose, not a clip, never wired). sprint => null, pendingReason null (no clip, no pending record — as printed).
- Retarget counts (loader printed): retarget_status counts {"pending":128}; retarget_pending_creatures dorowani NOT wired, gabu NOT wired (same text as manifest).

## Eye-check WALK family (viewed firsthand this run, no PASS from md5 alone)

- previews/walk.png: 378,836 B, md5 2cadfb9aca0e68e8d3acdf7b2654cd9b, 640x640 RGBA. What I see: gold articulated mannequin mid-stride on a grey floor, one leg forward planted and the other back with heel lifted, arms swinging in opposition. Clear walk pose, distinct from idle/run. CONSISTENT with quat-walk Walk_Loop, frames 0-32, verified-direct-preview. Verdict: PASS/CONSISTENT.
- previews/b5-walk-0201-173-side.png: 319,455 B, md5 c467137825e49f00278b72c3183fd784, 640x640 RGBA. What I see: grey stick skeleton in side view, mid-stride with legs split front/back, one foot planted and the other in toe-off. Clear walk pose. CONSISTENT with cj-walk-02-01, frames 1-344 (preview 173), verified-direct-preview. Verdict: PASS/CONSISTENT.
- previews/b5-walk-0701-159-side.png: 325,027 B, md5 1f582443b0547a2d1665bd8c46e70c28, 640x640 RGBA. What I see: grey stick skeleton in side view, mid-stride with legs split front/back. Clear walk pose. CONSISTENT with cj-walk-07-01, frames 1-317 (preview 159), verified-direct-preview. Verdict: PASS/CONSISTENT.
- previews/b3-quat-Walk_Formal_Loop.png: 381,257 B, md5 6ef02cea0e88d9dbce2b36c493a040b8, 640x640 RGBA. What I see: gold mannequin upright mid-stride, legs split, arms controlled at sides. Formal walk read. CONSISTENT with quat-walk-formal Walk_Formal_Loop, frames 0-32, verified-direct-preview. Verdict: PASS/CONSISTENT.
- previews/b4-ual2-Walk_Carry_Loop.png: 386,824 B, md5 f0ca0b02c11f4e3743f06c76c4654768, 640x640 RGBA. What I see: gold mannequin stepping with both arms raised forward in a carrying hold, fists forward. Carry walk read. CONSISTENT with ual2-walk-carry Walk_Carry_Loop, frames 0-48, verified-direct-preview. Verdict: PASS/CONSISTENT.
- previews/b4-ual2-Zombie_Walk_Fwd_Loop.png: 388,059 B, md5 977278482c69bf3f4994bac3624c2cf7, 640x640 RGBA. What I see: gold mannequin hunched forward, head down, arms hanging, shuffling step. Zombie walk read. CONSISTENT with ual2-walk-zombie Zombie_Walk_Fwd_Loop, frames 0-32, verified-direct-preview. Verdict: PASS/CONSISTENT.
- previews/b3-quat-Crouch_Fwd_Loop.png: 384,484 B, md5 0c72d1fcbe4d7c3cfc0c79ab23a69d3b, 640x640 RGBA. What I see: gold mannequin in deep crouch, knees bent, hips low, stepping forward. Crouch walk read. CONSISTENT with quat-crouch-walk Crouch_Fwd_Loop, frames 0-48, verified-direct-preview. Verdict: PASS/CONSISTENT.
- Eye-check result: 7/7 PASS/CONSISTENT. No new previews rendered this run.

## WALK mapping (this run, firsthand verified)

- walk => quat-walk | Walk_Loop | frames 0-32 | verified-direct-preview | previews/walk.png (loader first-resolved for walk).
- walk => cj-walk-02-01 | 02_01 (cape-jones motion) | frames 1-344 | verified-direct-preview | previews/b5-walk-0201-173-side.png (second walk clip).
- walk => cj-walk-07-01 | 07_01 (cape-jones motion) | frames 1-317 | verified-direct-preview | previews/b5-walk-0701-159-side.png (third walk clip).
- walk-formal => quat-walk-formal | Walk_Formal_Loop | frames 0-32 | verified-direct-preview | previews/b3-quat-Walk_Formal_Loop.png.
- walk-carry => ual2-walk-carry | Walk_Carry_Loop | frames 0-48 | verified-direct-preview | previews/b4-ual2-Walk_Carry_Loop.png.
- walk-zombie => ual2-walk-zombie | Zombie_Walk_Fwd_Loop | frames 0-32 | verified-direct-preview | previews/b4-ual2-Zombie_Walk_Fwd_Loop.png.
- crouch-walk => quat-crouch-walk | Crouch_Fwd_Loop | frames 0-48 | verified-direct-preview | previews/b3-quat-Crouch_Fwd_Loop.png.
- All seven walk-family clips: retarget_status = pending.

## System state

- Boot btime (/proc/stat): 1795858388.
- Disk: /home/hatch 150G total, 113G used, 36G available (76 pct used); /tmp tmpfs 512M total, 29M used, 484M available (6 pct used).
- Live Pages https://mhvnsnt.github.io/Mochiichao-Diamond-Version-2d-fresh-start/ : HTTP 404, 9,115 B, md5 1eb970ce5a18bec7165f016df8238566, checked firsthand this run. Not playable; no playable claim.

## Guardrails kept

- Local-staging-only: no GitHub push, no PR, no repo writes, no git commits, no deletions, no overwrites. wiring-manifest.json, INVENTORY.md, wiring-loader.ts untouched (upstream 0 changed, so verification-batch land with NO manifest change). No repo was touched.
- No Tekken-derived or unclear-origin material pulled/wired/staged for public push; CMU/open or Quaternius CC0 motion only, local staging only. No new file pulled this run (0 new files).
- New files this run: hidden_files/probe-run0455-2768-a.txt, /tmp/probe-run0455-2768-b.txt, hidden_files/bulk-run0455-2768.txt, /tmp/run0455-2768-pages.html, fetch_upstream_2768_run0455_land.py, hidden_files/wh_batch2768_run0455_fresh_upstream.json, hidden_files/wh_batch2768_run0455_loader_check.mts, hidden_files/wh_batch2768_run0455_loader_check.log, and this land file.

## Next

- Next batch: 2769 RUN (rotation WALK -> RUN -> DANCE -> GUARD).
- Owed (with counts): retarget 0/128 = 0 pct (firsthand verified this run: 128/128 pending); pending_not_wired 3 (intro, attack-kick from 143_24, A_TPose) held with documented reasons (firsthand verified); walk frames 15/50 = 30 pct (sprite lane owed, carried from run brief, not re-measured in this wiring lane); title second shots 0/10 = 0 pct (title lane owed, carried from run brief); Pages still 404 (9,115 B not-found page, firsthand verified this run) — live deploy/playtest not claimed; PR #428 and PR #429 still pending Mars (carried from run brief, not re-verified via API in this local-only run).

## Self-verification (appended after first write)

- First-write size: 14040 B
- First-write md5: 83e6acce6798762ad6713948a4b3d3b3
- First-write lines: 88
- Lane-home BATCH count before: BATCH-*.md 2641; *-SUMMARY.md 2637; *-LAND-SUMMARY.md 221
- Lane-home BATCH count after (with this file): BATCH-*.md 2642; *-SUMMARY.md 2638; *-LAND-SUMMARY.md 222
- Verify: stat/md5sum on this file after append (final on-disk values reported to parent).
