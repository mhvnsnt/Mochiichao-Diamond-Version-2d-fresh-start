# BATCH 2812 WALK — LAND SUMMARY

Verdict: LANDED (verification batch, no manifest change — upstream 0 changed)

- Batch: 2812 WALK
- Run: 2026-12-05 00:00 CST scheduled animation-wiring run (worker series run0000, firsthand only)
- Rotation: WALK -> RUN -> DANCE -> GUARD. Chain position: 2811 GUARD -> 2812 WALK (this batch) -> next 2813 RUN. Landing stands by ACTION (WALK).
- Scope: LOCAL-STAGING-ONLY in western-heart-anims lane home and goal hidden_files plus /tmp and home probe files. No GitHub push, no PR, no repo writes, no git commits, no deletions, no overwrites. Every file written is new with a 2812/run0000-distinct name. No repo was touched. Manifest/INVENTORY/loader are READ-ONLY this run (upstream 0 changed, so verification batch with NO manifest change — verified fresh this run, not assumed).

## Duplicate guard

- Checked lane home for BATCH-2812* before any 2812 land write: NONE lane. Checked goal hidden_files for *2812*: NONE hidden. No collision; land proceeded.
- Lane-home BATCH counts before this land file (firsthand recount this run): BATCH-*.md 2685; *-SUMMARY.md 2681; *-LAND-SUMMARY.md 265. After: see self-verification block.

## Gate probes (this run's own series run0000)

- hidden_files worker-probe-2812-run0000-a.txt create rc=0, append rc=0; 70 B, md5 73873573be76e5482ed8e02b94ead63d; content verified.
- Lane home worker-probe-2812-run0000-b.txt create rc=0, append rc=0; 66 B, md5 b71e1047fa8c9744dc7894436b5a798e; content verified.
- /tmp worker-probe-2812-run0000-c.txt create rc=0, append rc=0; 64 B, md5 b2e4bf509e1c5aa4e8ff5ff13d281380; content verified.
- Home ~/worker-probe-2812-run0000-d.txt create rc=0, append rc=0; 66 B, md5 3e93276d59f2f019bdecfb5325d1ff02; content verified.
- hidden_files worker-bulk-2812-run0000.txt 5,500 B bulk rc=0, md5 23350b3ee6f02028c2d68babc7aa78b9.
- Gate: FULL-OK (all paths writable, creates + appends + bulk landed rc=0, sizes/md5s/content verified firsthand). All probe writes used printf with text as argument (never a percent sign in the format string).
- Boot btime (/proc/stat): 1796448500.

## Previous-batch verification (firsthand stat/md5sum)

- BATCH-2811-GUARD-LAND-SUMMARY.md (immediate previous): 13,003 B, 97 lines, md5 e0f313df500e2f9aedea339d34b8e456. Matches parent observation exactly.
- wiring-manifest.json: 158,555 B, 3,310 lines, md5 5fea771be977af36996052af5091355d.
- INVENTORY.md: 64,015 B, 414 lines, md5 a34f1491b0711723af27593d4d720659.
- wiring-loader.ts: 10,850 B, 258 lines, md5 e0f9940cc2ec8c0958dcc8f4378d37a9.
- wh_batch2811_run2355_fresh_upstream.json (baseline): 9,200 B, md5 624099ffcbf609e540dd7239aad7c87d.
- Mismatches: none.

## Upstream re-verification (fresh fetch this run)

- Proved GitHub access first with python3 ~/workspace/custom-connectors/custom.github-api/bin/github_api.py me (returned login mhvnsnt, rc=0).
- Created fetch_upstream_2812_run0000_land.py (2,546 B, md5 2d5b869270ca57a050cd851470f33b1f, lane home) adapted from fetch_upstream_2811_run2355_land.py: same 6 candidate dirs, same custom.github-api route (dynamic_credentials add_surrogate_to_request, api.github.com only, no redirects); dest wh_batch2812_run0000_fresh_upstream.json in hidden_files. Dest verified by grep before the fetch ran.
- Ran it fresh, rc=0. Output wh_batch2812_run0000_fresh_upstream.json: 9,200 B, md5 624099ffcbf609e540dd7239aad7c87d.
- Per-dir counts (6 dirs, 62 entries total): AshLane-prototype/public/motion/ual 5; cape-jones/3d-assets/animation/mocap-cmu 15; cape-jones/3d-assets/animation/mocap-sit 2; western-heart/anims/show/cape-jones 13; western-heart/assets/free-pull-1/cmu-mocap/fighting 16; western-heart/game/assets/anim/oss/community 11.
- Byte-diff vs 2811 baseline (wh_batch2811_run2355_fresh_upstream.json, 9,200 B, md5 624099ffcbf609e540dd7239aad7c87d): cmp identical, cmp rc=0. Changed: 0/62 = 0%. No new candidate file; nothing to wire or pull this run. Verification batch with NO manifest change.
- Main heads as observed by this fetch: western-heart 39c142e5add6e38fc4afa3833681181f5ea13155 (2026-12-05T03:07:36Z, Merge PR #1889 workshop/studio system); fresh-start 4d43886e6b0122c8160409a41c6a2b096ec63fed (2026-12-05T02:59:21Z, Merge PR #432 workshop/studio system). Neither head touches any of the 6 candidate dirs (0/62 changed above), so no new clip exists to pull.
- Pages https://mhvnsnt.github.io/Mochiichao-Diamond-Version-2d-fresh-start/ : HTTP 404, 9,115 B (GitHub Pages Site not found), curl rc=0, md5 1eb970ce5a18bec7165f016df8238566; browser.open also HTTP 404. Pages still 404 — not a pass; recorded plainly. Playable/deployable NOT claimed.
- Open PRs re-verified firsthand this run via github_api.py read --path /repos/mhvnsnt/Mochiichao-Diamond-Version-2d-fresh-start/pulls?per_page=100: 14 open PRs [47, 48, 49, 51, 52, 53, 54, 55, 56, 57, 58, 312, 428, 429], including #428 and #429, both open.

## Manifest + loader (read-only except new check files)

- wiring-manifest.json: 158,555 B, 3,310 lines, md5 5fea771be977af36996052af5091355d. NOT edited this run (upstream 0 changed, so verification batch with NO manifest change).
- INVENTORY.md: 64,015 B, 414 lines, md5 a34f1491b0711723af27593d4d720659. NOT edited.
- wiring-loader.ts: 10,850 B, 258 lines, md5 e0f9940cc2ec8c0958dcc8f4378d37a9. NOT edited.
- Clips wired: 128. Distinct clip actions: 88. Action vocabulary (manifest field action_vocabulary): 84 entries.
- Counts (manifest field counts): files_pulled 58; total_bytes 115,629,453; clips_wired 128; previews_rendered 209; pending_actions 3.
- Verification mix: verified-direct-preview 111, verified-joint-render 10, partial-direct-preview 5, verified-fk-stick-render 2 (111+10+5+2 = 128).
- Staging totals (firsthand recount this run): 58 files / 115,629,453 B (staging 41 / 69,784,272 + staging-cape-jones 15 / 37,930,757 + staging-ual2 2 / 7,914,424) — matches manifest counts exactly. Previews on disk: 209.
- Staged missing: 0/128 = 0%. Previews missing: 0/128 = 0% (firsthand existence check this run over all 128 clips staged_path and preview fields).
- pending_not_wired: 3 — intro; attack-kick (from 143_24); A_TPose. All correctly resolve to null with documented reasons (no intro-distinct segment exists; 143_24 is wired as attack-knee, no clean kick apex; A_TPose is a bind pose, never an action). No segment invented.
- Retarget: 0/128 = 0% done (all 128 clips retarget_status pending; retarget_pending_creatures: dorowani NOT wired, gabu NOT wired — humanoid clips are retarget-pending until skeleton match + creature-rig render proof).
- Wiring completeness: upstream candidates wired 62/62 = 100%; clips 128; actions resolving per slot 88/88 = 100% (both slots, see loader sweep); pending 3 held with reasons; retarget 0/128 = 0% (owed, not claimed).
- Loader check: created wh_batch2812_run0000_loader_check.mts (1,926 B, md5 f07804ed0a2cb3338463094e103adb7e, in goal hidden_files, WALK-family filter /walk/i and absolute loader/manifest paths, plus pending/retarget reporting) and ran with Bun (/opt/hatch-image/bin/bun run) against wiring-loader.ts, rc=0. Log wh_batch2812_run0000_loader_check.log: 5,766 B, 25 lines, md5 a596aabf493b712c4944638dc4511b06 (in goal hidden_files).
- Loader sweep: clips 128; human-player actions 88 resolve 88/88 = 100%; human-npc actions 88 resolve 88/88 = 100%.
- WALK-family resolutions (loader lines exactly as printed): walk => quat-walk | Walk_Loop | frames 0-32 | verified-direct-preview | previews/walk.png (loader first-resolved for walk); walk-formal => quat-walk-formal | Walk_Formal_Loop | frames 0-32 | verified-direct-preview | previews/b3-quat-Walk_Formal_Loop.png; walk-carry => ual2-walk-carry | Walk_Carry_Loop | frames 0-48 | verified-direct-preview | previews/b4-ual2-Walk_Carry_Loop.png; walk-zombie => ual2-walk-zombie | Zombie_Walk_Fwd_Loop | frames 0-32 | verified-direct-preview | previews/b4-ual2-Zombie_Walk_Fwd_Loop.png; crouch-walk => quat-crouch-walk | Crouch_Fwd_Loop | frames 0-48 | verified-direct-preview | previews/b3-quat-Crouch_Fwd_Loop.png. Context checks: guard => cmu-guard-13-17, run => quat-run Sprint_Loop, idle => quat-idle Idle_Loop, sit => quat-sit Sitting_Idle_Loop — all resolve. Walk-family actions in clips: ["crouch-walk","walk","walk-carry","walk-formal","walk-zombie"] (5 actions, 7 clips total; exhaustive clip lines in loader log).
- Pending resolutions: intro => null, attack-kick (from 143_24) => null, A_TPose => null — each with its pendingReason as documented in the manifest (full reason strings in loader log). Retarget_status counts from loader: {"pending":128}.

## Eye-check WALK family (firsthand, no new previews rendered)

WALK-family list re-derived from wiring-manifest.json this run (action /walk/i): 7 clips, 5 actions, 7 previews — previews/walk.png, previews/b5-walk-0201-173-side.png, previews/b5-walk-0701-159-side.png, previews/b3-quat-Crouch_Fwd_Loop.png, previews/b3-quat-Walk_Formal_Loop.png, previews/b4-ual2-Walk_Carry_Loop.png, previews/b4-ual2-Zombie_Walk_Fwd_Loop.png. All 7 viewed firsthand via muse.read.

- previews/walk.png: 378,836 B, md5 2cadfb9aca0e68e8d3acdf7b2654cd9b, 640x640. What I see: gold mannequin mid-stride — one leg forward planted, the other trailing on toe, arms swinging low opposite the legs, torso upright with slight forward lean. A normal walking gait, not a stand. CONSISTENT with quat-walk Walk_Loop, frames 0-32, verified-direct-preview. Verdict: PASS/CONSISTENT.
- previews/b5-walk-0201-173-side.png: 319,455 B, md5 c467137825e49f00278b72c3183fd784, 640x640. What I see: gray stick skeleton in side view, legs in a split stride (one forward with bent knee, one back), arms low in swing. CONSISTENT with cj-walk-02-01 02_01 (cape-jones motion), frames 1-344, verified-direct-preview. Verdict: PASS/CONSISTENT.
- previews/b5-walk-0701-159-side.png: 325,027 B, md5 1f582443b0547a2d1665bd8c46e70c28, 640x640. What I see: gray stick skeleton in side view, legs split mid-stride, arms swinging opposite. CONSISTENT with cj-walk-07-01 07_01 (cape-jones motion), frames 1-317, verified-direct-preview. Verdict: PASS/CONSISTENT.
- previews/b3-quat-Crouch_Fwd_Loop.png: 384,484 B, md5 0c72d1fcbe4d7c3cfc0c79ab23a69d3b, 640x640. What I see: gold mannequin deeply crouched — knees bent, torso hunched forward, head down, arms low near the knees, one foot forward. A crouch-walk, not an upright walk. CONSISTENT with quat-crouch-walk Crouch_Fwd_Loop, frames 0-48, verified-direct-preview. Verdict: PASS/CONSISTENT.
- previews/b3-quat-Walk_Formal_Loop.png: 381,257 B, md5 6ef02cea0e88d9dbce2b36c493a040b8, 640x640. What I see: gold mannequin upright and stiff, arms held close at the sides, legs mid-step with one foot forward — a formal marching walk, more rigid than the casual Walk_Loop. CONSISTENT with quat-walk-formal Walk_Formal_Loop, frames 0-32, verified-direct-preview. Verdict: PASS/CONSISTENT.
- previews/b4-ual2-Walk_Carry_Loop.png: 386,824 B, md5 f0ca0b02c11f4e3743f06c76c4654768, 640x640. What I see: gold mannequin mid-stride with both arms bent forward at chest height as if carrying an object (no prop present, pose only). CONSISTENT with ual2-walk-carry Walk_Carry_Loop, frames 0-48, verified-direct-preview. Verdict: PASS/CONSISTENT.
- previews/b4-ual2-Zombie_Walk_Fwd_Loop.png: 388,059 B, md5 977278482c69bf3f4994bac3624c2cf7, 640x640. What I see: gold mannequin hunched with head tilted down, arms dangling limp, legs in a shuffling wide step. A zombie shuffle, not a normal walk. CONSISTENT with ual2-walk-zombie Zombie_Walk_Fwd_Loop, frames 0-32, verified-direct-preview. Verdict: PASS/CONSISTENT.
- Eye-check: 7/7 = 100% PASS (7 walk-family preview files viewed firsthand, covering all 7 walk clips).

## WALK mapping (from wiring-manifest.json, verified firsthand)

- walk => quat-walk | Walk_Loop | frames 0-32 | verified-direct-preview | previews/walk.png (loader first-resolved for walk).
- walk => cj-walk-02-01 | 02_01 (cape-jones motion) | frames 1-344 | verified-direct-preview | previews/b5-walk-0201-173-side.png.
- walk => cj-walk-07-01 | 07_01 (cape-jones motion) | frames 1-317 | verified-direct-preview | previews/b5-walk-0701-159-side.png.
- walk-formal => quat-walk-formal | Walk_Formal_Loop | frames 0-32 | verified-direct-preview | previews/b3-quat-Walk_Formal_Loop.png.
- walk-carry => ual2-walk-carry | Walk_Carry_Loop | frames 0-48 | verified-direct-preview | previews/b4-ual2-Walk_Carry_Loop.png.
- walk-zombie => ual2-walk-zombie | Zombie_Walk_Fwd_Loop | frames 0-32 | verified-direct-preview | previews/b4-ual2-Zombie_Walk_Fwd_Loop.png.
- crouch-walk => quat-crouch-walk | Crouch_Fwd_Loop | frames 0-48 | verified-direct-preview | previews/b3-quat-Crouch_Fwd_Loop.png.
- All seven walk-family clips: retarget_status = pending.

## System state

- Boot btime (/proc/stat): 1796448500.
- Disk: /home/hatch 150G total, 112G used, 37G available (76% used); /tmp tmpfs 512M total, 30M used, 483M available (6% used).
- Live Pages https://mhvnsnt.github.io/Mochiichao-Diamond-Version-2d-fresh-start/ : HTTP 404, 9,115 B, md5 1eb970ce5a18bec7165f016df8238566, checked firsthand this run (curl + browser.open both 404).

## Guardrails kept

- Local-staging-only: no GitHub push, no PR, no repo writes, no git commits, no deletions, no overwrites. wiring-manifest.json, INVENTORY.md, wiring-loader.ts untouched (upstream 0 changed, so verification-batch land with NO manifest change). No repo was touched.
- No Tekken-derived or unclear-origin material pulled/wired/staged for public push; CMU/open or Quaternius CC0 motion only, local staging only. No new file pulled this run (0 new files).
- New files this run (2812/run0000): hidden_files/worker-probe-2812-run0000-a.txt, lane home worker-probe-2812-run0000-b.txt, /tmp/worker-probe-2812-run0000-c.txt, ~/worker-probe-2812-run0000-d.txt, hidden_files/worker-bulk-2812-run0000.txt, fetch_upstream_2812_run0000_land.py, hidden_files/wh_batch2812_run0000_fresh_upstream.json, hidden_files/wh_batch2812_run0000_loader_check.mts, hidden_files/wh_batch2812_run0000_loader_check.log, /tmp wh_batch2812_run0000_prs.json + wh_batch2812_run0000_pages.html captures, and this land file.

## Next

- Next batch: 2813 RUN (rotation WALK -> RUN -> DANCE -> GUARD).
- Owed (with counts): retarget 0/128 = 0% (firsthand verified this run: 128/128 pending); pending_not_wired 3 (intro, attack-kick from 143_24, A_TPose) held with documented reasons (firsthand verified); Pages still 404 (9,115 B not-found page, firsthand verified this run) — live deploy/playtest not claimed; PR #428 and PR #429 still pending Mars (firsthand re-verified this run via API: 14 open PRs, #428 and #429 open).

## Self-verification (appended after first write)

- First-write size: 14637 B
- Lane-home BATCH count before: BATCH-*.md 2685; *-SUMMARY.md 2681; *-LAND-SUMMARY.md 265
- Lane-home BATCH count after (with this file): BATCH-*.md 2686; *-SUMMARY.md 2682; *-LAND-SUMMARY.md 266
