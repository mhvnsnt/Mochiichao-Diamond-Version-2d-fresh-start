# BATCH 2793 RUN — LAND SUMMARY

Verdict: LANDED (verification batch, no manifest change — upstream 0 changed)

- Batch: 2793 RUN
- Run: 2026-11-28 07:27 CST scheduled animation-wiring run (worker series run0727, firsthand only)
- Rotation: WALK -> RUN -> DANCE -> GUARD. Chain position: 2790 DANCE -> 2791 GUARD -> 2792 WALK -> 2793 RUN (this batch) -> next 2794 DANCE. Landing stands by ACTION (RUN).
- Scope: LOCAL-STAGING-ONLY in western-heart-anims lane home and goal hidden_files plus /tmp. No GitHub push, no PR, no repo writes, no git commits, no deletions, no overwrites. Every file written is new with a 2793/run0727-distinct name. No repo was touched. Manifest/INVENTORY/loader are READ-ONLY this run (upstream 0 changed, so verification batch with NO manifest change — verified fresh this run, not assumed).

## Duplicate guard

- Checked lane home, goal hidden_files, /tmp, and home root ~/ for BATCH-2793* before any 2793 write and re-checked immediately before writing this land file.
- Result both times: no BATCH-2793* land file existed in any of the four locations (No such file or directory each time). At re-check, the only run0727 *2793* names were this run's own files (worker-probe-run0727-2793a.txt, worker-bulk-run0727-2793.txt, wh_batch2793_run0727_fresh_upstream.json, wh_batch2793_run0727_loader_check.mts, wh_batch2793_run0727_loader_check.log in hidden_files; fetch_upstream_2793_run0727_land.py in lane home; worker-probe-run0727-2793.txt, run0727-2793-pages.html, run0727-2793-prs.json, run0727-2793-prs.err in /tmp) — none is a BATCH land file. No collision; land proceeded.
- Lane-home BATCH counts before this land file (firsthand recount this run, glob method ls BATCH-*.md / *-SUMMARY.md / *-LAND-SUMMARY.md in lane home): BATCH-*.md 2666; *-SUMMARY.md 2662; *-LAND-SUMMARY.md 246. After: see self-verification block.

## Gate probes (this run's own series run0727-2793)

- hidden_files worker-probe-run0727-2793a.txt: create rc=0, append rc=0; 70 B, md5 b14dc1895ad9dfbbbfab94ea9619f4c1; content verified (worker probe run0727 2793 a create / append lines).
- /tmp worker-probe-run0727-2793.txt: create rc=0, append rc=0; 74 B, md5 8631fe0f895339fd458b5334874d63e7; content verified (worker probe run0727 2793 tmp create / append lines).
- hidden_files worker-bulk-run0727-2793.txt: 5,500 B bulk rc=0, md5 aea4136523edd9484b1cd6bf5f95a022 (B repeated 5,500 times).
- Gate: FULL-OK (both paths writable, creates + appends + bulk landed rc=0, sizes/md5s/content verified firsthand). All probe writes used printf with text as argument (never a percent sign in the format string).
- Boot btime (/proc/stat): 1795865491.

## Previous-batch verification (firsthand stat/md5sum, read in full, not re-landed)

- BATCH-2792-WALK-LAND-SUMMARY.md (immediate previous): 15,816 B, 104 lines, md5 e5a66d3fbd6e22c08fc4bfb2f98b8c2d. Read in full by this run. Its upstream (9,200 B md5 624099ff, 0/62 changed), loader (128 clips, 88/88 both slots), manifest (158,555 B md5 5fea771b), and Pages (HTTP 404, 9,115 B md5 1eb970ce) claims all match this run's independent checks below. Its Next names 2793 RUN.
- Mismatches: none on previous-batch upstream/loader/manifest/Pages claims.

## Upstream re-verification (fresh fetch this run)

- Proved GitHub access first with python3 ~/workspace/custom-connectors/custom.github-api/bin/github_api.py me (returned login mhvnsnt, rc=0).
- Created fetch_upstream_2793_run0727_land.py (2,547 B, md5 5e40f92f60429c4cdf56cec6c4a21ea8, lane home) adapted from fetch_upstream_2792_run0717_land.py: same 6 candidate dirs, same custom.github-api route (dynamic_credentials add_surrogate_to_request, api.github.com only, no redirects); docstring/dest updated to 2793 RUN, dest wh_batch2793_run0727_fresh_upstream.json in hidden_files. Dest verified by grep before the fetch ran.
- Ran it fresh, rc=0. Output wh_batch2793_run0727_fresh_upstream.json: 9,200 B, md5 624099ffcbf609e540dd7239aad7c87d.
- Per-dir counts (6 dirs, 62 entries total): AshLane-prototype/public/motion/ual 5; cape-jones/3d-assets/animation/mocap-cmu 15; cape-jones/3d-assets/animation/mocap-sit 2; western-heart/anims/show/cape-jones 13; western-heart/assets/free-pull-1/cmu-mocap/fighting 16; western-heart/game/assets/anim/oss/community 11.
- Byte-diff vs 2792 baseline (wh_batch2792_run0717_fresh_upstream.json, 9,200 B, md5 624099ffcbf609e540dd7239aad7c87d): cmp identical, cmp rc=0. Changed: 0/62 = 0 pct. No new candidate file; nothing to wire or pull this run. Verification batch with NO manifest change.
- Main heads as observed by this fetch: western-heart 54cf05f4e1ecdbaf76aad15b01f2139627a2ee8a (2026-11-27T22:08:24Z, Merge PR #1868); fresh-start 2f544714362d992a42947d9c76692859148ce281 (2026-11-27T16:06:59Z, Merge PR #431).
- Pages https://mhvnsnt.github.io/Mochiichao-Diamond-Version-2d-fresh-start/ : HTTP 404, 9,115 B (GitHub Pages Site not found), curl rc=0. Saved /tmp/run0727-2793-pages.html md5 1eb970ce5a18bec7165f016df8238566, title "Site not found - GitHub Pages". Pages still 404 — not a pass; recorded plainly. Playable/deployable NOT claimed.
- Open PRs re-verified firsthand this run via github_api.py read --path /repos/mhvnsnt/Mochiichao-Diamond-Version-2d-fresh-start/pulls: 14 open PRs [47, 48, 49, 51, 52, 53, 54, 55, 56, 57, 58, 312, 428, 429], including #428 and #429, both open.

## Manifest + loader (read-only except new check files)

- wiring-manifest.json: 158,555 B, 3,310 lines, md5 5fea771be977af36996052af5091355d, mtime 2026-11-24 06:12:26 UTC. NOT edited this run (upstream 0 changed, so verification batch with NO manifest change).
- INVENTORY.md: 64,015 B, 414 lines, md5 a34f1491b0711723af27593d4d720659, mtime 2026-11-21 19:09:55 UTC. NOT edited.
- wiring-loader.ts: 10,850 B, 258 lines, md5 e0f9940cc2ec8c0958dcc8f4378d37a9, mtime 2026-11-24 06:13:07 UTC. NOT edited.
- Clips wired: 128. Distinct clip actions: 88. Action vocabulary (manifest field action_vocabulary): 84 entries.
- Counts (manifest field counts): files_pulled 58; clips_wired 128; previews_rendered 209; pending_actions 3.
- Verification mix: verified-direct-preview 111, verified-joint-render 10, partial-direct-preview 5, verified-fk-stick-render 2 (111+10+5+2 = 128).
- Staged missing: 0/128 = 0 pct. Previews missing: 0/128 = 0 pct (firsthand existence check this run over all 128 clips staged_path and preview fields).
- pending_not_wired: 3 — intro; attack-kick (from 143_24); A_TPose. All correctly resolve to null with documented reasons (no intro-distinct segment exists; 143_24 is wired as attack-knee, no clean kick apex; A_TPose is a bind pose, never an action). No segment invented.
- Retarget: 0/128 = 0 pct done (all 128 clips retarget_status pending; retarget_pending_creatures: dorowani NOT wired, gabu NOT wired — humanoid clips are retarget-pending until skeleton match + creature-rig render proof).
- Wiring completeness: upstream candidates wired 62/62 = 100 pct; clips 128; actions resolving per slot 88/88 = 100 pct (both slots, see loader sweep); pending 3 held with reasons; retarget 0/128 = 0 pct (owed, not claimed).
- Loader check: created wh_batch2793_run0727_loader_check.mts (2,263 B, md5 6278bc0b81289b9167d6e94199082a63, in goal hidden_files, adapted from wh_batch2792_run0717_loader_check.mts with RUN-family filter /run|jog|sprint/i and absolute loader/manifest paths, plus pending/retarget reporting) and ran with Bun (/opt/hatch-image/bin/bun run) against wiring-loader.ts, rc=0. Log wh_batch2793_run0727_loader_check.log: 9,349 B, 25 lines, md5 fb9d6b05cddb0cea7a551ce5e94d87fe (in goal hidden_files).
- Loader sweep: clips 128; human-player actions 88 resolve 88/88 = 100 pct; human-npc actions 88 resolve 88/88 = 100 pct.
- RUN-family resolutions (loader lines exactly as printed): run => quat-run | Sprint_Loop | frames 0-16 | verified-direct-preview | previews/run.png (loader first-resolved for run); jog => quat-jog | Jog_Fwd_Loop | frames 0-22 | verified-direct-preview | previews/b3-quat-Jog_Fwd_Loop.png; sprint => null (no sprint action wired; run resolves via Sprint_Loop clip). Run-family actions in clips: ["jog","run"] (2 actions, 3 clips total; exhaustive clip lines in loader log).
- Pending resolutions: intro => null, attack-kick (from 143_24) => null, A_TPose => null — each with its pendingReason as documented in the manifest (full reason strings in loader log). Retarget_status counts from loader: {"pending":128}.

## Eye-check RUN family (firsthand, no new previews rendered)

- previews/run.png: 375,270 B, md5 448f38ba530accb837cbf80d920beece, 640x640. What I see: the gold mannequin leaning forward into a run, elbows bent with fists pumping at waist height, one leg driving forward and down toward the ground and the other trailing bent behind — a sprint/run stride, clearly airborne-phase gait, not a walk. CONSISTENT with quat-run Sprint_Loop, frames 0-16, verified-direct-preview. Verdict: PASS/CONSISTENT.
- previews/b3-quat-Jog_Fwd_Loop.png: 375,217 B, md5 21f7f64b657adb00ff037103f3517723, 640x640. What I see: the gold mannequin in a running gait at a similar stride phase, torso slightly more upright than the sprint frame, arms pumping with elbows bent, front leg reaching and back leg trailing — a jog/run cycle frozen mid-stride. CONSISTENT with quat-jog Jog_Fwd_Loop, frames 0-22, verified-direct-preview. Verdict: PASS/CONSISTENT. Honest note: jog vs run single frames read near-identically; the jog/run distinction is tempo and frame count (0-22 vs 0-16), not single-frame pose — both frames pass as run-family gait.
- previews/b5-run-0203-88-side.png: 332,679 B, md5 f181f997392b69949674b4c00ca00eec, 640x640. What I see: the pale stick skeleton in side profile with legs split wide in a run stride, front leg reaching forward and back leg extended behind, arms bent in a pumping pose, spine leaned slightly forward — a running gait, wider and faster than the walk side frames. CONSISTENT with cj-run-02-03 02_03 (cape-jones motion), frames 1-174, verified-direct-preview. Verdict: PASS/CONSISTENT.
- Eye-check: 3/3 = 100 pct PASS (3 preview files viewed firsthand).

## RUN mapping (from wiring-manifest.json, verified firsthand)

- run => quat-run | Sprint_Loop | frames 0-16 | verified-direct-preview | previews/run.png (loader first-resolved for run).
- run => cj-run-02-03 | 02_03 (cape-jones motion) | frames 1-174 | verified-direct-preview | previews/b5-run-0203-88-side.png (CMU motion only, baked GLB never pulled).
- jog => quat-jog | Jog_Fwd_Loop | frames 0-22 | verified-direct-preview | previews/b3-quat-Jog_Fwd_Loop.png.
- All three run-family clips: retarget_status = pending.

## System state

- Boot btime (/proc/stat): 1795865491.
- Disk: /home/hatch 150G total, 113G used, 36G available (76 pct used); /tmp tmpfs 512M total, 60M used, 453M available (12 pct used).
- Live Pages https://mhvnsnt.github.io/Mochiichao-Diamond-Version-2d-fresh-start/ : HTTP 404, 9,115 B, md5 1eb970ce5a18bec7165f016df8238566, title "Site not found - GitHub Pages", checked firsthand this run.

## Guardrails kept

- Local-staging-only: no GitHub push, no PR, no repo writes, no git commits, no deletions, no overwrites. wiring-manifest.json, INVENTORY.md, wiring-loader.ts untouched (upstream 0 changed, so verification-batch land with NO manifest change). No repo was touched.
- No Tekken-derived or unclear-origin material pulled/wired/staged for public push; CMU/open or Quaternius CC0 motion only, local staging only. No new file pulled this run (0 new files).
- New files this run (2793): hidden_files/worker-probe-run0727-2793a.txt, /tmp/worker-probe-run0727-2793.txt, hidden_files/worker-bulk-run0727-2793.txt, /tmp/run0727-2793-pages.html, /tmp/run0727-2793-prs.json, /tmp/run0727-2793-prs.err, fetch_upstream_2793_run0727_land.py, hidden_files/wh_batch2793_run0727_fresh_upstream.json, hidden_files/wh_batch2793_run0727_loader_check.mts, hidden_files/wh_batch2793_run0727_loader_check.log, and this land file.

## Next

- Next batch: 2794 DANCE (rotation WALK -> RUN -> DANCE -> GUARD).
- Owed (with counts): retarget 0/128 = 0 pct (firsthand verified this run: 128/128 pending); pending_not_wired 3 (intro, attack-kick from 143_24, A_TPose) held with documented reasons (firsthand verified); walk frames 15/50 = 30 pct (sprite lane owed, carried from run brief, not re-measured in this wiring lane); title second shots 0/10 = 0 pct (title lane owed, carried from run brief); Pages still 404 (9,115 B not-found page, firsthand verified this run) — live deploy/playtest not claimed; PR #428 and PR #429 still pending Mars (firsthand re-verified this run via API: 14 open PRs, #428 and #429 open).

## Self-verification (appended after first write)

- First-write size: 12656 B
- First-write md5: 796b1473e2338284afe2a771f7e628fc
- First-write lines: 86
- Lane-home BATCH count before: BATCH-*.md 2666; *-SUMMARY.md 2662; *-LAND-SUMMARY.md 246
- Lane-home BATCH count after (with this file): BATCH-*.md 2667; *-SUMMARY.md 2663; *-LAND-SUMMARY.md 247
- Verify: stat/md5sum on this file after append (final on-disk values reported to parent).
