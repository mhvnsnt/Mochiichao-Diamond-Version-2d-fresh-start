# BATCH 2781 RUN — LAND SUMMARY

Verdict: LANDED (verification batch, no manifest change — upstream 0 changed)

- Batch: 2781 RUN
- Run: 2026-11-28 06:00 CST autonomous-continue animation-wiring land run (worker series run0600, firsthand only)
- Rotation: WALK -> RUN -> DANCE -> GUARD. Chain position: 2777 RUN -> 2778 DANCE -> 2779 GUARD -> 2780 WALK -> 2781 RUN (this batch) -> next 2782 DANCE. Landing stands by ACTION (RUN).
- Scope: LOCAL-STAGING-ONLY in western-heart-anims lane home and goal hidden_files plus /tmp. No GitHub push, no PR, no repo writes, no git commits, no deletions, no overwrites. Every file written is new with a 2781/run0600-distinct name. No repo was touched. Manifest/INVENTORY/loader are READ-ONLY this run (upstream 0 changed, so verification batch with NO manifest change).

## Duplicate guard

- Checked lane home and goal hidden_files for BATCH-2781* before any write and re-checked immediately before writing this land file.
- Result both times: no BATCH-2781* land file existed in lane home or hidden_files (No such file or directory). No collision; land proceeded. At re-check, the only *2781* names were this run's own files (worker-probe-run0600-2781a.txt, worker-bulk-run0600-2781.txt, wh_batch2781_run0600_fresh_upstream.json, wh_batch2781_run0600_loader_check.mts, wh_batch2781_run0600_loader_check.log in hidden_files; fetch_upstream_2781_run0600_land.py in lane home; worker-probe-run0600-2781.txt and run0600-2781-pages.html in /tmp) — none is a BATCH land file.
- Lane-home BATCH counts before this land file (firsthand recount this run, glob method ls BATCH-*.md / *-SUMMARY.md / *-LAND-SUMMARY.md in lane home): BATCH-*.md 2654; *-SUMMARY.md 2650; *-LAND-SUMMARY.md 234. After: see self-verification block.

## Gate probes (this run's own series run0600-2781)

- hidden_files worker-probe-run0600-2781a.txt: create rc=0, append rc=0; 54 B, md5 f750048369969c25fc46632533ed5aa1; tail verified (probe-run0600-2781a-create / probe-run0600-2781a-append lines).
- /tmp worker-probe-run0600-2781.txt: create rc=0, append rc=0; 60 B, md5 de46836e1ea0e403429a58a9d3cc2ebb; tail verified (probe-run0600-2781-tmp-create / probe-run0600-2781-tmp-append lines).
- hidden_files worker-bulk-run0600-2781.txt: 5,500 B bulk rc=0, md5 90ccf01d7a44584a408c529991f2e23e.
- Gate: FULL-OK (both paths writable, creates + appends + bulk landed rc=0, sizes/md5s/tails verified firsthand). All probe writes used printf with text as argument (never a percent sign in the format string).
- Boot btime (/proc/stat): 1795865491.

## Previous-batch verification (firsthand stat/md5sum, read in full, not re-landed)

- BATCH-2780-WALK-LAND-SUMMARY.md (immediate previous): 16,242 B, 102 lines, md5 187db781f0073e462013d15d9dd08b6c, mtime 2026-11-28 11:59:21 UTC. Read in full by this run. Its upstream (9,200 B md5 624099ff, 0/62 changed), loader (128 clips, 88/88 both slots), manifest (158,555 B md5 5fea771b), and Pages (HTTP 404, 9,115 B md5 1eb970ce) claims all match this run's independent checks below. Its Next names 2781 RUN.
- BATCH-2779-GUARD-LAND-SUMMARY.md (previous GUARD, read in full): 14,608 B, 95 lines, md5 e58def301918105440c4dfc269b92d88, mtime 2026-11-28 11:54:53 UTC. Read in full by this run. Its upstream/loader/manifest/Pages claims likewise match this run's independent checks. Its Next names 2780 WALK.
- Mismatches: none on previous-batch upstream/loader/manifest/Pages claims.

## Upstream re-verification (fresh fetch this run)

- Proved GitHub access first with python3 ~/workspace/custom-connectors/custom.github-api/bin/github_api.py me (returned login mhvnsnt, rc=0).
- Created fetch_upstream_2781_run0600_land.py (2,547 B, md5 2c06e7a9789adf7e7124f7e95966b37a, lane home) adapted from fetch_upstream_2780_run0557_land.py: same 6 candidate dirs, same custom.github-api route (dynamic_credentials add_surrogate_to_request, api.github.com only, no redirects); docstring/dest updated to 2781 RUN, dest wh_batch2781_run0600_fresh_upstream.json in hidden_files.
- Ran it fresh, rc=0. Output wh_batch2781_run0600_fresh_upstream.json: 9,200 B, md5 624099ffcbf609e540dd7239aad7c87d.
- Per-dir counts (6 dirs, 62 entries total): AshLane-prototype/public/motion/ual 5; cape-jones/3d-assets/animation/mocap-cmu 15; cape-jones/3d-assets/animation/mocap-sit 2; western-heart/anims/show/cape-jones 13; western-heart/assets/free-pull-1/cmu-mocap/fighting 16; western-heart/game/assets/anim/oss/community 11.
- Byte-diff vs 2780 baseline (wh_batch2780_run0557_fresh_upstream.json, 9,200 B, md5 624099ffcbf609e540dd7239aad7c87d): cmp identical, cmp rc=0. Changed: 0/62 = 0 pct. No new candidate file; nothing to wire or pull this run. No new candidate noted for parent decision. Verification batch with NO manifest change.
- Main heads as observed by this fetch and re-verified via github_api.py read: western-heart 54cf05f4e1ecdbaf76aad15b01f2139627a2ee8a (2026-11-27T22:08:24Z, Merge PR #1868); fresh-start 2f544714362d992a42947d9c76692859148ce281 (2026-11-27T16:06:59Z, Merge PR #431).
- Pages https://mhvnsnt.github.io/Mochiichao-Diamond-Version-2d-fresh-start/ : HTTP 404, 9,115 B (GitHub Pages Site not found), curl rc=0. Saved /tmp/run0600-2781-pages.html md5 1eb970ce5a18bec7165f016df8238566, title "Site not found · GitHub Pages". Pages still 404 — not a pass; recorded plainly. Playable/deployable NOT claimed.
- Open PRs re-verified firsthand this run via github_api.py read --path /repos/mhvnsnt/Mochiichao-Diamond-Version-2d-fresh-start/pulls: 14 open PRs [429, 428, 312, 58, 57, 56, 55, 54, 53, 52, 51, 49, 48, 47], including #428 (Docs: sourcing rule (Mars, 2026-11-19)) and #429 (Docs: pre-made parts first rule (Mars, 2026-11-20)), both open.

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
- Loader check: created wh_batch2781_run0600_loader_check.mts (2,195 B, md5 62fc4fa2bb6c86a54d1acb4810aebf10, in goal hidden_files, adapted from wh_batch2780_run0557_loader_check.mts with RUN-family filter /run/i and absolute loader/manifest paths, plus pending/retarget reporting) and ran with Bun (/opt/hatch-image/bin/bun run) against wiring-loader.ts, rc=0. Log wh_batch2781_run0600_loader_check.log: 8,652 B, 20 lines, md5 b8165550d7c455d1a2a3e5147e796b15 (in goal hidden_files).
- Loader sweep: clips 128; human-player actions 88 resolve 88/88 = 100 pct; human-npc actions 88 resolve 88/88 = 100 pct.
- RUN-family resolutions (loader lines exactly as printed): run => quat-run | Sprint_Loop | frames 0-16 | verified-direct-preview | previews/run.png (loader first-resolved for run). Run-family actions in clips: ["run"] (1 action, 2 clips total; exhaustive clip lines in loader log). Also observed: jog => quat-jog | Jog_Fwd_Loop | frames 0-22 (adjacent locomotion, not part of the RUN action family); sprint => null (no sprint action wired; sprint motion is carried by the run action Sprint_Loop).
- Pending resolutions: intro => null, attack-kick (from 143_24) => null, A_TPose => null — each with its pendingReason as documented in the manifest (full reason strings in loader log). Retarget_status counts from loader: {"pending":128}.

## Eye-check RUN family (firsthand, no new previews rendered)

- previews/run.png: 375,270 B, md5 448f38ba530accb837cbf80d920beece, 640x640 RGBA. What I see: a mustard mannequin with white ball joints on a grey floor, leaning sharply forward with the head down, both elbows bent and fists pumping close to the chest, the front leg driving down with the foot flexed and the rear leg kicked back with the knee folded and foot lifted clear of the floor. The forward drive and airborne rear leg read as a sprint stride, clearly faster and more committed than the upright walk poses. CONSISTENT with quat-run Sprint_Loop, frames 0-16, verified-direct-preview. Verdict: PASS/CONSISTENT.
- previews/b5-run-0203-88-side.png: 332,679 B, md5 f181f997392b69949674b4c00ca00eec, 640x640 RGBA. What I see: a thin grey stick figure in side profile, legs split in a long running stride — the front leg reaching forward and down, the back leg trailing extended behind with the foot pointed — and both arms bent at the elbow in a runner's pump, torso upright but in motion. It reads as running, not walking: the stride length and arm carriage are beyond a walk. CONSISTENT with cj-run-02-03, frames 1-174 (preview 88), verified-direct-preview. Verdict: PASS/CONSISTENT.
- Eye-check: 2/2 = 100 pct PASS (2 preview files viewed firsthand).

## RUN mapping (from wiring-manifest.json, verified firsthand)

- run => quat-run | Sprint_Loop | frames 0-16 | verified-direct-preview | previews/run.png (loader first-resolved for run). No TRIM warning.
- run => cj-run-02-03 | 02_03 (cape-jones motion) | frames 1-174 | verified-direct-preview | previews/b5-run-0203-88-side.png (second run clip). No TRIM warning.
- Both run-family clips: retarget_status = pending.

## System state

- Boot btime (/proc/stat): 1795865491.
- Disk: /home/hatch 150G total, 113G used, 36G available (76 pct used); /tmp tmpfs 512M total, 34M used, 479M available (7 pct used).
- Live Pages https://mhvnsnt.github.io/Mochiichao-Diamond-Version-2d-fresh-start/ : HTTP 404, 9,115 B, md5 1eb970ce5a18bec7165f016df8238566, title "Site not found · GitHub Pages", checked firsthand this run.

## Guardrails kept

- Local-staging-only: no GitHub push, no PR, no repo writes, no git commits, no deletions, no overwrites. wiring-manifest.json, INVENTORY.md, wiring-loader.ts untouched (upstream 0 changed, so verification-batch land with NO manifest change). No repo was touched.
- No Tekken-derived or unclear-origin material pulled/wired/staged for public push; CMU/open or Quaternius CC0 motion only, local staging only. No new file pulled this run (0 new files).
- New files this run: hidden_files/worker-probe-run0600-2781a.txt, /tmp/worker-probe-run0600-2781.txt, hidden_files/worker-bulk-run0600-2781.txt, /tmp/run0600-2781-pages.html, fetch_upstream_2781_run0600_land.py, hidden_files/wh_batch2781_run0600_fresh_upstream.json, hidden_files/wh_batch2781_run0600_loader_check.mts, hidden_files/wh_batch2781_run0600_loader_check.log, and this land file.

## Next

- Next batch: 2782 DANCE (rotation WALK -> RUN -> DANCE -> GUARD).
- Owed (with counts): retarget 0/128 = 0 pct (firsthand verified this run: 128/128 pending); pending_not_wired 3 (intro, attack-kick from 143_24, A_TPose) held with documented reasons (firsthand verified); walk frames 15/50 = 30 pct (sprite lane owed, carried from run brief, not re-measured in this wiring lane); title second shots 0/10 = 0 pct (title lane owed, carried from run brief); Pages still 404 (9,115 B not-found page, firsthand verified this run) — live deploy/playtest not claimed; PR #428 and PR #429 still pending Mars (firsthand re-verified this run via API: 14 open PRs, #428 and #429 open).

## Self-verification (appended after first write)

- First-write size: 12502 B
- First-write md5: d75db7e0c466a2cb34cdd36a9e550a46
- First-write lines: 85
- Lane-home BATCH count before: BATCH-*.md 2654; *-SUMMARY.md 2650; *-LAND-SUMMARY.md 234
- Lane-home BATCH count after (with this file): BATCH-*.md 2655; *-SUMMARY.md 2651; *-LAND-SUMMARY.md 235
- Verify: stat/md5sum on this file after append (final on-disk values reported to parent).
