# BATCH-2844 SIT LAND SUMMARY

- Verdict: LANDED (local staging only)
- Scope: local-staging-only verification. NO GitHub push, NO PR, NO repo writes, NO git commits, NO deletions, NO overwrites. Manifest/INVENTORY/loader READ-ONLY. No held confirmation items decided. CMU/open or Quaternius CC0 motion only. Playable/deployable NOT claimed.
- Rotation: 2843 GUARD -> 2844 SIT -> next (next batch in rotation per parent dispatch)
- Worker series: run0240
- Date: 2026-12-05 02:35 CST autonomous-continue run

## Duplicate guard (before any 2844 write)
- ls lane home BATCH-2844*: No such file or directory
- ls hidden files *batch2844*: No such file or directory
- Counts before: BATCH-*.md 2728, *-LAND-SUMMARY.md 297, maxdepth-1 files 4302, recursive files 5392
- Result: no duplicate, proceed

## Gate probes (series run0240)
- date -u: Sat Dec  5 08:36:41 UTC 2026
- btime: 1796456537 (from /proc/stat)
- df: /dev/mapper/rv 150G 112G used 37G avail 76% /home/hatch; tmpfs 512M 22M used 491M avail 5% /tmp
- probe-a hidden_files/batch2844-run0240-probe-a.txt: create+append rc=0, 42 B, md5 e31fccd9d34189579884df2da32e51fb, read-back ok
- probe-b lane home batch2844-run0240-probe-b.txt: create+append rc=0, 42 B, md5 6fa7034457b016baad75bd11b086d79c, read-back ok
- probe-c /tmp/batch2844-run0240-probe-c.txt: create+append rc=0, 42 B, md5 f7c1beb3d0bc201ca5decf774b4c7bb6, read-back ok
- probe-d ~/batch2844-run0240-probe-d.txt: create+append rc=0, 42 B, md5 87697cf4163de81ffe80c2e54f2c6490, read-back ok
- bulk hidden_files/batch2844-run0240-bulk.txt: 5500 B, md5 aea4136523edd9484b1cd6bf5f95a022, rc=0
- All writes FULL-OK, no EDQUOT

## Previous-batch verification firsthand
- BATCH-2843-GUARD-LAND-SUMMARY.md: 7654 B, 82 lines, md5 6bd713d9257ac140db487fe0e45be0e7
- wiring-manifest.json: 158555 B, 3310 lines, md5 5fea771be977af36996052af5091355d — matches value stated inside BATCH-2843 (158555 B, md5 5fea771be977af36996052af5091355d)
- INVENTORY.md: 64015 B, 414 lines, md5 a34f1491b0711723af27593d4d720659 — matches BATCH-2843 (64015 B, md5 a34f1491b0711723af27593d4d720659)
- wiring-loader.ts: 10850 B, 258 lines, md5 e0f9940cc2ec8c0958dcc8f4378d37a9 — matches BATCH-2843 (10850 B, md5 e0f9940cc2ec8c0958dcc8f4378d37a9)
- Manifest/INVENTORY/loader unchanged since 2843, verified firsthand in this session

## SIT family re-derived from wiring-manifest.json firsthand
- Total clips: 128
- Distinct actions: 88
- Strict action 'sit' clip count: 3
- Retarget pending manifest-wide: 128/128 = 100% pending (0 retargeted)

### Sit clips
- index 4: quat-sit | Sitting_Idle_Loop | frames 0-40 | previews/sit.png (391031 B on disk) | verified-direct-preview | [human-player, human-npc] | retarget_status pending, target WH-Canonical-22 | staged staging/assets/free-pull-1/quaternius/gltf-animations/glTF/AnimationLibrary_Godot_Standard.gltf, 2459987 B (matches manifest bytes), glTF, CC0 1.0 (Quaternius Universal Animation Library, free standard set). Notes: "Seated, knees bent, hands on thighs."
- index 119: cj-sit-13-05 | 13_05 (cape-jones motion) | frames 1-4404 | previews/b5-sit-1305-2501-side.png (332815 B on disk) | verified-direct-preview | [human-player, human-npc] | retarget_status pending, target WH-Canonical-22 | staged staging-cape-jones/3d-assets/animation/mocap-cmu/13_05.bvh, 3335785 B (matches manifest bytes), BVH, CMU Graphics Lab (free for commercial use per INVENTORY.md, NSF EIA-0196217 credit). Notes: "MOTION ONLY from cape-jones; baked sit_idle.glb never pulled (RESTRICTED). Seated hold at Blender frame 2501 (side): hips low (~10 units vs ~18.5 standing), thigh horizontal, shin down, foot forward. The take is sit/stand cycles (seated holds ~600-1100 and ~2200+, standing between), so the clip needs a trim to the seated hold before single-pose use; first seated hold at frame 801 also rendered (previews/b5-sit-1305-801-side.png). INDEX.json sit_idle <- 13_05.bvh."
- index 121: cj-sit-stand-13-29 | 13_29 (cape-jones motion) | frames 1-4593 | previews/b5-sitstand-1329-3951-side.png (336342 B on disk) | verified-direct-preview | [human-player, human-npc] | retarget_status pending, target WH-Canonical-22 | staged staging-cape-jones/3d-assets/animation/mocap-cmu/13_29.bvh, 3450144 B (matches manifest bytes), BVH, CMU Graphics Lab (free for commercial use per INVENTORY.md, NSF EIA-0196217 credit). Notes: "MOTION ONLY from cape-jones; baked sit_stand.glb never pulled (RESTRICTED). Seated hold at Blender frame 3951 (side): hips low (~9.3 in the 3900-4000 FK window vs ~18.5 standing), thigh horizontal forward, legs folded. CORRECTION TO THE FIRST PROBE: frames 150/2297 read as standing because this take stays standing for its first ~3800 frames and only sits near the end (sit ~3900-4000, stand ~4100, sit ~4300-4400, stand ~4500); the 4001 frame is the tail of the first sit (already rising), not the hold. Second seated hold at frame 4351 also rendered (previews/b5-sitstand-1329-4351-side.png). The take is sit/stand cycles, so the clip needs a trim to a seated hold before single-pose use. INDEX.json sit_stand <- 13_29.bvh."
- All 3 preview files exist on disk, all 3 staged files exist with manifest-matching size

## Loader check
- Script: hidden_files/wh_batch2844_run0240_loader_check.mjs (1908 B, md5 aebe196b29dbc1215467d39959c4c5e4); log: wh_batch2844_run0240_loader_check.log (2027 B, md5 02e71bf9a1d579d78854f5a488a01f62). Run with node rc=0. Replicates wiring-loader.ts playClip ranking (verified-direct-preview first, then joint-render, partial, family-verified, not-visually-verified, fk-stick-render).
- Total clips 128, distinct actions 88
- human-player resolve 88/88 = 100%
- human-npc resolve 88/88 = 100%
- sit first-resolved per slot: human-player -> quat-sit (Sitting_Idle_Loop, verified-direct-preview); human-npc -> quat-sit (same)
- Exhaustive sit clip list: 3 clips (quat-sit index 4, cj-sit-13-05 index 119, cj-sit-stand-13-29 index 121) — see SIT family above
- pending_not_wired entries (3, all resolve null with reason): intro (null), attack-kick (from 143_24) (null), A_TPose (null)
- Retarget pending count: 128

## SIT eye-check firsthand (muse.read on each preview PNG)
- previews/sit.png (391031 B): orange mannequin seated on grey plane, knees bent, shins down, both large white hands resting on thighs, upright torso. Matches manifest note "Seated, knees bent, hands on thighs." PASS
- previews/b5-sit-1305-2501-side.png (332815 B): grey stick figure side view, hips low near ground plane, one thigh horizontal, shin vertical down, foot forward, torso upright. Matches manifest note hips low, thigh horizontal, shin down, foot forward. PASS
- previews/b5-sitstand-1329-3951-side.png (336342 B): grey stick figure side view, hips low, thigh horizontal forward, legs folded, torso leaning slightly. Matches manifest note hips low, thigh horizontal forward, legs folded. PASS
- Eye-check result: 3/3 = 100% PASS

## Upstream via GitHub API helper
- main: sha 4d43886e6b0122c8160409a41c6a2b096ec63fed, message "Merge pull request #432 from mhvnsnt/docs/workshop-studio-system\n\nDocs: workshop/studio system (7 docs)", date 2026-12-05T02:59:21Z. Raw: hidden_files/wh_batch2844_run0240_upstream_main.json (58013 B)
- pulls open per_page=100: count 14, numbers [429, 428, 312, 58, 57, 56, 55, 54, 53, 52, 51, 49, 48, 47]. Raw: hidden_files/wh_batch2844_run0240_upstream_pulls.json (280069 B)
- branches/gh-pages: absent (404 Branch not found). Raw: hidden_files/wh_batch2844_run0240_upstream_ghpages.json (166 B)
- No rate limit observed in this run; .err files empty

## Pages check
- curl -sI https://mhvnsnt.github.io/Mochiichao-Diamond-Version-2d-fresh-start/ — HTTP/1.1 404 Not Found

## Owed items with percentages + counts
- Retarget: 0/128 = 0% done (128 pending, target WH-Canonical-22)
- pending_not_wired: 3 entries unresolved (intro, attack-kick (from 143_24), A_TPose) — 0/3 = 0% wired, by design with reasons in manifest
- Pages: 404, gh-pages branch absent — 0/1 = 0% live
- PR #428: open (pending Mars) — 0/1 merged
- PR #429: open (pending Mars) — 0/1 merged
- Loader resolve: 88/88 = 100% per slot (human-player, human-npc)
- Eye-check: 3/3 = 100%

## Counts after
- BATCH-*.md: 2728 before -> 2729 after (+1)
- *-LAND-SUMMARY.md: 297 before -> 298 after (+1)
- Lane maxdepth-1 files: 4302 before, +2 in lane home from this run (probe-b + this land file) plus any other lane writes in this session counted firsthand below in verification
- Recursive files: 5392 before

