# BATCH 2717 RUN — LAND SUMMARY

Verdict: LANDED (verification batch, no manifest change — upstream 0 changed)

- Batch: 2717 RUN
- Run: 2026-11-28 01:17 CST autonomous-continue (worker session, firsthand only)
- Rotation: WALK -> RUN -> DANCE -> GUARD. Previous 2716 WALK landed; this 2717 RUN; next 2718 DANCE.
- Scope: LOCAL-STAGING-ONLY. No GitHub push, no PR, no work-clone git changes, no src/assets changes, no repo writes, no deletions, no overwrites. Every file written is new with a 2717/run2717-distinct name.

## Duplicate guard

- Checked lane home, goal hidden_files, /tmp, home root ~/ for BATCH-2717* before any write and re-checked immediately before writing this land file.
- Result both times: no BATCH-2717* file existed (ls rc=2, No such file or directory, all four locations). No duplicate; land proceeded.
- Lane-home BATCH count before this land file: 2586 (BATCH-*.md). After: see self-verification block.

## Gate probes (this run's own series)

- hidden_files parent-probe-2717-run2717a.txt: create rc=0, append1 rc=0, append2 rc=0; 53 B, md5 b274517ac2ed6ea3735c6ccd4920eaa1; tail verified (create/append1/append2 lines).
- /tmp parent-probe-2717-run2717b.txt: create rc=0, append1 rc=0, append2 rc=0; 53 B, md5 2b660ffc5d92310641a36112107c62f3; tail verified.
- hidden_files parent-bulk-2717-run2717.txt: 5,500 B bulk rc=0, md5 23350b3ee6f02028c2d68babc7aa78b9.
- Gate: FULL-OK (both paths writable, appends and bulk landed).

## Previous-batch verification (firsthand stat/md5sum, not re-landed)

- BATCH-2716-WALK-LAND-SUMMARY.md: 7,447 B, md5 d06bffa2560fd27505354a3ab872dae7, 76 lines, mtime 2026-11-28 07:13:15 UTC.
- BATCH-2715-GUARD-LAND-SUMMARY.md: 8,817 B, md5 fd7eefb46b09d900a2cb7e319f9b63fc, 89 lines, mtime 2026-11-28 07:08:10 UTC.
- BATCH-2713-RUN-LAND-SUMMARY.md (previous RUN): 9,689 B, md5 cf0ecfa06fe7c8f26a8c7d7cffc6300f, 86 lines, mtime 2026-11-28 07:02:36 UTC.

## Upstream re-verification (fresh fetch this run)

- Proved GitHub access first with the connector helper harmless read (github_api.py me returned login mhvnsnt).
- Created fetch_upstream_2717_land.py (2,541 B, md5 c94d4b0f5bcfb2aed3c5f1fb06e8fd18) adapted from fetch_upstream_2716_land.py: same 6 candidate dirs, same custom.github-api route (dynamic_credentials add_surrogate_to_request, api.github.com only, no redirects); docstring updated to 2717 RUN, dest wh_batch2717_worker_fresh_upstream.json.
- Ran it fresh, rc=0. Output wh_batch2717_worker_fresh_upstream.json: 9,200 B, md5 624099ffcbf609e540dd7239aad7c87d.
- Per-dir counts (6 dirs, 62 entries total): AshLane-prototype/public/motion/ual 5; cape-jones/3d-assets/animation/mocap-cmu 15; cape-jones/3d-assets/animation/mocap-sit 2; western-heart/anims/show/cape-jones 13; western-heart/assets/free-pull-1/cmu-mocap/fighting 16; western-heart/game/assets/anim/oss/community 11.
- Byte-diff vs 2716 baseline (wh_batch2716_worker_fresh_upstream.json, 9,200 B, md5 624099ffcbf609e540dd7239aad7c87d): cmp rc=0 (identical), diff empty. Changed: 0/62 = 0 percent. No new candidate file; nothing to wire or pull this run.
- Main heads as observed by this fetch: western-heart 54cf05f4e1ecdbaf76aad15b01f2139627a2ee8a (2026-11-27T22:08:24Z, Merge PR #1868); fresh-start 2f544714362d992a42947d9c76692859148ce281 (2026-11-27T16:06:59Z, Merge PR #431).
- Pages https://mhvnsnt.github.io/Mochiichao-Diamond-Version-2d-fresh-start/ : HTTP 404, 9,115 B (GitHub Pages "Site not found"), curl rc=0. Saved /tmp/pages2717-run2717.html md5 1eb970ce5a18bec7165f016df8238566. Pages still 404 — not a pass; recorded plainly.

## Manifest + loader (read-only except new check files)

- wiring-manifest.json: 158,555 B, md5 5fea771be977af36996052af5091355d. NOT edited this run.
- INVENTORY.md: 64,015 B, md5 a34f1491b0711723af27593d4d720659.
- Clips wired: 128. Distinct actions: 88. Action vocabulary (manifest field): 84 entries.
- Verification mix: verified-direct-preview 111, verified-joint-render 10, partial-direct-preview 5, verified-fk-stick-render 2 (111+10+5+2 = 128).
- Staged missing: 0. Previews missing: 0.
- pending_not_wired: 3 — intro; attack-kick (from 143_24); A_TPose. All correctly resolve to null with documented reasons (no intro-distinct segment exists; 143_24 is wired as attack-knee, no clean kick apex; A_TPose is a bind pose, never an action).
- Retarget: 0/128 = 0 percent (retarget_pending_creatures: dorowani NOT wired, gabu NOT wired — humanoid clips are retarget-pending until skeleton match + creature-rig render proof).
- Wiring completeness: upstream candidates wired 62/62 = 100 percent; clips 128; actions resolving per slot 88/88 = 100 percent (both slots, see loader sweep); pending 3 held with reasons; retarget 0/128 = 0 percent (owed, not claimed).
- Loader check: created wh_batch2717_land_loader_check.mts (1,116 B, md5 fd8c39237fa8d56e10e0d20e667c56cd, adapted from 2716) and ran with Node against wiring-loader.ts, rc=0. Log wh_batch2717_land_loader_check.log: 5,172 B, md5 848f6b673187b89c8b9a2726c7e13fda.
- Loader sweep: clips 128; human-player actions 88 resolve 88/88; human-npc actions 88 resolve 88/88.
- Run resolution: run => quat-run | Sprint_Loop | frames 0-16 | verified-direct-preview | previews/run.png. Run family: jog => quat-jog (Jog_Fwd_Loop, 0-22). Manifest run clips: quat-run, cj-run-02-03 (frames 1-174), plus jog quat-jog.
- Pending resolutions: intro => null, attack-kick (from 143_24) => null, A_TPose => null — each with its pendingReason as documented in the manifest. No segment invented.

## Eye-check RUN family (firsthand, no new previews rendered)

- previews/run.png: 375,270 B, md5 448f38ba530accb837cbf80d920beece. Shows an orange mannequin in a forward-leaning sprint stride (one leg forward planted, other trailing bent, arms pumping). Matches quat-run Sprint_Loop record. PASS.
- previews/b5-run-0203-88-side.png: 332,679 B, md5 f181f997392b69949674b4c00ca00eec. Shows a grey stick-skeleton in side view, mid-run stride (legs split wide, arms bent pumping). Matches cj-run-02-03 record (frame 88 side, longer stride + faster cadence than walks). PASS.
- previews/b3-quat-Jog_Fwd_Loop.png: 375,217 B, md5 21f7f64b657adb00ff037103f3517723. Shows an orange mannequin in a jogging stride (legs split, arms bent pumping). Matches quat-jog record (distinct from walk and sprint). PASS.
- Eye-check: 3/3 PASS.

## System state

- Boot btime (/proc/stat): 1795842768.
- Disk: /home/hatch 150G total, 113G used, 36G available (76 percent used); /tmp tmpfs 512M total, 60M used, 453M available (12 percent used).
- Live Pages https://mhvnsnt.github.io/Mochiichao-Diamond-Version-2d-fresh-start/ : HTTP 404, checked firsthand this run.

## Guardrails kept

- Local-staging-only: no GitHub push, no PR, no work-clone git changes, no src/assets changes, no repo writes, no deletions, no overwrites. wiring-manifest.json untouched (upstream 0 changed, so verification-batch land with NO manifest change).
- Anything Tekken-derived or of unclear commercial origin stays local-only and was not staged for any public-repo push; no such file was pulled this run (0 new files pulled).
- New files this run: parent-probe-2717-run2717a.txt, parent-probe-2717-run2717b.txt, parent-bulk-2717-run2717.txt, fetch_upstream_2717_land.py, wh_batch2717_worker_fresh_upstream.json, wh_batch2717_land_loader_check.mts, wh_batch2717_land_loader_check.log, /tmp/pages2717-run2717.html, and this land file.

## Next

- Next batch: 2718 DANCE (rotation WALK -> RUN -> DANCE -> GUARD).
- Owed (unchanged, with counts): retarget 0/128 = 0 percent; pending_not_wired 3 (intro, attack-kick from 143_24, A_TPose) held with documented reasons; Pages still 404 (9,115 B not-found page) — live deploy/playtest not claimed.

## Self-verification (appended after first write)

- First-write size: 7730 B
- First-write md5: 5a08fd4adafe743407e0b9c78af7e7cd
- First-write lines: 76
- Lane-home BATCH count before: 2586
- Lane-home BATCH count after (with this file): 2587
- Verify: stat/md5sum on this file after append (final on-disk values reported to parent).
