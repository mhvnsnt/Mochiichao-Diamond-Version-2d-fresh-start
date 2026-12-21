# BATCH 2797 RUN — LAND SUMMARY

Verdict: LANDED (verification batch, no manifest change — upstream 0 changed)

- Batch: 2797 RUN
- Run: 2026-11-28 08:07 CST scheduled animation-wiring run (worker series run0807, firsthand only)
- Rotation: WALK -> RUN -> DANCE -> GUARD. Chain position: 2794 DANCE -> 2795 GUARD -> 2796 WALK -> 2797 RUN (this batch) -> next 2798 DANCE. Landing stands by ACTION (RUN).
- Scope: LOCAL-STAGING-ONLY in western-heart-anims lane home and goal hidden_files plus /tmp. No GitHub push, no PR, no repo writes, no git commits, no deletions, no overwrites. Every file written is new with a 2797/run0807-distinct name. No repo was touched. Manifest/INVENTORY/loader are READ-ONLY this run (upstream 0 changed, so verification batch with NO manifest change — verified fresh this run, not assumed).

## Duplicate guard

- Checked lane home for BATCH-2797* before any 2797 write: no BATCH-2797* land file existed (No such file or directory). No collision; land proceeded.
- Lane-home BATCH counts before this land file (firsthand recount this run, glob method ls BATCH-*.md / *-SUMMARY.md / *-LAND-SUMMARY.md in lane home): BATCH-*.md 2670; *-SUMMARY.md 2666; *-LAND-SUMMARY.md 250. After: see self-verification block.

## Gate probes (this run's own series run0807-2797)

- hidden_files run0807-2797chk-hidden-a.txt: create rc=0, append rc=0; 64 B, md5 152793f478b1803750996bda4b83bbf9; content verified (gate run0807-2797 hidden create / append lines).
- /tmp run0807-2797chk-tmp-b.txt: create rc=0, append rc=0; 58 B, md5 ae594597224f76cc854b4d36f5997608; content verified.
- hidden_files run0807-2797chk-bulk.txt: 5,500 B bulk rc=0, md5 aea4136523edd9484b1cd6bf5f95a022 (B repeated 5,500 times).
- Gate: FULL-OK (both paths writable, creates + appends + bulk landed rc=0, sizes/md5s/content verified firsthand). All probe writes used printf with text as argument (never a percent sign in the format string).
- Boot btime (/proc/stat): 1795865491.

## Previous-batch verification (firsthand stat/md5sum)

- BATCH-2796-WALK-LAND-SUMMARY.md (immediate previous): 15,517 B, 103 lines, md5 135a1b1e6297f63ea3f2f1964562223b, mtime 2026-11-28 14:02:40 UTC. Its upstream (9,200 B md5 624099ff, 0/62 changed), loader (128 clips, 88/88 both slots), manifest (158,555 B md5 5fea771b), and Pages (HTTP 404, 9,115 B md5 1eb970ce) claims all match this run's independent checks below. Its Next names 2797 RUN.
- Mismatches: none on previous-batch upstream/loader/manifest/Pages claims.

## Upstream re-verification (fresh fetch this run)

- Proved GitHub access first with python3 ~/workspace/custom-connectors/custom.github-api/bin/github_api.py me (returned login mhvnsnt, rc=0).
- Created fetch_upstream_2797_run0807_land.py (2,547 B, md5 4a3f27ac245ccf74663ae6b0dee8d8f9, lane home) adapted from fetch_upstream_2796_run0757_land.py: same 6 candidate dirs, same custom.github-api route (dynamic_credentials add_surrogate_to_request, api.github.com only, no redirects); docstring/dest updated to 2797 RUN, dest wh_batch2797_run0807_fresh_upstream.json in hidden_files. Dest verified by grep before the corrected fetch ran. (First adapted run wrote wh_batch2796_run0807_fresh_upstream.json, 9,200 B, before the dest was corrected to 2797; it is not a land file.)
- Ran it fresh, rc=0. Output wh_batch2797_run0807_fresh_upstream.json: 9,200 B, md5 624099ffcbf609e540dd7239aad7c87d.
- Per-dir counts (6 dirs, 62 entries total): AshLane-prototype/public/motion/ual 5; cape-jones/3d-assets/animation/mocap-cmu 15; cape-jones/3d-assets/animation/mocap-sit 2; western-heart/anims/show/cape-jones 13; western-heart/assets/free-pull-1/cmu-mocap/fighting 16; western-heart/game/assets/anim/oss/community 11.
- Byte-diff vs 2796 baseline (wh_batch2796_run0757_fresh_upstream.json, 9,200 B, md5 624099ffcbf609e540dd7239aad7c87d): cmp identical, cmp rc=0. Changed: 0/62 = 0 pct. No new candidate file; nothing to wire or pull this run. Verification batch with NO manifest change.
- Main heads as observed by this fetch: western-heart 54cf05f4e1ecdbaf76aad15b01f2139627a2ee8a (2026-11-27T22:08:24Z, Merge PR #1868); fresh-start 2f544714362d992a42947d9c76692859148ce281 (2026-11-27T16:06:59Z, Merge PR #431).
- Pages https://mhvnsnt.github.io/Mochiichao-Diamond-Version-2d-fresh-start/ : HTTP 404, 9,115 B (GitHub Pages Site not found), curl rc=0. Saved /tmp/run0807-2797-pages.html md5 1eb970ce5a18bec7165f016df8238566. Pages still 404 — not a pass; recorded plainly. Playable/deployable NOT claimed.
- Open PRs re-verified firsthand this run via github_api.py read --path /repos/mhvnsnt/Mochiichao-Diamond-Version-2d-fresh-start/pulls: 14 open PRs [47, 48, 49, 51, 52, 53, 54, 55, 56, 57, 58, 312, 428, 429], including #428 and #429, both open.

## Manifest + loader (read-only except new check files)

- wiring-manifest.json: 158,555 B, 3,310 lines, md5 5fea771be977af36996052af5091355d, mtime 2026-11-24 06:12:26 UTC. NOT edited this run (upstream 0 changed, so verification batch with NO manifest change).
- INVENTORY.md: 64,015 B, md5 a34f1491b0711723af27593d4d720659, mtime 2026-11-21 19:09:55 UTC. NOT edited.
- wiring-loader.ts: 10,850 B, md5 e0f9940cc2ec8c0958dcc8f4378d37a9, mtime 2026-11-24 06:13:07 UTC. NOT edited.
- Clips wired: 128. Distinct clip actions: 88. Action vocabulary (manifest field action_vocabulary): 84 entries.
- Counts (manifest field counts): files_pulled 58; clips_wired 128; previews_rendered 209; pending_actions 3.
- Verification mix: verified-direct-preview 111, verified-joint-render 10, partial-direct-preview 5, verified-fk-stick-render 2 (111+10+5+2 = 128).
- Staged missing: 0/128 = 0 pct. Previews missing: 0/128 = 0 pct (firsthand existence check this run over all 128 clips staged_path and preview fields).
- pending_not_wired: 3 — intro; attack-kick (from 143_24); A_TPose. All correctly resolve to null with documented reasons (no intro-distinct segment exists; 143_24 is wired as attack-knee, no clean kick apex; A_TPose is a bind pose, never an action). No segment invented.
- Retarget: 0/128 = 0 pct done (all 128 clips retarget_status pending; retarget_pending_creatures: dorowani NOT wired, gabu NOT wired — humanoid clips are retarget-pending until skeleton match + creature-rig render proof).
- Wiring completeness: upstream candidates wired 62/62 = 100 pct; clips 128; actions resolving per slot 88/88 = 100 pct (both slots, see loader sweep); pending 3 held with reasons; retarget 0/128 = 0 pct (owed, not claimed).
- Loader check: created wh_batch2797_run0807_loader_check.mts (2,261 B, md5 935a42a910fd246cf6f14b5cadb7fc99, in goal hidden_files, adapted from wh_batch2796_run0757_loader_check.mts with RUN-family filter /run|jog|sprint/i and absolute loader/manifest paths, plus pending/retarget reporting) and ran with Bun (/opt/hatch-image/bin/bun run) against wiring-loader.ts, rc=0. Log wh_batch2797_run0807_loader_check.log: 9,349 B, 25 lines, md5 fb9d6b05cddb0cea7a551ce5e94d87fe (in goal hidden_files).
- Loader sweep: clips 128; human-player actions 88 resolve 88/88 = 100 pct; human-npc actions 88 resolve 88/88 = 100 pct.
- RUN-family resolutions (loader lines exactly as printed): run => quat-run | Sprint_Loop | frames 0-16 | verified-direct-preview | previews/run.png (loader first-resolved for run); jog => quat-jog | Jog_Fwd_Loop | frames 0-22 | verified-direct-preview | previews/b3-quat-Jog_Fwd_Loop.png. Run-family actions in clips: ["jog","run"] (2 actions, 3 clips total; exhaustive clip lines in loader log). Note: action word "sprint" resolves null (no clip wired under that word; the sprint clip is wired as action "run").
- Pending resolutions: intro => null, attack-kick (from 143_24) => null, A_TPose => null — each with its pendingReason as documented in the manifest (full reason strings in loader log). Retarget_status counts from loader: {"pending":128}.

## Eye-check RUN family (firsthand, no new previews rendered)

- previews/run.png: 375,270 B, md5 448f38ba530accb837cbf80d920beece, 640x640. What I see: the gold mannequin leaning forward in a sprint stride, one leg driving down under the body and the other trailing bent behind, arms pumping with fists up near chest height, head down — a running gait, clearly faster posture than any walk. CONSISTENT with quat-run Sprint_Loop, frames 0-16, verified-direct-preview. Verdict: PASS/CONSISTENT.
- previews/b3-quat-Jog_Fwd_Loop.png: 375,217 B, md5 21f7f64b657adb00ff037103f3517723, 640x640. What I see: the gold mannequin mid-jog with a longer reaching stride, front leg extended forward and back leg trailing, arms pumping, torso leaning slightly forward — a jogging gait, distinct from the walk stride by leg reach and arm pump. CONSISTENT with quat-jog Jog_Fwd_Loop, frames 0-22, verified-direct-preview. Verdict: PASS/CONSISTENT.
- previews/b5-run-0203-88-side.png: 332,679 B, md5 f181f997392b69949674b4c00ca00eec, 640x640. What I see: the pale stick skeleton in side profile mid-run, legs split wide in a running stride with the front leg reaching down-forward and the back leg extended behind, arms bent in a runner's pump, spine leaning forward — a running gait frozen mid-stride. CONSISTENT with cj-run-02-03 02_03 (cape-jones motion), frames 1-174, verified-direct-preview. Verdict: PASS/CONSISTENT.
- Eye-check: 3/3 = 100 pct PASS (3 preview files viewed firsthand).

## RUN mapping (from wiring-manifest.json, verified firsthand)

- run => quat-run | Sprint_Loop | frames 0-16 | verified-direct-preview | previews/run.png (loader first-resolved for run).
- run => cj-run-02-03 | 02_03 (cape-jones motion) | frames 1-174 | verified-direct-preview | previews/b5-run-0203-88-side.png (CMU motion only, baked GLB never pulled).
- jog => quat-jog | Jog_Fwd_Loop | frames 0-22 | verified-direct-preview | previews/b3-quat-Jog_Fwd_Loop.png.
- All three run-family clips: retarget_status = pending.

## System state

- Boot btime (/proc/stat): 1795865491.
- Disk: /home/hatch 150G total, 113G used, 36G available (76 pct used); /tmp tmpfs 512M total, 82M used, 431M available (16 pct used).
- Live Pages https://mhvnsnt.github.io/Mochiichao-Diamond-Version-2d-fresh-start/ : HTTP 404, 9,115 B, md5 1eb970ce5a18bec7165f016df8238566, checked firsthand this run.

## Guardrails kept

- Local-staging-only: no GitHub push, no PR, no repo writes, no git commits, no deletions, no overwrites. wiring-manifest.json, INVENTORY.md, wiring-loader.ts untouched (upstream 0 changed, so verification-batch land with NO manifest change). No repo was touched.
- No Tekken-derived or unclear-origin material pulled/wired/staged for public push; CMU/open or Quaternius CC0 motion only, local staging only. No new file pulled this run (0 new files).
- New files this run (2797): hidden_files/run0807-2797chk-hidden-a.txt, /tmp/run0807-2797chk-tmp-b.txt, hidden_files/run0807-2797chk-bulk.txt, /tmp/run0807-2797-pages.html, /tmp/run0807-2797-prs.json, /tmp/run0807-2797-prs.err, fetch_upstream_2797_run0807_land.py, hidden_files/wh_batch2797_run0807_fresh_upstream.json, hidden_files/wh_batch2796_run0807_fresh_upstream.json (first adapted run, pre-dest-fix), hidden_files/wh_batch2797_run0807_loader_check.mts, hidden_files/wh_batch2797_run0807_loader_check.log, and this land file.

## Next

- Next batch: 2798 DANCE (rotation WALK -> RUN -> DANCE -> GUARD).
- Owed (with counts): retarget 0/128 = 0 pct (firsthand verified this run: 128/128 pending); pending_not_wired 3 (intro, attack-kick from 143_24, A_TPose) held with documented reasons (firsthand verified); Pages still 404 (9,115 B not-found page, firsthand verified this run) — live deploy/playtest not claimed; PR #428 and PR #429 still pending Mars (firsthand re-verified this run via API: 14 open PRs, #428 and #429 open).

## Self-verification (appended after first write)

- First-write size: 11733 B
- Lane-home BATCH count before: BATCH-*.md 2670; *-SUMMARY.md 2666; *-LAND-SUMMARY.md 250
- Lane-home BATCH count after (with this file): BATCH-*.md 2671; *-SUMMARY.md 2667; *-LAND-SUMMARY.md 251
