# BATCH 2815 GUARD — LAND SUMMARY

Verdict: LANDED (verification batch, no manifest change — upstream 0 changed)

- Batch: 2815 GUARD
- Run: 2026-12-05 00:15 CST scheduled animation-wiring run (worker series run0015, firsthand only)
- Rotation: WALK -> RUN -> DANCE -> GUARD. Chain position: 2814 DANCE -> 2815 GUARD (this batch) -> next 2816 WALK. Landing stands by ACTION (GUARD).
- Scope: LOCAL-STAGING-ONLY in western-heart-anims lane home and goal hidden_files plus /tmp and home probe files. No GitHub push, no PR, no repo writes, no git commits, no deletions, no overwrites. Every file written is new with a 2815/run0015-distinct name. No repo was touched. Manifest/INVENTORY/loader are READ-ONLY this run (upstream 0 changed, so verification batch with NO manifest change — verified fresh this run, not assumed).

## Duplicate guard

- Checked lane home for BATCH-2815* before any 2815 land write: NONE lane. Checked goal hidden_files for *2815* batch files: no BATCH-2815 batch file present. No collision; land proceeded.
- Unrelated old parent-probe series files present and untouched: hidden_files parent-bulk-2815.txt (5,500 B, 2026-11-23) and parent-probe-2815b.txt (119 B, 2026-11-23). Recorded as unrelated 2026-11-23 parent-probe series, NOT a batch collision; none touched.
- Lane-home BATCH counts before this land file (firsthand recount this run): BATCH-*.md 2689; *-SUMMARY.md 2685; *-LAND-SUMMARY.md 268. After: see self-verification block.

## Gate probes (this run's own series run0015)

- hidden_files wh_batch2815_run0015_gate_probe.txt create rc=0, append rc=0; 83 B, md5 5d8b23891d835eae25843ec9dc110a4d; content verified.
- Lane home wh_batch2815_run0015_gate_probe_lane.txt create rc=0, append rc=0; 75 B, md5 dc251fc8e2cc13096828f5687e1b1bb7; content verified.
- /tmp wh_batch2815_run0015_gate_probe.txt create rc=0, append rc=0; 74 B, md5 cc1b8886cef93e8819421fd95bfb6fbc; content verified.
- Home ~/wh_batch2815_run0015_gate_probe.txt create rc=0, append rc=0; 75 B, md5 a02c985d129bc1fcd538d7d398c73207; content verified.
- hidden_files wh_batch2815_run0015_bulk.txt 5,500 B bulk rc=0, md5 aea4136523edd9484b1cd6bf5f95a022.
- Gate: FULL-OK (all paths writable, creates + appends + bulk landed rc=0, sizes/md5s/content verified firsthand). All probe writes used printf with text as argument (never a percent sign in the format string).
- Boot btime (/proc/stat): 1796448500.

## Previous-batch verification (firsthand stat/md5sum)

- BATCH-2814-DANCE-LAND-SUMMARY.md (immediate previous): 12,355 B, 102 lines, md5 212f9b0695f1ebb3af2bc7b08808cf21.
- wiring-manifest.json: 158,555 B, 3,310 lines, md5 5fea771be977af36996052af5091355d.
- INVENTORY.md: 64,015 B, 414 lines, md5 a34f1491b0711723af27593d4d720659.
- wiring-loader.ts: 10,850 B, 258 lines, md5 e0f9940cc2ec8c0958dcc8f4378d37a9.
- wh_batch2814_run0010_fresh_upstream.json (baseline): 9,200 B, 385 lines, md5 624099ffcbf609e540dd7239aad7c87d.
- Mismatches: none.

## Upstream re-verification (fresh fetch this run)

- Created fetch_upstream_2815_run0015_land.py (2,612 B, md5 3cb252fae24a0c7cc5c15ab3f807f8e1, in goal hidden_files) adapted from fetch_upstream_parent_20261205_0015.py: same 6 candidate dirs, same custom.github-api route (dynamic_credentials add_surrogate_to_request, api.github.com only, no redirects); dest wh_batch2815_run0015_fresh_upstream.json in hidden_files. Dest verified by grep before the fetch ran.
- Ran it fresh, rc=0. Output wh_batch2815_run0015_fresh_upstream.json: 9,200 B, md5 624099ffcbf609e540dd7239aad7c87d.
- Per-dir counts (6 dirs, 62 entries total): AshLane-prototype/public/motion/ual 5; cape-jones/3d-assets/animation/mocap-cmu 15; cape-jones/3d-assets/animation/mocap-sit 2; western-heart/anims/show/cape-jones 13; western-heart/assets/free-pull-1/cmu-mocap/fighting 16; western-heart/game/assets/anim/oss/community 11.
- Byte-diff vs 2814 baseline (wh_batch2814_run0010_fresh_upstream.json, 9,200 B, md5 624099ffcbf609e540dd7239aad7c87d): cmp identical, cmp rc=0. Changed: 0/62 = 0%. No new candidate file; nothing to wire or pull this run. Verification batch with NO manifest change.
- Main heads as observed by this fetch: western-heart 39c142e5add6e38fc4afa3833681181f5ea13155 (2026-12-05T03:07:36Z, Merge PR #1889 workshop/studio system); fresh-start 4d43886e6b0122c8160409a41c6a2b096ec63fed (2026-12-05T02:59:21Z, Merge PR #432 workshop/studio system). Neither head touches any of the 6 candidate dirs (0/62 changed above), so no new clip exists to pull.
- Pages https://mhvnsnt.github.io/Mochiichao-Diamond-Version-2d-fresh-start/ : HTTP 404, 9,115 B (GitHub Pages Site not found), curl rc=0, md5 1eb970ce5a18bec7165f016df8238566. Pages still 404 — not a pass; recorded plainly. Playable/deployable NOT claimed.
- Open PRs re-verified firsthand this run via the same API route: 14 open PRs [47, 48, 49, 51, 52, 53, 54, 55, 56, 57, 58, 312, 428, 429], including #428 and #429, both open.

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
- Loader check: created wh_batch2815_run0015_loader_check.mts (1,831 B, md5 bdb3eacf74adb048b769e5e7e64748b4, in goal hidden_files, GUARD-family action guard — 2 clips derived from the manifest this run — and absolute loader/manifest paths, plus pending/retarget reporting) and ran with Bun (/opt/hatch-image/bin/bun run) against wiring-loader.ts, rc=0. Log wh_batch2815_run0015_loader_check.log: 878 B, 11 lines, md5 0ba8b098c2b11dbd995514b9bd382ef9 (in goal hidden_files).
- Loader sweep: clips 128; human-player actions 88 resolve 88/88 = 100%; human-npc actions 88 resolve 88/88 = 100%.
- GUARD-family resolutions (loader lines exactly as printed): human-player guard => cmu-guard-13-17 | 13_17 (Boxing) TRIMMED guard hold | frames 3176-3296 TRIM (preview 3236) | verified-direct-preview | previews/b2-guard-1317-3236.png; human-npc guard => cmu-guard-13-17 | 13_17 (Boxing) TRIMMED guard hold | frames 3176-3296 TRIM (preview 3236) | verified-direct-preview | previews/b2-guard-1317-3236.png. Exhaustive clip lines: clip guard => cmu-guard-13-17 | 13_17 (Boxing) TRIMMED guard hold | frames 3176-3296 TRIM (preview 3236) | verified-direct-preview | previews/b2-guard-1317-3236.png; clip guard => quat-guard-enter | Punch_Enter | frames 0-20 | verified-direct-preview | previews/b3-quat-Punch_Enter.png. Pending: intro => null (reason present); attack-kick (from 143_24) => null (reason present); A_TPose => null (reason present). Retarget: pending=128.

## GUARD eye-check (firsthand, every GUARD-family preview viewed this run)

- GUARD-family clip list derived from wiring-manifest.json this run (action guard): 2 clips. Primary preview images (manifest preview field): 2. Supporting frames named in those clips' manifest notes: 0. Total viewed firsthand this run: 2.
- previews/b2-guard-1317-3236.png (343,278 B, md5 572dbcce1e9e95ced921fd38a9800822, 640x640): grey stick figure in a staggered boxing stance, feet planted, both fists up in front of face/chest, torso upright. Consistent with cmu-guard-13-17 / 13_17 (Boxing) TRIMMED guard hold / frames 3176-3296 TRIM (preview 3236) / verified-direct-preview. PASS.
- previews/b3-quat-Punch_Enter.png (380,967 B, md5 6300c69db666290eca34df1d2aceaf60, 640x640): orange mannequin stepping forward with both fists raised at face in a guard entry. Consistent with quat-guard-enter / Punch_Enter / frames 0-20 / verified-direct-preview. PASS.
- Eye-check: primary 2/2 = 100% PASS; supporting 0/0; total viewed 2/2 = 100% PASS.

## GUARD mapping

- guard (human-player + human-npc) => cmu-guard-13-17, 13_17 (Boxing) TRIMMED guard hold, frames 3176-3296 TRIM (preview 3236), verified-direct-preview, previews/b2-guard-1317-3236.png (loader first-resolved for guard).
- guard (alternate clip, same action) => quat-guard-enter, Punch_Enter, frames 0-20, verified-direct-preview, previews/b3-quat-Punch_Enter.png.

## System state

- Disk: /home/hatch 150G total, 112G used, 37G avail (76%); /tmp 512M, 39M used, 474M avail (8%).
- Boot btime: 1796448500.
- Gate probes: FULL-OK this run (see above).

## Guardrails kept

- Local-staging-only; no repo touched; no new files pulled (upstream 0/62 changed); no held confirmation items decided; no Tekken-derived or unclear-origin material; CMU/open or Quaternius CC0 motion only, local staging only.
- Manifest/INVENTORY/loader read-only this run; no deletions, no overwrites, no git commits.

## Next batch

- 2816 WALK (rotation WALK -> RUN -> DANCE -> GUARD).

## Owed (with counts)

- Retarget: 0/128 = 0% done (128 clips pending) — owed, not claimed.
- Pending actions held: 3 (intro, attack-kick from 143_24, A_TPose) — held with reasons, not wired.
- Pages: still HTTP 404 — playable/deployable NOT claimed.

## Self-verification

- First-write size: PENDING. BATCH counts before: BATCH-*.md 2689; *-SUMMARY.md 2685; *-LAND-SUMMARY.md 268. After this land file: BATCH-*.md 2690; *-SUMMARY.md 2686; *-LAND-SUMMARY.md 269 (to be verified firsthand after first write).
- Self-verification correction (appended to this new land file only): first-write size was 10716 B; BATCH counts after first write verified firsthand as BATCH-*.md 2690, *-SUMMARY.md 2686, *-LAND-SUMMARY.md 269.
- Second self-verification correction (appended to this new land file only): recount after first write gave BATCH-*.md 2691, *-SUMMARY.md 2687, *-LAND-SUMMARY.md 269 (one parallel land file landed between this runs before/after counts); the 2690/2686 figures in the lines above are superseded by this recount.
