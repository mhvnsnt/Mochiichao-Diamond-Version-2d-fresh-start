# BATCH 2725 RUN — LAND SUMMARY

Verdict: LANDED (verification batch, no manifest change — upstream 0 changed)

- Batch: 2725 RUN
- Run: 2026-11-28 01:50 CST autonomous-continue run (worker session, firsthand only)
- Rotation: WALK -> RUN -> DANCE -> GUARD. Previous 2724 WALK landed; this 2725 RUN; next 2726 DANCE.
- Scope: LOCAL-STAGING-ONLY. No GitHub push, no PR, no work-clone git changes, no src/assets changes, no repo writes, no deletions, no overwrites. Every file written is new with a 2725/run2725-distinct name.

## Duplicate guard

- Checked lane home, goal hidden_files, /tmp, home root ~/ for BATCH-2725* before any 2725 write and re-checked immediately before writing this land file.
- Result both times: no BATCH-2725* file existed (No such file or directory, all four locations). No duplicate; land proceeded.
- Lane-home BATCH counts before this land file: BATCH-*.md 2594; *-SUMMARY.md 2590; *-LAND-SUMMARY.md 178. After: see self-verification block.

## Gate probes (this run's own series)

- hidden_files animw2725-run2725a.txt: create rc=0, append1 rc=0, append2 rc=0; 101 B, md5 35c52615b61880655b8d7d3cbf8cf474; tail verified (create/append1/append2 lines).
- /tmp animw2725-run2725b.txt: create rc=0, append1 rc=0, append2 rc=0; 101 B, md5 f94d2d489ae52387ffcba2a691620073; tail verified.
- hidden_files animw2725-bulk-run2725.txt: 5,500 B bulk rc=0, md5 23350b3ee6f02028c2d68babc7aa78b9.
- Gate: FULL-OK (both paths writable, appends and bulk landed). All probe writes used printf with text as argument.

## Previous-batch verification (firsthand stat/md5sum, not re-landed)

- BATCH-2724-WALK-LAND-SUMMARY.md: 10,872 B, md5 e01a216693c7321700f8f97d24442be9, mtime 2026-11-28 07:49:07 UTC.
- BATCH-2721-RUN-LAND-SUMMARY.md (previous RUN): 8,961 B, md5 ad99b5cbc065a9a419efd3e6ec7ab444, mtime 2026-11-28 07:38:19 UTC.

## Upstream re-verification (fresh fetch this run)

- Proved GitHub access first with the connector helper harmless read (github_api.py me returned login mhvnsnt, rc=0).
- Created fetch_upstream_2725_run2725_land.py (2,545 B, md5 2348da43d057d82bfdc70b90162961e4, lane home) adapted from fetch_upstream_2724_w0147_land.py: same 6 candidate dirs, same custom.github-api route (dynamic_credentials add_surrogate_to_request, api.github.com only, no redirects); docstring/dest updated to 2725 RUN, dest wh_batch2725_run2725_fresh_upstream.json in hidden_files.
- Ran it fresh, rc=0. Output wh_batch2725_run2725_fresh_upstream.json: 9,200 B, md5 624099ffcbf609e540dd7239aad7c87d.
- Per-dir counts (6 dirs, 62 entries total): AshLane-prototype/public/motion/ual 5; cape-jones/3d-assets/animation/mocap-cmu 15; cape-jones/3d-assets/animation/mocap-sit 2; western-heart/anims/show/cape-jones 13; western-heart/assets/free-pull-1/cmu-mocap/fighting 16; western-heart/game/assets/anim/oss/community 11.
- Byte-diff vs 2724 baseline (wh_batch2724_w0147_fresh_upstream.json, 9,200 B, md5 624099ffcbf609e540dd7239aad7c87d): cmp identical, cmp rc=0. Changed: 0/62 = 0 percent. No new candidate file; nothing to wire or pull this run.
- Main heads as observed by this fetch: western-heart 54cf05f4e1ecdbaf76aad15b01f2139627a2ee8a (2026-11-27T22:08:24Z, Merge PR #1868); fresh-start 2f544714362d992a42947d9c76692859148ce281 (2026-11-27T16:06:59Z, Merge PR #431).
- Pages https://mhvnsnt.github.io/Mochiichao-Diamond-Version-2d-fresh-start/ : HTTP 404, 9,115 B (GitHub Pages Site not found), curl rc=0. Pages still 404 — not a pass; recorded plainly.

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
- Loader check: created wh_batch2725_run2725_loader_check.mts (1,649 B, md5 836885c2fa9b96dcaa8cdbf8ae1ab262) and ran with Node against wiring-loader.ts, rc=0. Log wh_batch2725_run2725_loader_check.log: 5,729 B, md5 a86046f3399056c800d6e90c5e2ce498.
- Loader sweep: clips 128; human-player actions 88 resolve 88/88; human-npc actions 88 resolve 88/88.
- RUN-family resolutions: run => quat-run | Sprint_Loop | frames 0-16 | verified-direct-preview | previews/run.png. jog => quat-jog | Jog_Fwd_Loop | frames 0-22 | verified-direct-preview | previews/b3-quat-Jog_Fwd_Loop.png. Run-family actions in clips: jog, run (2 actions, 3 clips total including cj-run-02-03 as second run clip).
- Pending resolutions: intro => null, attack-kick (from 143_24) => null, A_TPose => null — each with its pendingReason as documented in the manifest.

## Eye-check RUN family (firsthand, no new previews rendered)

- previews/run.png: 375,270 B, md5 448f38ba530accb837cbf80d920beece. Shows a gold articulated mannequin in a forward-leaning sprint stride, front leg forward bent at the knee with foot just off the ground, rear leg trailing bent, arms pumped with fists up near chest and waist, head down and forward. Clear sprint/run pose, distinct from walk and idle. Matches quat-run Sprint_Loop record (frames 0-16). PASS.
- previews/b3-quat-Jog_Fwd_Loop.png: 375,217 B, md5 21f7f64b657adb00ff037103f3517723. Shows the same gold mannequin in a more upright jogging stride, front leg extended forward, rear leg back and bent, arms in a jog pump, less forward lean than the sprint frame. Clear jog pose, distinct from walk. Matches quat-jog Jog_Fwd_Loop record (frames 0-22). PASS.
- previews/b5-run-0203-88-side.png: 332,679 B, md5 f181f997392b69949674b4c00ca00eec. Shows a grey stick/joint skeleton in side view mid-run, legs split wide fore and aft, arms bent in a running pump, torso upright with slight lean. Clear run stride in side profile. Matches cj-run-02-03 record (frames 1-174). PASS.
- Eye-check: 3/3 = 100 percent PASS.

## RUN mapping (from wiring-manifest.json, verified firsthand)

- run => quat-run | Sprint_Loop | frames 0-16 | verified-direct-preview | previews/run.png (loader first-resolved for run).
- run => cj-run-02-03 | 02_03 (cape-jones motion) | frames 1-174 | verified-direct-preview | previews/b5-run-0203-88-side.png (second run clip).
- jog => quat-jog | Jog_Fwd_Loop | frames 0-22 | verified-direct-preview | previews/b3-quat-Jog_Fwd_Loop.png.

## System state

- Boot btime (/proc/stat): 1795851032.
- Disk: /home/hatch 150G total, 113G used, 36G available (76 percent used); /tmp tmpfs 512M total, 11M used, 502M available (2 percent used).
- Live Pages https://mhvnsnt.github.io/Mochiichao-Diamond-Version-2d-fresh-start/ : HTTP 404, 9,115 B, checked firsthand this run.

## Guardrails kept

- Local-staging-only: no GitHub push, no PR, no work-clone git changes, no src/assets changes, no repo writes, no deletions, no overwrites. wiring-manifest.json, INVENTORY.md, RETARGET-NOTES.md, wiring-loader.ts untouched (upstream 0 changed, so verification-batch land with NO manifest change). sprites-bake/rigged/ not read or touched.
- No Tekken-derived or unclear-origin material pulled/wired/staged for public push; CMU/open or Quaternius CC0 motion only, local staging only. No new file pulled this run (0 new files).
- New files this run: hidden_files/animw2725-run2725a.txt, /tmp/animw2725-run2725b.txt, hidden_files/animw2725-bulk-run2725.txt, fetch_upstream_2725_run2725_land.py, hidden_files/wh_batch2725_run2725_fresh_upstream.json, wh_batch2725_run2725_loader_check.mts, wh_batch2725_run2725_loader_check.log, /tmp/animw2725_pages.html, and this land file.

## Next

- Next batch: 2726 DANCE (rotation WALK -> RUN -> DANCE -> GUARD).
- Owed (unchanged, with counts): retarget 0/128 = 0 percent; pending_not_wired 3 (intro, attack-kick from 143_24, A_TPose) held with documented reasons; Pages still 404 (9,115 B not-found page) — live deploy/playtest not claimed.

## Self-verification (appended after first write)

- First-write size: 8963 B
- First-write md5: 113e694dbc72ee93f70a5ff05539a998
- First-write lines: 82
- Lane-home BATCH count before: BATCH-*.md 2594; *-SUMMARY.md 2590; *-LAND-SUMMARY.md 178
- Lane-home BATCH count after (with this file): BATCH-*.md 2595; *-SUMMARY.md 2591; *-LAND-SUMMARY.md 179
- Verify: stat/md5sum on this file after append (final on-disk values reported to parent).
