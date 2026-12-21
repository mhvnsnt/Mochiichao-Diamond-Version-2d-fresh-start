# CHECK-ONLY — 2811 GUARD verified, landed by parallel run2355 (run2357, 2026-12-04 23:57 CST)

Verdict: CHECK-ONLY PASS. Nothing landed by this run, nothing edited, no push, no manifest change.

- Batch checked: 2811 GUARD. Rotation WALK -> RUN -> DANCE -> GUARD. Chain: 2810 DANCE -> 2811 GUARD -> next 2812 WALK.
- Reason held: at this run's start (23:57 CST / 05:57 UTC) a parallel animation-wiring LAND worker for 2811 GUARD was already active (worker series run2355, scheduled 23:55 CST autonomous-continue, subagent 78506260-1058-4a94-8faa-5ec77909932f, running 39s at first check). Landing 2811 again would clobber that land, so this run verified firsthand check-only, per lane precedent CHECKONLY-2579-GUARD-animw2579chk.md.
- 2811 status at start: no BATCH-2811* land file in lane home; run2355 gate probes + fetch_upstream_2811_run2355_land.py + wh_batch2811_run2355_fresh_upstream.json already present.
- 2811 status at end: BATCH-2811-GUARD-LAND-SUMMARY.md landed by run2355 during this run — 13,003 B, 97 lines, md5 e0f313df500e2f9aedea339d34b8e456, mtime 2026-12-05 05:58:35 UTC. Read in full by this run; its upstream / loader / manifest / Pages / PR claims match this run's independent firsthand checks below, mismatches: none.
- Scope: LOCAL-STAGING-ONLY in western-heart-anims lane home and goal hidden_files plus /tmp. No GitHub push, no PR, no repo writes, no git commits, no deletions, no overwrites. Manifest/INVENTORY/loader READ-ONLY. Every file written by this run is new with a run2357-distinct name.

## Gate probes (series run2357, firsthand, ~05:58 UTC)

- hidden_files run2357-2811-gate-hidden.txt create rc=0, append rc=0; 57 B, md5 6872998d53f7d0a22e731d9193966425; content verified.
- Lane home run2357-2811-gate-lane.txt create rc=0, append rc=0; 53 B, md5 058430fc949f52de643384d47178175c; content verified.
- /tmp run2357-2811-gate-tmp.txt create rc=0, append rc=0; 51 B, md5 f6c681291ec7d27b36a4f822c3448d15; content verified.
- Home ~/run2357-2811-gate-home.txt create rc=0, append rc=0; 53 B, md5 cc1d043de761aa7fe0784738aa6b8eef; content verified.
- hidden_files run2357-2811-bulk.txt 5,500 B bulk rc=0, md5 23350b3ee6f02028c2d68babc7aa78b9.
- Gate: FULL-OK. Boot btime (/proc/stat): 1796448500. Disk: /home/hatch 150G total, 112G used, 37G available (76% used); /tmp tmpfs 512M total, 15M used, 498M available (3% used at end check).
- All probe writes used printf with text as argument (never a percent sign in the format string).

## Previous-batch verification (firsthand stat/md5sum)

- BATCH-2810-DANCE-LAND-SUMMARY.md: 14,493 B, 97 lines, md5 ceb9edfddc8ae1b1def8551b0d3b0f47, mtime 2026-12-05 05:49:01 UTC.
- BATCH-2809-RUN-LAND-SUMMARY.md: 13,012 B, 94 lines, md5 929695e08e88212b1c6dbae3782304f6.
- Lane-home BATCH counts at end check: BATCH-*.md 2685; *-SUMMARY.md 2681; *-LAND-SUMMARY.md 265 (2811 land included; +1 vs 2810 after-count 2684/2680/264).

## Upstream re-verification (fresh fetch this run)

- Proved GitHub access first with python3 ~/workspace/custom-connectors/custom.github-api/bin/github_api.py me (returned login mhvnsnt, rc=0).
- Created fetch_upstream_2811_run2357_check.py (2,676 B, md5 422a48872340c35727fc8924cf91f59d, lane home), same 6 candidate dirs, same custom.github-api route (dynamic_credentials add_surrogate_to_request, api.github.com only, no redirects); dest wh_batch2811_run2357_check_fresh_upstream.json in hidden_files. Dest verified by grep before the fetch ran.
- Ran it fresh, rc=0. Output: 9,200 B, md5 624099ffcbf609e540dd7239aad7c87d.
- Per-dir counts (6 dirs, 62 entries total): AshLane-prototype/public/motion/ual 5; cape-jones/3d-assets/animation/mocap-cmu 15; cape-jones/3d-assets/animation/mocap-sit 2; western-heart/anims/show/cape-jones 13; western-heart/assets/free-pull-1/cmu-mocap/fighting 16; western-heart/game/assets/anim/oss/community 11.
- Byte-diff vs 2810 baseline (wh_batch2810_run2347_fresh_upstream.json, 9,200 B, md5 624099ffcbf609e540dd7239aad7c87d): cmp identical, cmp rc=0. Changed: 0/62 = 0%. Also cmp identical vs run2355's wh_batch2811_run2355_fresh_upstream.json (same md5), cmp rc=0. No new candidate file; nothing to wire or pull. No unwired animation batch remains.
- Main heads as observed by this fetch: western-heart 39c142e5add6e38fc4afa3833681181f5ea13155 (2026-12-05T03:07:36Z, Merge PR #1889 workshop/studio system); fresh-start 4d43886e6b0122c8160409a41c6a2b096ec63fed (2026-12-05T02:59:21Z, Merge PR #432 workshop/studio system). Neither head touches any of the 6 candidate dirs (0/62 changed).
- Pages https://mhvnsnt.github.io/Mochiichao-Diamond-Version-2d-fresh-start/ : HTTP 404, 9,115 B (GitHub Pages Site not found), curl rc=0, md5 1eb970ce5a18bec7165f016df8238566, capture /tmp/run2357-2811-pages.html. Pages still 404 — not a pass; recorded plainly. Playable/deployable NOT claimed.
- Open PRs re-verified firsthand via github_api.py read --path /repos/mhvnsnt/Mochiichao-Diamond-Version-2d-fresh-start/pulls: 14 open PRs [429, 428, 312, 58, 57, 56, 55, 54, 53, 52, 51, 49, 48, 47], including #428 and #429, both open.

## Manifest + loader (read-only except new check files)

- wiring-manifest.json: 158,555 B, 3,310 lines, md5 5fea771be977af36996052af5091355d, mtime 2026-11-24 06:12:26 UTC. NOT edited.
- INVENTORY.md: 64,015 B, 414 lines, md5 a34f1491b0711723af27593d4d720659, mtime 2026-11-21 19:09:55 UTC. NOT edited.
- wiring-loader.ts: 10,850 B, 258 lines, md5 e0f9940cc2ec8c0958dcc8f4378d37a9, mtime 2026-11-24 06:13:07 UTC. NOT edited.
- Clips wired: 128. Distinct clip actions: 88. Action vocabulary: 84 entries.
- Counts (manifest field counts): files_pulled 58; total_bytes 115,629,453; clips_wired 128; previews_rendered 209; pending_actions 3.
- Verification mix: verified-direct-preview 111, verified-joint-render 10, partial-direct-preview 5, verified-fk-stick-render 2 (111+10+5+2 = 128).
- Staging totals (firsthand recount): 58 files / 115,629,453 B (staging 41 / 69,784,272 + staging-cape-jones 15 / 37,930,757 + staging-ual2 2 / 7,914,424) — matches manifest counts exactly. Previews on disk: 209.
- Staged missing: 0/128 = 0%. Previews missing: 0/128 = 0%.
- pending_not_wired: 3 — intro; attack-kick (from 143_24); A_TPose. All resolve to null with documented reasons. No segment invented.
- Retarget: 0/128 = 0% done (all 128 clips retarget_status pending).
- Wiring completeness: upstream candidates wired 62/62 = 100%; clips 128; actions resolving per slot 88/88 = 100% (both slots, loader sweep below); pending 3 held with reasons; retarget 0/128 = 0% (owed, not claimed).
- Loader check: created wh_batch2811_run2357_loader_check.mts (1,898 B, md5 cf6dedf0afba2e4c1880d9e4d96bfa32, in goal hidden_files, GUARD-family filter /guard/i) and ran with Bun (/opt/hatch-image/bin/bun run), rc=0. Log wh_batch2811_run2357_loader_check.log: 4,754 B, 19 lines, md5 7d6f0d3e947363daade2e31258dc6753 (in goal hidden_files).
- Loader sweep: clips 128; human-player actions 88 resolve 88/88 = 100%; human-npc actions 88 resolve 88/88 = 100%.
- GUARD-family resolutions (loader lines exactly as printed): guard => cmu-guard-13-17 | 13_17 (Boxing) TRIMMED guard hold | frames 3176-3296 TRIM (preview 3236) | verified-direct-preview | previews/b2-guard-1317-3236.png; guard-sword => ual2-guard-sword | Sword_Block | frames 0-29 | verified-direct-preview | previews/b4-ual2-Sword_Block.png. Guard-family actions in clips: ["guard","guard-sword"] (2 actions, 3 clips total).
- Pending resolutions: intro => null, attack-kick (from 143_24) => null, A_TPose => null, each with its pendingReason as documented in the manifest (full reason strings in loader log). Retarget_status counts: {"pending":128}.

## Eye-check GUARD family (firsthand, no new previews rendered)

- previews/b2-guard-1317-3236.png: 343,278 B, md5 572dbcce1e9e95ced921fd38a9800822. What I see: a gray stick skeleton with both arms raised and bent in front of the chest/face, torso upright, legs in a staggered fighting stance with one foot forward and the other back — a held boxing guard, not a neutral stand. CONSISTENT with cmu-guard-13-17 13_17 TRIMMED guard hold, frames 3176-3296 (preview 3236), verified-direct-preview. Verdict: PASS/CONSISTENT.
- previews/b3-quat-Punch_Enter.png: 380,967 B, md5 6300c69db666290eca34df1d2aceaf60. What I see: the gold mannequin with fists raised tight to the face, elbows tucked, head tucked, legs mid-step with one foot leading — entering a fighting guard. CONSISTENT with quat-guard-enter Punch_Enter, frames 0-20, verified-direct-preview. Verdict: PASS/CONSISTENT.
- previews/b4-ual2-Sword_Block.png: 390,012 B, md5 808c2ceb8b5c385dcfcf5b7d5c44119b. What I see: the gold mannequin in a wide athletic stance — knees bent, torso turned, one arm forward-down, the other arm back, feet staggered; no sword prop present, pose only. CONSISTENT with ual2-guard-sword Sword_Block, frames 0-29, verified-direct-preview (sword prop absent in preview, as the manifest note records). Verdict: PASS/CONSISTENT.
- Eye-check: 3/3 = 100% PASS (3 guard-family preview files viewed firsthand, covering all 3 guard clips).

## GUARD mapping (from wiring-manifest.json, verified firsthand)

- guard => cmu-guard-13-17 | 13_17 (Boxing) TRIMMED guard hold | frames 3176-3296 TRIM (preview 3236) | verified-direct-preview | previews/b2-guard-1317-3236.png (loader first-resolved for guard).
- guard => quat-guard-enter | Punch_Enter | frames 0-20 | verified-direct-preview | previews/b3-quat-Punch_Enter.png.
- guard-sword => ual2-guard-sword | Sword_Block | frames 0-29 | verified-direct-preview | previews/b4-ual2-Sword_Block.png.
- All three guard-family clips: retarget_status = pending.

## Guardrails kept

- Local-staging-only: no GitHub push, no PR, no repo writes, no git commits, no deletions, no overwrites. wiring-manifest.json, INVENTORY.md, wiring-loader.ts untouched. No repo was touched. No work-clone git changes, no src/assets/ changes.
- No Tekken-derived or unclear-origin material pulled/wired/staged for public push; CMU/open or Quaternius CC0 motion only, local staging only. No new file pulled this run (0 new files). No payments, no Kaggle notebook/dataset creation, no paid tools.
- New files this run (run2357): hidden_files/run2357-2811-gate-hidden.txt, lane home run2357-2811-gate-lane.txt, /tmp/run2357-2811-gate-tmp.txt, ~/run2357-2811-gate-home.txt, hidden_files/run2357-2811-bulk.txt, fetch_upstream_2811_run2357_check.py, hidden_files/wh_batch2811_run2357_check_fresh_upstream.json, hidden_files/wh_batch2811_run2357_loader_check.mts, hidden_files/wh_batch2811_run2357_loader_check.log, /tmp/run2357-2811-pages.html, /tmp/run2357-2811-prs.json, and this check-only file.

## Next

- Next batch: 2812 WALK (rotation WALK -> RUN -> DANCE -> GUARD). This run did NOT land 2812 — held to avoid racing the next dispatch; no 2812 files existed at end check, and no 2812 worker was active at end check.
- Owed (with counts): retarget 0/128 = 0% (128/128 pending, firsthand verified); pending_not_wired 3 (intro, attack-kick from 143_24, A_TPose) held with documented reasons; Pages still 404 (9,115 B not-found page, firsthand verified) — live deploy/playtest not claimed; PR #428 and PR #429 still pending Mars (14 open PRs, firsthand re-verified).
- Inventory fully wired: upstream candidates 62/62 = 100%, clips 128, no unwired animation batch remains. The only INVENTORY CANDIDATE files never pulled are the 8 Quaternius character-part GLBs (hair/eyebrow meshes, not animation clips — deliberately excluded as meshes-not-clips since Stage 2 batch 1, per STAGE-2-SUMMARY.md).
