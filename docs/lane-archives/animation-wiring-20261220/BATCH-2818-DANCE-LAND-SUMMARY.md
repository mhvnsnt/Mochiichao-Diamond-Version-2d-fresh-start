# BATCH 2818 DANCE — LAND SUMMARY

Verdict: LANDED (verification batch, no manifest change — upstream 0 changed)

- Batch: 2818 DANCE
- Run: 2026-12-05 00:30 CST scheduled animation-wiring run (worker series run0030, firsthand only)
- Rotation: WALK -> RUN -> DANCE -> GUARD. Chain position: 2817 RUN -> 2818 DANCE (this batch) -> next 2819 GUARD. Landing stands by ACTION (DANCE).
- Scope: LOCAL-STAGING-ONLY in western-heart-anims lane home and goal hidden_files plus /tmp and home probe files. No GitHub push, no PR, no repo writes, no git commits, no deletions, no overwrites. Every file written is new with a 2818/run0030-distinct name. No repo was touched. Manifest/INVENTORY/loader are READ-ONLY this run (upstream 0 changed, so verification batch with NO manifest change — verified fresh this run, not assumed).

## Duplicate guard

- Checked lane home for BATCH-2818* before any 2818 land write: NONE. Checked goal hidden_files for BATCH-2818* batch files: none present. No collision; land proceeded.
- Unrelated parent-probe series files present and untouched: lane home parent-probe-*.txt series; hidden_files parent-probe-*.txt series; home ~/parent-probe-*.txt series. Recorded as parent-probe series, NOT a batch land collision; none touched.
- Lane-home BATCH counts before this land file (firsthand recount this run): BATCH-*.md 2694; *-SUMMARY.md 2690; *-LAND-SUMMARY.md 271. After: see self-verification block.

## Gate probes (this run's own series run0030)

- hidden_files wh_batch2818_run0030_gate_probe.txt create rc=0, append rc=0; 45 B, md5 5d57c8ab2437952876af03a274e0c8aa; content verified.
- Lane home wh_batch2818_run0030_gate_probe_lane.txt create rc=0, append rc=0; 43 B, md5 60ab1fcc6060d10cbe49d10df1720b5e; content verified.
- /tmp wh_batch2818_run0030_gate_probe.txt create rc=0, append rc=0; 42 B, md5 5cb2d7eb5b9865a361bcee6d6637e362; content verified.
- Home ~/wh_batch2818_run0030_gate_probe.txt create rc=0, append rc=0; 43 B, md5 19b4070f9aa78c4e40dd37c93b84cbd4; content verified.
- hidden_files wh_batch2818_run0030_bulk.txt 5,500 B bulk rc=0, md5 23350b3ee6f02028c2d68babc7aa78b9.
- Gate: FULL-OK (all paths writable, creates + appends + bulk landed rc=0, sizes/md5s/content verified firsthand). All probe writes used printf with text as argument (never a percent sign in the format string).
- Boot btime (/proc/stat): 1796448500.

## Previous-batch verification (firsthand stat/md5sum)

- BATCH-2817-RUN-LAND-SUMMARY.md (immediate previous): 10,723 B, 98 lines, md5 683f4996ee232341bd7241a3bc610d05.
- wiring-manifest.json: 158,555 B, 3,310 lines, md5 5fea771be977af36996052af5091355d.
- INVENTORY.md: 64,015 B, 414 lines, md5 a34f1491b0711723af27593d4d720659.
- wiring-loader.ts: 10,850 B, 258 lines, md5 e0f9940cc2ec8c0958dcc8f4378d37a9.
- wh_batch2817_run0025_fresh_upstream.json (baseline): 9,200 B, 385 lines, md5 624099ffcbf609e540dd7239aad7c87d.
- Mismatches: none.

## Upstream re-verification (fresh fetch this run)

- Created fetch_upstream_2818_run0030_land.py (2,631 B, md5 469e2b6babc3a387f175cd406d395c41, in goal hidden_files) adapted from fetch_upstream_2817_run0025_land.py: same 6 candidate dirs, same custom.github-api route (dynamic_credentials add_surrogate_to_request, api.github.com only, no redirects); dest wh_batch2818_run0030_fresh_upstream.json in hidden_files. Dest verified by grep before the fetch ran.
- Ran it fresh, rc=0. Output wh_batch2818_run0030_fresh_upstream.json: 9,200 B, 385 lines, md5 624099ffcbf609e540dd7239aad7c87d.
- Per-dir counts (6 dirs, 62 entries total): AshLane-prototype/public/motion/ual 5; cape-jones/3d-assets/animation/mocap-cmu 15; cape-jones/3d-assets/animation/mocap-sit 2; western-heart/anims/show/cape-jones 13; western-heart/assets/free-pull-1/cmu-mocap/fighting 16; western-heart/game/assets/anim/oss/community 11.
- Byte-diff vs 2817 baseline (wh_batch2817_run0025_fresh_upstream.json, 9,200 B, md5 624099ffcbf609e540dd7239aad7c87d): cmp identical, cmp rc=0. Changed: 0/62 = 0%. No new candidate file; nothing to wire or pull this run. Verification batch with NO manifest change.
- Main heads as observed by this fetch: western-heart 39c142e5add6e38fc4afa3833681181f5ea13155 (2026-12-05T03:07:36Z, Merge PR #1889 workshop/studio system); fresh-start 4d43886e6b0122c8160409a41c6a2b096ec63fed (2026-12-05T02:59:21Z, Merge PR #432 workshop/studio system). Neither head touches any of the 6 candidate dirs (0/62 changed above), so no new clip exists to pull.
- Pages https://mhvnsnt.github.io/Mochiichao-Diamond-Version-2d-fresh-start/ : HTTP 404, 9,115 B (GitHub Pages Site not found, title "Site not found · GitHub Pages"), curl rc=0, md5 1eb970ce5a18bec7165f016df8238566. Pages still 404 — not a pass; recorded plainly. Playable/deployable NOT claimed.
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
- Loader check: created wh_batch2818_run0030_loader_check.mts (1,831 B, md5 4d6be5c0f997c5f5acc89c2174cefb46, in goal hidden_files, DANCE-family action dance — 3 clips derived from the manifest this run — and absolute loader/manifest paths, plus pending/retarget reporting) and ran with Bun (/opt/hatch-image/bin/bun run) against wiring-loader.ts, rc=0. Log wh_batch2818_run0030_loader_check.log: 1,074 B, 12 lines, md5 7e82419365010d2b1c0dbe14854115d7 (in goal hidden_files).
- Loader sweep: clips 128; human-player actions 88 resolve 88/88 = 100%; human-npc actions 88 resolve 88/88 = 100%.
- DANCE-family resolutions (loader lines exactly as printed): human-player dance => cmu-dance-lambada | cmu_55_02_lambada_loop | frames 1-72 (preview 36) | verified-direct-preview | previews/b2-dance-lambada-36.png; human-npc dance => cmu-dance-lambada | cmu_55_02_lambada_loop | frames 1-72 (preview 36) | verified-direct-preview | previews/b2-dance-lambada-36.png. Exhaustive clip lines: clip dance => cmu-dance-lambada | cmu_55_02_lambada_loop | frames 1-72 (preview 36) | verified-direct-preview | previews/b2-dance-lambada-36.png; clip dance => quat-dance | Dance_Loop | frames 0-24 | verified-direct-preview | previews/b3-quat-Dance_Loop.png; clip dance => cj-dance-15-04 | 15_04 dance loop (multi-activity trial, dance window) | frames 12625-13100 (source frames @120fps; 96 frames @24fps per upstream research doc; eye-check preview 12800) | verified-fk-stick-render | previews/b1073-dance-1504-12800.png. Pending: intro => null (reason present); attack-kick (from 143_24) => null (reason present); A_TPose => null (reason present). Retarget: pending=128.

## DANCE eye-check (firsthand, every DANCE-family preview viewed this run)

- DANCE-family clip list derived from wiring-manifest.json this run (action dance): 3 clips. Primary preview images (manifest preview field): 3. Supporting frames named in those clips' manifest notes: 2 (quat-dance notes name previews/b3-quat2-Dance_Loop-0_25.png and previews/b3-quat2-Dance_Loop-0_75.png). Total viewed firsthand this run: 5.
- previews/b2-dance-lambada-36.png (337,824 B, md5 8605a798974b15b0f1d8233aeb517660, 640x640): grey stick figure with one arm raised high, the other extended out, legs in a stepping dance pose. Consistent with cmu-dance-lambada / cmu_55_02_lambada_loop / frames 1-72 (preview 36) / verified-direct-preview. PASS.
- previews/b3-quat-Dance_Loop.png (382,405 B, md5 f1500b40824357b35d2ae56fbfc26bb8, 640x640): orange mannequin in a slight standing step, arms slightly out at the sides — the mid-frame standing-step read the manifest notes describe. Consistent with quat-dance / Dance_Loop / frames 0-24 / verified-direct-preview. PASS.
- previews/b1073-dance-1504-12800.png (58,265 B, md5 07a02d3dcc2744c334f1f20431e937db, 640x640): FK stick-render plot titled "15_04 dance window, source frame 12800 (FK stick render, no Blender)", front (x-y) and side (z-y) panels; front panel shows a wide stance with one hand raised above head level and hips low — the crouched wide-stance dance dip the manifest notes describe. Consistent with cj-dance-15-04 / 15_04 dance loop / frames 12625-13100 (eye-check preview 12800) / verified-fk-stick-render. PASS.
- previews/b3-quat2-Dance_Loop-0_25.png (389,154 B, md5 ea1992b79493d035eb6b57dfaad09aed, 640x640): orange mannequin stepping with arms swinging slightly out. Consistent with quat-dance notes (0.25 frame). PASS.
- previews/b3-quat2-Dance_Loop-0_75.png (389,479 B, md5 1019c8997737a573ecf24fa0a8632601, 640x640): orange mannequin in the opposite step, arms out. Consistent with quat-dance notes (0.75 frame). PASS.
- Eye-check: primary 3/3 = 100% PASS; supporting 2/2 = 100% PASS; total viewed 5/5 = 100% PASS.

## DANCE mapping

- dance (human-player + human-npc) => cmu-dance-lambada, cmu_55_02_lambada_loop, frames 1-72 (preview 36), verified-direct-preview, previews/b2-dance-lambada-36.png (loader first-resolved for dance).
- dance (alternate clip, same action) => quat-dance, Dance_Loop, frames 0-24, verified-direct-preview, previews/b3-quat-Dance_Loop.png.
- dance (alternate clip, same action) => cj-dance-15-04, 15_04 dance loop (multi-activity trial, dance window), frames 12625-13100 (source frames @120fps; 96 frames @24fps per upstream research doc; eye-check preview 12800), verified-fk-stick-render, previews/b1073-dance-1504-12800.png.

## System state

- Disk: /home/hatch 150G total, 112G used, 37G avail (76%); /tmp 512M, 43M used, 470M avail (9%).
- Boot btime: 1796448500.
- Gate probes: FULL-OK this run (see above).

## Guardrails kept

- Local-staging-only; no repo touched; no new files pulled (upstream 0/62 changed); no held confirmation items decided; no Tekken-derived or unclear-origin material; CMU/open or Quaternius CC0 motion only, local staging only.
- Manifest/INVENTORY/loader read-only this run; no deletions, no overwrites, no git commits.

## Next batch

- 2819 GUARD (rotation WALK -> RUN -> DANCE -> GUARD).

## Owed (with counts)

- Retarget: 0/128 = 0% done (128 clips pending) — owed, not claimed.
- Pending actions held: 3 (intro, attack-kick from 143_24, A_TPose) — held with reasons, not wired.
- Pages: still HTTP 404 — playable/deployable NOT claimed.

## Self-verification

- First-write size: PENDING. BATCH counts before: BATCH-*.md 2694; *-SUMMARY.md 2690; *-LAND-SUMMARY.md 271. After this land file: BATCH-*.md 2695; *-SUMMARY.md 2691; *-LAND-SUMMARY.md 272 (to be verified firsthand after first write).
- Self-verification correction (appended to this new land file only): first-write size was 12257 B, 101 lines, md5 ac089744244a014a35cd358f4f2a9dcd; BATCH counts after first write verified firsthand as BATCH-*.md 2695, *-SUMMARY.md 2691, *-LAND-SUMMARY.md 272.
