# BATCH 2823 GUARD — LAND SUMMARY

Verdict: LANDED (verification batch, no manifest change — upstream 0 changed)

- Batch: 2823 GUARD
- Run: 2026-12-05 00:55 CST scheduled animation-wiring run (worker series run0055, firsthand only)
- Rotation: WALK -> RUN -> DANCE -> GUARD. Chain position: 2822 DANCE -> 2823 GUARD (this batch) -> next 2824 WALK. Landing stands by ACTION (GUARD).
- Scope: LOCAL-STAGING-ONLY in western-heart-anims lane home and goal hidden_files plus /tmp and home probe files. No GitHub push, no PR, no repo writes, no git commits, no deletions, no overwrites. Every file written is new with a 2823/run0055-distinct name. No repo was touched. Manifest/INVENTORY/loader are READ-ONLY this run (upstream 0 changed, so verification batch with NO manifest change — verified fresh this run, not assumed).

## Duplicate guard

- Checked lane home for BATCH-2823* before any 2823 land write: NONE (ls cannot access). Checked goal hidden_files for *2823* batch files before any 2823 write: none present (0 files). No collision; land proceeded. Files matching *2823* now present in hidden_files are this run's own run0055 files (fetch script, fresh upstream json, gate probe, bulk, loader check mts/log, pages html).
- Lane-home BATCH counts before this land file (firsthand recount this run): BATCH-*.md 2701; *-SUMMARY.md 2697; *-LAND-SUMMARY.md 276. After: see self-verification block.

## Gate probes (this run's own series run0055)

- hidden_files wh_batch2823_run0055_gate_probe_hidden.txt create rc=0, append rc=0; 76 B, md5 bbe0b74654e970c8e607468d52ac26b9; content verified (both lines present, tail checked).
- Lane home wh_batch2823_run0055_gate_probe_lane.txt create rc=0, append rc=0; 72 B, md5 3d3e382f18c93917e8879c37855de2a7; content verified.
- /tmp wh_batch2823_run0055_gate_probe_tmp.txt create rc=0, append rc=0; 70 B, md5 ad72af7605f9f5e72db8a263e43c48a7; content verified.
- Home ~/wh_batch2823_run0055_gate_probe_home.txt create rc=0, append rc=0; 72 B, md5 23ecaa690ddbe7b96607d352524c24a2; content verified.
- hidden_files wh_batch2823_run0055_bulk.txt 5,500 B bulk rc=0, md5 23350b3ee6f02028c2d68babc7aa78b9.
- Gate: FULL-OK (all paths writable, creates + appends + bulk landed rc=0, sizes/md5s/content verified firsthand). All probe writes used printf with text as argument (never a percent sign in the format string).
- Boot btime (/proc/stat): 1796448500.

## Previous-batch verification (firsthand stat/md5sum)

- BATCH-2822-DANCE-LAND-SUMMARY.md (immediate previous): 13,284 B, 101 lines, md5 675ece274e88c1f8a46f6ea4e960cb38.
- wiring-manifest.json: 158,555 B, 3,310 lines, md5 5fea771be977af36996052af5091355d.
- INVENTORY.md: 64,015 B, 414 lines, md5 a34f1491b0711723af27593d4d720659.
- wiring-loader.ts: 10,850 B, 258 lines, md5 e0f9940cc2ec8c0958dcc8f4378d37a9.
- wh_batch2822_run0050_fresh_upstream.json (baseline): 9,200 B, 385 lines, md5 624099ffcbf609e540dd7239aad7c87d.
- Mismatches: none. The parent-stated md5s for manifest/INVENTORY/loader/baseline and the 2822 file's own claims match this run's firsthand measurements exactly.

## Upstream re-verification (fresh fetch this run)

- Created fetch_upstream_2823_run0055_land.py (2,631 B, md5 27dd4e2538af8663b581e19d19041076, in goal hidden_files) adapted from fetch_upstream_2822_run0050_land.py: same 6 candidate dirs, same custom.github-api route (dynamic_credentials add_surrogate_to_request, api.github.com only, no redirects); dest wh_batch2823_run0055_fresh_upstream.json in hidden_files. Dest verified by grep before the fetch ran.
- Ran it fresh, rc=0. Output wh_batch2823_run0055_fresh_upstream.json: 9,200 B, 385 lines, md5 624099ffcbf609e540dd7239aad7c87d.
- Per-dir counts (6 dirs, 62 entries total): AshLane-prototype/public/motion/ual 5; cape-jones/3d-assets/animation/mocap-cmu 15; cape-jones/3d-assets/animation/mocap-sit 2; western-heart/anims/show/cape-jones 13; western-heart/assets/free-pull-1/cmu-mocap/fighting 16; western-heart/game/assets/anim/oss/community 11.
- Byte-diff vs 2822 baseline (wh_batch2822_run0050_fresh_upstream.json, 9,200 B, md5 624099ffcbf609e540dd7239aad7c87d): cmp identical, cmp rc=0. Changed: 0/62 = 0%. No new candidate file; nothing to wire or pull this run. Verification batch with NO manifest change.
- Main heads as observed by this fetch: western-heart 39c142e5add6e38fc4afa3833681181f5ea13155 (2026-12-05T03:07:36Z, Merge PR #1889 workshop/studio system); fresh-start 4d43886e6b0122c8160409a41c6a2b096ec63fed (2026-12-05T02:59:21Z, Merge PR #432 workshop/studio system). Neither head touches any of the 6 candidate dirs (0/62 changed above), so no new clip exists to pull.
- Pages https://mhvnsnt.github.io/Mochiichao-Diamond-Version-2d-fresh-start/ : HTTP 404, 9,115 B (GitHub Pages Site not found, title "Site not found · GitHub Pages"), curl rc=0, md5 1eb970ce5a18bec7165f016df8238566, saved as wh_batch2823_run0055_pages.html in hidden_files. Pages still 404 — not a pass; recorded plainly. Playable/deployable NOT claimed.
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
- Loader check: created wh_batch2823_run0055_loader_check.mts (1,860 B, md5 44b943da93fe6da20e7f72bb43296d22, in goal hidden_files, GUARD-family actions guard, guard-sword — 3 clips derived from the manifest this run — and absolute loader/manifest paths, plus pending/retarget reporting) and ran with Bun (/opt/hatch-image/bin/bun run) against wiring-loader.ts, rc=0. Log wh_batch2823_run0055_loader_check.log: 1,269 B, 14 lines, md5 1d2af0cce0274617f67d9d9fc3e71434 (in goal hidden_files).
- Loader sweep: clips 128; human-player actions 88 resolve 88/88 = 100%; human-npc actions 88 resolve 88/88 = 100%.
- GUARD-family resolutions (loader lines exactly as printed): human-player guard => cmu-guard-13-17 | 13_17 (Boxing) TRIMMED guard hold | frames 3176-3296 TRIM (preview 3236) | verified-direct-preview | previews/b2-guard-1317-3236.png; human-player guard-sword => ual2-guard-sword | Sword_Block | frames 0-29 | verified-direct-preview | previews/b4-ual2-Sword_Block.png; human-npc guard => cmu-guard-13-17 | 13_17 (Boxing) TRIMMED guard hold | frames 3176-3296 TRIM (preview 3236) | verified-direct-preview | previews/b2-guard-1317-3236.png; human-npc guard-sword => ual2-guard-sword | Sword_Block | frames 0-29 | verified-direct-preview | previews/b4-ual2-Sword_Block.png. Exhaustive clip lines: clip guard => cmu-guard-13-17 | 13_17 (Boxing) TRIMMED guard hold | frames 3176-3296 TRIM (preview 3236) | verified-direct-preview | previews/b2-guard-1317-3236.png; clip guard => quat-guard-enter | Punch_Enter | frames 0-20 | verified-direct-preview | previews/b3-quat-Punch_Enter.png; clip guard-sword => ual2-guard-sword | Sword_Block | frames 0-29 | verified-direct-preview | previews/b4-ual2-Sword_Block.png. Pending: intro => null (reason present); attack-kick (from 143_24) => null (reason present); A_TPose => null (reason present). Retarget: pending=128.

## GUARD eye-check (firsthand, every GUARD-family preview viewed this run)

- GUARD-family clip list derived from wiring-manifest.json this run: strict action guard = 2 clips; GUARD family including guard-sword (following the 2819 GUARD convention) = 3 clips. Primary preview images (manifest preview field): 3. Supporting frames named in those clips' manifest notes: 0 (no previews/ paths named in the 3 clips' notes — verified by grep this run). Total viewed firsthand this run: 3.
- previews/b2-guard-1317-3236.png (343,278 B, md5 572dbcce1e9e95ced921fd38a9800822, 640x640): I see a grey stick-figure skeleton with both arms bent up in front of the chest/face, elbows tucked, torso upright, and legs in a staggered planted stance. Consistent with cmu-guard-13-17 / 13_17 (Boxing) TRIMMED guard hold / frames 3176-3296 TRIM (preview 3236) / verified-direct-preview (manifest notes: feet planted, fists up in front of face/chest, torso upright). PASS.
- previews/b3-quat-Punch_Enter.png (380,967 B, md5 6300c69db666290eca34df1d2aceaf60, 640x640): I see an orange mannequin with both fists raised tight to the face, elbows tucked to the ribs, head slightly down, and a stepping stance with knees bent and one foot forward. Consistent with quat-guard-enter / Punch_Enter / frames 0-20 / verified-direct-preview (manifest notes: entry into a fighting guard, fists raised at face, stepping forward — a guard ENTRY, not a held guard). PASS.
- previews/b4-ual2-Sword_Block.png (390,012 B, md5 808c2ceb8b5c385dcfcf5b7d5c44119b, 640x640): I see an orange mannequin in a crouched stance with knees bent, one arm forward-down with a clenched fist, the other arm back and out to the side, and no sword prop visible. Consistent with ual2-guard-sword / Sword_Block / frames 0-29 / verified-direct-preview (manifest notes: knees bent, one arm forward-down, other arm back; sword prop absent, guard arm pose only). PASS as stance; no sword prop visible, matching the notes.
- Eye-check: primary 3/3 = 100% PASS (strict guard subset 2/2 = 100% PASS); supporting 0/0 (none named); total viewed 3/3 = 100% PASS.

## GUARD mapping

- guard (human-player + human-npc) => cmu-guard-13-17, 13_17 (Boxing) TRIMMED guard hold, frames 3176-3296 TRIM (preview 3236), verified-direct-preview, previews/b2-guard-1317-3236.png (loader first-resolved for guard).
- guard (alternate clip, same action) => quat-guard-enter, Punch_Enter, frames 0-20, verified-direct-preview, previews/b3-quat-Punch_Enter.png.
- guard-sword (human-player + human-npc) => ual2-guard-sword, Sword_Block, frames 0-29, verified-direct-preview, previews/b4-ual2-Sword_Block.png.

## System state

- Disk: /home/hatch 150G total, 112G used, 37G avail (76%); /tmp 512M, 60M used, 453M avail (12%).
- Boot btime: 1796448500.
- Gate probes: FULL-OK this run (see above).

## Guardrails kept

- Local-staging-only; no repo touched; no new files pulled (upstream 0/62 changed); no held confirmation items decided; no Tekken-derived or unclear-origin material; CMU/open or Quaternius CC0 motion only, local staging only.
- Manifest/INVENTORY/loader read-only this run; no deletions, no overwrites, no git commits.

## Next batch

- 2824 WALK (rotation WALK -> RUN -> DANCE -> GUARD).

## Owed (with counts)

- Retarget: 0/128 = 0% done (128 clips pending) — owed, not claimed.
- Pending actions held: 3 (intro, attack-kick from 143_24, A_TPose) — held with reasons, not wired.
- Pages: still HTTP 404 — playable/deployable NOT claimed.

## Self-verification

- First-write size: PENDING. BATCH counts before: BATCH-*.md 2701; *-SUMMARY.md 2697; *-LAND-SUMMARY.md 276. After this land file: BATCH-*.md 2702; *-SUMMARY.md 2698; *-LAND-SUMMARY.md 277 (to be verified firsthand after first write).
- Self-verification correction (appended to this new land file only): first-write size was 12601 B, 98 lines, md5 c02c40d25c0311832b51926b230df759; BATCH counts after first write verified firsthand as BATCH-*.md 2702, *-SUMMARY.md 2698, *-LAND-SUMMARY.md 277; manifest md5s re-verified unchanged (wiring-manifest.json 5fea771be977af36996052af5091355d, INVENTORY.md a34f1491b0711723af27593d4d720659, wiring-loader.ts e0f9940cc2ec8c0958dcc8f4378d37a9).
