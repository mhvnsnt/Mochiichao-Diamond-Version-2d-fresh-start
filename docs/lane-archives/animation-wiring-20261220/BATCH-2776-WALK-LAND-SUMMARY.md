# BATCH 2776 WALK — LAND SUMMARY

Verdict: LANDED (verification batch, no manifest change — upstream 0 changed)

- Batch: 2776 WALK
- Run: 2026-11-28 05:37 CST animation-wiring-continue scheduled run (worker series animw-0537, firsthand only)
- Rotation: WALK -> RUN -> DANCE -> GUARD. Chain position: 2772 WALK -> 2773 RUN -> 2774 DANCE -> 2775 GUARD -> 2776 WALK (this batch) -> next 2777 RUN. Landing stands by ACTION (WALK).
- Scope: LOCAL-STAGING-ONLY in western-heart-anims lane home and goal hidden_files plus /tmp. No GitHub push, no PR, no repo writes, no git commits, no deletions, no overwrites. Every file written is new with a 2776/animw-0537-distinct name. No repo was touched. Manifest/INVENTORY/loader are READ-ONLY this run (upstream 0 changed, so verification batch with NO manifest change).

## Duplicate guard

- Checked lane home, goal hidden_files, /tmp, and home root ~/ for BATCH-2776* before any write and re-checked immediately before writing this land file.
- Result both times: no BATCH-2776* land file existed in lane home, hidden_files, /tmp, or home root (No such file or directory each time). No duplicate; land proceeded. At first check, hidden_files held parent-probe-2776.txt and parent-probe-2776b.txt and home root held parent-probe-2776a.txt — probes, NOT land files. At re-check, the only *2776* names in hidden_files were this run's own files (wh_batch2776_animw0537_fresh_upstream.json, wh_batch2776_animw0537_loader_check.mts, wh_batch2776_animw0537_loader_check.log) plus the parent-probe files — none is a BATCH land file. In /tmp at re-check: no *2776* names.
- Lane-home BATCH counts before this land file (firsthand recount this run, glob method ls BATCH-*.md / *-SUMMARY.md / *-LAND-SUMMARY.md in lane home): BATCH-*.md 2649; *-SUMMARY.md 2645; *-LAND-SUMMARY.md 229. After: see self-verification block.

## Gate probes (this run's own series animw-0537)

- hidden_files animw-probe-0537a.txt: create rc=0, append rc=0; 58 B, 2 lines, md5 767e2163ef8d93382bf21c12e039e77d; content verified (animw-0537 gate probe create / append lines).
- /tmp animw-probe-0537b.txt: create rc=0, append rc=0; 58 B, 2 lines, md5 767e2163ef8d93382bf21c12e039e77d; content verified (animw-0537 gate probe create / append lines).
- hidden_files animw-bulk-0537.txt: 5,500 B bulk rc=0, md5 aea4136523edd9484b1cd6bf5f95a022 (B repeated 5,500 times).
- Gate: FULL-OK (both paths writable, creates + appends + bulk landed rc=0, sizes/md5s/content verified firsthand). All probe writes used printf with text as argument (never a percent sign in the format string).

## Previous-batch verification (firsthand stat/md5sum, read in full, not re-landed)

- BATCH-2775-GUARD-LAND-SUMMARY.md (immediate previous): 15,454 B, 95 lines, md5 6911637b30562c56b17a8338e1b465a2, mtime 2026-11-28 11:37:16 UTC. Read in full by this run. Its upstream (9,200 B md5 624099ff, 0/62 changed), loader (128 clips, 88/88 both slots), manifest (158,555 B md5 5fea771b), and Pages (HTTP 404, 9,115 B md5 1eb970ce) claims all match this run's independent checks below. Its Next names 2776 WALK.
- BATCH-2772-WALK-LAND-SUMMARY.md (previous WALK): 14,716 B, 102 lines, md5 09bfd9bbc627552175b31d12cac36f19, mtime 2026-11-28 11:18:17 UTC. Read in full by this run. Its WALK mapping claims match this run's firsthand re-verification below (same 7 clips, same previews, same frames); its eye-check was re-done independently this run (own wording below, not copied).
- Mismatches: none on previous-batch upstream/loader/manifest/Pages claims.

## Upstream re-verification (fresh fetch this run)

- Proved GitHub access first with python3 ~/workspace/custom-connectors/custom.github-api/bin/github_api.py me (returned login mhvnsnt, rc=0).
- Created fetch_upstream_2776_animw0537_land.py (2,553 B, md5 f89d96e6ab3af05fa7ef9fd0c75346b4, lane home) adapted from fetch_upstream_2775_run0530_land.py: same 6 candidate dirs, same custom.github-api route (dynamic_credentials add_surrogate_to_request, api.github.com only, no redirects); docstring/dest updated to 2776 WALK, dest wh_batch2776_animw0537_fresh_upstream.json in hidden_files.
- Ran it fresh, rc=0. Output wh_batch2776_animw0537_fresh_upstream.json: 9,200 B, md5 624099ffcbf609e540dd7239aad7c87d.
- Per-dir counts (6 dirs, 62 entries total): AshLane-prototype/public/motion/ual 5; cape-jones/3d-assets/animation/mocap-cmu 15; cape-jones/3d-assets/animation/mocap-sit 2; western-heart/anims/show/cape-jones 13; western-heart/assets/free-pull-1/cmu-mocap/fighting 16; western-heart/game/assets/anim/oss/community 11.
- Byte-diff vs 2775 baseline (wh_batch2775_run0530_fresh_upstream.json, 9,200 B, md5 624099ffcbf609e540dd7239aad7c87d): cmp identical, cmp rc=0. Changed: 0/62 = 0 pct. No new candidate file; nothing to wire or pull this run. No new candidate noted for parent decision. Verification batch with NO manifest change.
- Main heads as observed by this fetch: western-heart 54cf05f4e1ecdbaf76aad15b01f2139627a2ee8a (2026-11-27T22:08:24Z, Merge PR #1868); fresh-start 2f544714362d992a42947d9c76692859148ce281 (2026-11-27T16:06:59Z, Merge PR #431).
- Pages https://mhvnsnt.github.io/Mochiichao-Diamond-Version-2d-fresh-start/ : HTTP 404, 9,115 B (GitHub Pages Site not found), curl rc=0. Saved /tmp/animw-0537-pages.html md5 1eb970ce5a18bec7165f016df8238566, title "Site not found · GitHub Pages". Pages still 404 — not a pass; recorded plainly. Playable/deployable NOT claimed.
- Open PRs re-verified firsthand this run via github_api.py read --path /repos/mhvnsnt/Mochiichao-Diamond-Version-2d-fresh-start/pulls: 14 open PRs, including #428 (Docs: sourcing rule) and #429 (Docs: pre-made parts first rule), both open.

## Manifest + loader (read-only except new check files)

- wiring-manifest.json: 158,555 B, 3,310 lines, md5 5fea771be977af36996052af5091355d, mtime 2026-11-24 06:12:26 UTC. NOT edited this run (upstream 0 changed, so verification batch with NO manifest change).
- INVENTORY.md: 64,015 B, 414 lines, md5 a34f1491b0711723af27593d4d720659, mtime 2026-11-21 19:09:55 UTC. NOT edited.
- wiring-loader.ts: 10,850 B, 258 lines, md5 e0f9940cc2ec8c0958dcc8f4378d37a9, mtime 2026-11-24 06:13:07 UTC. NOT edited.
- Clips wired: 128. Distinct clip actions: 88. Action vocabulary (manifest field action_vocabulary): 84 entries.
- Verification mix: verified-direct-preview 111, verified-joint-render 10, partial-direct-preview 5, verified-fk-stick-render 2 (111+10+5+2 = 128).
- Staged missing: 0/128 = 0 pct. Previews missing: 0/128 = 0 pct (firsthand existence check this run).
- pending_not_wired: 3 — intro; attack-kick (from 143_24); A_TPose. All correctly resolve to null with documented reasons (no intro-distinct segment exists; 143_24 is wired as attack-knee, no clean kick apex; A_TPose is a bind pose, never an action). No segment invented.
- Retarget: 0/128 = 0 pct done (all 128 clips retarget_status pending; retarget_pending_creatures: dorowani NOT wired, gabu NOT wired — humanoid clips are retarget-pending until skeleton match + creature-rig render proof).
- Wiring completeness: upstream candidates wired 62/62 = 100 pct; clips 128; actions resolving per slot 88/88 = 100 pct (both slots, see loader sweep); pending 3 held with reasons; retarget 0/128 = 0 pct (owed, not claimed).
- Loader check: created wh_batch2776_animw0537_loader_check.mts (2,206 B, md5 568db8312583c616212deea86457b5c9, in goal hidden_files, adapted from wh_batch2772_run0515_loader_check.mts with WALK-family filter /walk/i and absolute loader/manifest paths, plus pending/retarget reporting) and ran with Bun (/opt/hatch-image/bin/bun run) against wiring-loader.ts, rc=0. Log wh_batch2776_animw0537_loader_check.log: 9,658 B, 25 lines, md5 481483ab7e1728f219476d19ab08c8ac (in goal hidden_files).
- Loader sweep: clips 128; human-player actions 88 resolve 88/88 = 100 pct; human-npc actions 88 resolve 88/88 = 100 pct.
- WALK-family resolutions (loader lines exactly as printed): walk => quat-walk | Walk_Loop | frames 0-32 | verified-direct-preview | previews/walk.png (loader first-resolved for walk). Walk-family actions in clips: ["crouch-walk","walk","walk-carry","walk-formal","walk-zombie"] (5 actions, 7 clips total; exhaustive clip lines in loader log).
- Pending resolutions: intro => null, attack-kick (from 143_24) => null, A_TPose => null — each with its pendingReason as documented in the manifest (full reason strings in loader log). Retarget_status counts from loader: {"pending":128}.

## Eye-check WALK family (firsthand, no new previews rendered)

- previews/walk.png: 378,836 B, md5 2cadfb9aca0e68e8d3acdf7b2654cd9b. What I see: an ochre mannequin with white ball joints caught mid-stride on a grey floor, front leg reaching down toward the ground and rear leg trailing with the toe still down, arms hanging low in counter-swing. The head is bowed slightly. It reads as a plain walk step, clearly not a run (no airborne phase, no forward lean). CONSISTENT with quat-walk Walk_Loop, frames 0-32, verified-direct-preview. Verdict: PASS/CONSISTENT.
- previews/b5-walk-0201-173-side.png: 319,455 B, md5 c467137825e49f00278b72c3183fd784. What I see: a thin grey stick skeleton in pure side profile, legs opened in a stride scissor — one leg angled forward with the foot flat near the floor line, the other bent back with the foot lifted. The torso is upright and the arms hang close to the body. A clean side-view walk pose. CONSISTENT with cj-walk-02-01, frames 1-344 (preview 173), verified-direct-preview. Verdict: PASS/CONSISTENT.
- previews/b5-walk-0701-159-side.png: 325,027 B, md5 1f582443b0547a2d1665bd8c46e70c28. What I see: another grey stick skeleton in side profile, again mid-stride with the legs split front and back, front knee softening as it takes weight and rear foot peeling off. Upright torso, arms low. Reads as walking, not standing. CONSISTENT with cj-walk-07-01, frames 1-317 (preview 159), verified-direct-preview. Verdict: PASS/CONSISTENT.
- previews/b3-quat-Walk_Formal_Loop.png: 381,257 B, md5 6ef02cea0e88d9dbce2b36c493a040b8. What I see: the ochre mannequin upright in a controlled step, legs split in stride, arms held close and low with fists loosely closed. At this single frame it is visually very close to previews/walk.png — the formal character (restrained arm swing, upright carriage) is subtle in a still; the distinction rests on the clip name and frame range rather than this frame alone. Still a clear walk pose. CONSISTENT with quat-walk-formal Walk_Formal_Loop, frames 0-32, verified-direct-preview. Verdict: PASS/CONSISTENT (with the still-frame similarity to Walk_Loop noted).
- previews/b4-ual2-Walk_Carry_Loop.png: 386,824 B, md5 f0ca0b02c11f4e3743f06c76c4654768. What I see: the ochre mannequin stepping forward with both forearms raised in front of the belly, fists cupped upward as if cradling an unseen load, while the legs continue a normal stride underneath. The carry hold is unmistakable and distinct from the plain walk. CONSISTENT with ual2-walk-carry Walk_Carry_Loop, frames 0-48, verified-direct-preview. Verdict: PASS/CONSISTENT.
- previews/b4-ual2-Zombie_Walk_Fwd_Loop.png: 388,059 B, md5 977278482c69bf3f4994bac3624c2cf7. What I see: the ochre mannequin slumped forward, head dropped, shoulders rolled in, arms dangling heavily, legs taking a wide shuffling step. The hunched, dragging posture reads as a zombie shamble rather than a normal walk. CONSISTENT with ual2-walk-zombie Zombie_Walk_Fwd_Loop, frames 0-32, verified-direct-preview. Verdict: PASS/CONSISTENT.
- previews/b3-quat-Crouch_Fwd_Loop.png: 384,484 B, md5 0c72d1fcbe4d7c3cfc0c79ab23a69d3b. What I see: the ochre mannequin dropped low with hips near knee height, both knees deeply bent, torso pitched forward over the thighs, one foot stepping ahead while staying in the crouch. Clearly a crouched advance, distinct from both the upright walks and a static crouch. CONSISTENT with quat-crouch-walk Crouch_Fwd_Loop, frames 0-48, verified-direct-preview. Verdict: PASS/CONSISTENT.
- Eye-check: 7/7 = 100 pct PASS (7 preview files viewed firsthand).

## WALK mapping (from wiring-manifest.json, verified firsthand)

- walk => quat-walk | Walk_Loop | frames 0-32 | verified-direct-preview | previews/walk.png (loader first-resolved for walk). No TRIM warning.
- walk => cj-walk-02-01 | 02_01 (cape-jones motion) | frames 1-344 | verified-direct-preview | previews/b5-walk-0201-173-side.png (second walk clip). No TRIM warning.
- walk => cj-walk-07-01 | 07_01 (cape-jones motion) | frames 1-317 | verified-direct-preview | previews/b5-walk-0701-159-side.png (third walk clip). No TRIM warning.
- walk-formal => quat-walk-formal | Walk_Formal_Loop | frames 0-32 | verified-direct-preview | previews/b3-quat-Walk_Formal_Loop.png. No TRIM warning.
- walk-carry => ual2-walk-carry | Walk_Carry_Loop | frames 0-48 | verified-direct-preview | previews/b4-ual2-Walk_Carry_Loop.png. No TRIM warning.
- walk-zombie => ual2-walk-zombie | Zombie_Walk_Fwd_Loop | frames 0-32 | verified-direct-preview | previews/b4-ual2-Zombie_Walk_Fwd_Loop.png. No TRIM warning.
- crouch-walk => quat-crouch-walk | Crouch_Fwd_Loop | frames 0-48 | verified-direct-preview | previews/b3-quat-Crouch_Fwd_Loop.png. No TRIM warning.
- All seven walk-family clips: retarget_status = pending.

## System state

- Boot btime (/proc/stat): 1795865491.
- Disk: /home/hatch 150G total, 113G used, 36G available (76 pct used); /tmp tmpfs 512M total, 4.3M used, 508M available (1 pct used).
- Live Pages https://mhvnsnt.github.io/Mochiichao-Diamond-Version-2d-fresh-start/ : HTTP 404, 9,115 B, md5 1eb970ce5a18bec7165f016df8238566, title "Site not found · GitHub Pages", checked firsthand this run.

## Guardrails kept

- Local-staging-only: no GitHub push, no PR, no repo writes, no git commits, no deletions, no overwrites. wiring-manifest.json, INVENTORY.md, wiring-loader.ts untouched (upstream 0 changed, so verification-batch land with NO manifest change). No repo was touched.
- No Tekken-derived or unclear-origin material pulled/wired/staged for public push; CMU/open or Quaternius CC0 motion only, local staging only. No new file pulled this run (0 new files).
- New files this run: hidden_files/animw-probe-0537a.txt, /tmp/animw-probe-0537b.txt, hidden_files/animw-bulk-0537.txt, /tmp/animw-0537-pages.html, fetch_upstream_2776_animw0537_land.py, hidden_files/wh_batch2776_animw0537_fresh_upstream.json, hidden_files/wh_batch2776_animw0537_loader_check.mts, hidden_files/wh_batch2776_animw0537_loader_check.log, and this land file.

## Next

- Next batch: 2777 RUN (rotation WALK -> RUN -> DANCE -> GUARD).
- Owed (with counts): retarget 0/128 = 0 pct (firsthand verified this run: 128/128 pending); pending_not_wired 3 (intro, attack-kick from 143_24, A_TPose) held with documented reasons (firsthand verified); walk frames 15/50 = 30 pct (sprite lane owed, carried from run brief, not re-measured in this wiring lane); title second shots 0/10 = 0 pct (title lane owed, carried from run brief); Pages still 404 (9,115 B not-found page, firsthand verified this run) — live deploy/playtest not claimed; PR #428 and PR #429 still pending Mars (firsthand re-verified this run via API: 14 open PRs, #428 and #429 open).

## Self-verification (appended after first write)

- First-write size: 15614 B
- First-write md5: 2807275d3a23ff5e9b4f8727db0d04a0
- First-write lines: 102
- Lane-home BATCH count before: BATCH-*.md 2649; *-SUMMARY.md 2645; *-LAND-SUMMARY.md 229
- Lane-home BATCH count after (with this file): BATCH-*.md 2650; *-SUMMARY.md 2646; *-LAND-SUMMARY.md 230
- Verify: stat/md5sum on this file after append (final on-disk values reported to parent).
