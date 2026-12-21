# BATCH 2803 GUARD — LAND SUMMARY

Verdict: LANDED (verification batch, no manifest change — upstream 0 changed)

- Batch: 2803 GUARD
- Run: 2026-11-28 18:27 CST scheduled animation-wiring run (worker series run1827, firsthand only)
- Rotation: WALK -> RUN -> DANCE -> GUARD. Chain position: 2802 DANCE -> 2803 GUARD (this batch) -> next 2804 WALK. Landing stands by ACTION (GUARD).
- Scope: LOCAL-STAGING-ONLY in western-heart-anims lane home and goal hidden_files plus /tmp. No GitHub push, no PR, no repo writes, no git commits, no deletions, no overwrites. Every file written is new with a 2803/run1827-distinct name. No repo was touched. Manifest/INVENTORY/loader are READ-ONLY this run (upstream 0 changed, so verification batch with NO manifest change — verified fresh this run, not assumed).
- Prior 2803 attempts noted: run1237 (12:37 CST) and run1627 (16:27 CST) left probes, fetch scripts, upstream JSONs and a loader .mts in lane home/hidden_files, but no loader log and no BATCH-2803 land file. This run1827 land is fresh firsthand work with run1827-distinct names; no prior file was overwritten or copied back.

## Duplicate guard

- Checked lane home for BATCH-2803* before any 2803 land write: no BATCH-2803* land file existed in lane home (No such file or directory). No collision; land proceeded. (My own probes use distinct run1827-2803-* names.)
- Lane-home BATCH counts before this land file (firsthand recount this run): BATCH-*.md 2676; *-SUMMARY.md 2672; *-LAND-SUMMARY.md 256. After: see self-verification block.

## Gate probes (this run's own series run1827)

- hidden_files run1827-2803-hidden-a.txt create rc=0, append rc=0; 87 B, md5 f2972379e67d9e421bf5391de87dbb24; content verified.
- Lane home run1827-2803-lane-a.txt create rc=0, append rc=0; 83 B, md5 ae0da34b322d729ddfbb6eb4347825eb; content verified.
- /tmp run1827-2803-tmp.txt create rc=0, append rc=0; 81 B, md5 600eb0062235427fd6b29039c359cef7; content verified.
- hidden_files run1827-2803-bulk.txt 5,500 B bulk rc=0, md5 23350b3ee6f02028c2d68babc7aa78b9.
- Gate: FULL-OK (all paths writable, creates + appends + bulk landed rc=0, sizes/md5s/content verified firsthand). All probe writes used printf with text as argument (never a percent sign in the format string).
- Boot btime (/proc/stat): 1795911956.

## Previous-batch verification (firsthand stat/md5sum)

- BATCH-2802-DANCE-LAND-SUMMARY.md (immediate previous): 14,132 B, 94 lines, md5 8b568ac6e26e61d5aa160459b99794ab. Its upstream (9,200 B md5 624099ff, 0/62 changed), loader (128 clips, 88/88 both slots), manifest (158,555 B md5 5fea771b), and Pages (HTTP 404, 9,115 B md5 1eb970ce) claims all match this run independent checks below.
- Mismatches: none on previous-batch upstream/loader/manifest/Pages claims.

## Upstream re-verification (fresh fetch this run)

- Proved GitHub access first with python3 ~/workspace/custom-connectors/custom.github-api/bin/github_api.py me (returned login mhvnsnt, rc=0).
- Created fetch_upstream_2803_run1827_land.py (2,547 B, md5 a662093897f0987cebcc386a71b922d9, lane home) adapted from fetch_upstream_2802_run1227_land.py: same 6 candidate dirs, same custom.github-api route (dynamic_credentials add_surrogate_to_request, api.github.com only, no redirects); dest wh_batch2803_run1827_fresh_upstream.json in hidden_files. Dest verified by grep before the fetch ran.
- Ran it fresh, rc=0. Output wh_batch2803_run1827_fresh_upstream.json: 9,200 B, md5 624099ffcbf609e540dd7239aad7c87d.
- Per-dir counts (6 dirs, 62 entries total): AshLane-prototype/public/motion/ual 5; cape-jones/3d-assets/animation/mocap-cmu 15; cape-jones/3d-assets/animation/mocap-sit 2; western-heart/anims/show/cape-jones 13; western-heart/assets/free-pull-1/cmu-mocap/fighting 16; western-heart/game/assets/anim/oss/community 11.
- Byte-diff vs 2802 baseline (wh_batch2802_run1227_fresh_upstream.json, 9,200 B, md5 624099ffcbf609e540dd7239aad7c87d): cmp identical, cmp rc=0. Also cmp identical vs the run1627 2803 fetch. Changed: 0/62 = 0 pct. No new candidate file; nothing to wire or pull this run. Verification batch with NO manifest change.
- Main heads as observed by this fetch: western-heart 54cf05f4e1ecdbaf76aad15b01f2139627a2ee8a (2026-11-27T22:08:24Z, Merge PR #1868); fresh-start 2f544714362d992a42947d9c76692859148ce281 (2026-11-27T16:06:59Z, Merge PR #431).
- Pages https://mhvnsnt.github.io/Mochiichao-Diamond-Version-2d-fresh-start/ : HTTP 404, 9,115 B (GitHub Pages Site not found), curl rc=0, md5 1eb970ce5a18bec7165f016df8238566. Pages still 404 — not a pass; recorded plainly. Playable/deployable NOT claimed.
- Open PRs re-verified firsthand this run via github_api.py read --path /repos/mhvnsnt/Mochiichao-Diamond-Version-2d-fresh-start/pulls: 14 open PRs [47, 48, 49, 51, 52, 53, 54, 55, 56, 57, 58, 312, 428, 429], including #428 and #429, both open.

## Manifest + loader (read-only except new check files)

- wiring-manifest.json: 158,555 B, 3,310 lines, md5 5fea771be977af36996052af5091355d, mtime 2026-11-24 06:12:26 UTC. NOT edited this run (upstream 0 changed, so verification batch with NO manifest change).
- INVENTORY.md: 64,015 B, 414 lines, md5 a34f1491b0711723af27593d4d720659, mtime 2026-11-21 19:09:55 UTC. NOT edited.
- wiring-loader.ts: 10,850 B, 258 lines, md5 e0f9940cc2ec8c0958dcc8f4378d37a9, mtime 2026-11-24 06:13:07 UTC. NOT edited.
- Clips wired: 128. Distinct clip actions: 88. Action vocabulary (manifest field action_vocabulary): 84 entries.
- Counts (manifest field counts): files_pulled 58; clips_wired 128; previews_rendered 209; pending_actions 3.
- Verification mix: verified-direct-preview 111, verified-joint-render 10, partial-direct-preview 5, verified-fk-stick-render 2 (111+10+5+2 = 128).
- Staging totals (firsthand recount this run): 58 files / 115,629,453 B (staging 41 / 69,784,272 + staging-cape-jones 15 / 37,930,757 + staging-ual2 2 / 7,914,424) — matches manifest counts exactly. Previews on disk: 209.
- Staged missing: 0/128 = 0 pct. Previews missing: 0/128 = 0 pct (firsthand existence check this run over all 128 clips staged_path and preview fields).
- pending_not_wired: 3 — intro; attack-kick (from 143_24); A_TPose. All correctly resolve to null with documented reasons (no intro-distinct segment exists; 143_24 is wired as attack-knee, no clean kick apex; A_TPose is a bind pose, never an action). No segment invented.
- Retarget: 0/128 = 0 pct done (all 128 clips retarget_status pending; retarget_pending_creatures: dorowani NOT wired, gabu NOT wired — humanoid clips are retarget-pending until skeleton match + creature-rig render proof).
- Wiring completeness: upstream candidates wired 62/62 = 100 pct; clips 128; actions resolving per slot 88/88 = 100 pct (both slots, see loader sweep); pending 3 held with reasons; retarget 0/128 = 0 pct (owed, not claimed).
- Loader check: created wh_batch2803_run1827_loader_check.mts (1,904 B, md5 96376012eac87f7d865631d99b264c81, in goal hidden_files, GUARD-family filter /guard/i and absolute loader/manifest paths, plus pending/retarget reporting) and ran with Bun (/opt/hatch-image/bin/bun run) against wiring-loader.ts, rc=0. Log wh_batch2803_run1827_loader_check.log: 4,861 B, 20 lines, md5 644cab9c81d0539559246fe0bdd86485 (in goal hidden_files).
- Loader sweep: clips 128; human-player actions 88 resolve 88/88 = 100 pct; human-npc actions 88 resolve 88/88 = 100 pct.
- GUARD-family resolutions (loader lines exactly as printed): guard => cmu-guard-13-17 | 13_17 (Boxing) TRIMMED guard hold | frames 3176-3296 TRIM (preview 3236) | verified-direct-preview | previews/b2-guard-1317-3236.png (loader first-resolved for guard); guard-sword => ual2-guard-sword | Sword_Block | frames 0-29 | verified-direct-preview | previews/b4-ual2-Sword_Block.png. Guard-family actions in clips: ["guard","guard-sword"] (2 actions, 3 clips total; exhaustive clip lines in loader log).
- Pending resolutions: intro => null, attack-kick (from 143_24) => null, A_TPose => null — each with its pendingReason as documented in the manifest (full reason strings in loader log). Retarget_status counts from loader: {"pending":128}.

## Eye-check GUARD family (firsthand, no new previews rendered)

- previews/b2-guard-1317-3236.png: 343,278 B, md5 572dbcce1e9e95ced921fd38a9800822, 640x640. What I see: a gray stick skeleton in a staggered boxing stance, both arms raised and bent in front of the face/chest, legs wide with one foot forward — a guard hold, not a strike or locomotion stride. CONSISTENT with cmu-guard-13-17 13_17 (Boxing) TRIMMED guard hold, frames 3176-3296 TRIM (preview 3236), verified-direct-preview. Verdict: PASS/CONSISTENT.
- previews/b3-quat-Punch_Enter.png: 380,967 B, md5 6300c69db666290eca34df1d2aceaf60, 640x640. What I see: the gold mannequin stepping in with both fists raised at face height, elbows tucked, knees bent — a punch/guard entry into stance. CONSISTENT with quat-guard-enter Punch_Enter, frames 0-20, verified-direct-preview. Verdict: PASS/CONSISTENT.
- previews/b4-ual2-Sword_Block.png: 390,012 B, md5 808c2ceb8b5c385dcfcf5b7d5c44119b, 640x640. What I see: the gold mannequin in a low braced stance, knees bent, weight sunk, fists clenched and held low/wide — a block brace mid-frame (no sword mesh in the preview render). CONSISTENT with ual2-guard-sword Sword_Block, frames 0-29, verified-direct-preview. Verdict: PASS/CONSISTENT.
- Eye-check: 3/3 = 100 pct PASS (3 guard-family clip preview files viewed firsthand; previews/guard.png also viewed — it is not any wired clip's preview field, so it is not counted).

## GUARD mapping (from wiring-manifest.json, verified firsthand)

- guard => cmu-guard-13-17 | 13_17 (Boxing) TRIMMED guard hold | frames 3176-3296 TRIM (preview 3236) | verified-direct-preview | previews/b2-guard-1317-3236.png (loader first-resolved for guard).
- guard => quat-guard-enter | Punch_Enter | frames 0-20 | verified-direct-preview | previews/b3-quat-Punch_Enter.png.
- guard-sword => ual2-guard-sword | Sword_Block | frames 0-29 | verified-direct-preview | previews/b4-ual2-Sword_Block.png.
- All three guard-family clips: retarget_status = pending.

## System state

- Boot btime (/proc/stat): 1795911956.
- Disk: /home/hatch 150G total, 113G used, 36G available (76 pct used); /tmp tmpfs 512M total, 404K used, 512M available (1 pct used).
- Live Pages https://mhvnsnt.github.io/Mochiichao-Diamond-Version-2d-fresh-start/ : HTTP 404, 9,115 B, md5 1eb970ce5a18bec7165f016df8238566, checked firsthand this run.

## Guardrails kept

- Local-staging-only: no GitHub push, no PR, no repo writes, no git commits, no deletions, no overwrites. wiring-manifest.json, INVENTORY.md, wiring-loader.ts untouched (upstream 0 changed, so verification-batch land with NO manifest change). No repo was touched.
- No Tekken-derived or unclear-origin material pulled/wired/staged for public push; CMU/open or Quaternius CC0 motion only, local staging only. No new file pulled this run (0 new files).
- New files this run (2803/run1827): hidden_files/run1827-2803-hidden-a.txt, lane home run1827-2803-lane-a.txt, /tmp/run1827-2803-tmp.txt, hidden_files/run1827-2803-bulk.txt, fetch_upstream_2803_run1827_land.py, hidden_files/wh_batch2803_run1827_fresh_upstream.json, hidden_files/wh_batch2803_run1827_loader_check.mts, hidden_files/wh_batch2803_run1827_loader_check.log, /tmp run1827 pages/prs captures, and this land file.

## Next

- Next batch: 2804 WALK (rotation WALK -> RUN -> DANCE -> GUARD).
- Owed (with counts): retarget 0/128 = 0 pct (firsthand verified this run: 128/128 pending); pending_not_wired 3 (intro, attack-kick from 143_24, A_TPose) held with documented reasons (firsthand verified); Pages still 404 (9,115 B not-found page, firsthand verified this run) — live deploy/playtest not claimed; PR #428 and PR #429 still pending Mars (firsthand re-verified this run via API: 14 open PRs, #428 and #429 open).

## Self-verification (appended after first write)

- First-write size: 11882 B
- Lane-home BATCH count before: BATCH-*.md 2676; *-SUMMARY.md 2672; *-LAND-SUMMARY.md 256
- Lane-home BATCH count after (with this file): BATCH-*.md 2677; *-SUMMARY.md 2673; *-LAND-SUMMARY.md 257
