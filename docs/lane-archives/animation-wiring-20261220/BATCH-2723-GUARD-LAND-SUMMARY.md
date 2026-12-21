# BATCH 2723 GUARD — LAND SUMMARY

## Verdict
LANDED. All firsthand checks in this worker session passed: duplicate guard clear, gate probes FULL-OK, upstream re-fetched fresh with 0/62 entries changed (0 percent), manifest + loader sweep 88/88 both slots, GUARD eye-check 3/3 (100 percent). Local-staging-only; no push, no PR, no repo writes.

## Batch / Run / Rotation / Scope
- Batch: 2723 GUARD.
- Run: 2026-11-28 01:45 CST autonomous-continue (mochiichao-autonomous-continue).
- Rotation: WALK -> RUN -> DANCE -> GUARD repeating. Previous 2722 DANCE landed; this 2723 GUARD; next 2724 WALK.
- Scope: LOCAL-STAGING-ONLY. No GitHub push, no PR, no work-clone git changes, no src/assets changes, no repo writes, no deletions, no overwrites. Every file written is new with a 2723/guard2723-distinct name. wiring-manifest.json untouched.

## Duplicate guard
- Before any write, `ls` for BATCH-2723* in lane home, goal hidden_files, /tmp, and home root ~/ : no match in any of the four locations (all "No such file or directory").
- Re-checked immediately before writing this land file: still no BATCH-2723* in any of the four locations.
- Lane-home BATCH counts before: BATCH-*.md = 2592; BATCH-*-SUMMARY.md = 2587; BATCH-*-LAND-SUMMARY.md = 176.

## Gate probes
- hidden_files/parent-probe-2723-guard2723a.txt: create rc=0, append1 rc=0, append2 rc=0; size 88 B; md5 d0e1086400bb81fc0332005e0370c5a8; tail verified (3 lines: line1, append1, append2). Mtime 2026-11-28 07:46:52 UTC.
- /tmp/parent-probe-2723-guard2723b.txt: create rc=0, append1 rc=0, append2 rc=0; size 88 B; md5 81a54cac49d044ebaaf188f8c7961a88; tail verified (3 lines). Mtime 2026-11-28 07:46:52 UTC.
- hidden_files/parent-bulk-2723-guard2723.txt: 5,500 B bulk, rc=0; md5 23350b3ee6f02028c2d68babc7aa78b9. Mtime 2026-11-28 07:46:52 UTC.
- All appends used printf '%s\n' with text as argument. No EDQUOT or other failure.

## Previous-batch verification (firsthand stat/md5sum/wc, not re-landed)
- BATCH-2722-DANCE-LAND-SUMMARY.md: size 9057 B, md5 67f5b3d60a3db02f17448762b2303a00, 88 lines, mtime 2026-11-28 07:43:14 UTC.
- BATCH-2721-RUN-LAND-SUMMARY.md: size 8961 B, md5 ad99b5cbc065a9a419efd3e6ec7ab444, 97 lines, mtime 2026-11-28 07:38:19 UTC.
- BATCH-2719-GUARD-LAND-SUMMARY.md (previous GUARD): size 9633 B, md5 fe504eb5298273e729966177f3d720cd, 93 lines, mtime 2026-11-28 07:28:20 UTC.

## Upstream re-verification (fresh fetch this run)
- GitHub access proven first: `python3 ~/workspace/custom-connectors/custom.github-api/bin/github_api.py me` returned login mhvnsnt, rc=0.
- New file fetch_upstream_2723_land.py created in lane home, adapted from fetch_upstream_2722_land.py (same 6 candidate dirs, same custom.github-api route via dynamic_credentials add_surrogate_to_request, api.github.com only, no redirects; docstring updated to 2723 GUARD; dest wh_batch2723_worker_fresh_upstream.json in hidden_files). Its md5: ea5bc0f89dc1c53c8cdd06476664d006.
- Run fresh: rc=0. Output hidden_files/wh_batch2723_worker_fresh_upstream.json: size 9200 B, md5 624099ffcbf609e540dd7239aad7c87d, mtime 2026-11-28 07:47:10 UTC.
- Per-dir counts (6 dirs, 62 entries total): mhvnsnt/AshLane-prototype/public/motion/ual = 5; mhvnsnt/cape-jones/3d-assets/animation/mocap-cmu = 15; mhvnsnt/cape-jones/3d-assets/animation/mocap-sit = 2; mhvnsnt/western-heart/anims/show/cape-jones = 13; mhvnsnt/western-heart/assets/free-pull-1/cmu-mocap/fighting = 16; mhvnsnt/western-heart/game/assets/anim/oss/community = 11.
- Byte-diff vs 2722 baseline wh_batch2722_worker_fresh_upstream.json (9200 B, md5 624099ffcbf609e540dd7239aad7c87d): cmp rc=0 (identical). Changed entries: 0/62 = 0 percent changed.
- Main heads as observed by this fetch: mhvnsnt/western-heart main = 54cf05f4e1ecdbaf76aad15b01f2139627a2ee8a (2026-11-27T22:08:24Z, "Merge pull request #1868 ..."); mhvnsnt/Mochiichao-Diamond-Version-2d-fresh-start main = 2f544714362d992a42947d9c76692859148ce281 (2026-11-27T16:06:59Z, "Merge pull request #431 ...").
- Pages: curl of https://mhvnsnt.github.io/Mochiichao-Diamond-Version-2d-fresh-start/ saved to /tmp/pages2723-guard2723.html: HTTP 404, size 9115 B, md5 1eb970ce5a18bec7165f016df8238566. Pages 404 is NOT a pass — recorded plainly.

## Manifest + loader
- wiring-manifest.json (lane home, read-only, not edited): size 158555 B, md5 5fea771be977af36996052af5091355d, 3310 lines, mtime 2026-11-24 06:12:26 UTC.
- INVENTORY.md (read-only, not edited): size 64015 B, md5 a34f1491b0711723af27593d4d720659, 414 lines, mtime 2026-11-21 19:09:55 UTC.
- From the manifest as read in this session: clips wired = 128; distinct actions in clips = 88; action vocabulary count = 84 entries; verification mix: verified-direct-preview = 111, partial-direct-preview = 5, verified-joint-render = 10, verified-fk-stick-render = 2 (total 128); staged missing = 0; previews missing = 0; previews_rendered = 209; files_pulled = 58; total_bytes = 115629453; pending_actions = 3.
- Retarget: retarget_status = pending for 128/128 clips; retargeted = 0/128 = 0 percent done. Retarget-pending creatures: dorowani NOT wired, gabu NOT wired (both pending rigging-coordinator skeleton confirmation).
- Wiring completeness: 128 clips wired for human-player + human-npc; loader resolves 88/88 actions per slot (see below).
- pending_not_wired (3, with reasons as documented):
  1. intro — source assets/free-pull-1/cmu-mocap/fighting/13_17.bvh. Reason: no intro-distinct segment found; 13_17 sampled at frames 100/500/3236/4780 shows stance/guard/punch only, no bow/walk-in/taunt; Quaternius Punch_Enter is a guard entry, Sitting_Enter/Spell_Simple_Enter are sit/cast transitions; UAL2 Idle_Rail_Call is a call gesture; cape-jones long-tail set shows no intro; batch 8 full-frame proof over all 4,841 frames found hands below head in every 100-frame window, stable hip height, no walk-in stepping. No segment invented.
  2. attack-kick (from 143_24) — source assets/free-pull-1/cmu-mocap/fighting/143_24.bvh. Reason: 143_24 is wired as attack-knee (frame 295), not a kick; left-leg peak is a knee raise (foot 15.8 units, knee ~85 deg), right-leg event at 621 is a low extended leg in a leaning pose; batch 8 full-frame proof over all 1,006 frames found no frame combining high foot + extended leg. No kick clip claimed from this take.
  3. A_TPose — source assets/free-pull-1/quaternius/gltf-animations/glTF/AnimationLibrary_Godot_Standard.gltf. Reason: A_TPose is a bind pose, not a clip; never wired as an action.
- Loader check: new file wh_batch2723_land_loader_check.mts created in lane home (adapted from wh_batch2722_land_loader_check.mts; md5 eafc223caa7a681966594c957a65457a), run with Node against wiring-loader.ts (md5 e0f9940cc2ec8c0958dcc8f4378d37a9): rc=0. Log wh_batch2723_land_loader_check.log: size 5172 B, md5 848f6b673187b89c8b9a2726c7e13fda.
- Loader sweep results: clips = 128; human-player actions resolved 88/88; human-npc actions resolved 88/88.
- Guard resolutions (exactly as loader gives them):
  - guard => cmu-guard-13-17 | 13_17 (Boxing) TRIMMED guard hold | frames 3176-3296 TRIM (preview 3236) | verified-direct-preview | previews/b2-guard-1317-3236.png
  - guard-sword => ual2-guard-sword | Sword_Block | frames 0-29 | verified-direct-preview | previews/b4-ual2-Sword_Block.png
- Pending resolutions (exactly as loader gives them):
  - intro => null (pendingReason: no intro-distinct segment; full text in log)
  - attack-kick (from 143_24) => null (pendingReason: wired as attack-knee, no clean kick apex; full text in log)
  - A_TPose => null (pendingReason: bind pose, not a clip)
- No segment invented.

## Eye-check GUARD family (firsthand, no new previews rendered)
Each preview below was viewed with the read tool in this session and described from what was seen. Dimensions measured 640x640 for all three.
1. previews/b2-guard-1317-3236.png — size 343278 B, md5 572dbcce1e9e95ced921fd38a9800822, 640x640. What I see: a gray stick-figure skeleton on a gray floor against a dark background, legs in a wide staggered stance, both arms bent with forearms raised up in front of the upper body — reads as a held boxing guard. PASS.
2. previews/b3-quat-Punch_Enter.png — size 380967 B, md5 6300c69db666290eca34df1d2aceaf60, 640x640. What I see: a gold mannequin with both white-gloved fists held up tight in front of the face, elbows tucked, legs in a stepping stance — reads as entering a fighting guard. PASS.
3. previews/b4-ual2-Sword_Block.png — size 390012 B, md5 808c2ceb8b5c385dcfcf5b7d5c44119b, 640x640. What I see: a gold mannequin in a low stance with knees bent, right arm reaching forward-down with a clenched fist, left arm back — reads as a sword-block stance; no sword prop is visible, guard arm pose only. PASS.
- Eye-check result: 3/3 = 100 percent pass.

## GUARD mapping (from wiring-manifest.json as read in this session)
- guard => cmu-guard-13-17 | 13_17 (Boxing) TRIMMED guard hold | source mhvnsnt/western-heart assets/free-pull-1/cmu-mocap/fighting/13_17.bvh (staged staging/assets/free-pull-1/cmu-mocap/fighting/13_17.bvh, BVH) | frames 3176-3296 TRIM (preview 3236) | verified-direct-preview | previews/b2-guard-1317-3236.png | WARNING: TRIM, NOT WHOLE FILE — low-motion window 3176-3296 only; the whole 13_17 file is a boxing sequence and must NOT be used as guard.
- guard => quat-guard-enter | Punch_Enter | source mhvnsnt/western-heart assets/free-pull-1/quaternius/gltf-animations/glTF/AnimationLibrary_Godot_Standard.gltf (staged staging/assets/free-pull-1/quaternius/gltf-animations/glTF/AnimationLibrary_Godot_Standard.gltf, glTF) | frames 0-20 | verified-direct-preview | previews/b3-quat-Punch_Enter.png | NOTE: guard ENTRY, not a held guard (held guard is cmu-guard-13-17) and NOT a prefight intro; glTF-mirror-only clip (UAL1 FBX has no Punch_Enter take). Loader resolves guard to cmu-guard-13-17 first.
- guard-sword => ual2-guard-sword | Sword_Block | source mhvnsnt/AshLane-prototype public/motion/ual/UAL2_Standard.glb (staged staging-ual2/public/motion/ual/UAL2_Standard.glb, GLB) | frames 0-29 | verified-direct-preview | previews/b4-ual2-Sword_Block.png | NOTE: sword prop absent; guard arm pose only.
- All three guard-family clips: retarget_status = pending.

## System state
- Boot btime from /proc/stat: 1795851032.
- Disk: /home/hatch 150G total, 113G used, 36G avail, 76 percent used; /tmp tmpfs 512M total, 8.6M used, 504M avail, 2 percent used.
- Pages HTTP code from this run's curl: 404 (NOT a pass).

## Guardrails kept
- Local-staging-only. No GitHub push, no PR, no work-clone git changes, no src/assets changes, no repo writes, no deletions, no overwrites.
- wiring-manifest.json untouched (read-only this run; md5 5fea771be977af36996052af5091355d unchanged as measured).
- Anything Tekken-derived or of unclear origin stays local-only and was not staged for push; nothing was staged for push in this run.
- New files pulled count: 0 (upstream re-fetch is a read-only listing; no new upstream files pulled into staging this run).
- New files created in this run (all new, none overwriting):
  1. ~/workspace/goals/mochiichao-fresh-start-repo/hidden_files/parent-probe-2723-guard2723a.txt (88 B)
  2. /tmp/parent-probe-2723-guard2723b.txt (88 B)
  3. ~/workspace/goals/mochiichao-fresh-start-repo/hidden_files/parent-bulk-2723-guard2723.txt (5500 B)
  4. ~/workspace/mochiichao-work/western-heart-anims/fetch_upstream_2723_land.py (2543 B)
  5. ~/workspace/goals/mochiichao-fresh-start-repo/hidden_files/wh_batch2723_worker_fresh_upstream.json (9200 B)
  6. /tmp/pages2723-guard2723.html (9115 B)
  7. ~/workspace/mochiichao-work/western-heart-anims/wh_batch2723_land_loader_check.mts
  8. ~/workspace/mochiichao-work/western-heart-anims/wh_batch2723_land_loader_check.log (5172 B)
  9. ~/workspace/mochiichao-work/western-heart-anims/BATCH-2723-GUARD-LAND-SUMMARY.md (this file)

## Next
- Next batch in rotation: 2724 WALK.
- Owed (with counts/percents, as measured this run):
  - Retarget to creatures: 0/128 = 0 percent done (128/128 pending; dorowani NOT wired, gabu NOT wired).
  - Pending unwired actions: 3 remaining (intro, attack-kick from 143_24, A_TPose) — 0/3 = 0 percent resolved; no segment invented for any of them.
  - Pages deploy: HTTP 404 — 0/1 = 0 percent (not a pass).
  - Upstream drift this run: 0/62 = 0 percent changed (no new upstream work owed from this fetch).

## Self-verification (appended after first write)
- First-write size/md5/lines: 12353 B, md5 2e638c1535d141780908caa5051ccc7f, 98 lines (measured firsthand in this session before this append).
- BATCH counts before: BATCH-*.md = 2592, BATCH-*-LAND-SUMMARY.md = 176. After first write: BATCH-*.md = 2593, BATCH-*-LAND-SUMMARY.md = 177 (+1 each, this file).
- Final on-disk size/md5/lines are reported in the worker result after this append (re-measured post-append).
