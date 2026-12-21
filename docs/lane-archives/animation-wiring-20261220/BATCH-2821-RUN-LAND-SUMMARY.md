# BATCH 2821 RUN — LAND SUMMARY

Verdict: LANDED (verification batch, no manifest change — upstream 0 changed)

- Batch: 2821 RUN
- Run: 2026-12-05 00:45 CST scheduled animation-wiring run (worker series run0045, firsthand only)
- Rotation: WALK -> RUN -> DANCE -> GUARD. Chain position: 2820 WALK -> 2821 RUN (this batch) -> next 2822 DANCE. Landing stands by ACTION (RUN).
- Scope: LOCAL-STAGING-ONLY in western-heart-anims lane home and goal hidden_files plus /tmp and home probe files. No GitHub push, no PR, no repo writes, no git commits, no deletions, no overwrites. Every file written is new with a 2821/run0045-distinct name. No repo was touched. Manifest/INVENTORY/loader are READ-ONLY this run (upstream 0 changed, so verification batch with NO manifest change — verified fresh this run, not assumed).

## Duplicate guard

- Checked lane home for BATCH-2821* before any 2821 land write: NONE (ls cannot access). No collision; land proceeded.
- Lane-home BATCH counts before this land file (firsthand recount this run): BATCH-*.md 2698; *-SUMMARY.md 2694; *-LAND-SUMMARY.md 274. After: see self-verification block.

## Gate probes (this run's own series run0045)

- hidden_files wh_batch2821_run0045_gate_probe_hidden.txt create rc=0, append rc=0; 77 B, md5 47f7c63685f431b03c7e2dd00d18c007; content verified (both lines present, tail checked).
- Lane home wh_batch2821_run0045_gate_probe_lane.txt create rc=0, append rc=0; 73 B, md5 61f685ec09d0534247630b0acaf3092d; content verified.
- /tmp wh_batch2821_run0045_gate_probe_tmp.txt create rc=0, append rc=0; 71 B, md5 935c066719104a7e0f821f5f36e736ca; content verified.
- Home ~/wh_batch2821_run0045_gate_probe_home.txt create rc=0, append rc=0; 73 B, md5 012dcb44e570e84822081db4d88ca5d3; content verified.
- hidden_files wh_batch2821_run0045_bulk.txt 5,500 B bulk rc=0, md5 54638577665f988834f7c8d05f7b4e56.
- Gate: FULL-OK (all paths writable, creates + appends + bulk landed rc=0, sizes/md5s/content verified firsthand). All probe writes used printf with text as argument (never a percent sign in the format string).
- Boot btime (/proc/stat): 1796448500.

## Previous-batch verification (firsthand stat/md5sum)

- BATCH-2820-WALK-LAND-SUMMARY.md (immediate previous): 7,406 B, 76 lines, md5 ded62bec502d749103a6fd81db356c99.
- wiring-manifest.json: 158,555 B, 3,310 lines, md5 5fea771be977af36996052af5091355d.
- INVENTORY.md: 64,015 B, 414 lines, md5 a34f1491b0711723af27593d4d720659.
- wiring-loader.ts: 10,850 B, 258 lines, md5 e0f9940cc2ec8c0958dcc8f4378d37a9.
- wh_batch2820_run0040_fresh_upstream.json (baseline): 9,200 B, 385 lines, md5 624099ffcbf609e540dd7239aad7c87d. Parent wh_parent_20261205_0045_fresh_upstream.json same size/md5.
- Mismatches: none.

## Upstream re-verification (fresh fetch this run)

- Created fetch_upstream_2821_run0045_land.py (2,629 B, md5 7e9e3609c0ded04051c0cb8866e8b65f, in goal hidden_files) adapted from fetch_upstream_2820_run0040_land.py: same 6 candidate dirs, same custom.github-api route (dynamic_credentials add_surrogate_to_request, api.github.com only, no redirects); dest wh_batch2821_run0045_fresh_upstream.json in hidden_files. Dest verified by grep before the fetch ran.
- Ran it fresh, rc=0. Output wh_batch2821_run0045_fresh_upstream.json: 9,200 B, 385 lines, md5 624099ffcbf609e540dd7239aad7c87d.
- Per-dir counts (6 dirs, 62 entries total): AshLane-prototype/public/motion/ual 5; cape-jones/3d-assets/animation/mocap-cmu 15; cape-jones/3d-assets/animation/mocap-sit 2; western-heart/anims/show/cape-jones 13; western-heart/assets/free-pull-1/cmu-mocap/fighting 16; western-heart/game/assets/anim/oss/community 11.
- Byte-diff vs 2820 baseline (wh_batch2820_run0040_fresh_upstream.json, 9,200 B, md5 624099ffcbf609e540dd7239aad7c87d): cmp identical, cmp rc=0. Also identical vs parent wh_parent_20261205_0045_fresh_upstream.json, cmp rc=0. Changed: 0/62 = 0%. No new candidate file; nothing to wire or pull this run. Verification batch with NO manifest change.
- Main heads as observed by this fetch: western-heart 39c142e5add6e38fc4afa3833681181f5ea13155 (2026-12-05T03:07:36Z, Merge PR #1889 workshop/studio system); fresh-start 4d43886e6b0122c8160409a41c6a2b096ec63fed (2026-12-05T02:59:21Z, Merge PR #432 workshop/studio system). Neither head touches any of the 6 candidate dirs (0/62 changed above), so no new clip exists to pull.
- Pages https://mhvnsnt.github.io/Mochiichao-Diamond-Version-2d-fresh-start/ : HTTP 404, 9,115 B (GitHub Pages Site not found, title "Site not found · GitHub Pages"), curl rc=0, md5 1eb970ce5a18bec7165f016df8238566, saved as wh_batch2821_run0045_pages.html in hidden_files. Pages still 404 — not a pass; recorded plainly. Playable/deployable NOT claimed.
- Open PRs re-verified firsthand this run via the fetch (pulls?per_page=100): 14 open PRs [47, 48, 49, 51, 52, 53, 54, 55, 56, 57, 58, 312, 428, 429], including #428 and #429, both open.

## Manifest + loader (read-only except new check files)

- wiring-manifest.json: 158,555 B, 3,310 lines, md5 5fea771be977af36996052af5091355d. NOT edited this run (upstream 0 changed, so verification batch with NO manifest change).
- INVENTORY.md: 64,015 B, 414 lines, md5 a34f1491b0711723af27593d4d720659. NOT edited.
- wiring-loader.ts: 10,850 B, 258 lines, md5 e0f9940cc2ec8c0958dcc8f4378d37a9. NOT edited.
- Clips wired: 128. Distinct clip actions: 88. Action vocabulary (manifest field action_vocabulary): 84 entries.
- Counts (manifest field counts): files_pulled 58; total_bytes 115,629,453; clips_wired 128; previews_rendered 209; pending_actions 3.
- Verification mix: verified-direct-preview 111, verified-joint-render 10, partial-direct-preview 5, verified-fk-stick-render 2 (111+10+5+2 = 128).
- Staging totals (firsthand recount this run): 58 files (staging 41 + staging-cape-jones 15 + staging-ual2 2) — matches manifest counts exactly. Previews on disk: 209. Retargeted files on disk: 818.
- Staged missing: 0/128 = 0%. Previews missing: 0/128 = 0% (firsthand existence check this run over all 128 clips staged_path and preview fields).
- pending_not_wired: 3 — intro; attack-kick (from 143_24); A_TPose. All correctly resolve to null with documented reasons (no intro-distinct segment exists; 143_24 is wired as attack-knee, no clean kick apex; A_TPose is a bind pose, never an action). No segment invented.
- Retarget: 0/128 = 0% done (all 128 clips retarget_status pending; humanoid clips are retarget-pending until skeleton match + creature-rig render proof).
- Wiring completeness: upstream candidates wired 62/62 = 100%; clips 128; actions resolving per slot 88/88 = 100% (both slots, see loader sweep); pending 3 held with reasons; retarget 0/128 = 0% (owed, not claimed).
- Loader check: created wh_batch2821_run0045_loader_check.mts (1,756 B, md5 0c0dddfc41e8ba47f20a22b91714a746, in goal hidden_files, RUN-family action run — 2 clips derived from the manifest this run — and absolute loader/manifest paths, plus pending/retarget reporting) and ran with Bun (/opt/hatch-image/bin/bun run) against wiring-loader.ts, rc=0. Log wh_batch2821_run0045_loader_check.log: 674 B, 11 lines, md5 f14a0ce05318f1e1a591dcd6a1de840a (in goal hidden_files).
- Loader sweep: clips 128; human-player actions 88 resolve 88/88 = 100%; human-npc actions 88 resolve 88/88 = 100%.
- RUN-family resolutions (loader lines exactly as printed): human-player run => quat-run | Sprint_Loop | frames 0-16 | verified-direct-preview | previews/run.png; human-npc run => quat-run | Sprint_Loop | frames 0-16 | verified-direct-preview | previews/run.png. Exhaustive clip lines: clip run => quat-run | Sprint_Loop | frames 0-16 | verified-direct-preview | previews/run.png; clip run => cj-run-02-03 | 02_03 (cape-jones motion) | frames 1-174 | verified-direct-preview | previews/b5-run-0203-88-side.png. Pending: intro => null (reason present); attack-kick (from 143_24) => null (reason present); A_TPose => null (reason present). Retarget: pending=128.

## RUN eye-check (firsthand, every RUN-family preview viewed this run)

- RUN-family clip list derived from wiring-manifest.json this run (action run): 2 clips. Primary preview images (manifest preview field): 2. Supporting frames named in those clips' manifest notes: 0. Total viewed firsthand this run: 2.
- previews/run.png (375,270 B, md5 448f38ba530accb837cbf80d920beece, 640x640): orange mannequin in a forward-leaning sprint stride, one leg extended forward and the other trailing bent behind, arms pumped at the sides. Consistent with quat-run / Sprint_Loop / frames 0-16 / verified-direct-preview. PASS.
- previews/b5-run-0203-88-side.png (332,679 B, md5 f181f997392b69949674b4c00ca00eec, 640x640): grey stick figure in side view in a long run stride, legs split wide with a trailing extended leg, arms bent in a running pump. Consistent with cj-run-02-03 / 02_03 (cape-jones motion) / frames 1-174 / verified-direct-preview. PASS.
- Eye-check: primary 2/2 = 100% PASS; supporting 0/0; total viewed 2/2 = 100% PASS.

## RUN mapping

- run (human-player + human-npc) => quat-run, Sprint_Loop, frames 0-16, verified-direct-preview, previews/run.png (loader first-resolved for run).
- run (alternate clip, same action) => cj-run-02-03, 02_03 (cape-jones motion), frames 1-174, verified-direct-preview, previews/b5-run-0203-88-side.png.

## System state

- Disk: /home/hatch 150G total, 112G used, 37G avail (76%); /tmp 512M, 54M used, 459M avail (11%).
- Boot btime: 1796448500.
- Gate probes: FULL-OK this run (see above).

## Guardrails kept

- Local-staging-only; no repo touched; no new files pulled (upstream 0/62 changed); no held confirmation items decided; no Tekken-derived or unclear-origin material; CMU/open or Quaternius CC0 motion only, local staging only.
- Manifest/INVENTORY/loader read-only this run; no deletions, no overwrites, no git commits.

## Next batch

- 2822 DANCE (rotation WALK -> RUN -> DANCE -> GUARD).

## Owed (with counts)

- Retarget: 0/128 = 0% done (128 clips pending) — owed, not claimed.
- Pending actions held: 3 (intro, attack-kick from 143_24, A_TPose) — held with reasons, not wired.
- Pages: still HTTP 404 — playable/deployable NOT claimed.

## Self-verification

- First-write size: PENDING. BATCH counts before: BATCH-*.md 2698; *-SUMMARY.md 2694; *-LAND-SUMMARY.md 274. After this land file: BATCH-*.md 2699; *-SUMMARY.md 2695; *-LAND-SUMMARY.md 275 (to be verified firsthand after first write).
- Self-verification correction (appended to this new land file only): first-write size was 10420 B, 96 lines, md5 fdce9a870f09eab71733a42d27da4c8a; BATCH counts after first write verified firsthand as BATCH-*.md 2699, *-SUMMARY.md 2695, *-LAND-SUMMARY.md 275; manifest md5s re-verified unchanged (wiring-manifest.json 5fea771be977af36996052af5091355d, INVENTORY.md a34f1491b0711723af27593d4d720659, wiring-loader.ts e0f9940cc2ec8c0958dcc8f4378d37a9).
