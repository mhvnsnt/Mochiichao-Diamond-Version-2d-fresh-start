# BATCH 2811 GUARD — LAND SUMMARY

Verdict: LANDED (verification batch, no manifest change — upstream 0 changed)

- Batch: 2811 GUARD
- Run: 2026-12-04 23:55 CST scheduled animation-wiring run (worker series run2355, firsthand only)
- Rotation: WALK -> RUN -> DANCE -> GUARD. Chain position: 2810 DANCE -> 2811 GUARD (this batch) -> next 2812 WALK. Landing stands by ACTION (GUARD).
- Scope: LOCAL-STAGING-ONLY in western-heart-anims lane home and goal hidden_files plus /tmp. No GitHub push, no PR, no repo writes, no git commits, no deletions, no overwrites. Every file written is new with a 2811/run2355-distinct name. No repo was touched. Manifest/INVENTORY/loader are READ-ONLY this run (upstream 0 changed, so verification batch with NO manifest change — verified fresh this run, not assumed).

## Duplicate guard

- Checked lane home for BATCH-2811* before any 2811 land write: no BATCH-2811* land file existed in lane home (No such file or directory); no 2811 land files in /tmp. In goal hidden_files the only *2811* files were parent-probe-2811b.txt (70 B, mtime 2026-11-22 23:11:18 UTC) and parent-bulk-2811.txt (5,500 B, mtime 2026-11-22 23:11:18 UTC) — old Nov 22 parent probes, verified firsthand by stat this run, not a land. No collision; land proceeded. (My own probes use distinct run2355-2811-* names.)
- Lane-home BATCH counts before this land file (firsthand recount this run): BATCH-*.md 2684; *-SUMMARY.md 2680; *-LAND-SUMMARY.md 264. After: see self-verification block.

## Gate probes (this run's own series run2355)

- hidden_files run2355-2811-gate-hidden.txt create rc=0, append rc=0; 57 B, md5 52ad767a2d4c981d04b9526260ab448e; content verified.
- Lane home run2355-2811-gate-lane.txt create rc=0, append rc=0; 53 B, md5 a6bc8c2883163ab98da47d49f91350e1; content verified.
- /tmp run2355-2811-gate-tmp.txt create rc=0, append rc=0; 51 B, md5 a3c5488049783fdb4569f4c4a3923cba; content verified.
- Home ~/run2355-2811-gate-home.txt create rc=0, append rc=0; 53 B, md5 8d87cf31dd1d2349b23ac076d5a4347c; content verified.
- hidden_files run2355-2811-bulk.txt 5,500 B bulk rc=0, md5 23350b3ee6f02028c2d68babc7aa78b9.
- Gate: FULL-OK (all paths writable, creates + appends + bulk landed rc=0, sizes/md5s/content verified firsthand). All probe writes used printf with text as argument (never a percent sign in the format string).
- Boot btime (/proc/stat): 1796448500.

## Previous-batch verification (firsthand stat/md5sum)

- BATCH-2810-DANCE-LAND-SUMMARY.md (immediate previous): 14,493 B, 97 lines, md5 ceb9edfddc8ae1b1def8551b0d3b0f47, mtime 2026-12-05 05:49:01 UTC. Its upstream (9,200 B md5 624099ff, 0/62 changed), loader (128 clips, 88/88 both slots), manifest (158,555 B md5 5fea771b), and Pages (HTTP 404, 9,115 B md5 1eb970ce) claims all match this run independent checks below.
- wiring-manifest.json: 158,555 B, 3,310 lines, md5 5fea771be977af36996052af5091355d, mtime 2026-11-24 06:12:26 UTC.
- INVENTORY.md: 64,015 B, 414 lines, md5 a34f1491b0711723af27593d4d720659, mtime 2026-11-21 19:09:55 UTC.
- wiring-loader.ts: 10,850 B, 258 lines, md5 e0f9940cc2ec8c0958dcc8f4378d37a9, mtime 2026-11-24 06:13:07 UTC.
- Mismatches: none on previous-batch upstream/loader/manifest/Pages claims.

## Upstream re-verification (fresh fetch this run)

- Proved GitHub access first with python3 ~/workspace/custom-connectors/custom.github-api/bin/github_api.py me (returned login mhvnsnt, rc=0).
- Created fetch_upstream_2811_run2355_land.py (2,547 B, md5 dd8d01072171b1a44abf954d078031ae, lane home) adapted from fetch_upstream_2810_run2347_land.py: same 6 candidate dirs, same custom.github-api route (dynamic_credentials add_surrogate_to_request, api.github.com only, no redirects); dest wh_batch2811_run2355_fresh_upstream.json in hidden_files. Dest verified by grep before the fetch ran.
- Ran it fresh, rc=0. Output wh_batch2811_run2355_fresh_upstream.json: 9,200 B, md5 624099ffcbf609e540dd7239aad7c87d.
- Per-dir counts (6 dirs, 62 entries total): AshLane-prototype/public/motion/ual 5; cape-jones/3d-assets/animation/mocap-cmu 15; cape-jones/3d-assets/animation/mocap-sit 2; western-heart/anims/show/cape-jones 13; western-heart/assets/free-pull-1/cmu-mocap/fighting 16; western-heart/game/assets/anim/oss/community 11.
- Byte-diff vs 2810 baseline (wh_batch2810_run2347_fresh_upstream.json, 9,200 B, md5 624099ffcbf609e540dd7239aad7c87d): cmp identical, cmp rc=0. Changed: 0/62 = 0%. No new candidate file; nothing to wire or pull this run. Verification batch with NO manifest change.
- Main heads as observed by this fetch: western-heart 39c142e5add6e38fc4afa3833681181f5ea13155 (2026-12-05T03:07:36Z, Merge PR #1889 workshop/studio system); fresh-start 4d43886e6b0122c8160409a41c6a2b096ec63fed (2026-12-05T02:59:21Z, Merge PR #432 workshop/studio system). Neither head touches any of the 6 candidate dirs (0/62 changed above), so no new clip exists to pull.
- Pages https://mhvnsnt.github.io/Mochiichao-Diamond-Version-2d-fresh-start/ : HTTP 404, 9,115 B (GitHub Pages Site not found), curl rc=0, md5 1eb970ce5a18bec7165f016df8238566. Pages still 404 — not a pass; recorded plainly. Playable/deployable NOT claimed.
- Open PRs re-verified firsthand this run via github_api.py read --path /repos/mhvnsnt/Mochiichao-Diamond-Version-2d-fresh-start/pulls: 14 open PRs [47, 48, 49, 51, 52, 53, 54, 55, 56, 57, 58, 312, 428, 429], including #428 and #429, both open.

## Manifest + loader (read-only except new check files)

- wiring-manifest.json: 158,555 B, 3,310 lines, md5 5fea771be977af36996052af5091355d, mtime 2026-11-24 06:12:26 UTC. NOT edited this run (upstream 0 changed, so verification batch with NO manifest change).
- INVENTORY.md: 64,015 B, 414 lines, md5 a34f1491b0711723af27593d4d720659, mtime 2026-11-21 19:09:55 UTC. NOT edited.
- wiring-loader.ts: 10,850 B, 258 lines, md5 e0f9940cc2ec8c0958dcc8f4378d37a9, mtime 2026-11-24 06:13:07 UTC. NOT edited.
- Clips wired: 128. Distinct clip actions: 88. Action vocabulary (manifest field action_vocabulary): 84 entries.
- Counts (manifest field counts): files_pulled 58; total_bytes 115,629,453; clips_wired 128; previews_rendered 209; pending_actions 3.
- Verification mix: verified-direct-preview 111, verified-joint-render 10, partial-direct-preview 5, verified-fk-stick-render 2 (111+10+5+2 = 128).
- Staging totals (firsthand recount this run): 58 files / 115,629,453 B (staging 41 / 69,784,272 + staging-cape-jones 15 / 37,930,757 + staging-ual2 2 / 7,914,424) — matches manifest counts exactly. Previews on disk: 209.
- Staged missing: 0/128 = 0%. Previews missing: 0/128 = 0% (firsthand existence check this run over all 128 clips staged_path and preview fields).
- pending_not_wired: 3 — intro; attack-kick (from 143_24); A_TPose. All correctly resolve to null with documented reasons (no intro-distinct segment exists; 143_24 is wired as attack-knee, no clean kick apex; A_TPose is a bind pose, never an action). No segment invented.
- Retarget: 0/128 = 0% done (all 128 clips retarget_status pending; retarget_pending_creatures: dorowani NOT wired, gabu NOT wired — humanoid clips are retarget-pending until skeleton match + creature-rig render proof).
- Wiring completeness: upstream candidates wired 62/62 = 100%; clips 128; actions resolving per slot 88/88 = 100% (both slots, see loader sweep); pending 3 held with reasons; retarget 0/128 = 0% (owed, not claimed).
- Loader check: created wh_batch2811_run2355_loader_check.mts (1,896 B, md5 dbdc902b444b95310d668f9f1e0e1edf, in goal hidden_files, GUARD-family filter /guard/i and absolute loader/manifest paths, plus pending/retarget reporting) and ran with Bun (/opt/hatch-image/bin/bun run) against wiring-loader.ts, rc=0. Log wh_batch2811_run2355_loader_check.log: 4,721 B, 19 lines, md5 98a7ed5404f9cc00fad18230021b290e (in goal hidden_files).
- Loader sweep: clips 128; human-player actions 88 resolve 88/88 = 100%; human-npc actions 88 resolve 88/88 = 100%.
- GUARD-family resolutions (loader lines exactly as printed): guard => cmu-guard-13-17 | 13_17 (Boxing) TRIMMED guard hold | frames 3176-3296 TRIM (preview 3236) | verified-direct-preview | previews/b2-guard-1317-3236.png (loader first-resolved for guard); guard-sword => ual2-guard-sword | Sword_Block | frames 0-29 | verified-direct-preview | previews/b4-ual2-Sword_Block.png. Guard-family actions in clips: ["guard","guard-sword"] (2 actions, 3 clips total; exhaustive clip lines in loader log).
- Pending resolutions: intro => null, attack-kick (from 143_24) => null, A_TPose => null — each with its pendingReason as documented in the manifest (full reason strings in loader log). Retarget_status counts from loader: {"pending":128}.

## Eye-check GUARD family (firsthand, no new previews rendered)

- previews/b2-guard-1317-3236.png: 343,278 B, md5 572dbcce1e9e95ced921fd38a9800822, 640x640. What I see: a gray stick skeleton in a boxing guard — both arms raised and bent in front of the chest/face with elbows tucked, torso upright, legs in a staggered stance with one foot forward planted and the other back — a held guard posture, not a neutral stand (fists up at face height, weight in a fighting stance). CONSISTENT with cmu-guard-13-17 13_17 TRIMMED guard hold, frames 3176-3296 (preview 3236), verified-direct-preview. Verdict: PASS/CONSISTENT.
- previews/b3-quat-Punch_Enter.png: 380,967 B, md5 6300c69db666290eca34df1d2aceaf60, 640x640. What I see: the gold mannequin with fists raised tight to the face, elbows in, head tucked, legs mid-step with one foot leading — entering a fighting guard, not a held neutral pose. CONSISTENT with quat-guard-enter Punch_Enter, frames 0-20, verified-direct-preview. Verdict: PASS/CONSISTENT.
- previews/b4-ual2-Sword_Block.png: 390,012 B, md5 808c2ceb8b5c385dcfcf5b7d5c44119b, 640x640. What I see: the gold mannequin in a wide athletic stance — knees bent, torso turned, one arm extended forward-down (the sword-block arm; no sword prop is present in the mannequin preview, pose only), the other arm back for balance, feet staggered. Reads as a sword-block defensive stance, not a neutral stand. CONSISTENT with ual2-guard-sword Sword_Block, frames 0-29, verified-direct-preview (sword prop absent in preview, as the manifest note records). Verdict: PASS/CONSISTENT.
- Eye-check: 3/3 = 100% PASS (3 guard-family preview files viewed firsthand, covering all 3 guard clips).

## GUARD mapping (from wiring-manifest.json, verified firsthand)

- guard => cmu-guard-13-17 | 13_17 (Boxing) TRIMMED guard hold | frames 3176-3296 TRIM (preview 3236) | verified-direct-preview | previews/b2-guard-1317-3236.png (loader first-resolved for guard).
- guard => quat-guard-enter | Punch_Enter | frames 0-20 | verified-direct-preview | previews/b3-quat-Punch_Enter.png.
- guard-sword => ual2-guard-sword | Sword_Block | frames 0-29 | verified-direct-preview | previews/b4-ual2-Sword_Block.png.
- All three guard-family clips: retarget_status = pending.

## System state

- Boot btime (/proc/stat): 1796448500.
- Disk: /home/hatch 150G total, 112G used, 37G available (76% used); /tmp tmpfs 512M total, 14M used, 499M available (3% used).
- Live Pages https://mhvnsnt.github.io/Mochiichao-Diamond-Version-2d-fresh-start/ : HTTP 404, 9,115 B, md5 1eb970ce5a18bec7165f016df8238566, checked firsthand this run.

## Guardrails kept

- Local-staging-only: no GitHub push, no PR, no repo writes, no git commits, no deletions, no overwrites. wiring-manifest.json, INVENTORY.md, wiring-loader.ts untouched (upstream 0 changed, so verification-batch land with NO manifest change). No repo was touched.
- No Tekken-derived or unclear-origin material pulled/wired/staged for public push; CMU/open or Quaternius CC0 motion only, local staging only. No new file pulled this run (0 new files).
- New files this run (2811/run2355): hidden_files/run2355-2811-gate-hidden.txt, lane home run2355-2811-gate-lane.txt, /tmp/run2355-2811-gate-tmp.txt, ~/run2355-2811-gate-home.txt, hidden_files/run2355-2811-bulk.txt, fetch_upstream_2811_run2355_land.py, hidden_files/wh_batch2811_run2355_fresh_upstream.json, hidden_files/wh_batch2811_run2355_loader_check.mts, hidden_files/wh_batch2811_run2355_loader_check.log, /tmp run2355 pages/prs captures, and this land file.

## Next

- Next batch: 2812 WALK (rotation WALK -> RUN -> DANCE -> GUARD).
- Owed (with counts): retarget 0/128 = 0% (firsthand verified this run: 128/128 pending); pending_not_wired 3 (intro, attack-kick from 143_24, A_TPose) held with documented reasons (firsthand verified); Pages still 404 (9,115 B not-found page, firsthand verified this run) — live deploy/playtest not claimed; PR #428 and PR #429 still pending Mars (firsthand re-verified this run via API: 14 open PRs, #428 and #429 open).

## Self-verification (appended after first write)

- First-write size: 12727 B
- Lane-home BATCH count before: BATCH-*.md 2684; *-SUMMARY.md 2680; *-LAND-SUMMARY.md 264
- Lane-home BATCH count after (with this file): BATCH-*.md 2685; *-SUMMARY.md 2681; *-LAND-SUMMARY.md 265
