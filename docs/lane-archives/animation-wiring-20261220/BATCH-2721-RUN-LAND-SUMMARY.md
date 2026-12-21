# BATCH 2721 RUN — LAND SUMMARY

Verdict: LANDED (verification batch, no manifest change — upstream 0 changed)

- Batch: 2721 RUN
- Run: 2026-11-28 01:37 CST scheduled run (mochiichao-animation-wiring-continue, worker firsthand)
- Rotation: WALK -> RUN -> DANCE -> GUARD. Previous 2720 WALK landed; this 2721 RUN; next 2722 DANCE.
- Scope: LOCAL-STAGING-ONLY. No GitHub push, no PR, no work-clone git changes, no src/assets changes, no repo writes, no deletions, no overwrites. Every file written is new with a 2721/run2721-distinct name.

## Duplicate guard

- Checked lane home, goal hidden_files, /tmp, and home root ~/ for BATCH-2721* before any write and re-checked immediately before writing this land file.
- Result both times: no BATCH-2721* file existed (ls rc=2, No such file or directory, all four locations). No duplicate; land proceeded. Note: hidden_files/parent-probe-2721.txt (68 B, 2026-11-18) is an old probe with a different name, not a BATCH-2721 land file.
- Lane-home BATCH count before this land file: BATCH-*.md 2590; BATCH-*-SUMMARY.md 2585; BATCH-*-LAND-SUMMARY.md 174. After: see self-verification block.

## Gate probes (this run's own series)

- hidden_files parent-probe-2721-run2721a.txt: create rc=0, append1 rc=0, append2 rc=0; 53 B, md5 4990ecb7993dc628d5f8a306416a5f44; tail verified (gate2721a create/append1/append2).
- /tmp parent-probe-2721-run2721b.txt: create rc=0, append1 rc=0, append2 rc=0; 53 B, md5 d04c7d71de4e27d77feb1a5ad746e537; tail verified.
- hidden_files parent-bulk-2721-run2721.txt: 5,500 B bulk rc=0, md5 23350b3ee6f02028c2d68babc7aa78b9.
- Gate: FULL-OK (both paths writable, appends and bulk landed). No EDQUOT.

## Previous-batch verification (firsthand stat/md5sum, not re-landed)

- BATCH-2720-WALK-LAND-SUMMARY.md: 7,798 B, md5 b362d97cf6645aa5a8cb48cd9aef08d6, 80 lines, mtime 2026-11-28 07:34:48 UTC.
- BATCH-2719-GUARD-LAND-SUMMARY.md: 9,633 B, md5 fe504eb5298273e729966177f3d720cd, 93 lines, mtime 2026-11-28 07:28:20 UTC.
- BATCH-2717-RUN-LAND-SUMMARY.md (previous RUN): 8,066 B, md5 9318bb7244d83edcd1a2092c1ce1ec55, 85 lines, mtime 2026-11-28 07:18:21 UTC.

## Upstream re-verification (fresh fetch this run)

- Proved GitHub access first with the connector helper harmless read (github_api.py me returned login mhvnsnt, id 197314870).
- Created fetch_upstream_2721_land.py (2,541 B, md5 5156fe6a12228078cb38e0811786c18c) adapted from fetch_upstream_2720_land.py: same 6 candidate dirs, same custom.github-api route (dynamic_credentials add_surrogate_to_request, api.github.com only, no redirects); docstring updated to 2721 RUN, dest wh_batch2721_worker_fresh_upstream.json.
- Ran it fresh, rc=0. Output wh_batch2721_worker_fresh_upstream.json: 9,200 B, md5 624099ffcbf609e540dd7239aad7c87d.
- Per-dir counts (6 dirs, 62 entries total): AshLane-prototype/public/motion/ual 5; cape-jones/3d-assets/animation/mocap-cmu 15; cape-jones/3d-assets/animation/mocap-sit 2; western-heart/anims/show/cape-jones 13; western-heart/assets/free-pull-1/cmu-mocap/fighting 16; western-heart/game/assets/anim/oss/community 11.
- Byte-diff vs 2720 baseline (wh_batch2720_worker_fresh_upstream.json, 9,200 B, md5 624099ffcbf609e540dd7239aad7c87d): cmp rc=0 (identical), diff empty. Changed: 0/62 = 0 percent. No new candidate file; nothing to wire or pull this run.
- Main heads as observed by this fetch: western-heart 54cf05f4e1ecdbaf76aad15b01f2139627a2ee8a (2026-11-27T22:08:24Z, Merge PR #1868); fresh-start 2f544714362d992a42947d9c76692859148ce281 (2026-11-27T16:06:59Z, Merge PR #431).

## Pages check

curl https://mhvnsnt.github.io/Mochiichao-Diamond-Version-2d-fresh-start/ -> /tmp/pages2721-run2721.html: HTTP 404, 9,115 B, md5 1eb970ce5a18bec7165f016df8238566, curl rc=0. Recorded plainly as 404, never a pass. No playable/deployable claim.

## Manifest + loader (read-only except new check files)

- wiring-manifest.json: 158,555 B, md5 5fea771be977af36996052af5091355d. INVENTORY.md: 64,015 B, md5 a34f1491b0711723af27593d4d720659.
- Manifest NOT edited (upstream 0 changed).
- Loader check wh_batch2721_land_loader_check.mts (1,116 B, md5 3aa92e25649d1fdea9cd7238b549ab17, from 2720) run rc=0; log wh_batch2721_land_loader_check.log (5,172 B, md5 848f6b673187b89c8b9a2726c7e13fda).
- Clips wired: 128. Distinct actions: 88. Verification mix: verified-direct-preview 111, verified-joint-render 10, partial-direct-preview 5, verified-fk-stick-render 2 (111+10+5+2=128).
- Staged missing: 0. Previews missing: 0 (checked firsthand over all 128 clips).
- pending_not_wired: 3 entries — intro, attack-kick (from 143_24), A_TPose (reasons in run resolution below).
- Retarget: retarget_pending_creatures 2 (dorowani, gabu — NOT wired); retarget_notes status PREP ONLY, no clip retargeted.
- Loader sweep: human-player 88/88 = 100 percent; human-npc 88/88 = 100 percent.

## Run resolution (from wiring-manifest.json via loader, firsthand)

- run => quat-run | Sprint_Loop | frames 0-16 | verified-direct-preview | previews/run.png. Also cj-run-02-03 (02_03 cape-jones motion, frames 1-174) wired under run.
- jog => quat-jog | Jog_Fwd_Loop | frames 0-22 | verified-direct-preview | previews/b3-quat-Jog_Fwd_Loop.png
- Pending (null, no segment invented): intro (no bow/walk-in/taunt segment in any checked take; Batch 8 full-frame proof over 4,841 frames of 13_17); attack-kick from 143_24 (wired as attack-knee; no clean kick apex — left max footH 15.8 bent knee, right max 10.7 low lean; calibration kicks 24.5/27.5); A_TPose => null (bind pose, not a clip, never wired).

## Eye-check run family (firsthand view, no new previews rendered) — 3/3 = 100 percent PASS

- previews/run.png: 375,270 B, 640x640 RGBA, md5 448f38ba530accb837cbf80d920beece. Shows orange mannequin in forward-leaning sprint stride (front leg reaching down, rear leg bent back, arms pumping) on grey floor/dark bg. PASS vs quat-run Sprint_Loop frames 0-16.
- previews/b3-quat-Jog_Fwd_Loop.png: 375,217 B, 640x640 RGBA, md5 21f7f64b657adb00ff037103f3517723. Shows orange mannequin in upright jogging stride (longer extended stride, arms pumping, less lean than sprint) on grey floor/dark bg. PASS vs quat-jog Jog_Fwd_Loop frames 0-22; distinct from sprint and walk.
- previews/b5-run-0203-88-side.png: 332,679 B, 640x640 RGBA, md5 f181f997392b69949674b4c00ca00eec. Shows side-view stick/skeleton figure in long run stride (legs split front/back, arms bent pumping) on grey ground/dark bg. PASS vs cj-run-02-03 record (frames 1-174, preview frame 88 side).

## Run mapping

Run family maps to human-player + human-npc slots (both 88/88 resolve). No new segment invented; pending 3 stay unwired. Rotation: WALK -> RUN -> DANCE -> GUARD.

## System state

btime 1795851032 from /proc/stat; df -h /home/hatch: 150G size, 113G used, 37G avail, 76 percent use (firsthand, 2026-11-28 07:37:48 UTC).

## Guardrails kept

LOCAL-STAGING-ONLY. No GitHub push, no PR, no work-clone git changes, no src/assets changes, no repo writes, no deletions, no overwrites. Tekken-derived/unclear-origin material stays local-only. Read-only GitHub API via custom.github-api route only.

## Next

2722 DANCE (rotation WALK -> RUN -> DANCE -> GUARD).

## Owed (counts + percentages)

- Upstream entries changed this run: 0/62 = 0 percent changed; unchanged 62/62 = 100 percent.
- Loader resolve: human-player 88/88 = 100 percent; human-npc 88/88 = 100 percent.
- Eye-check run family: 3/3 = 100 percent PASS.
- Pending not wired: 3 (intro, attack-kick from 143_24, A_TPose) — held, no segment invented.
- Retarget pending creatures: 2 (dorowani, gabu) — NOT wired.
- Pages: 404 (not a pass; 0 percent deploy claim).

## Self-verification (appended after first write, firsthand)

- First-write land file: 7,642 B, md5 73c2f9b9f00f07a060e0d2faf76329f0, 88 lines.
- Gate probes (re-verified firsthand): parent-probe-2721-run2721a.txt 53 B md5 4990ecb7993dc628d5f8a306416a5f44; /tmp/parent-probe-2721-run2721b.txt 53 B md5 d04c7d71de4e27d77feb1a5ad746e537; parent-bulk-2721-run2721.txt 5,500 B md5 23350b3ee6f02028c2d68babc7aa78b9.
- Previous-batch md5s: 2720 b362d97cf6645aa5a8cb48cd9aef08d6 (7,798 B, 80 lines); 2719 fe504eb5298273e729966177f3d720cd (9,633 B, 93 lines); 2717 9318bb7244d83edcd1a2092c1ce1ec55 (8,066 B, 85 lines).
- System state: btime 1795851032; df -h /home/hatch: 150G size, 113G used, 36G avail, 76 percent use (avail 37G at fetch time, 36G at self-verification — normal drift, recorded as observed).
- BATCH counts: before land file 2,590 / 2,585 / 174 (BATCH-*.md / *-SUMMARY / *-LAND-SUMMARY); after 2,591 / 2,586 / 175.
- New files written this run: fetch_upstream_2721_land.py (lane home); wh_batch2721_land_loader_check.mts + wh_batch2721_land_loader_check.log (lane home); BATCH-2721-RUN-LAND-SUMMARY.md (lane home); wh_batch2721_worker_fresh_upstream.json + parent-probe-2721-run2721a.txt + parent-bulk-2721-run2721.txt (goal hidden_files); /tmp/parent-probe-2721-run2721b.txt; /tmp/pages2721-run2721.html.
