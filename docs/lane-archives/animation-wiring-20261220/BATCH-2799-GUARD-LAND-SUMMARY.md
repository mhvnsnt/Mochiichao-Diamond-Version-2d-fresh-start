# BATCH 2799 GUARD — LAND SUMMARY

Verdict: LANDED (verification batch, no manifest change — upstream 0 changed)

- Batch: 2799 GUARD
- Run: 2026-11-28 10:37 CST scheduled animation-wiring run (worker series run1037, firsthand only)
- Rotation: WALK -> RUN -> DANCE -> GUARD. Chain position: 2798 DANCE -> 2799 GUARD (this batch) -> next 2800 WALK. Landing stands by ACTION (GUARD).
- Scope: LOCAL-STAGING-ONLY in western-heart-anims lane home and goal hidden_files plus /tmp. No GitHub push, no PR, no repo writes, no git commits, no deletions, no overwrites. Every file written is new with a 2799/run1037-distinct name. No repo was touched. Manifest/INVENTORY/loader are READ-ONLY this run (upstream 0 changed, so verification batch with NO manifest change — verified fresh this run, not assumed).
- Mid-run write history (honest, firsthand): initial gate probes FULL-FAIL on home paths (Disk quota exceeded EDQUOT rc=1 on hidden_files, lane home, and ~/; /tmp OK, boot btime 1795865491). VM then rebooted mid-run (btime 1795884038, uptime 3 min at recheck; /tmp wiped — pre-reboot /tmp upstream/loader artifacts lost and re-run fresh post-reboot, not copied back). Post-reboot gate: FULL-OK (see below). A /tmp check-only draft (CHECKONLY-2799-GUARD-run1037.md) was superseded by this land after the post-reboot gate passed and fresh re-runs completed; landing is claimed only on this verified land file.

## Duplicate guard

- Checked lane home for BATCH-2799* before any 2799 land write (pre-reboot, post-reboot, and immediately before this write): no BATCH-2799* land file existed (No such file or directory). No collision; land proceeded.
- Lane-home BATCH counts before this land file (firsthand recount this run): BATCH-*.md 2672; *-SUMMARY.md 2668; *-LAND-SUMMARY.md 252. After: see self-verification block.

## Gate probes (post-reboot, worker series run1037)

- hidden_files run1037-gate1-a.txt: create rc=0, append rc=0; 68 B, md5 6c35f6669daaae827656712b484a7b24; content verified.
- hidden_files run1037-gate2-a.txt: create rc=0, append rc=0; 68 B, md5 8676ac0b34529e414ff4bfd622457de2; content verified.
- /tmp run1037-gate1-a.txt + run1037-gate2-a.txt: creates + appends rc=0; 62 B each.
- hidden_files run1037-gate-bulk.txt: 5,500 B bulk rc=0, md5 afb2a5d249559f645f97ddad425c3383.
- Gate: FULL-OK post-reboot (both paths writable, 2 probe pairs + bulk landed rc=0, sizes/md5s/content verified firsthand). All probe writes used printf with text as argument (never a percent sign in the format string).
- Boot btime (/proc/stat) at land: 1795884038.

## Previous-batch verification (firsthand stat/md5sum)

- BATCH-2798-DANCE-LAND-SUMMARY.md (immediate previous): 12,577 B, 91 lines, md5 e4d53e87d8a2c360cc8ad5900946bffe. Its upstream (9,200 B md5 624099ff, 0/62 changed), loader (128 clips, 88/88 both slots), manifest (158,555 B md5 5fea771b), and Pages (HTTP 404, 9,115 B md5 1eb970ce) claims all match this run independent checks below.
- Mismatches: none on previous-batch upstream/loader/manifest/Pages claims.

## Upstream re-verification (fresh fetch this run, post-reboot re-run)

- Proved GitHub access first with python3 ~/workspace/custom-connectors/custom.github-api/bin/github_api.py me (returned login mhvnsnt, rc=0), both pre- and post-reboot.
- Created fetch_upstream_2799_run1037_land.py (2,549 B, md5 898b24a6d79f6375ca2150917f9917fe, lane home) adapted from fetch_upstream_2799_run0820_land.py: same 6 candidate dirs, same custom.github-api route (dynamic_credentials add_surrogate_to_request, api.github.com only, no redirects); dest wh_batch2799_run1037_fresh_upstream.json in hidden_files. Dest verified by grep before the fetch ran.
- Ran it fresh post-reboot, rc=0. Output wh_batch2799_run1037_fresh_upstream.json: 9,200 B, md5 624099ffcbf609e540dd7239aad7c87d.
- Per-dir counts (6 dirs, 62 entries total): AshLane-prototype/public/motion/ual 5; cape-jones/3d-assets/animation/mocap-cmu 15; cape-jones/3d-assets/animation/mocap-sit 2; western-heart/anims/show/cape-jones 13; western-heart/assets/free-pull-1/cmu-mocap/fighting 16; western-heart/game/assets/anim/oss/community 11.
- Byte-diff vs 2799 run0820 baseline and vs 2798 baseline (both 9,200 B, md5 624099ffcbf609e540dd7239aad7c87d): cmp identical, cmp rc=0 both. Changed: 0/62 = 0 pct. No new candidate file; nothing to wire or pull this run. Verification batch with NO manifest change.
- Main heads as observed by this fetch: western-heart 54cf05f4e1ecdbaf76aad15b01f2139627a2ee8a (2026-11-27T22:08:24Z, Merge PR #1868); fresh-start 2f544714362d992a42947d9c76692859148ce281 (2026-11-27T16:06:59Z, Merge PR #431).
- Pages https://mhvnsnt.github.io/Mochiichao-Diamond-Version-2d-fresh-start/ : HTTP 404, 9,115 B (GitHub Pages Site not found), curl rc=0, md5 1eb970ce5a18bec7165f016df8238566 (checked pre- and post-reboot, identical). Pages still 404 — not a pass; recorded plainly. Playable/deployable NOT claimed.
- Open PRs re-verified firsthand this run via github_api.py read --path /repos/mhvnsnt/Mochiichao-Diamond-Version-2d-fresh-start/pulls: 14 open PRs [429, 428, 312, 58, 57, 56, 55, 54, 53, 52, 51, 49, 48, 47], including #428 and #429, both open.

## Manifest + loader (read-only except new check files)

- wiring-manifest.json: 158,555 B, md5 5fea771be977af36996052af5091355d. NOT edited this run (upstream 0 changed, so verification batch with NO manifest change).
- INVENTORY.md: 64,015 B, md5 a34f1491b0711723af27593d4d720659. NOT edited.
- wiring-loader.ts: 10,850 B, md5 e0f9940cc2ec8c0958dcc8f4378d37a9. NOT edited.
- Clips wired: 128. Distinct clip actions: 88. Action vocabulary (manifest field action_vocabulary): 84 entries.
- Counts (manifest field counts): files_pulled 58; clips_wired 128; previews_rendered 209; pending_actions 3.
- Verification mix: verified-direct-preview 111, verified-joint-render 10, partial-direct-preview 5, verified-fk-stick-render 2 (111+10+5+2 = 128).
- Staged missing: 0/128 = 0 pct. Previews missing: 0/128 = 0 pct (firsthand existence check this run over all 128 clips staged_path and preview fields).
- pending_not_wired: 3 — intro; attack-kick (from 143_24); A_TPose. All correctly resolve to null with documented reasons (no intro-distinct segment exists; 143_24 is wired as attack-knee, no clean kick apex; A_TPose is a bind pose, never an action). No segment invented.
- Retarget: 0/128 = 0 pct done (all 128 clips retarget_status pending; retarget_pending_creatures: dorowani NOT wired, gabu NOT wired — humanoid clips are retarget-pending until skeleton match + creature-rig render proof).
- Wiring completeness: upstream candidates wired 62/62 = 100 pct; clips 128; actions resolving per slot 88/88 = 100 pct (both slots, see loader sweep); pending 3 held with reasons; retarget 0/128 = 0 pct (owed, not claimed).
- Loader check: created wh_batch2799_run1037_loader_check.mts (1,898 B, md5 890f063d24124017af8d1b5c5b191f15, in goal hidden_files, GUARD-family filter /guard/i and absolute loader/manifest paths, plus pending/retarget reporting) and ran with Bun (/opt/hatch-image/bin/bun run) against wiring-loader.ts, rc=0 (post-reboot fresh re-run; pre-reboot /tmp run gave identical md5s and was lost in the reboot wipe). Log wh_batch2799_run1037_loader_check.log: 4,754 B, md5 7d2f1b6f758d488dee9f1473ac0dc693 (in goal hidden_files).
- Loader sweep: clips 128; human-player actions 88 resolve 88/88 = 100 pct; human-npc actions 88 resolve 88/88 = 100 pct.
- GUARD-family resolutions (loader lines exactly as printed): guard => cmu-guard-13-17 | 13_17 (Boxing) TRIMMED guard hold | frames 3176-3296 TRIM (preview 3236) | verified-direct-preview | previews/b2-guard-1317-3236.png (loader first-resolved for guard). guard-sword => ual2-guard-sword | Sword_Block | frames 0-29 | verified-direct-preview | previews/b4-ual2-Sword_Block.png. Guard-family actions in clips: ["guard","guard-sword"] (2 actions, 3 clips total; exhaustive clip lines in loader log).
- Pending resolutions: intro => null, attack-kick (from 143_24) => null, A_TPose => null — each with its pendingReason as documented in the manifest (full reason strings in loader log). Retarget_status counts from loader: {"pending":128}.

## Eye-check GUARD family (firsthand, no new previews rendered)

- previews/b2-guard-1317-3236.png: 343,278 B, md5 572dbcce1e9e95ced921fd38a9800822, 640x640. What I see: a gray stick skeleton in three-quarter view, feet planted wide in a fighting stance, both forearms raised up in front of face/chest height, torso upright — a held boxing guard, not a punch extension. CONSISTENT with cmu-guard-13-17, 13_17 TRIMMED guard hold, frames 3176-3296 TRIM (preview 3236), verified-direct-preview. Verdict: PASS/CONSISTENT.
- previews/b3-quat-Punch_Enter.png: 380,967 B, md5 6300c69db666290eca34df1d2aceaf60, 640x640. What I see: the gold mannequin with both fists raised tight at face height, elbows tucked, legs in a stepping entry stance — entering a boxing guard. CONSISTENT with quat-guard-enter, Punch_Enter, frames 0-20, verified-direct-preview. Verdict: PASS/CONSISTENT.
- previews/b4-ual2-Sword_Block.png: 390,012 B, md5 808c2ceb8b5c385dcfcf5b7d5c44119b, 640x640. What I see: the gold mannequin in a crouched blocking stance, knees bent, weight low, arms held out/down in a block carriage; no blade mesh is present in the staging render (pose only). CONSISTENT with ual2-guard-sword, Sword_Block, frames 0-29, verified-direct-preview. Verdict: PASS/CONSISTENT.
- Eye-check: 3/3 = 100 pct PASS (3 preview files viewed firsthand; md5s re-verified post-reboot, unchanged).

## GUARD mapping (from wiring-manifest.json, verified firsthand)

- guard => cmu-guard-13-17 | 13_17 (Boxing) TRIMMED guard hold | frames 3176-3296 TRIM (preview 3236) | verified-direct-preview | previews/b2-guard-1317-3236.png (loader first-resolved for guard).
- guard => quat-guard-enter | Punch_Enter | frames 0-20 | verified-direct-preview | previews/b3-quat-Punch_Enter.png.
- guard-sword => ual2-guard-sword | Sword_Block | frames 0-29 | verified-direct-preview | previews/b4-ual2-Sword_Block.png.
- All three guard-family clips: retarget_status = pending.

## System state

- Boot btime (/proc/stat): 1795884038 (rebooted mid-run from 1795865491; no reboot count claimed).
- Disk: /home/hatch 150G total, 112G used, 37G available (76 pct used); /tmp tmpfs 512M total, 624K used, 512M available (1 pct used, post-reboot).
- Live Pages https://mhvnsnt.github.io/Mochiichao-Diamond-Version-2d-fresh-start/ : HTTP 404, 9,115 B, md5 1eb970ce5a18bec7165f016df8238566, checked firsthand this run.

## Guardrails kept

- Local-staging-only: no GitHub push, no PR, no repo writes, no git commits, no deletions, no overwrites. wiring-manifest.json, INVENTORY.md, wiring-loader.ts untouched (upstream 0 changed, so verification-batch land with NO manifest change). No repo was touched.
- No Tekken-derived or unclear-origin material pulled/wired/staged for public push; CMU/open or Quaternius CC0 motion only, local staging only. No new file pulled this run (0 new files).
- New files this run (2799/run1037): hidden_files/run1037-2799w probes (pre-reboot /tmp only, lost), hidden_files/run1037-gate1-a.txt, hidden_files/run1037-gate2-a.txt, hidden_files/run1037-gate-bulk.txt, hidden_files/run1037-recheck-a.txt, hidden_files/run1037-2799-pages.html, fetch_upstream_2799_run1037_land.py, hidden_files/wh_batch2799_run1037_fresh_upstream.json, hidden_files/wh_batch2799_run1037_loader_check.mts, hidden_files/wh_batch2799_run1037_loader_check.log, /tmp run1037b pages/prs captures, and this land file.

## Next

- Next batch: 2800 WALK (rotation WALK -> RUN -> DANCE -> GUARD).
- Owed (with counts): retarget 0/128 = 0 pct (firsthand verified this run: 128/128 pending); pending_not_wired 3 (intro, attack-kick from 143_24, A_TPose) held with documented reasons (firsthand verified); Pages still 404 (9,115 B not-found page, firsthand verified this run) — live deploy/playtest not claimed; PR #428 and PR #429 still pending Mars (firsthand re-verified this run via API: 14 open PRs, #428 and #429 open).

## Self-verification (appended after first write)

- First-write size: 12061 B
- Lane-home BATCH count before: BATCH-*.md 2672; *-SUMMARY.md 2668; *-LAND-SUMMARY.md 252
- Lane-home BATCH count after (with this file): BATCH-*.md 2673; *-SUMMARY.md 2669; *-LAND-SUMMARY.md 253
