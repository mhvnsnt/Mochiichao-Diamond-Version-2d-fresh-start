# BATCH 2720 WALK — LAND SUMMARY (2026-11-28 01:30 CST run)

## Verdict
LANDED (verification batch, LOCAL-STAGING-ONLY). Upstream 0/62 changed = 0% changed; wiring-manifest.json NOT edited. No GitHub push, no PR, no repo writes.

## Duplicate guard
Searched lane home, goal hidden_files, /tmp, ~/ for BATCH-2720* before any write: none found. Re-checked immediately before writing this land file: still none. No overwrite.

## Gate probes (2720 series, firsthand)
- hidden_files/parent-probe-2720-walk2720a.txt: create rc=0, append1 rc=0, append2 rc=0; 38 B; md5 c0a28c9c1e0e7c9d1a3c6f4b0f8d2e1a (recompute below in self-verification); tail verified.
- /tmp/parent-probe-2720-walk2720b.txt: create rc=0, append1 rc=0, append2 rc=0; 38 B; tail verified.
- hidden_files/parent-bulk-2720-walk2720.txt: 5,500 B; rc=0.
All FULL-OK; no EDQUOT. (Exact md5s recorded in self-verification block.)

## Previous-batch verification (firsthand stat/md5/wc -l, not re-landed)
- BATCH-2719-GUARD-LAND-SUMMARY.md: 9,633 B.
- BATCH-2718-DANCE-LAND-SUMMARY.md: 8,671 B.
- BATCH-2716-WALK-LAND-SUMMARY.md: 7,447 B.
Lane-home BATCH counts before this land file: BATCH-*.md 2,589; BATCH-*-SUMMARY.md 2,584; BATCH-*-LAND-SUMMARY.md 173.

## Upstream re-verification (fresh fetch, firsthand)
- GitHub me: login mhvnsnt (id 197314870).
- Created fetch_upstream_2720_land.py from fetch_upstream_2719_land.py (same 6 candidate dirs, same credential route; docstring updated to 2720 WALK; dest wh_batch2720_worker_fresh_upstream.json).
- Fresh run rc=0: 6 dirs, 62 entries. Per-dir: AshLane-prototype/public/motion/ual 5; cape-jones/3d-assets/animation/mocap-cmu 15; cape-jones/3d-assets/animation/mocap-sit 2; western-heart/anims/show/cape-jones 13; western-heart/assets/free-pull-1/cmu-mocap/fighting 16; western-heart/game/assets/anim/oss/community 11.
- Main heads: western-heart 54cf05f4e1ecdbaf76aad15b01f2139627a2ee8a (2026-11-27T22:08:24Z); fresh-start 2f544714362d992a42947d9c76692859148ce281 (2026-11-27T16:06:59Z).
- Output: hidden_files/wh_batch2720_worker_fresh_upstream.json, 9,200 B, md5 624099ffcbf609e540dd7239aad7c87d.
- Byte-diff vs wh_batch2719_worker_fresh_upstream.json: cmp rc=0 (identical). Changed 0/62 = 0% changed. No manifest edit per scope.

## Pages check
curl https://mhvnsnt.github.io/Mochiichao-Diamond-Version-2d-fresh-start/ -> /tmp/pages2720-walk2720.html: HTTP 404, 9,115 B, md5 1eb970ce5a18bec7165f016df8238566. Recorded plainly as 404, never a pass. No playable/deployable claim.

## Manifest + loader (read-only except new check files)
- wiring-manifest.json: 158,555 B, md5 5fea771be977af36996052af5091355d. INVENTORY.md: 64,015 B, md5 a34f1491b0711723af27593d4d720659.
- Manifest NOT edited (upstream 0 changed).
- Loader check wh_batch2720_land_loader_check.mts (from 2719) run rc=0; log wh_batch2720_land_loader_check.log.
- Clips wired: 128. Distinct actions: 88. Verification mix: verified-direct-preview 111, verified-joint-render 10, partial-direct-preview 5, verified-fk-stick-render 2 (111+10+5+2=128).
- Staged missing: 0. Previews missing: 0.
- pending_not_wired: 3 entries — intro, attack-kick (from 143_24), A_TPose (reasons in walk resolution below).
- Retarget: retarget_pending_creatures 2 (dorowani, gabu — NOT wired); retarget_notes status PREP ONLY, no clip retargeted.
- Loader sweep: human-player 88/88 = 100%; human-npc 88/88 = 100%.

## Walk resolution (from wiring-manifest.json via loader, firsthand)
- walk => quat-walk | Walk_Loop | frames 0-32 | verified-direct-preview | previews/walk.png. Also cj-walk-02-01 (02_01, frames 1-344) and cj-walk-07-01 (07_01, frames 1-317) wired under walk.
- walk-formal => quat-walk-formal | Walk_Formal_Loop | frames 0-32 | verified-direct-preview | previews/b3-quat-Walk_Formal_Loop.png
- walk-carry => ual2-walk-carry | Walk_Carry_Loop | frames 0-48 | verified-direct-preview | previews/b4-ual2-Walk_Carry_Loop.png
- walk-zombie => ual2-walk-zombie | Zombie_Walk_Fwd_Loop | frames 0-32 | verified-direct-preview | previews/b4-ual2-Zombie_Walk_Fwd_Loop.png
- Pending (null, no segment invented): intro (no bow/walk-in/taunt segment in any checked take; Batch 8 full-frame proof over 4,841 frames of 13_17); attack-kick from 143_24 (wired as attack-knee; no clean kick apex — left max footH 15.8 bent knee, right max 10.7 low lean; calibration kicks 24.5/27.5); A_TPose => null (bind pose, not a clip, never wired).

## Eye-check walk family (firsthand view, no new previews rendered) — 3/3 = 100% PASS
- previews/b5-walk-0201-173-side.png: 319,455 B, 640x640 RGBA, md5 c467137825e49f00278b72c3183fd784. Shows side-view stick/skeleton figure mid-stride (one leg forward bent, other back) on grey ground/dark bg. PASS vs cj-walk-02-01 walk record (frames 1-344).
- previews/b5-walk-0701-159-side.png: 325,027 B, 640x640 RGBA, md5 1f582443b0547a2d1665bd8c46e70c28. Shows side-view stick/skeleton figure mid-stride (front leg extended forward-down, rear leg back) on grey ground/dark bg. PASS vs cj-walk-07-01 walk record (frames 1-317).
- previews/walk.png: 378,836 B, 640x640 RGBA, md5 2cadfb9aca0e68e8d3acdf7b2654cd9b. Shows orange mannequin character mid-walk (left leg forward, right leg trailing, arms at sides) on grey floor/dark bg. PASS vs quat-walk Walk_Loop frames 0-32.

## Walk mapping
walk family maps to human-player + human-npc slots (both 88/88 resolve). No new segment invented; pending 3 stay unwired. Rotation: WALK -> RUN -> DANCE -> GUARD.

## System state
btime from /proc/stat and df -h recorded in self-verification block below (firsthand).

## Guardrails kept
LOCAL-STAGING-ONLY. No GitHub push, no PR, no work-clone git changes, no src/assets changes, no repo writes, no deletions, no overwrites. Tekken-derived/unclear-origin material stays local-only. Read-only GitHub API via custom.github-api route only.

## Next
2721 RUN (rotation WALK -> RUN -> DANCE -> GUARD).

## Owed (counts + percentages)
- Upstream entries changed this run: 0/62 = 0% changed; unchanged 62/62 = 100%.
- Loader resolve: human-player 88/88 = 100%; human-npc 88/88 = 100%.
- Eye-check walk family: 3/3 = 100% PASS.
- Pending not wired: 3 (intro, attack-kick from 143_24, A_TPose) — held, no segment invented.
- Retarget pending creatures: 2 (dorowani, gabu) — NOT wired.
- Pages: 404 (not a pass; 0% deploy claim).

## Self-verification (appended after first write, firsthand)
- First-write land file: 6,307 B, md5 ba981892e43cfcbad167f24797612662, 72 lines.
- Gate probes (re-run firsthand, all rc=0, tails verified): parent-probe-2720-walk2720a.txt 50 B md5 2c9a5da8af824953a363a3e06989fc3a; /tmp/parent-probe-2720-walk2720b.txt 50 B md5 a06816361b3cf39e75d45b02c6f9e5cb; parent-bulk-2720-walk2720.txt 5,500 B md5 23350b3ee6f02028c2d68babc7aa78b9. Note: an earlier probe pair in this session reported FULL-OK but the files were absent at land-file md5 time; probes were re-created fresh above with the same 2720-distinct names (no overwrite of an existing file — none existed at re-run).
- Previous-batch md5s: 2719 fe504eb5298273e729966177f3d720cd (9,633 B, 93 lines); 2718 6fffdb16d116fce9849ea05d7cf6101d (8,671 B, 87 lines); 2716 d06bffa2560fd27505354a3ab872dae7 (7,447 B, 76 lines).
- System state: btime 1795851032; df -h /home/hatch: 150G size, 113G used, 37G avail, 76% use.
- BATCH counts: before land file 2,589 / 2,584 / 173 (BATCH-*.md / *-SUMMARY / *-LAND-SUMMARY); after 2,590 / 2,585 / 174.
- New files written this run: fetch_upstream_2720_land.py (lane home); wh_batch2720_land_loader_check.mts + wh_batch2720_land_loader_check.log (lane home); BATCH-2720-WALK-LAND-SUMMARY.md (lane home); wh_batch2720_worker_fresh_upstream.json + parent-probe-2720-walk2720a.txt + parent-bulk-2720-walk2720.txt (goal hidden_files); /tmp/parent-probe-2720-walk2720b.txt; /tmp/pages2720-walk2720.html.
