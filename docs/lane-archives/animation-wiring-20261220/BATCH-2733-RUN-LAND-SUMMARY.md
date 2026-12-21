# BATCH 2733 RUN — LAND SUMMARY

Verdict: LANDED (verification batch, no manifest change — upstream 0 changed)

- Batch: 2733 RUN
- Run: 2026-11-28 02:17 CST animation-wiring scheduled run (worker session, firsthand only)
- Rotation: WALK -> RUN -> DANCE -> GUARD. Previous 2732 WALK landed by the parallel 02:15 animation-wiring run (verified firsthand by this run, not re-landed); this 2733 RUN; next 2734 DANCE.
- Scope: LOCAL-STAGING-ONLY. No GitHub push, no PR, no work-clone git changes, no src/assets changes, no repo writes, no deletions, no overwrites. Every file written is new with a 2733/run0217-distinct name (plus this run's earlier 2732-targeted corroboration files, listed below).

## Duplicate guard

- Checked lane home, goal hidden_files, /tmp, home root ~/ for BATCH-2733* land files before any 2733 write and re-checked immediately before writing this land file.
- Result both times: no BATCH-2733* land file existed in any of the four locations (No such file or directory each time). No duplicate; land proceeded.
- Note on 2732: this run initially targeted 2732 WALK, completed its own upstream/loader/eye-check corroboration, then found BATCH-2732-WALK-LAND-SUMMARY.md already landed by the parallel 02:15 run at the pre-write re-check. 2732 was NOT re-landed or overwritten; this run verified it firsthand and landed the next rotation batch, 2733 RUN.
- Lane-home BATCH counts before this land file: BATCH-*.md 2602; *-SUMMARY.md 2598; *-LAND-SUMMARY.md 186. After: see self-verification block.

## Gate probes (this run's own series run0217)

- hidden_files run0217-gate-a.txt: create rc=0, append1 rc=0, append2 rc=0; 93 B, md5 f452146eadfbe6370ee2eaca499a3969; tail verified (create/append1/append2 lines).
- /tmp run0217-gate-a.txt: create rc=0, append1 rc=0, append2 rc=0; 93 B, md5 f452146eadfbe6370ee2eaca499a3969; tail verified.
- hidden_files run0217-bulk.txt: 5,500 B bulk rc=0, md5 23350b3ee6f02028c2d68babc7aa78b9.
- hidden_files run0217-gate2733-a.txt: create rc=0, append1 rc=0, append2 rc=0; 105 B, md5 36a3c1dd5e3184c113e6ba3b0e8fed86; tail verified.
- /tmp run0217-gate2733-a.txt: create rc=0, append1 rc=0, append2 rc=0; 105 B, md5 36a3c1dd5e3184c113e6ba3b0e8fed86; tail verified.
- hidden_files run0217-bulk2733.txt: 5,500 B bulk rc=0, md5 23350b3ee6f02028c2d68babc7aa78b9.
- Gate: FULL-OK (both paths writable, appends and bulk landed). All probe writes used printf with text as argument.

## Previous-batch verification (firsthand stat/md5sum, read in full, not re-landed)

- BATCH-2732-WALK-LAND-SUMMARY.md: 12,658 B, 103 lines, md5 7b68a2f4df68305cfca5f0325cff862f, mtime 2026-11-28 08:19:10 UTC. Read in full by this run; its upstream (9,200 B md5 624099ff, 0/62 changed), loader (128 clips, 88/88 both slots, walk => quat-walk), manifest (158,555 B md5 5fea771b), WALK preview md5s, and Pages (HTTP 404, 9,115 B md5 1eb970ce) claims all match this run's independent checks, including this run's own 2732-targeted corroboration fetch (fetch_upstream_2732_run0217_land.py, 2,548 B, md5 7a23af248e6218d78ccbab075f7819f1; output wh_batch2732_run0217_fresh_upstream.json 9,200 B md5 624099ff, cmp identical to the 2731 baseline) and loader check (wh_batch2732_run0217_loader_check.mts, 1,589 B, md5 50fdd9c9158622d9f141791e07e807b9; log wh_batch2732_run0217_loader_check.log, 6,146 B, 28 lines, md5 5254df446c63f943a7c44e4b246156bc).
- BATCH-2729-RUN-LAND-SUMMARY.md (previous RUN): 9,963 B, 92 lines, md5 36d6cbdc5b32c3c3e22a84e1096ed525, mtime 2026-11-28 08:08:00 UTC. Its RUN mapping and eye-check claims match this run's firsthand re-verification below.

## Upstream re-verification (fresh fetch this run)

- Proved GitHub access first with the connector helper harmless read (github_api.py me returned login mhvnsnt, rc=0).
- Created fetch_upstream_2733_run0217_land.py (2,547 B, md5 6a41468b4f45eeb003c8ba4d08fecf89, lane home) adapted from fetch_upstream_2732_run0217_land.py: same 6 candidate dirs, same custom.github-api route (dynamic_credentials add_surrogate_to_request, api.github.com only, no redirects); docstring/dest updated to 2733 RUN, dest wh_batch2733_run0217_fresh_upstream.json in hidden_files.
- Ran it fresh, rc=0. Output wh_batch2733_run0217_fresh_upstream.json: 9,200 B, md5 624099ffcbf609e540dd7239aad7c87d.
- Per-dir counts (6 dirs, 62 entries total): AshLane-prototype/public/motion/ual 5; cape-jones/3d-assets/animation/mocap-cmu 15; cape-jones/3d-assets/animation/mocap-sit 2; western-heart/anims/show/cape-jones 13; western-heart/assets/free-pull-1/cmu-mocap/fighting 16; western-heart/game/assets/anim/oss/community 11.
- Byte-diff vs 2732 baseline (wh_batch2732_run0215_fresh_upstream.json, 9,200 B, md5 624099ffcbf609e540dd7239aad7c87d): cmp identical, cmp rc=0. Changed: 0/62 = 0 percent. No new candidate file; nothing to wire or pull this run.
- Main heads as observed by this fetch: western-heart 54cf05f4e1ecdbaf76aad15b01f2139627a2ee8a (2026-11-27T22:08:24Z, Merge PR #1868); fresh-start 2f544714362d992a42947d9c76692859148ce281 (2026-11-27T16:06:59Z, Merge PR #431).
- Pages https://mhvnsnt.github.io/Mochiichao-Diamond-Version-2d-fresh-start/ : HTTP 404, 9,115 B (GitHub Pages Site not found), curl rc=0. Saved /tmp/wh_pages2733.html md5 1eb970ce5a18bec7165f016df8238566. Pages still 404 — not a pass; recorded plainly.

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
- Loader check: created wh_batch2733_run0217_loader_check.mts (1,547 B, md5 13c59489ac8a562cfb3a5e0306591994) and ran with Node against wiring-loader.ts, rc=0. Log wh_batch2733_run0217_loader_check.log: 4,918 B, 21 lines, md5 4d25ad35c99d356eb98395af675dbcc2 (in goal hidden_files). Executed filter is /run|jog|sprint/i; log output is correct.
- Loader sweep: clips 128; human-player actions 88 resolve 88/88; human-npc actions 88 resolve 88/88.
- RUN-family resolutions: run => quat-run | Sprint_Loop | frames 0-16 | verified-direct-preview | previews/run.png (loader first-resolved for run). jog => quat-jog | Jog_Fwd_Loop | frames 0-22 | verified-direct-preview | previews/b3-quat-Jog_Fwd_Loop.png. sprint => null, pendingReason null (there is no "sprint" action word; Sprint_Loop is wired under "run"). Run-family actions in clips: jog, run (2 actions, 3 clips total including cj-run-02-03 as the second run clip).
- Pending resolutions: intro => null, attack-kick (from 143_24) => null, A_TPose => null — each with its pendingReason as documented in the manifest.

## Eye-check RUN family (firsthand, no new previews rendered)

- previews/run.png: 375,270 B, md5 448f38ba530accb837cbf80d920beece, 640x640. Shows the gold articulated mannequin in a forward-leaning sprint stride, front leg planted forward, rear leg trailing bent up behind, arms bent in a running pump. Clear sprint/run pose, distinct from walk and idle. Matches quat-run Sprint_Loop record (frames 0-16). PASS.
- previews/b3-quat-Jog_Fwd_Loop.png: 375,217 B, md5 21f7f64b657adb00ff037103f3517723, 640x640. Shows the same gold mannequin in a jogging stride, legs split front/back, arms in a jog pump, slightly more upright than the sprint frame. Clear jog pose. Matches quat-jog Jog_Fwd_Loop record (frames 0-22). PASS.
- previews/b5-run-0203-88-side.png: 332,679 B, md5 f181f997392b69949674b4c00ca00eec, 640x640. Shows a grey stick skeleton in side view mid-run, legs split fore/aft, arms bent in a running pump. Clear run stride in side profile. Matches cj-run-02-03 record (frames 1-174, preview 88). PASS.
- Eye-check: 3/3 = 100 percent PASS.

## RUN mapping (from wiring-manifest.json, verified firsthand)

- run => quat-run | Sprint_Loop | frames 0-16 | verified-direct-preview | previews/run.png (loader first-resolved for run).
- run => cj-run-02-03 | 02_03 (cape-jones motion) | frames 1-174 | verified-direct-preview | previews/b5-run-0203-88-side.png (second run clip).
- jog => quat-jog | Jog_Fwd_Loop | frames 0-22 | verified-direct-preview | previews/b3-quat-Jog_Fwd_Loop.png.
- All three run-family clips: retarget_status = pending.

## System state

- Boot btime (/proc/stat): 1795851032.
- Disk: /home/hatch 150G total, 113G used, 36G available (76 percent used); /tmp tmpfs 512M total, 26M used, 487M available (6 percent used).
- Live Pages https://mhvnsnt.github.io/Mochiichao-Diamond-Version-2d-fresh-start/ : HTTP 404, 9,115 B, checked firsthand this run.

## Guardrails kept

- Local-staging-only: no GitHub push, no PR, no work-clone git changes, no src/assets changes, no repo writes, no deletions, no overwrites. wiring-manifest.json, INVENTORY.md, RETARGET-NOTES.md, wiring-loader.ts untouched (upstream 0 changed, so verification-batch land with NO manifest change). sprites-bake/rigged/ not read or touched.
- No Tekken-derived or unclear-origin material pulled/wired/staged for public push; CMU/open or Quaternius CC0 motion only, local staging only. No new file pulled this run (0 new files).
- New files this run: hidden_files/run0217-gate-a.txt, /tmp/run0217-gate-a.txt, hidden_files/run0217-bulk.txt, fetch_upstream_2732_run0217_land.py, hidden_files/wh_batch2731_run0217_fresh_upstream.json (misnamed first-run dest for the 2732 corroboration fetch, left in place), hidden_files/wh_batch2732_run0217_fresh_upstream.json, wh_batch2732_run0217_loader_check.mts, hidden_files/wh_batch2732_run0217_loader_check.log, /tmp/wh_pages2732.html, hidden_files/run0217-gate2733-a.txt, /tmp/run0217-gate2733-a.txt, hidden_files/run0217-bulk2733.txt, fetch_upstream_2733_run0217_land.py, hidden_files/wh_batch2733_run0217_fresh_upstream.json, wh_batch2733_run0217_loader_check.mts, hidden_files/wh_batch2733_run0217_loader_check.log, /tmp/wh_pages2733.html, and this land file.

## Next

- Next batch: 2734 DANCE (rotation WALK -> RUN -> DANCE -> GUARD).
- Owed (unchanged, with counts): retarget 0/128 = 0 percent; pending_not_wired 3 (intro, attack-kick from 143_24, A_TPose) held with documented reasons; Pages still 404 (9,115 B not-found page) — live deploy/playtest not claimed.

## Self-verification (appended after first write)

- First-write size: 11378 B
- First-write md5: 3e6dde69805bdec5b68db2ce3570e4cf
- First-write lines: 87
- Lane-home BATCH count before: BATCH-*.md 2602; *-SUMMARY.md 2598; *-LAND-SUMMARY.md 186
- Lane-home BATCH count after (with this file): BATCH-*.md 2603; *-SUMMARY.md 2599; *-LAND-SUMMARY.md 187
- Verify: stat/md5sum on this file after append (final on-disk values reported to parent).
