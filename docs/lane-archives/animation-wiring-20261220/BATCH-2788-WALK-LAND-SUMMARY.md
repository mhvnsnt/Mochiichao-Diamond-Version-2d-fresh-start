# BATCH 2788 WALK — LAND SUMMARY

Verdict: LANDED (verification batch, no manifest change — upstream 0 changed)

- Batch: 2788 WALK
- Run: 2026-11-28 06:47 CST scheduled animation-wiring run (worker series run0647, firsthand only)
- Rotation: WALK -> RUN -> DANCE -> GUARD. Chain position: 2784 WALK -> 2785 RUN -> 2786 DANCE -> 2787 GUARD -> 2788 WALK (this batch) -> next 2789 RUN. Landing stands by ACTION (WALK).
- Scope: LOCAL-STAGING-ONLY in western-heart-anims lane home and goal hidden_files plus /tmp. No GitHub push, no PR, no repo writes, no git commits, no deletions, no overwrites. Every file written is new with a 2788/run0647-distinct name. No repo was touched. Manifest/INVENTORY/loader are READ-ONLY this run (upstream 0 changed, so verification batch with NO manifest change — verified fresh this run, not assumed).

## Duplicate guard

- Checked lane home, goal hidden_files, /tmp, and home root ~/ for BATCH-2788* before any 2788 write and re-checked immediately before writing this land file.
- Result both times: no BATCH-2788* land file existed in any of the four locations (No such file or directory each time). Hidden_files held only a parent dispatch probe (parent-probe-2788b.txt) — not a land file. No collision; land proceeded. At re-check, the only *2788* names were this run's own files (worker-probe-run0647-2788a.txt, worker-bulk-run0647-2788.txt, wh_batch2788_run0647_fresh_upstream.json, wh_batch2788_run0647_loader_check.mts, wh_batch2788_run0647_loader_check.log in hidden_files; fetch_upstream_2788_run0647_land.py in lane home; worker-probe-run0647-2788.txt, run0647-2788-pages.html, run0647-2788-prs.json, run0647-2788-prs.err in /tmp) plus the parent probe — none is a BATCH land file.
- Lane-home BATCH counts before this land file (firsthand recount this run, glob method ls BATCH-*.md / *-SUMMARY.md / *-LAND-SUMMARY.md in lane home): BATCH-*.md 2661; *-SUMMARY.md 2657; *-LAND-SUMMARY.md 241. After: see self-verification block.

## Gate probes (this run's own series run0647-2788)

- hidden_files worker-probe-run0647-2788a.txt: create rc=0, append rc=0; 70 B, md5 13801f10a6a2067c15eabb9b38e19ce9; content verified (worker probe run0647 2788 a create / append lines).
- /tmp worker-probe-run0647-2788.txt: create rc=0, append rc=0; 74 B, md5 8cd0dc33ca7e16fc42b4e4c963c5d227; content verified (worker probe run0647 2788 tmp create / append lines).
- hidden_files worker-bulk-run0647-2788.txt: 5,500 B bulk rc=0, md5 aea4136523edd9484b1cd6bf5f95a022 (B repeated 5,500 times).
- Gate: FULL-OK (both paths writable, creates + appends + bulk landed rc=0, sizes/md5s/content verified firsthand). All probe writes used printf with text as argument (never a percent sign in the format string).
- Boot btime (/proc/stat): 1795865491.

## Previous-batch verification (firsthand stat/md5sum, read in full, not re-landed)

- BATCH-2787-GUARD-LAND-SUMMARY.md (immediate previous): 12,963 B, 95 lines, md5 ba1db312a7e53344d131724dbfbbbd5d, mtime 2026-11-28 12:46:30 UTC. Read in full by this run. Its upstream (9,200 B md5 624099ff, 0/62 changed), loader (128 clips, 88/88 both slots), manifest (158,555 B md5 5fea771b), and Pages (HTTP 404, 9,115 B md5 1eb970ce) claims all match this run's independent checks below. Its Next names 2788 WALK.
- Mismatches: none on previous-batch upstream/loader/manifest/Pages claims.

## Upstream re-verification (fresh fetch this run)

- Proved GitHub access first with python3 ~/workspace/custom-connectors/custom.github-api/bin/github_api.py me (returned login mhvnsnt, rc=0).
- Created fetch_upstream_2788_run0647_land.py (2,548 B, md5 2de1db8292fa7d32e635548e6e8e71bf, lane home) adapted from fetch_upstream_2787_run0640_land.py: same 6 candidate dirs, same custom.github-api route (dynamic_credentials add_surrogate_to_request, api.github.com only, no redirects); docstring/dest updated to 2788 WALK, dest wh_batch2788_run0647_fresh_upstream.json in hidden_files. Dest verified by grep before the fetch ran.
- Ran it fresh, rc=0. Output wh_batch2788_run0647_fresh_upstream.json: 9,200 B, md5 624099ffcbf609e540dd7239aad7c87d.
- Per-dir counts (6 dirs, 62 entries total): AshLane-prototype/public/motion/ual 5; cape-jones/3d-assets/animation/mocap-cmu 15; cape-jones/3d-assets/animation/mocap-sit 2; western-heart/anims/show/cape-jones 13; western-heart/assets/free-pull-1/cmu-mocap/fighting 16; western-heart/game/assets/anim/oss/community 11.
- Byte-diff vs 2787 baseline (wh_batch2787_run0640_fresh_upstream.json, 9,200 B, md5 624099ffcbf609e540dd7239aad7c87d): cmp identical, cmp rc=0. Changed: 0/62 = 0 pct. No new candidate file; nothing to wire or pull this run. Verification batch with NO manifest change.
- Main heads as observed by this fetch: western-heart 54cf05f4e1ecdbaf76aad15b01f2139627a2ee8a (2026-11-27T22:08:24Z, Merge PR #1868); fresh-start 2f544714362d992a42947d9c76692859148ce281 (2026-11-27T16:06:59Z, Merge PR #431).
- Pages https://mhvnsnt.github.io/Mochiichao-Diamond-Version-2d-fresh-start/ : HTTP 404, 9,115 B (GitHub Pages Site not found), curl rc=0. Saved /tmp/run0647-2788-pages.html md5 1eb970ce5a18bec7165f016df8238566, title "Site not found · GitHub Pages". Pages still 404 — not a pass; recorded plainly. Playable/deployable NOT claimed.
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
- Loader check: created wh_batch2788_run0647_loader_check.mts (2,203 B, md5 191eae62e07fd24dd2f9e9ccfd08b06d, in goal hidden_files, adapted from wh_batch2784_run0627_loader_check.mts with WALK-family filter /walk/i and absolute loader/manifest paths, plus pending/retarget reporting) and ran with Bun (/opt/hatch-image/bin/bun run) against wiring-loader.ts, rc=0. Log wh_batch2788_run0647_loader_check.log: 9,658 B, 25 lines, md5 481483ab7e1728f219476d19ab08c8ac (in goal hidden_files).
- Loader sweep: clips 128; human-player actions 88 resolve 88/88 = 100 pct; human-npc actions 88 resolve 88/88 = 100 pct.
- WALK-family resolutions (loader lines exactly as printed): walk => quat-walk | Walk_Loop | frames 0-32 | verified-direct-preview | previews/walk.png (loader first-resolved for walk). Walk-family actions in clips: ["crouch-walk","walk","walk-carry","walk-formal","walk-zombie"] (5 actions, 7 clips total; exhaustive clip lines in loader log).
- Pending resolutions: intro => null, attack-kick (from 143_24) => null, A_TPose => null — each with its pendingReason as documented in the manifest (full reason strings in loader log). Retarget_status counts from loader: {"pending":128}.

## Eye-check WALK family (firsthand, no new previews rendered)

- previews/walk.png: 378,836 B, md5 2cadfb9aca0e68e8d3acdf7b2654cd9b, 640x640. What I see: a gold mannequin caught mid-stride with one leg planted forward and the other trailing behind, arms hanging low at the sides, torso upright and head level — an ordinary walking stride with no airborne phase or forward lean. CONSISTENT with quat-walk Walk_Loop, frames 0-32, verified-direct-preview. Verdict: PASS/CONSISTENT.
- previews/b5-walk-0201-173-side.png: 319,455 B, md5 c467137825e49f00278b72c3183fd784, 640x640. What I see: a pale stick skeleton in strict side profile, legs split in a stride with the front leg reaching forward and the back leg extended behind, spine near vertical, arms down along the body — a walking gait frozen mid-step. CONSISTENT with cj-walk-02-01 02_01 (cape-jones motion), frames 1-344, verified-direct-preview. Verdict: PASS/CONSISTENT.
- previews/b5-walk-0701-159-side.png: 325,027 B, md5 1f582443b0547a2d1665bd8c46e70c28, 640x640. What I see: the same pale stick skeleton in side profile at the opposite stride phase, one foot flat under the hip and the other leg swinging through with the knee bent, spine straight — again a plain walk cycle with no crouch or lean. CONSISTENT with cj-walk-07-01 07_01 (cape-jones motion), frames 1-317, verified-direct-preview. Verdict: PASS/CONSISTENT.
- previews/b3-quat-Crouch_Fwd_Loop.png: 384,484 B, md5 0c72d1fcbe4d7c3cfc0c79ab23a69d3b, 640x640. What I see: the gold mannequin folded into a deep crouch, knees sharply bent, torso pitched forward, head down, hands hanging low beside the knees, one foot forward — crouched forward movement, clearly lower than any standing walk. CONSISTENT with quat-crouch-walk Crouch_Fwd_Loop, frames 0-48, verified-direct-preview. Verdict: PASS/CONSISTENT.
- previews/b3-quat-Walk_Formal_Loop.png: 381,257 B, md5 6ef02cea0e88d9dbce2b36c493a040b8, 640x640. What I see: the gold mannequin walking with an upright, composed carriage — chest up, arms held close to the body with small swing, steps measured — a formal walk, distinct from the looser quat-walk stride by posture rather than speed. CONSISTENT with quat-walk-formal Walk_Formal_Loop, frames 0-32, verified-direct-preview. Verdict: PASS/CONSISTENT.
- previews/b4-ual2-Walk_Carry_Loop.png: 386,824 B, md5 f0ca0b02c11f4e3743f06c76c4654768, 640x640. What I see: the gold mannequin mid-stride with both forearms raised and held out in front at waist height, palms up as if supporting a load; no carried object is visible in the frame. CONSISTENT with ual2-walk-carry Walk_Carry_Loop, frames 0-48, verified-direct-preview, with the manifest caveat that the carried prop is absent and this is a carry arm pose only. Verdict: PASS/CONSISTENT (with prop-absent caveat noted).
- previews/b4-ual2-Zombie_Walk_Fwd_Loop.png: 388,059 B, md5 977278482c69bf3f4994bac3624c2cf7, 640x640. What I see: the gold mannequin slumped forward with the head lolled down, shoulders rolled, arms hanging slack and heavy, legs in a dragging shuffle stride — a shambling zombie walk, not a normal gait. CONSISTENT with ual2-walk-zombie Zombie_Walk_Fwd_Loop, frames 0-32, verified-direct-preview. Verdict: PASS/CONSISTENT.
- Eye-check: 7/7 = 100 pct PASS (7 preview files viewed firsthand).

## WALK mapping (from wiring-manifest.json, verified firsthand)

- walk => quat-walk | Walk_Loop | frames 0-32 | verified-direct-preview | previews/walk.png (loader first-resolved for walk).
- walk => cj-walk-02-01 | 02_01 (cape-jones motion) | frames 1-344 | verified-direct-preview | previews/b5-walk-0201-173-side.png (second walk clip; CMU motion only, baked GLB never pulled).
- walk => cj-walk-07-01 | 07_01 (cape-jones motion) | frames 1-317 | verified-direct-preview | previews/b5-walk-0701-159-side.png (third walk clip; CMU motion only, baked GLB never pulled).
- crouch-walk => quat-crouch-walk | Crouch_Fwd_Loop | frames 0-48 | verified-direct-preview | previews/b3-quat-Crouch_Fwd_Loop.png.
- walk-formal => quat-walk-formal | Walk_Formal_Loop | frames 0-32 | verified-direct-preview | previews/b3-quat-Walk_Formal_Loop.png.
- walk-carry => ual2-walk-carry | Walk_Carry_Loop | frames 0-48 | verified-direct-preview | previews/b4-ual2-Walk_Carry_Loop.png (carried prop absent; carry arm pose only).
- walk-zombie => ual2-walk-zombie | Zombie_Walk_Fwd_Loop | frames 0-32 | verified-direct-preview | previews/b4-ual2-Zombie_Walk_Fwd_Loop.png.
- All seven walk-family clips: retarget_status = pending.

## System state

- Boot btime (/proc/stat): 1795865491.
- Disk: /home/hatch 150G total, 113G used, 36G available (76 pct used); /tmp tmpfs 512M total, 49M used, 464M available (10 pct used).
- Live Pages https://mhvnsnt.github.io/Mochiichao-Diamond-Version-2d-fresh-start/ : HTTP 404, 9,115 B, md5 1eb970ce5a18bec7165f016df8238566, title "Site not found · GitHub Pages", checked firsthand this run.

## Guardrails kept

- Local-staging-only: no GitHub push, no PR, no repo writes, no git commits, no deletions, no overwrites. wiring-manifest.json, INVENTORY.md, wiring-loader.ts untouched (upstream 0 changed, so verification-batch land with NO manifest change). No repo was touched.
- No Tekken-derived or unclear-origin material pulled/wired/staged for public push; CMU/open or Quaternius CC0 motion only, local staging only. No new file pulled this run (0 new files).
- New files this run: hidden_files/worker-probe-run0647-2788a.txt, /tmp/worker-probe-run0647-2788.txt, hidden_files/worker-bulk-run0647-2788.txt, /tmp/run0647-2788-pages.html, /tmp/run0647-2788-prs.json, /tmp/run0647-2788-prs.err, fetch_upstream_2788_run0647_land.py, hidden_files/wh_batch2788_run0647_fresh_upstream.json, hidden_files/wh_batch2788_run0647_loader_check.mts, hidden_files/wh_batch2788_run0647_loader_check.log, and this land file.

## Next

- Next batch: 2789 RUN (rotation WALK -> RUN -> DANCE -> GUARD).
- Owed (with counts): retarget 0/128 = 0 pct (firsthand verified this run: 128/128 pending); pending_not_wired 3 (intro, attack-kick from 143_24, A_TPose) held with documented reasons (firsthand verified); walk frames 15/50 = 30 pct (sprite lane owed, carried from run brief, not re-measured in this wiring lane); title second shots 0/10 = 0 pct (title lane owed, carried from run brief); Pages still 404 (9,115 B not-found page, firsthand verified this run) — live deploy/playtest not claimed; PR #428 and PR #429 still pending Mars (firsthand re-verified this run via API: 14 open PRs, #428 and #429 open).

## Self-verification (appended after first write)

- First-write size: 14973 B
- First-write md5: 2548b96184404b73f2e5510156a1583e
- First-write lines: 94
- Lane-home BATCH count before: BATCH-*.md 2661; *-SUMMARY.md 2657; *-LAND-SUMMARY.md 241
- Lane-home BATCH count after (with this file): BATCH-*.md 2662; *-SUMMARY.md 2658; *-LAND-SUMMARY.md 242
- Verify: stat/md5sum on this file after append (final on-disk values reported to parent).
