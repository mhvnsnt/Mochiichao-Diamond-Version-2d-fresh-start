# Western Heart animation inventory — STAGE 1 (inventory only)

- **Date:** 2026-10-25 (CDT). **Repo:** `mhvnsnt/western-heart` (public).
- **Repo description (GitHub API, verified):** “WESTERN HEART — Chimera-built fighting game. Tekken 7 base + Tekken 3 legacy + Eastern Mind soul + wrestling systems.”
- **Repo size (GitHub API):** 10,821,369 KB (~10.8 GB), default branch `main`.
- **Method:** Contents API walk, directory by directory — NO clone, NO recursive tree dump, NO GLB binary downloaded in this stage. Small JSON/MD/YAML index, manifest, license, skeleton and workflow files (a few KB each) were downloaded and read for provenance. All sizes below are the Contents API `size` field (bytes).
- **Raw records:** `wh-walk.json` (broad walk, 2,350 dirs), `wh-targeted.json` (targeted animation-subtree sweep, 185 dirs), `wh-merged.json` (deduplicated merge). `walk_wh.py` / `walk_wh_targeted.py` are the scripts used.

## Status rules (applied to every row)

- **CANDIDATE** = a clear original or open-licensed origin is stated in the repo itself (LICENSE file, README, manifest, or file header) — safe to consider for Stage 2 wiring into the public Mochiichao repo, subject to the note in its row.
- **RESTRICTED** = Tekken-derived, other-commercial-game-derived, Mixamo-account-holder-only, anime/commercial-character, or origin unstated/unknown. Local reference only, NEVER for the public repo. Unknown origin defaults to RESTRICTED.
- **RESTRICTED (motion: candidate)** = the baked file itself is bound to a Tekken-derived rig and stays RESTRICTED, but its *motion data* has a stated open origin (CMU) and could be re-retargeted onto an original rig in Stage 2 — that re-retarget is new work, not a pull of the file.
- The repo description's “Tekken 7 base + Tekken 3 legacy” is treated as a provenance FLAG, not proof about any single file: each row's provenance is what the repo itself states for that file or its directory.

## Coverage caveats — read before using the counts

- The broad walk visited 2,350 directories and was then stopped (it was crawling thousands of texture/model subtrees). A second targeted sweep then listed EVERY animation-relevant subtree completely: `anims/`, `assets/anim/`, `assets/free-pull-1/`, `assets/poses/`, `game/assets/anim/`, `game/assets/models/`, `lab/`, `moveset-library/`, `tools/anim*`, `tools/retarget`, `tools/auto_rig`, `tools/unirig`, `tools/gltfpack`, `tools/asset-pipeline`, `tools/dxmmii-poser`, `teardown/*/animations`, `teardown/tekken6/models` (skeleton GLBs), `teardown/wwf-no-mercy/animations`, `teardown/wmxix/animations`, `teardown/urban-reign/animations`, `docs/anim/`, `customization/templates/`, and roster intake/rig subdirs. Animation coverage is complete; non-animation texture/stage/part subtrees are only partially listed and are out of scope here.
- **5 walker errors, all the same cause (space in a directory name, un-encoded URL) — 4 fully resolved by a quoted retry:** `roster/mina-ashido/intake/Mina Ashido rigify/` (Mina Ashido rigify.blend 7,396,031 + .blend1 backup + `Mina textures/` dir), `roster/miruko/intake/miruko IK/` (mirkoIK.blend 6,310,244 + `textures/` dir), `roster/tsuyu-asui/intake/Tsuyu Asui IK/` (Tsuyu Asui IK.blend 14,248,117 + .blend1 backup + `textures/` dir), `teardown/wwf-no-mercy/re-docs/assets/3d Assets/` (contains only an `environments/` subdir, not descended — a texture dir, not animation). The targeted sweep itself returned **0 errors**.
- **One count discrepancy, stated plainly:** `moveset-library/animations/README.md` says the WWF No Mercy set holds 5,787 clips, but only **1,000** `.npy` files exist under `teardown/wwf-no-mercy/animations/clips/` (plus `manifest.json` + `FORMAT.md`). 5,787 is the README's clip claim, not a file count found here — do not report 5,787 files.
- **One stale index, stated plainly:** `anims/show/INDEX.json` lists every character's `baked` array as empty, including cape-jones — yet 12 cape-jones GLBs exist on disk. The index predates the bakes. Also `INDEX.json` describes `guard_stance`/`prefight_intro` as “fight-derived slots”, while the newer `anims/show/cape-jones/SOURCES.md` (2026-10-23) says both come from CMU take 13_17. SOURCES.md is the more specific record and is used below.
- **One gap, stated plainly:** the cape-jones walk/run/idle BVH sources named in `INDEX.json` (02_01, 07_01, 02_03, 140_06, 140_07, 13_05, 13_01, 13_29, 18_08, 13_26, 13_14, 18_10, 13_09, 113_15) live in the separate `mhvnsnt/cape-jones` repo (`3d-assets/animation/mocap-cmu/`), NOT in western-heart. Western-heart itself holds only the 16 fighting BVHs below. Stage 2 must pull those takes from cape-jones or re-derive them; they are not counted as western-heart files.

---

## 1. Western-heart animation paths

### 1A. Show clips — `anims/show/cape-jones/` (the only baked show set; all 12 verified)

Provenance (read from `anims/show/cape-jones/SOURCES.md`, 2026-10-23): motion retargeted from CMU mocap with `tools/anim-retarget/retarget_rot.py` + `bone_maps/cmu_to_wh.json` at 30 fps (CMU 120 fps, step 4), onto the rig of `game/assets/models/cyborg-x.glb`, which SOURCES.md itself calls a “T7 Alisa SFM port, 160 joints”. License note in the same file: “CMU Graphics Lab Motion Capture Database (mocap.cs.cmu.edu). Free to use, including commercially” with the NSF EIA-0196217 credit line. So: **motion = CMU (open), baked file = Tekken-derived rig → every row below is RESTRICTED (motion: candidate).** Slots `sit_couch` and `victory_pose` from `INDEX.json` have NO baked GLB here.

| path | type | size (bytes) | provenance | status |
|---|---|---|---|---|
| `anims/show/cape-jones/idle.glb` | GLB clip | 211,380 | CMU 140_06 (per SOURCES.md; INDEX.json also lists 140_07); baked onto T7-Alisa-derived cyborg-x rig | RESTRICTED (motion: candidate) |
| `anims/show/cape-jones/walk.glb` | GLB clip | 191,628 | CMU 02_01 (cape-jones repo, not in WH); baked onto T7-Alisa-derived cyborg-x rig | RESTRICTED (motion: candidate) |
| `anims/show/cape-jones/run.glb` | GLB clip | 177,432 | CMU 02_03 (cape-jones repo, not in WH); baked onto T7-Alisa-derived cyborg-x rig | RESTRICTED (motion: candidate) |
| `anims/show/cape-jones/guard_stance.glb` | GLB clip | 211,388 | CMU 13_17 per SOURCES.md (INDEX.json calls it fight-derived); baked onto T7-Alisa-derived cyborg-x rig | RESTRICTED (motion: candidate) |
| `anims/show/cape-jones/prefight_intro.glb` | GLB clip | 211,388 | CMU 13_17 per SOURCES.md (INDEX.json calls it fight-derived); baked onto T7-Alisa-derived cyborg-x rig | RESTRICTED (motion: candidate) |
| `anims/show/cape-jones/react_anger.glb` | GLB clip | 211,384 | CMU 18_10; baked onto T7-Alisa-derived cyborg-x rig | RESTRICTED (motion: candidate) |
| `anims/show/cape-jones/react_laugh.glb` | GLB clip | 211,384 | CMU 13_14; baked onto T7-Alisa-derived cyborg-x rig | RESTRICTED (motion: candidate) |
| `anims/show/cape-jones/talk_gesture.glb` | GLB clip | 211,388 | CMU 18_08; baked onto T7-Alisa-derived cyborg-x rig | RESTRICTED (motion: candidate) |
| `anims/show/cape-jones/wave.glb` | GLB clip | 211,380 | CMU 13_26; baked onto T7-Alisa-derived cyborg-x rig | RESTRICTED (motion: candidate) |
| `anims/show/cape-jones/sit_idle.glb` | GLB clip | 211,384 | CMU 13_05; baked onto T7-Alisa-derived cyborg-x rig | RESTRICTED (motion: candidate) |
| `anims/show/cape-jones/sit_stand.glb` | GLB clip | 213,168 | CMU 13_01 (SOURCES.md; INDEX.json also lists 13_29); baked onto T7-Alisa-derived cyborg-x rig | RESTRICTED (motion: candidate) |
| `anims/show/cape-jones/drink.glb` | GLB clip | 201,892 | CMU 13_09; baked onto T7-Alisa-derived cyborg-x rig | RESTRICTED (motion: candidate) |

`anims/show/` also holds `INDEX.json` (4,928), `CLIP-INDEX.json` (1,949) and `README.md` (681) — see §1F. `INDEX.json` names 34 character dirs under `anims/show/<char>/` (armor-king, awa-pop, baek, burger, charger, demonio, diablo, dxmmii, kinpo, koreshi, kronos, michiko, mina-ashido, miruko, pantera, parvati, phantom, purplerain, rahkasa, ryuji-rock, sakura, sam-ur-a1, silvertongue, skull, slice, thor, tsuyu-asui, vainabel, vixen, waterfall, zangief, zen, zui, cape-jones) but **only cape-jones has baked files**; the other 33 dirs do not exist as listed content (no files found). `CLIP-INDEX.json` defines 6 scenes (portal_01_couch, portal_02_pull_in, portal_03_arrival, prefight_generic, heart_mind_01, return_home), all `status=planned`.

### 1B. CMU mocap fighting BVHs — `assets/free-pull-1/cmu-mocap/fighting/` (16 files, all CANDIDATE)

Provenance: `assets/free-pull-1/INVENTORY.md` (2026-10-13, “Free Asset Pull #1”, 126 MB total): “CMU Mocap Fighting Clips (36 MB) … free for research/commercial per CMU terms”, sourced from the CMU database mirror. Same 16 IDs as the `docs`-side animation pipeline doc (Quaternius + CMU → Tekken retarget plan). These are the raw motion sources — the cleanest Stage 2 pull after Quaternius.

| path | type | size (bytes) | provenance | status |
|---|---|---|---|---|
| `assets/free-pull-1/cmu-mocap/fighting/13_17.bvh` | BVH mocap | 3,675,245 | CMU mocap, free for commercial use per repo INVENTORY.md; Boxing; also cape-jones guard/prefight source | CANDIDATE |
| `assets/free-pull-1/cmu-mocap/fighting/14_01.bvh` | BVH mocap | 4,227,101 | CMU mocap, free for commercial use per repo INVENTORY.md; Boxing | CANDIDATE |
| `assets/free-pull-1/cmu-mocap/fighting/17_10.bvh` | BVH mocap | 2,106,429 | CMU mocap, free for commercial use per repo INVENTORY.md; Boxing | CANDIDATE |
| `assets/free-pull-1/cmu-mocap/fighting/143_23.bvh` | BVH mocap | 621,290 | CMU mocap, free for commercial use per repo INVENTORY.md; Punching / kicking | CANDIDATE |
| `assets/free-pull-1/cmu-mocap/fighting/143_24.bvh` | BVH mocap | 761,432 | CMU mocap, free for commercial use per repo INVENTORY.md; Punching / kicking | CANDIDATE |
| `assets/free-pull-1/cmu-mocap/fighting/144_20.bvh` | BVH mocap | 1,717,048 | CMU mocap, free for commercial use per repo INVENTORY.md; Punch sequence | CANDIDATE |
| `assets/free-pull-1/cmu-mocap/fighting/144_13.bvh` | BVH mocap | 1,480,910 | CMU mocap, free for commercial use per repo INVENTORY.md; Punch sequence | CANDIDATE |
| `assets/free-pull-1/cmu-mocap/fighting/144_05.bvh` | BVH mocap | 2,115,639 | CMU mocap, free for commercial use per repo INVENTORY.md; Front kick | CANDIDATE |
| `assets/free-pull-1/cmu-mocap/fighting/144_09.bvh` | BVH mocap | 2,572,011 | CMU mocap, free for commercial use per repo INVENTORY.md; Front kick | CANDIDATE |
| `assets/free-pull-1/cmu-mocap/fighting/144_07.bvh` | BVH mocap | 1,850,576 | CMU mocap, free for commercial use per repo INVENTORY.md; Block | CANDIDATE |
| `assets/free-pull-1/cmu-mocap/fighting/144_26.bvh` | BVH mocap | 2,512,737 | CMU mocap, free for commercial use per repo INVENTORY.md; Block | CANDIDATE |
| `assets/free-pull-1/cmu-mocap/fighting/135_04.bvh` | BVH mocap | 994,158 | CMU mocap, free for commercial use per repo INVENTORY.md; Karate (mae-geri) | CANDIDATE |
| `assets/free-pull-1/cmu-mocap/fighting/135_07.bvh` | BVH mocap | 1,119,538 | CMU mocap, free for commercial use per repo INVENTORY.md; Karate (mawashi-geri) | CANDIDATE |
| `assets/free-pull-1/cmu-mocap/fighting/135_09.bvh` | BVH mocap | 1,629,354 | CMU mocap, free for commercial use per repo INVENTORY.md; Karate (oi-zuki) | CANDIDATE |
| `assets/free-pull-1/cmu-mocap/fighting/135_11.bvh` | BVH mocap | 1,874,229 | CMU mocap, free for commercial use per repo INVENTORY.md; Karate (yoko-geri) | CANDIDATE |
| `assets/free-pull-1/cmu-mocap/fighting/86_06.bvh` | BVH mocap | 7,537,985 | CMU mocap, free for commercial use per repo INVENTORY.md; Kicking / punching / knee (largest file) | CANDIDATE |

### 1C. Quaternius Universal Animation Library — CC0 (all CANDIDATE)

Provenance: CC0 1.0 LICENSE files in-repo (`assets/free-pull-1/quaternius/animations/LICENSE` and `.../gltf-animations/LICENSE`, both 7,048 bytes), the glTF README (“standard FREE version … licensed under CC0 1.0”, itch.io 2025-06-10 distribution), the free-pull INVENTORY.md (“Quaternius Animation Libraries (39 MB) … CC0, no signup … Mixamo-compatible rig”), and `moveset-library/animations/UAL-CC0.json` (“Quaternius Universal Animation Library, free standard set, CC0”, 86 clips: UAL1 43 locomotion/barehand/reactions + UAL2 43 melee/weapon). UAL-CC0.json notes the UAL GLBs themselves live in the owner's AshLane-prototype repo and are fetched at build time, not copied into WH — the WH copies below are the ones actually in this repo.

| path | type | size (bytes) | provenance | status |
|---|---|---|---|---|
| `assets/free-pull-1/quaternius/animations/UAL1_Standard.fbx` | FBX clip library | 24,908,124 | Quaternius UAL1 Standard, CC0; 65-joint rig, Mixamo-compatible | CANDIDATE |
| `assets/free-pull-1/quaternius/gltf-animations/glTF/AnimationLibrary_Godot_Standard.gltf` | glTF clip library | 2,459,987 | Quaternius UAL glTF mirror, CC0 (Godot Standard) | CANDIDATE |
| `assets/free-pull-1/quaternius/gltf-animations/glTF/AnimationLibrary_Godot_Standard.bin` | glTF binary | 1,587,224 | Companion .bin for the glTF above, CC0 | CANDIDATE |
| `assets/free-pull-1/quaternius/animations/LICENSE` | License text | 7,048 | CC0 1.0 legal code | CANDIDATE |
| `assets/free-pull-1/quaternius/gltf-animations/LICENSE` | License text | 7,048 | CC0 1.0 legal code | CANDIDATE |
| `assets/free-pull-1/quaternius/gltf-animations/README.md` | README | 1,051 | States CC0 + itch.io free distribution | CANDIDATE |
| `assets/free-pull-1/quaternius/animations/README.md` | README | 108 | Points to quaternius.com UAL page | CANDIDATE |

Quaternius character parts in-repo (same CC0 set, per `moveset-library/animations/UAL-CC0.json` companion note “Superhero Male/Female full bodies + 9 hair/beard/eyebrow parts (CC0)”, 65-joint skeleton, attach by bone-name rebind):

| path | type | size (bytes) | provenance | status |
|---|---|---|---|---|
| `assets/characters/quaternius/Eyebrows_Female.glb` | GLB part mesh | 118,584 | Quaternius CC0 modular part (65-joint skeleton) | CANDIDATE |
| `assets/characters/quaternius/Eyebrows_Regular.glb` | GLB part mesh | 60,148 | Quaternius CC0 modular part (65-joint skeleton) | CANDIDATE |
| `assets/characters/quaternius/Hair_Beard.glb` | GLB part mesh | 57,844 | Quaternius CC0 modular part (65-joint skeleton) | CANDIDATE |
| `assets/characters/quaternius/Hair_Buns.glb` | GLB part mesh | 222,988 | Quaternius CC0 modular part (65-joint skeleton) | CANDIDATE |
| `assets/characters/quaternius/Hair_Buzzed.glb` | GLB part mesh | 49,860 | Quaternius CC0 modular part (65-joint skeleton) | CANDIDATE |
| `assets/characters/quaternius/Hair_BuzzedFemale.glb` | GLB part mesh | 50,412 | Quaternius CC0 modular part (65-joint skeleton) | CANDIDATE |
| `assets/characters/quaternius/Hair_Long.glb` | GLB part mesh | 198,832 | Quaternius CC0 modular part (65-joint skeleton) | CANDIDATE |
| `assets/characters/quaternius/Hair_SimpleParted.glb` | GLB part mesh | 67,820 | Quaternius CC0 modular part (65-joint skeleton) | CANDIDATE |
| `assets/characters/quaternius/QUATERNIUS_LICENSE_CC0.txt` | License text | 784 | Quaternius CC0 license record | CANDIDATE |
| `assets/characters/quaternius/QUATERNIUS_MANIFEST.md` | Manifest | 5,726 | Quaternius parts manifest | CANDIDATE |

### 1D. Open-source / community clip banks under `game/assets/anim/`

| path | type | size (bytes) | provenance | status |
|---|---|---|---|---|
| `game/assets/anim/oss/community/wired-clips.json` | Index JSON (55-move map) | 44,836 | WH-authored map of 9 CMU FBX bases to 55 moves; every entry retarget_status=pending-gpu-retarget, clip_trim/hit_frame UNMAPPED | CANDIDATE |
| `game/assets/anim/oss/community/144_05.fbx` | FBX clip | 400,012 | CMU-derived community mocap base (per oss/community/README.md: “Retarget-ready GENERIC BASES … from community motion-capture libraries”; NOT finished canon animation) | CANDIDATE |
| `game/assets/anim/oss/community/144_09.fbx` | FBX clip | 454,956 | CMU-derived community mocap base (per oss/community/README.md: “Retarget-ready GENERIC BASES … from community motion-capture libraries”; NOT finished canon animation) | CANDIDATE |
| `game/assets/anim/oss/community/144_13.fbx` | FBX clip | 308,732 | CMU-derived community mocap base (per oss/community/README.md: “Retarget-ready GENERIC BASES … from community motion-capture libraries”; NOT finished canon animation) | CANDIDATE |
| `game/assets/anim/oss/community/144_20.fbx` | FBX clip | 348,540 | CMU-derived community mocap base (per oss/community/README.md: “Retarget-ready GENERIC BASES … from community motion-capture libraries”; NOT finished canon animation) | CANDIDATE |
| `game/assets/anim/oss/community/144_28.fbx` | FBX clip | 345,324 | CMU-derived community mocap base (per oss/community/README.md: “Retarget-ready GENERIC BASES … from community motion-capture libraries”; NOT finished canon animation) | CANDIDATE |
| `game/assets/anim/oss/community/86_01.fbx` | FBX clip | 604,732 | CMU-derived community mocap base (per oss/community/README.md: “Retarget-ready GENERIC BASES … from community motion-capture libraries”; NOT finished canon animation) | CANDIDATE |
| `game/assets/anim/oss/community/86_06.fbx` | FBX clip | 1,177,836 | CMU-derived community mocap base (per oss/community/README.md: “Retarget-ready GENERIC BASES … from community motion-capture libraries”; NOT finished canon animation) | CANDIDATE |
| `game/assets/anim/oss/community/88_06.fbx` | FBX clip | 111,612 | CMU-derived community mocap base (per oss/community/README.md: “Retarget-ready GENERIC BASES … from community motion-capture libraries”; NOT finished canon animation) | CANDIDATE |
| `game/assets/anim/oss/community/90_05.fbx` | FBX clip | 144,508 | CMU-derived community mocap base (per oss/community/README.md: “Retarget-ready GENERIC BASES … from community motion-capture libraries”; NOT finished canon animation) | CANDIDATE |
| `game/assets/anim/oss/community/README.md` | README | 2,559 | States: no Mixamo clips (login-gated, nothing downloaded), no Rokoko clips, 105 no-base moves tracked separately | CANDIDATE |
| `game/assets/anim/oss/cyborgx/stance.glb` | GLB clip | 211,388 | No per-file provenance stated; same 211,388-byte size class as the cape-jones cyborg-x bakes — treat as same pipeline/rig until verified | RESTRICTED (motion: candidate) |

`game/assets/anim/made/` — WH-authored, but NOT open-licensed motion and NOT decoded motion. Both READMEs are explicit warnings, so both groups stay RESTRICTED:

| path | type | size (bytes) | provenance | status |
|---|---|---|---|---|
| `game/assets/anim/made/pantera/made_pantera_battle-itself.json` | MADE clip JSON | 77,770 | README-MADE.md: “ADAPT of a real decoded T3 King clip … None of these files is decoded motion”; wiring blocked until game/js labels become data-driven | RESTRICTED |
| `game/assets/anim/made/pantera/made_pantera_honest-hold.json` | MADE clip JSON | 65,286 | ADAPT of decoded T3 King clip (same README) | RESTRICTED |
| `game/assets/anim/made/pantera/made_pantera_tail-tip-lunge.json` | MADE clip JSON | 49,663 | ADAPT of decoded T3 King clip (same README) | RESTRICTED |
| `game/assets/anim/made/megami/megami-canon-made.json` | MADE spec JSON | 5,016 | README-MADE.md: “MADE — NOT DECODED … authored from documented move descriptions” for Megami (Jun Kazama, TTT2 base); to be REPLACED by decoded clips when they land | RESTRICTED |
| `game/assets/anim/made/megami/megami-jun-core-made.json` | MADE spec JSON | 6,708 | Same MADE / TTT2-Jun README; startup values quoted only where the canon-moves file gives them | RESTRICTED |

### 1E. Tekken 3 / Tekken 7 clip banks — all RESTRICTED (commercial-game-derived)

**T3 decoded JSON banks, `game/assets/anim/t3/` (748 files) + `assets/anim/t3/king_on_pantera_leoman/` (31 files) = 779 files.** Per-character JSON sets (each ~30–36 files: backdash, block, crouch, dash, grab, heavy, hit, hit_launch, jumps, ko, light, medium, sidesteps, stances, walks, wins, plus reactions/skeleton/hit_frames in some sets):

| character set | files | provenance | status |
|---|---|---|---|
| `game/assets/anim/t3/anna/` | 34 JSON | Decoded Tekken 3 motion (t3_bank pipeline; see §2) | RESTRICTED |
| `game/assets/anim/t3/armorking/` | 34 JSON | Decoded Tekken 3 motion (t3_bank pipeline; see §2) | RESTRICTED |
| `game/assets/anim/t3/bosconovitch/` | 34 JSON | Decoded Tekken 3 motion (t3_bank pipeline; see §2) | RESTRICTED |
| `game/assets/anim/t3/bryan/` | 34 JSON | Decoded Tekken 3 motion (t3_bank pipeline; see §2) | RESTRICTED |
| `game/assets/anim/t3/eddy/` | 34 JSON | Decoded Tekken 3 motion (t3_bank pipeline; see §2) | RESTRICTED |
| `game/assets/anim/t3/forestlaw_on_law/` | 33 JSON | Decoded Tekken 3 motion (t3_bank pipeline; see §2) | RESTRICTED |
| `game/assets/anim/t3/gon/` | 34 JSON | Decoded Tekken 3 motion (t3_bank pipeline; see §2) | RESTRICTED |
| `game/assets/anim/t3/gunjack/` | 34 JSON | Decoded Tekken 3 motion (t3_bank pipeline; see §2) | RESTRICTED |
| `game/assets/anim/t3/heihachi/` | 33 JSON | Decoded Tekken 3 motion (t3_bank pipeline; see §2) | RESTRICTED |
| `game/assets/anim/t3/heihachi_on_jin/` | 30 JSON | Decoded Tekken 3 motion (t3_bank pipeline; see §2) | RESTRICTED |
| `game/assets/anim/t3/hwoarang/` | 34 JSON | Decoded Tekken 3 motion (t3_bank pipeline; see §2) | RESTRICTED |
| `game/assets/anim/t3/jin/` | 34 JSON | Decoded Tekken 3 motion (t3_bank pipeline; see §2) | RESTRICTED |
| `game/assets/anim/t3/julia/` | 34 JSON | Decoded Tekken 3 motion (t3_bank pipeline; see §2) | RESTRICTED |
| `game/assets/anim/t3/king_on_pantera_leoman/` | 36 JSON | Decoded Tekken 3 motion (t3_bank pipeline; see §2) | RESTRICTED |
| `game/assets/anim/t3/kuma/` | 34 JSON | Decoded Tekken 3 motion (t3_bank pipeline; see §2) | RESTRICTED |
| `game/assets/anim/t3/law/` | 35 JSON | Decoded Tekken 3 motion (t3_bank pipeline; see §2) | RESTRICTED |
| `game/assets/anim/t3/lei/` | 34 JSON | Decoded Tekken 3 motion (t3_bank pipeline; see §2) | RESTRICTED |
| `game/assets/anim/t3/nina/` | 34 JSON | Decoded Tekken 3 motion (t3_bank pipeline; see §2) | RESTRICTED |
| `game/assets/anim/t3/ogre/` | 34 JSON | Decoded Tekken 3 motion (t3_bank pipeline; see §2) | RESTRICTED |
| `game/assets/anim/t3/paul/` | 34 JSON | Decoded Tekken 3 motion (t3_bank pipeline; see §2) | RESTRICTED |
| `game/assets/anim/t3/xiaoyu/` | 34 JSON | Decoded Tekken 3 motion (t3_bank pipeline; see §2) | RESTRICTED |
| `game/assets/anim/t3/yoshimitsu/` | 34 JSON | Decoded Tekken 3 motion (t3_bank pipeline; see §2) | RESTRICTED |
| `assets/anim/t3/king_on_pantera_leoman/` | 31 JSON | Earlier T3 King-on-Pantera bank (same move slots, different generation from the 36-file game set) | RESTRICTED |
| `game/assets/anim/t3/anim-classification.json` | 1,336,276 bytes | T3 anim classification index | RESTRICTED |
| `game/assets/anim/t3/anim-classification-summary.json` | 4,337 bytes | T3 classification summary | RESTRICTED |
| `game/assets/anim/t3/reactions.json` | 1,912,315 bytes | T3 reactions bank | RESTRICTED |

**T7 banks, `game/assets/anim/t7/` — RESTRICTED, and mostly UNRESOLVED by the repo's own account.** `INDEX.json` (18,209) states: “ZERO T7 clip banks exist in game/assets/anim/ … Every T7 move in the overlay therefore has anim_ref UNMAPPED”. The two `.json` banks below are MOTA/move-index data (frv-pond 2,338 moves / 1,593 bank-0x8000 moves; dnc-ryusan 2,183 / 1,527), merged from the PRIVATE `mhvnsnt/game-reverse-engineering` repo (PR #61); the INDEX says bank-0x8000 clips “stay CLIP-UNRESOLVED” and “Do NOT substitute another bank's clips”. `STANCE-STATUS.json` (9,764) is a stance wiring status file.

| path | type | size (bytes) | provenance | status |
|---|---|---|---|---|
| `game/assets/anim/t7/INDEX.json` | Index JSON | 18,209 | WH wiring map; declares T7 clips UNRESOLVED, pakchunk0 ruled out (meshes/textures only) | RESTRICTED |
| `game/assets/anim/t7/STANCE-STATUS.json` | Status JSON | 9,764 | T7 stance wiring status | RESTRICTED |
| `game/assets/anim/t7/frv-pond-motbin-bank.json` | MOTA bank JSON | 478,249 | Tekken 7 move data, private-repo merge; clips unresolved | RESTRICTED |
| `game/assets/anim/t7/dnc-ryusan-motbin-bank.json` | MOTA bank JSON | 446,447 | Tekken 7 move data, private-repo merge; clips unresolved | RESTRICTED |

**Lab T3 rigged meshes, `lab/` (42 GLBs)** — small “t3real” rigged bodies + plain bodies per T3 fighter (anna, armorking, bosconovitch, bryan, eddy, forestlaw_on_law, gon, gunjack, heihachi, hwoarang, jin, julia, king, kuma, law, lei, nina, ogre, paul, xiaoyu, yoshimitsu, pantera_leoman), plus `lab/game/attire/` (1 GLB) and `lab/source_assets/original/` (2 GLBs). All Tekken 3-derived → RESTRICTED (listed as a group; full per-file list is in `wh-merged.json`). `lab/game/data/` holds 8 more JSONs (heights + T3 movesets for bryan, gunjack, heihachi, jin, king, xiaoyu, yoshimitsu) — also RESTRICTED.

### 1F. Animation index / manifest / skeleton JSONs

| path | type | size (bytes) | provenance | status |
|---|---|---|---|---|
| `anims/show/INDEX.json` | Slot index JSON | 4,928 | WH-authored; slot→CMU source map + 34 char dirs; stale baked arrays (see caveats) | CANDIDATE |
| `anims/show/CLIP-INDEX.json` | Scene index JSON | 1,949 | WH-authored; 6 planned scenes, cast/stage/slot lists | CANDIDATE |
| `anims/show/README.md` | README | 681 | WH rule: show anims live ONLY under anims/show/<char>/; fight movesets never modified | CANDIDATE |
| `anims/show/cape-jones/SOURCES.md` | Sources doc | 767 | CMU credit line + cyborg-x T7-Alisa rig note + 30 fps retarget note | CANDIDATE |
| `moveset-library/animations/UAL-CC0.json` | Index JSON | 2,559 | Quaternius CC0, 86 clips, build-time fetch from AshLane-prototype (not copied into WH) | CANDIDATE |
| `moveset-library/animations/ANIMATION-INDEX.json` | Index JSON | 655,748 | WH-authored index of 5,932 claimed clips across chimera sources — but the indexed clips are overwhelmingly commercial (WWF/Tekken/WWE); the index file itself is metadata, its targets are not | RESTRICTED |
| `moveset-library/animations/OWNER-MOTION-BANK.json` | Index JSON | 27,281 | “Owner's own motion bank … Mixamo source clips are royalty-free to the account holder” — account-holder royalty-free is NOT open redistribution | RESTRICTED |
| `moveset-library/animations/WMXIX-CLIP-INDEX.json` | Index JSON | 78,176 | WWE WrestleMania XIX clip index (170 clips, Yukes 70-bone skeleton) | RESTRICTED |
| `lab/skeleton/canonical_skeleton.json` | Skeleton def JSON | 1,550 | WH-Canonical-22: 22-bone Mixamo-compatible humanoid, Y-up, Tekken 3 stance bind pose, identity rest rotations | CANDIDATE |
| `lab/skeleton/retarget_maps.json` | Retarget map JSON | 2,275 | WH maps: tekken3_rigid27, mixamo49, rigify13 (13-bone rig flagged incomplete: no forearm/hand bones) | CANDIDATE |
| `tools/anim-retarget/bone_maps/cmu_to_wh.json` | Bone map JSON | 1,036 | CMU → WH map; used by retarget_rot.py for the cape-jones bakes | CANDIDATE |
| `tools/anim-retarget/bone_maps/mixamo_to_wh.json` | Bone map JSON | 2,222 | Mixamo → WH map (52-bone convention, strips mixamo: prefix) | CANDIDATE |
| `tools/anim-retarget/bone_maps/cmu_to_scarlett_def.json` | Bone map JSON | 2,156 | CMU → Scarlett deform rig map | CANDIDATE |
| `tools/retarget/tekken-bonemap.json` | Bone map JSON | 3,227 | Tekken bone map — maps INTO a Tekken skeleton | RESTRICTED |
| `tools/retarget/tekken_skeleton_base.json` | Skeleton def JSON | 7,234 | Tekken skeleton base definition | RESTRICTED |
| `teardown/wwf-no-mercy/animations/manifest.json` | Manifest JSON | 851,412 | WWF No Mercy clip manifest (companion to 1,000 .npy files) | RESTRICTED |
| `teardown/wmxix/WMXIX-MPC-INDEX.json` | Index JSON | 254,274 | WWE WrestleMania XIX MPC index | RESTRICTED |

**Owner motion bank clips, `moveset-library/animations/owner-motion-bank/` (75 files: 72 clip JSONs + `index.json` 34,787 + `local.json` 1,417 + `combat_clip_map.json` 13,690).** Clip JSONs are 52-bone Mixamo-convention conversions (e.g. IDLE, BOXING ×6, SUPLEX, CHOKESLAM 519,044, DDT 758,172, GERMANSUPLEX 503,917, CAPOEIRA, GINGA_*, DRUNK_*, LOCO_*, STANCE_*, TAUNT_*, HIT_*, KIP_UP, CORKSCREW_*), mined 2026-10-22 from the owner's `brutalfistgrokversiontenpointfive/public/motion/`, with a 140-move combat map scored by limb/trajectory. Provenance is stated, but the license line is “owner-granted (owner registry marking); Mixamo source clips are royalty-free to the account holder” — that does not grant public-repo redistribution, so the whole bank is **RESTRICTED** (local reference / re-license check needed before any public use). Full per-file list is in `wh-merged.json`.

### 1G. Teardown animation groups — all RESTRICTED (commercial-game-derived)

| group | files | provenance / note | status |
|---|---|---|---|
| `teardown/wwf-no-mercy/animations/clips/` | 1,000 `.npy` (int16, nframes×26×3) | WWF No Mercy move clips; join via `anim_id = file_id - 0x3322`; README claims 5,787 clips (see discrepancy caveat) | RESTRICTED |
| `teardown/wmxix/animations/` | 170 JSON | WWE WrestleMania XIX per-clip JSON (`[dt, ch1, ch2, asin_deg]`), Yukes 70-bone skeleton | RESTRICTED |
| `teardown/urban-reign/animations/motion-packs/` | 46 files | Urban Reign PPK motion pools (plus 72 `.ppk` containers under `teardown/urban-reign/ppks/`) | RESTRICTED |
| `teardown/tekken3/animations/` | 21 `.bin` (divmot00–20 + divmot99_common) | Tekken 3 divmot banks per character (Paul, Law, Lei, King, Yoshimitsu, Nina, Hwoarang, Xiaoyu, Eddy, Jin, Julia, Kuma, Bryan, Heihachi, Ogre, Gunjack, Anna, Bosconovitch, Gon, Forest Law + common) | RESTRICTED |
| `teardown/tekken6/models/` skeleton GLBs | 26 GLB (~15–35 KB each: idx00/01/04/05/08/09/12/13/16/17/20/21 × r9/r10/r11) | Tekken 6 extracted skeleton references (the other ~3,494 GLBs in that dir are meshes, not animation) | RESTRICTED |
| `teardown/tekken6/` other anim-adjacent | 46 ending cinematics noted in README; encrypted animation data (no usable banks) | Tekken 6 | RESTRICTED |
| `teardown/tekken7/king/` | 2 files (incl. pantera_rigged reference) | Tekken 7 King teardown reference | RESTRICTED |
| `teardown/soulcalibur-2/`, `teardown/dead-or-alive-4/`, `teardown/virtua-fighter-5/`, `teardown/street-fighter-3d-games/` | rigging-reference/model files (counts in raw data) | Other commercial fighting-game teardowns; no clip banks inventoried as animation | RESTRICTED |
| `tools/anim-retarget/mocap/cmu_55_02_lambada_loop.bvh` | 58,629 bytes | Extra CMU BVH (lambada loop) sitting in the retarget tool's mocap dir, not the fighting set | CANDIDATE |

### 1H. Rigged character meshes — NOT clips, but the skeletons clips retarget onto (all RESTRICTED unless noted)

**Roster attire/rigged meshes: 250 GLB/blend files** under `roster/<char>/attires/` (+ `transformations/`, `spirit-body/`, `tail-rig/`, `intake/`). Typical pattern per fighter: `model.glb` (base, ~19–57 MB) + `model-rigged.glb` / `model-rerig.glb` (rigged variant). Origin per file is generally unstated; many are Tripo/SFM-style ports of commercial characters (Tekken, anime, wrestling) — unknown/commercial → RESTRICTED as a group. Full 250-file list is in `wh-merged.json`. Individually notable for Stage 2:

| path | type | size (bytes) | provenance | status |
|---|---|---|---|---|
| `roster/pantera/pantera_rigged.glb` | Rigged GLB | 709,992 | 13-bone rigify rig; retarget_maps.json flags this rig incomplete (no forearm/hand bones); also the T3-bank test target | RESTRICTED |
| `roster/pantera/tail-rig/pantera_tail.glb` | GLB part | 28,360 | Pantera tail rig part (28,360 bytes, same file in attires/leomon/tail/) | RESTRICTED |
| `roster/dorowani/attires/attire1/source/dorowani-a1-crimson-cheeks-rigged.glb` | Rigged GLB | 30,982,692 | WH roster ALSO contains a Dorowani — same Tripo-source family as Mochiichao Dorowani #147; cross-check before assuming identity | RESTRICTED |
| `roster/dorowani/attires/attire1/source/dorowani-a1-crimson-cheeks.glb` | GLB mesh | 18,776,972 | Unrigged Dorowani counterpart in WH roster (18,776,972 bytes — same size as a Mochiichao tripo-pull model; see §3) | RESTRICTED |
| `roster/mina-ashido/intake/Mina Ashido rigify/Mina Ashido rigify.blend` | Blend rig | 7,396,031 | Anime character (My Hero Academia) intake rig — commercial likeness | RESTRICTED |
| `roster/miruko/intake/miruko IK/mirkoIK.blend` | Blend rig | 6,310,244 | Anime character intake IK rig — commercial likeness | RESTRICTED |
| `roster/tsuyu-asui/intake/Tsuyu Asui IK/Tsuyu Asui IK.blend` | Blend rig | 14,248,117 | Anime character intake IK rig — commercial likeness | RESTRICTED |
| `roster/rahkasa/intake/RahkasaV1.1.blend` | Blend rig | 11,459,182 | Rahkasa intake rig (origin unstated) | RESTRICTED |
| `roster/zen/oversoul/model-rigged.glb` | Rigged GLB | 21,025,188 | Zen oversoul variant (89,960,556 bytes, largest roster rigged file noted) | RESTRICTED |
| `assets/characters/zui-stage/zui_rework_v2.glb` | GLB mesh | 22,441,064 | Zui rework mesh (origin unstated; staged .blend workflow v1–v5 alongside) | RESTRICTED |
| `assets/characters/zui-stage/zui_stage1.blend` | Blend | 25,970,112 | Zui stage-1 Blender file (25,970,112); stages 2–5 are 25–27 MB each | RESTRICTED |
| `tools/dxmmii-poser/dxmmii_widget.glb` | GLB widget | 10,537,864 | Dxmmii poser widget (origin unstated) | RESTRICTED |
| `tools/dxmmii-poser/dxmmii_widget2.glb` | GLB widget | 10,539,280 | Dxmmii poser widget v2 (origin unstated) | RESTRICTED |
| `docs/tpose-refs/pantera-t7king/pantera-t7king.glb` | GLB T-pose ref | 14,731,564 | Tekken 7 King T-pose reference mesh (14,731,564) | RESTRICTED |

**Game runtime models: 64 GLBs** under `game/assets/models/` (the playable cast). Small “-body” files (381–904 KB: jin-body, kai-body, pantera-body, retsu-body, rin-body, sam-ur-a1-body, sha-body, skull, zen-body) sit next to full 8–92 MB character GLBs. All are WH fighter meshes of Tekken-derived or otherwise unstated origin → RESTRICTED as a group. Full table (generated from API data, no hand transcription):

| path | type | size (bytes) | provenance | status |
|---|---|---|---|---|
| `game/assets/models/awa-pop.glb` | GLB mesh | 405,888 | WH fighter mesh; origin unstated in file record (Tekken-derived cast per repo description) — unknown → RESTRICTED | RESTRICTED |
| `game/assets/models/baek.glb` | GLB mesh | 385,844 | WH fighter mesh; origin unstated in file record (Tekken-derived cast per repo description) — unknown → RESTRICTED | RESTRICTED |
| `game/assets/models/bruno.glb` | GLB mesh | 41,589,248 | WH fighter mesh; origin unstated in file record (Tekken-derived cast per repo description) — unknown → RESTRICTED | RESTRICTED |
| `game/assets/models/cape-jones.glb` | GLB mesh | 86,192,130 | WH fighter mesh; origin unstated in file record (Tekken-derived cast per repo description) — unknown → RESTRICTED | RESTRICTED |
| `game/assets/models/cyborg-x.glb` | GLB mesh | 41,346,180 | WH fighter mesh; origin unstated in file record (Tekken-derived cast per repo description) — unknown → RESTRICTED | RESTRICTED |
| `game/assets/models/demonio.glb` | GLB mesh | 8,808,768 | WH fighter mesh; origin unstated in file record (Tekken-derived cast per repo description) — unknown → RESTRICTED | RESTRICTED |
| `game/assets/models/diablo-house49.glb` | GLB mesh | 1,318,952 | WH fighter mesh; origin unstated in file record (Tekken-derived cast per repo description) — unknown → RESTRICTED | RESTRICTED |
| `game/assets/models/diablo.glb` | GLB mesh | 1,317,424 | WH fighter mesh; origin unstated in file record (Tekken-derived cast per repo description) — unknown → RESTRICTED | RESTRICTED |
| `game/assets/models/dio.glb` | GLB mesh | 45,193,928 | WH fighter mesh; origin unstated in file record (Tekken-derived cast per repo description) — unknown → RESTRICTED | RESTRICTED |
| `game/assets/models/doc-frank.glb` | GLB mesh | 2,523,148 | WH fighter mesh; origin unstated in file record (Tekken-derived cast per repo description) — unknown → RESTRICTED | RESTRICTED |
| `game/assets/models/dxmmii.glb` | GLB mesh | 389,936 | WH fighter mesh; origin unstated in file record (Tekken-derived cast per repo description) — unknown → RESTRICTED | RESTRICTED |
| `game/assets/models/jin-body.glb` | GLB mesh | 381,212 | WH fighter mesh; origin unstated in file record (Tekken-derived cast per repo description) — unknown → RESTRICTED | RESTRICTED |
| `game/assets/models/jin.glb` | GLB mesh | 26,441,180 | WH fighter mesh; origin unstated in file record (Tekken-derived cast per repo description) — unknown → RESTRICTED | RESTRICTED |
| `game/assets/models/kai-body.glb` | GLB mesh | 25,644,156 | WH fighter mesh; origin unstated in file record (Tekken-derived cast per repo description) — unknown → RESTRICTED | RESTRICTED |
| `game/assets/models/kiko-tanaka.glb` | GLB mesh | 92,208,012 | WH fighter mesh; origin unstated in file record (Tekken-derived cast per repo description) — unknown → RESTRICTED | RESTRICTED |
| `game/assets/models/kiko-tanaka_alt1.glb` | GLB mesh | 90,963,358 | WH fighter mesh; origin unstated in file record (Tekken-derived cast per repo description) — unknown → RESTRICTED | RESTRICTED |
| `game/assets/models/king-tyrant.glb` | GLB mesh | 25,643,940 | WH fighter mesh; origin unstated in file record (Tekken-derived cast per repo description) — unknown → RESTRICTED | RESTRICTED |
| `game/assets/models/king-tyrant_alt1.glb` | GLB mesh | 751,668 | WH fighter mesh; origin unstated in file record (Tekken-derived cast per repo description) — unknown → RESTRICTED | RESTRICTED |
| `game/assets/models/kinpo-t8.glb` | GLB mesh | 5,316,484 | WH fighter mesh; origin unstated in file record (Tekken-derived cast per repo description) — unknown → RESTRICTED | RESTRICTED |
| `game/assets/models/kinpo.glb` | GLB mesh | 18,399,780 | WH fighter mesh; origin unstated in file record (Tekken-derived cast per repo description) — unknown → RESTRICTED | RESTRICTED |
| `game/assets/models/kinpo_alt1.glb` | GLB mesh | 880,468 | WH fighter mesh; origin unstated in file record (Tekken-derived cast per repo description) — unknown → RESTRICTED | RESTRICTED |
| `game/assets/models/lili.glb` | GLB mesh | 20,585,564 | WH fighter mesh; origin unstated in file record (Tekken-derived cast per repo description) — unknown → RESTRICTED | RESTRICTED |
| `game/assets/models/mariposa.glb` | GLB mesh | 90,428,947 | WH fighter mesh; origin unstated in file record (Tekken-derived cast per repo description) — unknown → RESTRICTED | RESTRICTED |
| `game/assets/models/michiko-house49.glb` | GLB mesh | 1,164,976 | WH fighter mesh; origin unstated in file record (Tekken-derived cast per repo description) — unknown → RESTRICTED | RESTRICTED |
| `game/assets/models/michiko.glb` | GLB mesh | 1,163,716 | WH fighter mesh; origin unstated in file record (Tekken-derived cast per repo description) — unknown → RESTRICTED | RESTRICTED |
| `game/assets/models/n3g4tiv0.glb` | GLB mesh | 27,668,616 | WH fighter mesh; origin unstated in file record (Tekken-derived cast per repo description) — unknown → RESTRICTED | RESTRICTED |
| `game/assets/models/nightwolf.glb` | GLB mesh | 20,880,260 | WH fighter mesh; origin unstated in file record (Tekken-derived cast per repo description) — unknown → RESTRICTED | RESTRICTED |
| `game/assets/models/pantera-body.glb` | GLB mesh | 725,820 | WH fighter mesh; origin unstated in file record (Tekken-derived cast per repo description) — unknown → RESTRICTED | RESTRICTED |
| `game/assets/models/pantera.glb` | GLB mesh | 7,625,912 | WH fighter mesh; origin unstated in file record (Tekken-derived cast per repo description) — unknown → RESTRICTED | RESTRICTED |
| `game/assets/models/pantera_alt1.glb` | GLB mesh | 725,820 | WH fighter mesh; origin unstated in file record (Tekken-derived cast per repo description) — unknown → RESTRICTED | RESTRICTED |
| `game/assets/models/pantera_fixed.glb` | GLB mesh | 7,625,996 | WH fighter mesh; origin unstated in file record (Tekken-derived cast per repo description) — unknown → RESTRICTED | RESTRICTED |
| `game/assets/models/phantom-t8.glb` | GLB mesh | 5,414,480 | WH fighter mesh; origin unstated in file record (Tekken-derived cast per repo description) — unknown → RESTRICTED | RESTRICTED |
| `game/assets/models/phantom.glb` | GLB mesh | 381,212 | WH fighter mesh; origin unstated in file record (Tekken-derived cast per repo description) — unknown → RESTRICTED | RESTRICTED |
| `game/assets/models/purple-rain-main.glb` | GLB mesh | 89,476,474 | WH fighter mesh; origin unstated in file record (Tekken-derived cast per repo description) — unknown → RESTRICTED | RESTRICTED |
| `game/assets/models/purple-rain.glb` | GLB mesh | 408,392 | WH fighter mesh; origin unstated in file record (Tekken-derived cast per repo description) — unknown → RESTRICTED | RESTRICTED |
| `game/assets/models/rave.glb` | GLB mesh | 1,984,668 | WH fighter mesh; origin unstated in file record (Tekken-derived cast per repo description) — unknown → RESTRICTED | RESTRICTED |
| `game/assets/models/retsu-body.glb` | GLB mesh | 472,476 | WH fighter mesh; origin unstated in file record (Tekken-derived cast per repo description) — unknown → RESTRICTED | RESTRICTED |
| `game/assets/models/rin-body.glb` | GLB mesh | 8,808,768 | WH fighter mesh; origin unstated in file record (Tekken-derived cast per repo description) — unknown → RESTRICTED | RESTRICTED |
| `game/assets/models/saku-ra-main.glb` | GLB mesh | 88,713,343 | WH fighter mesh; origin unstated in file record (Tekken-derived cast per repo description) — unknown → RESTRICTED | RESTRICTED |
| `game/assets/models/saku-ra.glb` | GLB mesh | 16,816,172 | WH fighter mesh; origin unstated in file record (Tekken-derived cast per repo description) — unknown → RESTRICTED | RESTRICTED |
| `game/assets/models/saku-ra_alt1.glb` | GLB mesh | 1,501,100 | WH fighter mesh; origin unstated in file record (Tekken-derived cast per repo description) — unknown → RESTRICTED | RESTRICTED |
| `game/assets/models/sam-ur-a1-body.glb` | GLB mesh | 418,288 | WH fighter mesh; origin unstated in file record (Tekken-derived cast per repo description) — unknown → RESTRICTED | RESTRICTED |
| `game/assets/models/sam-ur-a1.glb` | GLB mesh | 418,288 | WH fighter mesh; origin unstated in file record (Tekken-derived cast per repo description) — unknown → RESTRICTED | RESTRICTED |
| `game/assets/models/scimitar-rigged.glb` | GLB mesh | 12,868,988 | WH fighter mesh; origin unstated in file record (Tekken-derived cast per repo description) — unknown → RESTRICTED | RESTRICTED |
| `game/assets/models/scimitar.glb` | GLB mesh | 13,789,832 | WH fighter mesh; origin unstated in file record (Tekken-derived cast per repo description) — unknown → RESTRICTED | RESTRICTED |
| `game/assets/models/sha-body.glb` | GLB mesh | 16,816,172 | WH fighter mesh; origin unstated in file record (Tekken-derived cast per repo description) — unknown → RESTRICTED | RESTRICTED |
| `game/assets/models/skull.glb` | GLB mesh | 472,476 | WH fighter mesh; origin unstated in file record (Tekken-derived cast per repo description) — unknown → RESTRICTED | RESTRICTED |
| `game/assets/models/star-house49.glb` | GLB mesh | 4,550,552 | WH fighter mesh; origin unstated in file record (Tekken-derived cast per repo description) — unknown → RESTRICTED | RESTRICTED |
| `game/assets/models/star.glb` | GLB mesh | 904,980 | WH fighter mesh; origin unstated in file record (Tekken-derived cast per repo description) — unknown → RESTRICTED | RESTRICTED |
| `game/assets/models/steve-fox.glb` | GLB mesh | 8,808,768 | WH fighter mesh; origin unstated in file record (Tekken-derived cast per repo description) — unknown → RESTRICTED | RESTRICTED |
| `game/assets/models/sun-ra-base.glb` | GLB mesh | 881,032 | WH fighter mesh; origin unstated in file record (Tekken-derived cast per repo description) — unknown → RESTRICTED | RESTRICTED |
| `game/assets/models/sun-ra.glb` | GLB mesh | 14,257,796 | WH fighter mesh; origin unstated in file record (Tekken-derived cast per repo description) — unknown → RESTRICTED | RESTRICTED |
| `game/assets/models/thor.glb` | GLB mesh | 298,856 | WH fighter mesh; origin unstated in file record (Tekken-derived cast per repo description) — unknown → RESTRICTED | RESTRICTED |
| `game/assets/models/thor_alt1.glb` | GLB mesh | 217,504 | WH fighter mesh; origin unstated in file record (Tekken-derived cast per repo description) — unknown → RESTRICTED | RESTRICTED |
| `game/assets/models/torch-house49.glb` | GLB mesh | 1,627,952 | WH fighter mesh; origin unstated in file record (Tekken-derived cast per repo description) — unknown → RESTRICTED | RESTRICTED |
| `game/assets/models/torch-tripo-a1.glb` | GLB mesh | 29,802,744 | WH fighter mesh; origin unstated in file record (Tekken-derived cast per repo description) — unknown → RESTRICTED | RESTRICTED |
| `game/assets/models/torch-tripo-a2.glb` | GLB mesh | 28,530,756 | WH fighter mesh; origin unstated in file record (Tekken-derived cast per repo description) — unknown → RESTRICTED | RESTRICTED |
| `game/assets/models/torch.glb` | GLB mesh | 1,626,744 | WH fighter mesh; origin unstated in file record (Tekken-derived cast per repo description) — unknown → RESTRICTED | RESTRICTED |
| `game/assets/models/waterfall.glb` | GLB mesh | 9,224,328 | WH fighter mesh; origin unstated in file record (Tekken-derived cast per repo description) — unknown → RESTRICTED | RESTRICTED |
| `game/assets/models/yukihyo.glb` | GLB mesh | 2,236,116 | WH fighter mesh; origin unstated in file record (Tekken-derived cast per repo description) — unknown → RESTRICTED | RESTRICTED |
| `game/assets/models/zafina.glb` | GLB mesh | 6,357,128 | WH fighter mesh; origin unstated in file record (Tekken-derived cast per repo description) — unknown → RESTRICTED | RESTRICTED |
| `game/assets/models/zen-body.glb` | GLB mesh | 20,880,260 | WH fighter mesh; origin unstated in file record (Tekken-derived cast per repo description) — unknown → RESTRICTED | RESTRICTED |
| `game/assets/models/zui_alt1.glb` | GLB mesh | 23,153,328 | WH fighter mesh; origin unstated in file record (Tekken-derived cast per repo description) — unknown → RESTRICTED | RESTRICTED |
| `game/assets/models/zui_alt2.glb` | GLB mesh | 737,556 | WH fighter mesh; origin unstated in file record (Tekken-derived cast per repo description) — unknown → RESTRICTED | RESTRICTED |

**Customization meshes (summary, not clips):** `customization/templates/meshes/` holds 10 body-template GLBs (athletic-w, highflyer, luchador, powerhouse, powerhouse-w, showman, striker-w, super-heavyweight, technician — 8,684,824–9,087,008 bytes each); `customization/parts/kaykit-adventurers/` holds 14 part GLBs (barbarian/knight/mage/rogue sets + cape + shields, ~3.2–3.3 MB each); `customization/parts/` overall holds 1,290 GLBs (mostly No Mercy weapon/part meshes and other part sets). No per-file license statement was verified for these in this stage → all RESTRICTED (KayKit parts need a license check before any candidate claim; they are meshes, not animation, so they do not affect the clip pull order).

### 1I. Workflows (all WH-authored code → CANDIDATE as tooling, not clips)

| path | type | size (bytes) | provenance | status |
|---|---|---|---|---|
| `.github/workflows/gltfpack-budget.yml` | Workflow YAML | 1,343 | Pins gltfpack pipeline unit tests on PRs touching tools/gltfpack (batch itself is a manual/Kaggle-GPU job) | CANDIDATE |
| `.github/workflows/asset-pipeline.yml` | Workflow YAML | 1,362 | GLB budget report for asset PRs; advisory in v1 (continue-on-error), fails only over GitHub 100 MB push limit | CANDIDATE |
| `.github/workflows/canon-names.yml` | Workflow YAML | 687 | Canon-name guard | CANDIDATE |
| `.github/workflows/clobber-guard.yml` | Workflow YAML | 2,492 | Clobber guard | CANDIDATE |
| `.github/workflows/coverage-guard.yml` | Workflow YAML | 1,013 | Coverage guard | CANDIDATE |
| `.github/workflows/deletion-guard.yml` | Workflow YAML | 2,595 | Deletion guard | CANDIDATE |
| `.github/workflows/no-deletion-guard.yml` | Workflow YAML | 1,295 | No-deletion guard | CANDIDATE |
| `.github/workflows/game-checks.yml` | Workflow YAML | 4,865 | Game checks | CANDIDATE |
| `.github/workflows/instruction-gate.yml` | Workflow YAML | 1,092 | Instruction gate | CANDIDATE |
| `.github/workflows/merge-tree-guard.yml` | Workflow YAML | 2,290 | Merge-tree guard | CANDIDATE |
| `.github/workflows/pr-safety-guard.yml` | Workflow YAML | 2,896 | PR safety guard | CANDIDATE |
| `.github/workflows/ui-sources.yml` | Workflow YAML | 925 | UI sources guard | CANDIDATE |
| `.github/workflows/wh-speed-quality.yml` | Workflow YAML | 2,047 | Speed/quality checks | CANDIDATE |

---

## 2. Western-heart rig / tool / workflow findings

- **Canonical skeleton (the retarget spine):** `lab/skeleton/canonical_skeleton.json` = WH-Canonical-22 (Root, Hips, Spine, Chest, Neck, Head, L/R Shoulder/Arm/ForeArm/Hand, L/R UpLeg/Leg/Foot/ToeBase). Mixamo-compatible names, Y-up, meters, faces +Z, left = +X, bind pose = Tekken 3 fighting stance, identity rest rotations — clips are authored in world axes and retarget by name with no rest-pose correction. This is the skeleton Stage 2 should target for humanoid clips; it is also the skeleton in the local `sprites-bake/rigged/gabu/wh/lab_skeleton_canonical_skeleton.json` already copied locally.
- **Retarget maps:** `lab/skeleton/retarget_maps.json` (tekken3_rigid27, mixamo49 with finger-drop rule, rigify13 flagged incomplete), `tools/anim-retarget/bone_maps/cmu_to_wh.json` (the exact map used for the cape-jones bakes), `mixamo_to_wh.json` (52-bone, strips `mixamo:` prefix), `cmu_to_scarlett_def.json`. The Tekken-side maps (`tools/retarget/tekken-bonemap.json`, `tekken_skeleton_base.json`) exist but point INTO Tekken skeletons — RESTRICTED tooling for Mochiichao purposes.
- **Retarget code (proven path):** `tools/anim-retarget/` (25 files) — `retarget_rot.py` (5,556; the cape-jones bake tool), `retarget_blender.py` (8,619), `retarget_def_rig.py` (14,113), `semantic_retarget.py` (16,346) + `semantic_tags.py` (9,131), `cmu_stance_export.py`, `trim_bvh.py`, `graph_rep.py`, `quat.py`, `render_proof.py`, `runtime/wh-retarget.js` (5,312, browser runtime retarget), plus `workflow-mixamo.md` / `workflow-rokoko.md` (docs; Mixamo/Rokoko clips themselves were NOT downloaded per the oss README). `tools/anim/` (16 files) is the T3 bank bake pipeline (`t3_bake_bank.py`, `t3_bank_skeleton.py` 14,676, `t3_reaction_bake.py`, `t3_hit_frames.py`, `t3_reaction_tables.py` 31,013, `made_pantera_build.py` — the MADE builder, RESTRICTED-adjacent by output). `tools/retarget/` (23 files) adds Tekken retarget + per-fighter hitprops JSONs (burger, demonio, diablo, kinpo, pantera, phantom, scimitar, skull, torch, zui).
- **Auto-rig (the local rigging lane's stack):** `tools/auto_rig/` (320 files — the largest tool tree, incl. backends: gamerig, blender_heat, knn_transfer, diffuse_weights, skeleton_template.json 52-bone, face_morphs.json). A copy already exists locally at `sprites-bake/rigged/wh-fetch/tools/auto_rig/` (see §3) — Stage 2 should reuse the local copy, not re-pull. `tools/unirig/` (3 files: UNIRIG-LANE.md, kaggle_batch_retarget.py 20,345, kaggle_unirig_notebook.py 52,055) is the Kaggle UniRig lane — GPU-gated, and a separate rigging coordinator owns the Dorowani/Gabu UniRig run; this inventory does not touch it.
- **Asset pipeline / budgets:** `tools/gltfpack/` (11 files: batch-optimize, check-budgets, run_gltfpack_job, fetch-gltfpack.sh — binary NOT committed, local step) + `tools/asset-pipeline/` (3 files: check-budgets.py, wh-asset-pipeline.sh) + the two workflows in §1I. Budget rule found: report fails only over GitHub's 100 MB push limit; gltfpack flags pinned as `-tc` opt-in, `-kn` skinned-only, simplification allow-list only.
- **Docs that matter for Stage 2 (not counted as clips):** `docs/anim/` (52 entries incl. MADE-PANTERA doc, proof-bank wiring 2026-10-20 per-fighter proof dirs), the animation-pipeline doc (Quaternius Path A / CMU Path B / IK Path C per fighter: Pantera/King, Demonio/Jin, Saku Ra/Xiaoyu, Zui/Steve, BURGER/Bob), `docs/research/SKELETON-VARIANTS-2026-10-23.md`, `docs/tpose-refs/` per-fighter T-pose reference dirs. `assets/poses/pantera/` holds 2 pose JSONs + proof PNGs (folded, lunge).
- **What western-heart does NOT have (gaps for Stage 2):** no baked show clips for any character except cape-jones; no T7 clip banks (INDEX says UNMAPPED, live-memory extraction still owed); no Quaternius UAL2 file in-repo (only via the UAL-CC0.json pointer to AshLane-prototype); no Mixamo or Rokoko clips at all (explicitly not downloaded); no non-fighting CMU takes in-repo except the single lambada BVH in tools/ (walk/run/idle/sit sources live in the cape-jones repo).

---

## 3. Local animation assets summary (read-only listing; nothing changed)

### 3A. `sprites-bake/` — Blender bakes and sheets

- `renders-v2/` — **44 files**: 22 Dorowani + 22 Gabu (front/back/side angles, 4 walk frames × 3 directions, battle ready/attack/recoil × front/back). v2 lighting even across views (per bake notes).
- `sheets-v2/` — **56 files**: 28 per creature (manifest-v2 JSON + front/back/side 64px + walk strips + walk frames + battle strips + battle frames + full sheet).
- `sheets/` (v1) — **20 files**: 5 per creature (manifest + front/back/side 64px + sheet) for Dorowani, Gabu, Manticlaw, Megalochrome.
- v1 angle PNGs — **16 files**: 4 angles each for Dorowani, Gabu, Manticlaw, Megalochrome (top-level `sprites-bake/<creature>/` dirs). Note: there is NO top-level `sprites-bake/renders/` dir (v1 renders live only as these angle PNGs + sheets).
- `gltf-tools/` — 4 decompressed source GLBs: dorowani 56,382,640; gabu 56,353,420; manticlaw 53,413,880; megalochrome 57,087,364 bytes (plus node_modules/package files).
- Bake scripts (not animation assets, listed for provenance): `bake.py`, `bake_v2.py`, `make_sheets.py`, `make_sheets_v2.py`.

### 3B. `sprites-bake/rigged/` — IN PROGRESS by a separate rigging coordinator (listed, NOT touched)

- **187 files total.** Dorowani: `dorowani-gamerig-raw.glb` (116,632,612), `dorowani-rig-stageA.blend` (253,864,129), `gamerig_metrics.json`, `rig_stage_a.py`, probe scripts + probe_views PNGs. Gabu: `gabu_rig.blend` (243,737,365), `rig_build.py`, `pose_test.py`, previews (arms/crouch/rest front PNGs), and a `wh/` copy of WH lab docs/tools (ANIMATION-PIPELINE, MODEL_IMPORT_AUTORIG, canonical skeleton + retarget maps, autorig/clips/gltf-eval/gltf-write/mask-fit/mesh-info/preview/rig-check/t3_common/t3_motion_bake/t3_to_gltf tools).
- `unirig-prep/` — UniRig GPU run package (NOT run): RUNBOOK.md, bone_alias_table.json (WH-Canonical-22), decimate_inputs.py, kaggle_unirig_dorowani_gabu.py, dry_run_log.txt, decimated inputs dorowani-decim100k (GLB 13,374,160 + OBJ 12,555,510) and gabu-decim100k (GLB 14,421,068 + OBJ 11,503,346). Full ~56 MB / ~1.9M-face GLBs must NOT be uploaded; approval for any Kaggle run is still owed elsewhere.
- `wh-fetch/` — local copy of WH `tools/` (dl_tree.py + anim-retarget bone map mixamo_to_wh.json + retarget_rot.py + auto_rig tree + open-source gamerig + tripo-intake facing_check.py), ~620 KB. This is the already-fetched subset of §2 — Stage 2 should build on it, not re-fetch.
- No rigged/animation file in `rigged/` was opened, modified, or re-baked by this inventory. Rigged Dorowani/Gabu animation clips do NOT exist yet here — only rigs, probes, previews, and prep.

### 3C. `sprite-art/2d-sheets/` — per-creature sheet counts (summary, not every filename)

- **49 creature dirs, 381 files total** (152 webp sheets + 186 generation JSONs + 1 README + per-dir handle files). Standard set is 7 files (main + angles + lighting sheets with their JSONs); outliers carry extra versions.
- 7-file standard (most creatures): aerobeak, aquariios, ashemit, astroleviathan, chromejaww, cocoonode, duneclaw, duskfiend, finblade, floatcalf, gearkid, gorokappa, inklet, kickmaster, krakenox, mechapion, megalochrome, mochii, mothrix, mythar, oblivirex, reaperdile, shellguard, sproutle, squirmite, tiidebiite, tyrage, yogiferno, zephling.
- Fewer: dorowani 5, gabu 6, kittember 6, pebblefist 6, pixilite 6, pupbble 6, pyropaw 6, quakehound 6, razorgater 6, stormtalon 6, toxitacle 6.
- More (multi-version sets): cragarm 13, dreadtoise 13, manticlaw 9, punchkid 17, strikechamp 15, wispkin 24 (v1/v2/v3 sheets + angles + lighting — v3 is the preferred trait-animation depiction per canon notes; v1 is the default base form).
- New since the last lane count: aquariios, chromejaww, duneclaw, oblivirex, reaperdile, tiidebiite (6 draft evolution sets, local only).
- Also under `sprite-art/` (outside 2d-sheets): `blender-bakes/` (Dorowani/Gabu decompressed GLB + render script + kaggle-corrected 256/64px views + manifests + VIEW-MAPPING.md), `dorowani/` + `gabu/` render scripts, `CANON-DRAFT-LIKENESSES.md`. These are bake/source material, not animation clips.

### 3D. `tripo-pull/models/` — 4 Tripo source models + manifests (72 MB total)

| file | size (bytes) | note |
|---|---|---|
| blue_dragon_creature_3d_model.glb | 18,776,972 | Same byte size as WH roster dorowani-a1-crimson-cheeks.glb — likely the same Tripo source model |
| cartoon_dragon_turtle_3d_model.glb | 19,428,348 | |
| fiery_rock_golem_3d_model.glb | 16,154,084 | |
| mechanical_shark_3d_model.glb | 20,286,924 | |
| *.manifest.json (×4) | 1,441–1,444 each | Per-model manifests |
These are static source meshes (no animation clips inside per their bake use: they are the inputs to the sprites-bake renders). `tripo-pull/` also holds `cape-jones_tripo-pull.py`, `Bannon_tripo-pull.py`, `Bannon_README.md` (pull scripts, not assets).

---

## 4. Counts summary

Counts are of files actually found by the API walk + targeted sweep (not README claims). “Anim paths” = the strict animation set below; the raw merged record (17,514 entries) also contains non-animation files caught by the broad walk filter (textures, meshes, docs) and is NOT the anim count.

| bucket | count | status split |
|---|---|---|
| Baked show clips (cape-jones) | 12 GLB | 0 CANDIDATE as files / 12 RESTRICTED (motion: candidate) |
| CMU fighting BVHs in WH | 16 BVH | 16 CANDIDATE |
| CMU extra BVH (tools mocap) | 1 BVH | 1 CANDIDATE |
| Quaternius clip libraries in WH | 3 files (FBX + glTF + .bin) | 3 CANDIDATE (+ 8 CC0 part GLBs + license/manifest) |
| OSS community CMU FBX bases | 9 FBX + 1 wired-clips index | 10 CANDIDATE |
| OSS cyborgx stance | 1 GLB | 1 RESTRICTED (motion: candidate) |
| MADE clip/spec JSONs | 5 (3 pantera + 2 megami) | 5 RESTRICTED |
| T3 decoded JSON banks | 779 (748 game + 31 assets) | 779 RESTRICTED |
| T3/T7 index + bank JSONs | 7 (classification ×2, reactions, T7 INDEX, STANCE-STATUS, 2 MOTA banks) | 7 RESTRICTED |
| Show/scene index JSONs | 2 (INDEX + CLIP-INDEX) | 2 CANDIDATE |
| Moveset-library index JSONs | 4 (ANIMATION-INDEX, OWNER-MOTION-BANK, UAL-CC0, WMXIX-CLIP-INDEX) | 1 CANDIDATE (UAL-CC0) / 3 RESTRICTED |
| Owner motion bank clips | 75 files (72 clips + index + local + combat map) | 75 RESTRICTED (Mixamo account-holder terms) |
| Skeleton / bone-map JSONs | 7 (lab skeleton ×2, bonemaps ×3, tekken bonemap + skeleton base) | 5 CANDIDATE / 2 RESTRICTED |
| Teardown clip files | 1,000 WWF .npy + 170 WMXIX JSON + 46 Urban Reign motion-packs (+ 72 .ppk) + 21 T3 .bin + 26 T6 skeleton GLB | all RESTRICTED |
| Rigged/mesh GLB + blend (roster 250 + game models 64 + lab 42 + zui-stage 7 + dxmmii 2 + tpose-ref 1) | 366 | all RESTRICTED (meshes, not clips; Quaternius parts excluded — counted above as CANDIDATE) |
| Rig/tool/workflow files (anim-retarget 25 + anim 16 + auto_rig 320 + retarget 23 + unirig 3 + gltfpack 11 + asset-pipeline 3 + dxmmii-poser counted above + workflows 13) | 414 tool/workflow files | CANDIDATE except Tekken-facing retarget maps/code (see §2) |
| **TOTAL strict anim paths (clips + banks + indexes + skeletons + rig/tool/workflow files, meshes counted once)** | **~3,000** | **46 strict CANDIDATE clip/index/skeleton files + ~390 WH-authored tool/workflow files (candidate as code); the bulk of the ~3,000 is RESTRICTED teardown banks + roster meshes + the 320-file auto_rig tree** |

Strict CANDIDATE clip set, tight count: 16 CMU BVH + 1 lambada BVH + 9 community FBX + 3 Quaternius library files + 8 Quaternius part GLBs + 2 show indexes + 1 UAL-CC0 index + 1 wired-clips index + 5 skeleton/bone-map JSONs = **46 files** that Stage 2 can pull without a provenance fight (plus ~390 WH-authored tool/workflow files, candidate as code). Everything else needs re-retargeting, re-licensing, or stays local-only.

Local totals: sprites-bake renders-v2 44 + sheets-v2 56 + sheets v1 20 + v1 angles 16 = 136 bake/sheet files; rigged/ 187 files (in progress, not clips); 2d-sheets 381 files / 49 creatures; tripo-pull models 4 GLB + 4 manifests.

---

## 5. Recommended pull order for Stage 2 (no downloads done in this stage)

1. **Clip indexes first.** `anims/show/INDEX.json` + `CLIP-INDEX.json` (slot/scene vocabulary), `moveset-library/animations/UAL-CC0.json` (86-clip CC0 map incl. UAL2 pointer), `game/assets/anim/oss/community/wired-clips.json` (55-move CMU base map), `game/assets/anim/t7/INDEX.json` (read as the UNRESOLVED warning — do not pull T7 banks expecting clips). These are kilobytes and define what everything else means.
2. **Named move/attack clips next.** The 16 CMU fighting BVHs (boxing → punches/kicks → karate → blocks, §1B) + the 9 community FBX conversions (already FBX, retarget-ready, with the 55-move map). These are the only in-repo, commercially-safe attack motions. Note the retarget precondition: `wired-clips.json` entries are all `pending-gpu-retarget` with clip_trim/hit_frame UNMAPPED — the GPU retarget/classifier run fills those, it is not done.
3. **Humanoid character sets next.** Quaternius UAL glTF (web-ready) + UAL1 FBX (fuller set) + the 8 CC0 part GLBs, retargeted via `lab/skeleton` WH-Canonical-22 + `cmu_to_wh.json`/`mixamo_to_wh.json` + `tools/anim-retarget/retarget_rot.py`/`retarget_blender.py` (the exact cape-jones-proven path). This is the locomotion base layer (idle/walk/run/jump) for humanoid Mochiichao characters and NPCs.
4. **Long tail last, and mostly NOT pulled.** Cape-jones 12 GLBs: pull the MOTION only, by re-running the CMU retarget onto an original rig — never the baked files (T7-Alisa rig). Owner motion bank: only after a license check confirms the “owner-granted” claim covers public redistribution (Mixamo account-holder terms say otherwise by default). MADE pantera/megami: only as spec references, never as motion. T3/T7/WWF/WMXIX/Urban Reign/T6 banks, roster meshes, game models: local reference only, in that order of usefulness for study (T3 banks first for move-slot vocabulary, then WWF grapple variety, then the rest) — none go to the public repo.
5. **Do not pull (explicit):** any GLB under `roster/` or `game/assets/models/` (250 + 64 files, 8–92 MB each, commercial/unstated origin); any file under `teardown/` except as local study; the `customization/` part meshes until a license is verified; anything from the private `game-reverse-engineering` repo (T7 MOTA sources) — it is private and out of scope for the public repo.

---

*End of Stage 1 inventory. No animation GLBs were downloaded, nothing was wired, nothing was pushed. Next stage needs: approval to pull the §5 order (indexes → CMU/Quaternius), and a decision on the cape-jones motion re-retarget (new rig target) before any cape-jones motion is used.*
