# BATCH 2824 WALK — LAND SUMMARY

Verdict: LANDED (verification batch, no manifest change — upstream 0 changed)

- Batch: 2824 WALK
- Run: 2026-12-05 01:00 CST scheduled animation-wiring run (worker series run0100, firsthand only)
- Rotation: WALK -> RUN -> DANCE -> GUARD. Chain position: 2823 GUARD -> 2824 WALK (this batch) -> next 2825 RUN. Landing stands by ACTION (WALK).
- Scope: LOCAL-STAGING-ONLY in western-heart-anims lane home and goal hidden_files plus /tmp and home probe files. No GitHub push, no PR, no repo writes, no git commits, no deletions, no overwrites. Every file written is new with a 2824/run0100-distinct name. No repo was touched. Manifest/INVENTORY/loader are READ-ONLY this run (upstream 0 changed, so verification batch with NO manifest change — verified fresh this run, not assumed).

## Duplicate guard

- Checked lane home for BATCH-2824* before any 2824 land write: NONE (ls cannot access). Checked goal hidden_files for *batch2824* and *run0100* before any 2824 write: none present (0 files; the only *2824* match was parent-probe-2824a.txt from 2026-11-23, an old parent probe, not a batch file). No collision; land proceeded. Files matching *2824* now present in hidden_files are this run's own run0100 files (fetch script, fresh upstream json, gate probe, bulk, loader check mts/log, pages html).
- Lane-home BATCH counts before this land file (firsthand recount this run): BATCH-*.md 2703; *-SUMMARY.md 2699; *-LAND-SUMMARY.md 277. After: see self-verification block.

## Gate probes (this run's own series run0100)

- hidden_files wh_batch2824_run0100_probe_hidden.txt create rc=0, append rc=0; 78 B, md5 6e3777eccdd52885c2d767353e823d0e; content verified (both lines present).
- Lane home wh_batch2824_run0100_probe_lane.txt create rc=0, append rc=0; 72 B, md5 ec132736561e464f680cdd3ae0e8fc5f; content verified.
- /tmp wh_batch2824_run0100_probe_tmp.txt create rc=0, append rc=0; 60 B, md5 7c7c625c4c46ad9eca44b0d2f7cd1e5b; content verified.
- Home ~/wh_batch2824_run0100_probe_home.txt create rc=0, append rc=0; 62 B, md5 3b0a6494f2f5d8ce59021675ecd9b963; content verified.
- hidden_files wh_batch2824_run0100_bulk.txt 5,500 B bulk rc=0, md5 90ccf01d7a44584a408c529991f2e23e.
- Gate: FULL-OK (all paths writable, creates + appends + bulk landed rc=0, sizes/md5s/content verified firsthand). All probe writes used printf with text as argument (never a percent sign in the format string).
- Boot btime (/proc/stat): 1796448500.

## Previous-batch verification (firsthand stat/md5sum)

- BATCH-2823-GUARD-LAND-SUMMARY.md (immediate previous): 13,052 B, 99 lines, md5 af6a8769e0e120db6be688dfb22dfa1f (its own self-verification block records first-write 12,601 B / 98 lines plus an appended correction line, which accounts for the difference).
- wiring-manifest.json: 158,555 B, 3,310 lines, md5 5fea771be977af36996052af5091355d.
- INVENTORY.md: 64,015 B, 414 lines, md5 a34f1491b0711723af27593d4d720659.
- wiring-loader.ts: 10,850 B, 258 lines, md5 e0f9940cc2ec8c0958dcc8f4378d37a9.
- wh_batch2823_run0055_fresh_upstream.json (baseline): 9,200 B, 385 lines, md5 624099ffcbf609e540dd7239aad7c87d.
- Mismatches: none. The 2823 file's own md5 claims for manifest/INVENTORY/loader/baseline match this run's firsthand measurements exactly.

## Upstream re-verification (fresh fetch this run)

- Created fetch_upstream_2824_run0100_land.py (2,630 B, md5 ef34b2b3010450278de313c15fc9fa42, in goal hidden_files) adapted from fetch_upstream_2823_run0055_land.py: same 6 candidate dirs, same custom.github-api route (dynamic_credentials add_surrogate_to_request, api.github.com only, no redirects); dest wh_batch2824_run0100_fresh_upstream.json in hidden_files. Dest verified by grep before the fetch ran.
- Ran it fresh, rc=0. Output wh_batch2824_run0100_fresh_upstream.json: 9,200 B, 385 lines, md5 624099ffcbf609e540dd7239aad7c87d.
- Per-dir counts (6 dirs, 62 entries total): AshLane-prototype/public/motion/ual 5; cape-jones/3d-assets/animation/mocap-cmu 15; cape-jones/3d-assets/animation/mocap-sit 2; western-heart/anims/show/cape-jones 13; western-heart/assets/free-pull-1/cmu-mocap/fighting 16; western-heart/game/assets/anim/oss/community 11.
- Byte-diff vs 2823 baseline (wh_batch2823_run0055_fresh_upstream.json, 9,200 B, md5 624099ffcbf609e540dd7239aad7c87d): cmp identical, cmp rc=0. Changed: 0/62 = 0%. No new candidate file; nothing to wire or pull this run. Verification batch with NO manifest change.
- Main heads as observed by this fetch: western-heart 39c142e5add6e38fc4afa3833681181f5ea13155 (2026-12-05T03:07:36Z, Merge PR #1889 workshop/studio system); fresh-start 4d43886e6b0122c8160409a41c6a2b096ec63fed (2026-12-05T02:59:21Z, Merge PR #432 workshop/studio system). Neither head touches any of the 6 candidate dirs (0/62 changed above), so no new clip exists to pull.
- Pages https://mhvnsnt.github.io/Mochiichao-Diamond-Version-2d-fresh-start/ : HTTP 404, 9,115 B (GitHub Pages Site not found, title "Site not found · GitHub Pages"), curl rc=0, md5 1eb970ce5a18bec7165f016df8238566, saved as wh_batch2824_run0100_pages.html in hidden_files. Pages still 404 — not a pass; recorded plainly. Playable/deployable NOT claimed.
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
- Loader check: created wh_batch2824_run0100_loader_check.mts (1,933 B, md5 dcd3c3fde6080098d4d710810948b773, in goal hidden_files, WALK-family actions walk, crouch-walk, walk-formal, walk-carry, walk-zombie — 7 clips derived from the manifest this run — and absolute loader/manifest paths, plus pending/retarget reporting) and ran with Bun (/opt/hatch-image/bin/bun run) against wiring-loader.ts, rc=0. Log wh_batch2824_run0100_loader_check.log: 2,504 B, 24 lines, md5 de36fc4dd23d7da50f1c77d8e78edc42 (in goal hidden_files).
- Loader sweep: clips 128; human-player actions 88 resolve 88/88 = 100%; human-npc actions 88 resolve 88/88 = 100%.
- WALK-family resolutions (loader lines exactly as printed): human-player walk => quat-walk | Walk_Loop | frames 0-32 | verified-direct-preview | previews/walk.png; human-player crouch-walk => quat-crouch-walk | Crouch_Fwd_Loop | frames 0-48 | verified-direct-preview | previews/b3-quat-Crouch_Fwd_Loop.png; human-player walk-formal => quat-walk-formal | Walk_Formal_Loop | frames 0-32 | verified-direct-preview | previews/b3-quat-Walk_Formal_Loop.png; human-player walk-carry => ual2-walk-carry | Walk_Carry_Loop | frames 0-48 | verified-direct-preview | previews/b4-ual2-Walk_Carry_Loop.png; human-player walk-zombie => ual2-walk-zombie | Zombie_Walk_Fwd_Loop | frames 0-32 | verified-direct-preview | previews/b4-ual2-Zombie_Walk_Fwd_Loop.png; human-npc walk => quat-walk | Walk_Loop | frames 0-32 | verified-direct-preview | previews/walk.png; human-npc crouch-walk => quat-crouch-walk | Crouch_Fwd_Loop | frames 0-48 | verified-direct-preview | previews/b3-quat-Crouch_Fwd_Loop.png; human-npc walk-formal => quat-walk-formal | Walk_Formal_Loop | frames 0-32 | verified-direct-preview | previews/b3-quat-Walk_Formal_Loop.png; human-npc walk-carry => ual2-walk-carry | Walk_Carry_Loop | frames 0-48 | verified-direct-preview | previews/b4-ual2-Walk_Carry_Loop.png; human-npc walk-zombie => ual2-walk-zombie | Zombie_Walk_Fwd_Loop | frames 0-32 | verified-direct-preview | previews/b4-ual2-Zombie_Walk_Fwd_Loop.png. Exhaustive clip lines: clip walk => quat-walk | Walk_Loop | frames 0-32 | verified-direct-preview | previews/walk.png; clip crouch-walk => quat-crouch-walk | Crouch_Fwd_Loop | frames 0-48 | verified-direct-preview | previews/b3-quat-Crouch_Fwd_Loop.png; clip walk-formal => quat-walk-formal | Walk_Formal_Loop | frames 0-32 | verified-direct-preview | previews/b3-quat-Walk_Formal_Loop.png; clip walk-carry => ual2-walk-carry | Walk_Carry_Loop | frames 0-48 | verified-direct-preview | previews/b4-ual2-Walk_Carry_Loop.png; clip walk-zombie => ual2-walk-zombie | Zombie_Walk_Fwd_Loop | frames 0-32 | verified-direct-preview | previews/b4-ual2-Zombie_Walk_Fwd_Loop.png; clip walk => cj-walk-02-01 | 02_01 (cape-jones motion) | frames 1-344 | verified-direct-preview | previews/b5-walk-0201-173-side.png; clip walk => cj-walk-07-01 | 07_01 (cape-jones motion) | frames 1-317 | verified-direct-preview | previews/b5-walk-0701-159-side.png. Pending: intro => null (reason present); attack-kick (from 143_24) => null (reason present); A_TPose => null (reason present). Retarget: pending=128.

## WALK eye-check (firsthand, every WALK-family preview viewed this run)

- WALK-family clip list derived from wiring-manifest.json this run: actions walk, crouch-walk, walk-formal, walk-carry, walk-zombie = 7 clips (walk x3, crouch-walk x1, walk-formal x1, walk-carry x1, walk-zombie x1). Primary preview images (manifest preview field): 7. Supporting frames named in those clips' manifest notes: 0 (no previews/ paths named in the 7 clips' notes — verified by grep this run). Total viewed firsthand this run: 7.
- previews/walk.png (378,836 B, md5 2cadfb9aca0e68e8d3acdf7b2654cd9b, 640x640): I see an orange mannequin mid-stride with one leg forward and one leg back, arms swinging naturally at the sides, torso upright. Consistent with quat-walk / Walk_Loop / frames 0-32 / verified-direct-preview (manifest notes: walk stride, one leg forward / one back). PASS.
- previews/b3-quat-Crouch_Fwd_Loop.png (384,484 B, md5 0c72d1fcbe4d7c3cfc0c79ab23a69d3b, 640x640): I see an orange mannequin in a deep crouch, knees strongly bent, torso leaning forward, caught mid-stride stepping forward with arms low. Consistent with quat-crouch-walk / Crouch_Fwd_Loop / frames 0-48 / verified-direct-preview (manifest notes: crouched forward-moving pose, knees bent, torso leaning forward, mid-stride — distinct from crouch idle). PASS.
- previews/b3-quat-Walk_Formal_Loop.png (381,257 B, md5 6ef02cea0e88d9dbce2b36c493a040b8, 640x640): I see an orange mannequin walking upright and stiff, arms held straight at the sides, one leg forward. Consistent with quat-walk-formal / Walk_Formal_Loop / frames 0-32 / verified-direct-preview (manifest notes: formal walk, upright, stiff, arms at sides, one leg forward — a formal/stiff gait distinct from the relaxed Walk_Loop). PASS.
- previews/b4-ual2-Walk_Carry_Loop.png (386,824 B, md5 f0ca0b02c11f4e3743f06c76c4654768, 640x640): I see an orange mannequin mid-stride with both hands held forward and cupped as if carrying something, and no carried object visible. Consistent with ual2-walk-carry / Walk_Carry_Loop / frames 0-48 / verified-direct-preview (manifest notes: carry walk, mid-stride, both hands forward cupped as if carrying; carried object absent, hand pose + stride only). PASS.
- previews/b4-ual2-Zombie_Walk_Fwd_Loop.png (388,059 B, md5 977278482c69bf3f4994bac3624c2cf7, 640x640): I see an orange mannequin hunched over with head down, in a shambling stride, arms hanging forward-down. Consistent with ual2-walk-zombie / Zombie_Walk_Fwd_Loop / frames 0-32 / verified-direct-preview (manifest notes: zombie walk, hunched shambling stride, arms forward-down). PASS.
- previews/b5-walk-0201-173-side.png (319,455 B, md5 c467137825e49f00278b72c3183fd784, 640x640): I see a grey stick-figure skeleton in side view, mid-stride with one leg forward and one leg back, arms swinging. Consistent with cj-walk-02-01 / 02_01 (cape-jones motion) / frames 1-344 / verified-direct-preview (manifest notes: mid-stride walk at Blender frame 173, side view, one leg forward one back, arms swinging). PASS.
- previews/b5-walk-0701-159-side.png (325,027 B, md5 1f582443b0547a2d1665bd8c46e70c28, 640x640): I see a grey stick-figure skeleton in side view, mid-stride with one leg forward and one leg back. Consistent with cj-walk-07-01 / 07_01 (cape-jones motion) / frames 1-317 / verified-direct-preview (manifest notes: mid-stride walk at Blender frame 159, side view, one leg forward one back). PASS.
- Eye-check: primary 7/7 = 100% PASS; supporting 0/0 (none named); total viewed 7/7 = 100% PASS.

## WALK mapping

- walk (human-player + human-npc) => quat-walk, Walk_Loop, frames 0-32, verified-direct-preview, previews/walk.png (loader first-resolved for walk).
- walk (alternate clips, same action) => cj-walk-02-01, 02_01 (cape-jones motion), frames 1-344, verified-direct-preview, previews/b5-walk-0201-173-side.png; cj-walk-07-01, 07_01 (cape-jones motion), frames 1-317, verified-direct-preview, previews/b5-walk-0701-159-side.png.
- crouch-walk (human-player + human-npc) => quat-crouch-walk, Crouch_Fwd_Loop, frames 0-48, verified-direct-preview, previews/b3-quat-Crouch_Fwd_Loop.png.
- walk-formal (human-player + human-npc) => quat-walk-formal, Walk_Formal_Loop, frames 0-32, verified-direct-preview, previews/b3-quat-Walk_Formal_Loop.png.
- walk-carry (human-player + human-npc) => ual2-walk-carry, Walk_Carry_Loop, frames 0-48, verified-direct-preview, previews/b4-ual2-Walk_Carry_Loop.png.
- walk-zombie (human-player + human-npc) => ual2-walk-zombie, Zombie_Walk_Fwd_Loop, frames 0-32, verified-direct-preview, previews/b4-ual2-Zombie_Walk_Fwd_Loop.png.

## System state

- Disk: /home/hatch 150G total, 112G used, 37G avail (76%); /tmp 512M, 72M used, 441M avail (14%).
- Boot btime: 1796448500.
- Gate probes: FULL-OK this run (see above).

## Guardrails kept

- Local-staging-only; no repo touched; no new files pulled (upstream 0/62 changed); no held confirmation items decided; no Tekken-derived or unclear-origin material; CMU/open or Quaternius CC0 motion only, local staging only.
- Manifest/INVENTORY/loader read-only this run; no deletions, no overwrites, no git commits.

## Next batch

- 2825 RUN (rotation WALK -> RUN -> DANCE -> GUARD).

## Owed (with counts)

- Retarget: 0/128 = 0% done (128 clips pending) — owed, not claimed.
- Pending actions held: 3 (intro, attack-kick from 143_24, A_TPose) — held with reasons, not wired.
- Pages: still HTTP 404 — playable/deployable NOT claimed.

## Self-verification

- First-write size: PENDING. BATCH counts before: BATCH-*.md 2703; *-SUMMARY.md 2699; *-LAND-SUMMARY.md 277. After this land file: BATCH-*.md 2704; *-SUMMARY.md 2700; *-LAND-SUMMARY.md 278 (to be verified firsthand after first write).
- Self-verification correction (appended to this new land file only): first-write size was 16044 B, 105 lines, md5 6022ff61d11be5ec8b75c85be64ab51d; BATCH counts after first write verified firsthand as BATCH-*.md 2704, *-SUMMARY.md 2700, *-LAND-SUMMARY.md 278; manifest md5s re-verified unchanged (wiring-manifest.json 5fea771be977af36996052af5091355d, INVENTORY.md a34f1491b0711723af27593d4d720659, wiring-loader.ts e0f9940cc2ec8c0958dcc8f4378d37a9).
