# BATCH 2775 GUARD — LAND SUMMARY

Verdict: LANDED (verification batch, no manifest change — upstream 0 changed)

- Batch: 2775 GUARD
- Run: 2026-11-28 05:30 CST autonomous-continue animation-wiring land run (worker series run0530, firsthand only)
- Rotation: WALK -> RUN -> DANCE -> GUARD. Chain position: 2771 GUARD -> 2772 WALK -> 2773 RUN -> 2774 DANCE -> 2775 GUARD (this batch) -> next 2776 WALK. Landing stands by ACTION (GUARD).
- Scope: LOCAL-STAGING-ONLY in western-heart-anims lane home and goal hidden_files plus /tmp. No GitHub push, no PR, no repo writes, no git commits, no deletions, no overwrites. Every file written is new with a 2775/run0530-distinct name. No repo was touched. Manifest/INVENTORY/loader are READ-ONLY this run (upstream 0 changed, so verification batch with NO manifest change).

## Duplicate guard

- Checked lane home, goal hidden_files, /tmp, and home root ~/ for BATCH-2775* before any write and re-checked immediately before writing this land file.
- Result both times: no BATCH-2775* land file existed in lane home, hidden_files, /tmp, or home root (No such file or directory each time). No duplicate; land proceeded. At first check, hidden_files held parent-probe files with 2775 in the name (parent-bulk-run0530-2775.txt, parent-probe-2775.txt, parent-probe-run0530-2775a.txt) and /tmp held parent-probe-run0530-2775b.txt plus run0530-2775-pages-parent.html — probes/Pages fetches, NOT land files. At re-check, the only *2775* names in hidden_files were this run's own files (worker-probe-run0530-2775a.txt, worker-bulk-run0530-2775.txt, wh_batch2775_run0530_fresh_upstream.json, wh_batch2775_run0530_loader_check.mts, wh_batch2775_run0530_loader_check.log) plus the parent-probe files — none is a BATCH land file. In /tmp at re-check: this run's worker-probe-run0530-2775b.txt and run0530-2775-pages.html plus the parent files.
- Lane-home BATCH counts before this land file (firsthand recount this run, glob method ls BATCH-*.md / *-SUMMARY.md / *-LAND-SUMMARY.md in lane home): BATCH-*.md 2648; *-SUMMARY.md 2644; *-LAND-SUMMARY.md 228. Matches parent-observed values exactly. After: see self-verification block.

## Gate probes (this run's own series run0530-2775)

- hidden_files worker-probe-run0530-2775a.txt: create rc=0, append rc=0, second-append rc=0; 124 B, 3 lines, md5 a5f51eed983a2d9b7cf88dfd4861367d; content verified (worker run0530-2775a gate probe create / append / second-append lines).
- /tmp worker-probe-run0530-2775b.txt: create rc=0, append rc=0, second-append rc=0; 124 B, 3 lines, md5 9c207de0403912919129b93638bf8bc0; content verified (worker run0530-2775b gate probe create / append / second-append lines).
- hidden_files worker-bulk-run0530-2775.txt: 5,500 B bulk rc=0, md5 aea4136523edd9484b1cd6bf5f95a022 (B repeated 5,500 times).
- Gate: FULL-OK (both paths writable, creates + appends + second appends + bulk landed rc=0, sizes/md5s/content verified firsthand). All probe writes used printf with text as argument (never a percent sign in the format string). Probes re-verified present after the boot-time change noted in System state.

## Previous-batch verification (firsthand stat/md5sum, read in full, not re-landed)

- BATCH-2774-DANCE-LAND-SUMMARY.md (immediate previous): 14,045 B, 94 lines, md5 668ff373d1d0835beab67c9082c65b63, mtime 2026-11-28 11:28:33 UTC. Matches parent-observed values exactly (14045 B, 94 lines, md5 668ff373d1d0835beab67c9082c65b63). Read in full by this run. Its upstream (9,200 B md5 624099ff, 0/62 changed), loader (128 clips, 88/88 both slots), manifest (158,555 B md5 5fea771b), and Pages (HTTP 404, 9,115 B md5 1eb970ce) claims all match this run's independent checks below. Its Next names 2775 GUARD.
- BATCH-2771-GUARD-LAND-SUMMARY.md (previous GUARD): 13,772 B, 95 lines, md5 d55ab6eb17db0b33c794a5fe8889f759, mtime 2026-11-28 11:13:33 UTC. Matches parent-observed values exactly (13772 B, 95 lines, md5 d55ab6eb17db0b33c794a5fe8889f759). Read in full by this run. Its GUARD mapping claims match this run's firsthand re-verification below (same 3 clips, same previews, same frames); its eye-check was re-done independently this run (own wording below, not copied).
- Mismatches: none on previous-batch upstream/loader/manifest/Pages claims. One system-state mismatch vs parent-observed values is flagged in System state (boot btime and /tmp free space differ — a reboot intervened).

## Upstream re-verification (fresh fetch this run)

- Proved GitHub access first with python3 ~/workspace/custom-connectors/custom.github-api/bin/github_api.py me (returned login mhvnsnt, rc=0).
- Created fetch_upstream_2775_run0530_land.py (2,549 B, md5 598a78672497c10e54ea1586cd71ff7d, lane home) adapted from fetch_upstream_2774_run0525_land.py: same 6 candidate dirs, same custom.github-api route (dynamic_credentials add_surrogate_to_request, api.github.com only, no redirects); docstring/dest updated to 2775 GUARD, dest wh_batch2775_run0530_fresh_upstream.json in hidden_files.
- Ran it fresh, rc=0. Output wh_batch2775_run0530_fresh_upstream.json: 9,200 B, md5 624099ffcbf609e540dd7239aad7c87d.
- Per-dir counts (6 dirs, 62 entries total): AshLane-prototype/public/motion/ual 5; cape-jones/3d-assets/animation/mocap-cmu 15; cape-jones/3d-assets/animation/mocap-sit 2; western-heart/anims/show/cape-jones 13; western-heart/assets/free-pull-1/cmu-mocap/fighting 16; western-heart/game/assets/anim/oss/community 11.
- Byte-diff vs 2774 baseline (wh_batch2774_run0525_fresh_upstream.json, 9,200 B, md5 624099ffcbf609e540dd7239aad7c87d): cmp identical, cmp rc=0. Changed: 0/62 = 0 pct. No new candidate file; nothing to wire or pull this run. No new candidate noted for parent decision. Verification batch with NO manifest change.
- Main heads as observed by this fetch: western-heart 54cf05f4e1ecdbaf76aad15b01f2139627a2ee8a (2026-11-27T22:08:24Z, Merge PR #1868); fresh-start 2f544714362d992a42947d9c76692859148ce281 (2026-11-27T16:06:59Z, Merge PR #431). Both match parent-observed values exactly.
- Pages https://mhvnsnt.github.io/Mochiichao-Diamond-Version-2d-fresh-start/ : HTTP 404, 9,115 B (GitHub Pages Site not found), curl rc=0. Saved /tmp/run0530-2775-pages.html md5 1eb970ce5a18bec7165f016df8238566, title "Site not found · GitHub Pages". Matches parent-observed values exactly. Pages still 404 — not a pass; recorded plainly. Playable/deployable NOT claimed.
- Open PRs re-verified firsthand this run via github_api.py read --path /repos/mhvnsnt/Mochiichao-Diamond-Version-2d-fresh-start/pulls: 14 open PRs, including #428 (Docs: sourcing rule) and #429 (Docs: pre-made parts first rule), both open. Matches parent-observed values.

## Manifest + loader (read-only except new check files)

- wiring-manifest.json: 158,555 B, 3,310 lines, md5 5fea771be977af36996052af5091355d, mtime 2026-11-24 06:12:26 UTC. Matches parent-observed values exactly. NOT edited this run (upstream 0 changed, so verification batch with NO manifest change).
- INVENTORY.md: 64,015 B, 414 lines, md5 a34f1491b0711723af27593d4d720659, mtime 2026-11-21 19:09:55 UTC. Matches parent-observed values exactly. NOT edited.
- wiring-loader.ts: 10,850 B, 258 lines, md5 e0f9940cc2ec8c0958dcc8f4378d37a9, mtime 2026-11-24 06:13:07 UTC. Matches parent-observed values exactly. NOT edited.
- Clips wired: 128. Distinct clip actions: 88. Action vocabulary (manifest field action_vocabulary): 84 entries.
- Verification mix: verified-direct-preview 111, verified-joint-render 10, partial-direct-preview 5, verified-fk-stick-render 2 (111+10+5+2 = 128).
- Staged missing: 0/128 = 0 pct. Previews missing: 0/128 = 0 pct (firsthand existence check this run).
- pending_not_wired: 3 — intro; attack-kick (from 143_24); A_TPose. All correctly resolve to null with documented reasons (no intro-distinct segment exists; 143_24 is wired as attack-knee, no clean kick apex; A_TPose is a bind pose, never an action). No segment invented.
- Retarget: 0/128 = 0 pct done (all 128 clips retarget_status pending; retarget_pending_creatures: dorowani NOT wired, gabu NOT wired — humanoid clips are retarget-pending until skeleton match + creature-rig render proof).
- Wiring completeness: upstream candidates wired 62/62 = 100 pct; clips 128; actions resolving per slot 88/88 = 100 pct (both slots, see loader sweep); pending 3 held with reasons; retarget 0/128 = 0 pct (owed, not claimed).
- Loader check: created wh_batch2775_run0530_loader_check.mts (2,212 B, md5 b1a13a903a95ed399aad70e8ed16f02b, in goal hidden_files, adapted from wh_batch2771_run0510_loader_check.mts with GUARD-family filter /guard/i and absolute loader/manifest paths, plus pending/retarget reporting) and ran with Bun (/opt/hatch-image/bin/bun run) against wiring-loader.ts, rc=0. Log wh_batch2775_run0530_loader_check.log: 8,911 B, 21 lines, md5 b688abbc191c67c957ed29fb8fd0faca (in goal hidden_files).
- Loader sweep: clips 128; human-player actions 88 resolve 88/88 = 100 pct; human-npc actions 88 resolve 88/88 = 100 pct.
- GUARD-family resolutions (loader lines exactly as printed): guard => cmu-guard-13-17 | 13_17 (Boxing) TRIMMED guard hold | frames 3176-3296 TRIM (preview 3236) | verified-direct-preview | previews/b2-guard-1317-3236.png (loader first-resolved for guard). Guard-family actions in clips: ["guard","guard-sword"] (2 actions, 3 clips total including quat-guard-enter as second guard clip and ual2-guard-sword for guard-sword; exhaustive clip lines in loader log).
- Pending resolutions: intro => null, attack-kick (from 143_24) => null, A_TPose => null — each with its pendingReason as documented in the manifest (full reason strings in loader log). Retarget_status counts from loader: {"pending":128}.

## Eye-check GUARD family (firsthand, no new previews rendered)

- previews/b2-guard-1317-3236.png: 343,278 B, md5 572dbcce1e9e95ced921fd38a9800822. What I see: a pale-grey stick skeleton standing on a flat grey floor against a dark backdrop, both arms bent sharply upward in front of the chest and face with the forearms held near-vertical — the classic boxing guard silhouette. The legs are set wide in a stagger, knees soft, feet angled outward. CONSISTENT with cmu-guard-13-17 TRIMMED guard hold, frames 3176-3296 (preview 3236), verified-direct-preview. Verdict: PASS/CONSISTENT.
- previews/b3-quat-Punch_Enter.png: 380,967 B, md5 6300c69db666290eca34df1d2aceaf60. What I see: an ochre mannequin with white ball joints and purple trim, both white fists tucked tight against the chin and cheeks with elbows pinned down, torso turned slightly side-on, and the feet caught mid-step in a stagger with one foot ahead of the other. It reads as stepping INTO a guard rather than holding one. CONSISTENT with quat-guard-enter Punch_Enter, frames 0-20, verified-direct-preview (guard ENTRY, not a held guard, not a prefight intro). Verdict: PASS/CONSISTENT.
- previews/b4-ual2-Sword_Block.png: 390,012 B, md5 808c2ceb8b5c385dcfcf5b7d5c44119b. What I see: the same ochre mannequin dropped into a low athletic crouch, knees bent, both arms reaching out to the sides at hip height with the fists clenched. I see no blade, hilt, or sword prop anywhere in the frame. CONSISTENT with ual2-guard-sword Sword_Block, frames 0-29, verified-direct-preview, with the manifest caveat that the sword prop is absent and this is a guard arm pose only. Verdict: PASS/CONSISTENT (with sword-absent caveat noted).
- previews/guard.png (extra file, not a manifest clip preview): 352,000 B, md5 ab7673031fbbbc7f8fc3bc7414975662. What I see: a pale-grey stick skeleton leaning forward over a wide lunge, one arm reaching down and forward, the other folded across the torso. Guard-adjacent stance, but not referenced as any clip preview in the loader output. Noted for completeness; no clip verdict attaches to it.
- Eye-check: 3/3 = 100 pct PASS (4 preview files viewed firsthand).

## GUARD mapping (from wiring-manifest.json, verified firsthand)

- guard => cmu-guard-13-17 | 13_17 (Boxing) TRIMMED guard hold | frames 3176-3296 TRIM (preview 3236) | verified-direct-preview | previews/b2-guard-1317-3236.png (loader first-resolved for guard). WARNING: TRIM, NOT WHOLE FILE — low-motion window 3176-3296 only; the whole 13_17 file is a boxing sequence and must NOT be used as guard.
- guard => quat-guard-enter | Punch_Enter | frames 0-20 | verified-direct-preview | previews/b3-quat-Punch_Enter.png (second guard clip; guard ENTRY, not a held guard, and NOT a prefight intro).
- guard-sword => ual2-guard-sword | Sword_Block | frames 0-29 | verified-direct-preview | previews/b4-ual2-Sword_Block.png (sword prop absent; guard arm pose only).
- All three guard-family clips: retarget_status = pending.

## System state

- Boot btime (/proc/stat): 1795865491. MISMATCH vs parent-observed 1795858388 — flagged plainly. Uptime at check was ~220 seconds (checked 2026-11-28 11:35 UTC), consistent with a VM reboot at ~11:31 UTC, after the parent's probe. Gate probes written this run were re-verified present afterward.
- Disk: /home/hatch 150G total, 113G used, 36G available (76 pct used) — matches parent-observed 36G free. /tmp tmpfs 512M total, 32K used, 512M available (1 pct used) — MISMATCH vs parent-observed 472M available, consistent with the reboot clearing /tmp.
- Live Pages https://mhvnsnt.github.io/Mochiichao-Diamond-Version-2d-fresh-start/ : HTTP 404, 9,115 B, md5 1eb970ce5a18bec7165f016df8238566, title "Site not found · GitHub Pages", checked firsthand this run.

## Guardrails kept

- Local-staging-only: no GitHub push, no PR, no repo writes, no git commits, no deletions, no overwrites. wiring-manifest.json, INVENTORY.md, wiring-loader.ts untouched (upstream 0 changed, so verification-batch land with NO manifest change). No repo was touched.
- No Tekken-derived or unclear-origin material pulled/wired/staged for public push; CMU/open or Quaternius CC0 motion only, local staging only. No new file pulled this run (0 new files).
- New files this run: hidden_files/worker-probe-run0530-2775a.txt, /tmp/worker-probe-run0530-2775b.txt, hidden_files/worker-bulk-run0530-2775.txt, /tmp/run0530-2775-pages.html, fetch_upstream_2775_run0530_land.py, hidden_files/wh_batch2775_run0530_fresh_upstream.json, hidden_files/wh_batch2775_run0530_loader_check.mts, hidden_files/wh_batch2775_run0530_loader_check.log, and this land file.

## Next

- Next batch: 2776 WALK (rotation WALK -> RUN -> DANCE -> GUARD).
- Owed (with counts): retarget 0/128 = 0 pct (firsthand verified this run: 128/128 pending); pending_not_wired 3 (intro, attack-kick from 143_24, A_TPose) held with documented reasons (firsthand verified); walk frames 15/50 = 30 pct (sprite lane owed, carried from run brief, not re-measured in this wiring lane); title second shots 0/10 = 0 pct (title lane owed, carried from run brief); Pages still 404 (9,115 B not-found page, firsthand verified this run) — live deploy/playtest not claimed; PR #428 and PR #429 still pending Mars (firsthand re-verified this run via API: 14 open PRs, #428 and #429 open).

## Self-verification (appended after first write)

- First-write size: 15011 B
- First-write md5: c764650059fd10d26d3b9858c197bf4f
- First-write lines: 86
- Lane-home BATCH count before: BATCH-*.md 2648; *-SUMMARY.md 2644; *-LAND-SUMMARY.md 228
- Lane-home BATCH count after (with this file): BATCH-*.md 2649; *-SUMMARY.md 2645; *-LAND-SUMMARY.md 229
- Verify: stat/md5sum on this file after append (final on-disk values reported to parent).
