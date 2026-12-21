# Human 432 art-ship inventory — 2026-10-27 (READ-ONLY investigation, NOT a PR)

Repo: mhvnsnt/Mochiichao-Diamond-Version-2d-fresh-start. Main head verified via GitHub API (git trees, recursive, not truncated): **b79529fcfa6ece033c86f4c544daed6620a211dd** (protected: true). This matches the claimed starting head b79529fc.
Local staged root: `~/workspace/mochiichao-work/human-characters/in-game-sheets/` (atlas PNGs + manifests + step-8 JSONs + source webps). No repo file was modified, no PR created, nothing uploaded. No file was re-rendered, renamed, or altered.

## Headline recount (see §6 for the step-count discrepancy — do NOT quote 113 without its definition)

| Measure | Claimed | Verified here |
|---|---|---|
| Main head | b79529fc | b79529fcfa6ece033c86f4c544daed6620a211dd — CONFIRMED |
| Atlas characters on main | 38 (18 core100 + 9 dojo/elite + 10 admin) | 38 CONFIRMED, none missing: Player A (baseline) + 18 core100 + 9 dojo/elite + 10 admin (incl. Tamsen redesign). See §5. The '18' is the #234 core100 closing-delta group; core atlas characters total 19 (Player A + 18). |
| Wired slots | 304/432 = 70.4% via PR #265 | NOT re-verified here (wiring code was out of scope; atlas presence only). 38 atlas characters x 8 = 304 arithmetic holds. |
| Battle-back webps on main, unwired | 15 | CONFIRMED: exactly the 15 back-only characters' cleaned backs under `src/assets/human-characters/in-game-sheets/battle-backs-2026-10-26/` (PR #245 pattern). Ferry has NO back on main. |
| Art on main | 319/432 = 73.8% | CONSISTENT under the established atlas convention: 304 wired + 15 backs on main = 319. |
| Not in game | 128/432 = 29.6% | CONSISTENT: 432 − 304 = 128 = 15 backs on main unwired + staged steps (see §6). |
| Staged-only steps (claimed) | 113 = 105 + 8 | DISCREPANCY — see §6. Segment-delta verified = 112 steps (16 x 7). Strict file-absence = 128 steps (112 + 16 step-1 models also absent from main). Claimed 113 matches neither consistent convention. |
| Art-ship Tier A files (steps 2–8 back-only + Ferry file set) | — | 99 files, 0 basename collisions with main (verified). See §3. |
| Optional Tier B files (step-1 model sheets, all 16) | — | 16 files, all exist locally. Parent decision whether to ship; see §4. Tier A + Tier B = 115 files. |

## §1 Per-character step tables (from each character's own step-8 JSON; filenames verbatim)

Step key: 1=model, 2=world views, 3=walk frames, 4=battle front/back, 5=portrait, 6=special, 7=data (step-8 JSON), 8=atlas PNG + atlas-manifest JSON. 'On main?' is by exact basename/path against the full main tree at b79529fc, not by slug guess. Step 2 for the 15 back-only characters has NO separate file: world views are derived from walk-sheet row 1 and live inside the atlas. Step 6 is N/A (no file) for 14 back-only characters and for Ferry; Castagnoli is the exception (staff special file).

### announcer
- Step-8 JSON: `announcer-step8-2026-10-26.json`, status: STAGED, SHOW-FIRST, NOT PR'd, NOT WIRED, NOT LIVE
- Counted (verbatim, abridged): Arena Announcer 1/8 -> 8/8 this segment (+7: world views derived from walk row 1, walk frames, battle front, portrait, special N/A confirmed, data, atlas+manifest). Battle back NOT generated — announcer is a non-battle s
- 1_model_sheet: HAVE (v1, pre-existing)
- 2_world_views: HAVE this segment — derived from walk sheet row 1 idle views (front/back/left/right), same method as prior trainer atlases
- 3_walk_frames: HAVE this segment: in-game-sheets/media-generation-announcer-walk-frames-v1-2026-0-43646007-f666-4337-baba-d267aea49505.webp — 2 bands x 4 runs (top: front idle, front step, back idle, back step; bottom: left idle, left step, right idle, right step)
- 4_battle_front_back: HAVE (front) this segment: in-game-sheets/media-generation-announcer-battle-front-v1-2026-0-cf45f93d-fd3e-49cd-be86-5174f183bb44.webp. BACK owed only if she becomes a battler
- 5_portrait: HAVE this segment: in-game-sheets/media-generation-announcer-portrait-v1-2026-10-0-37dae204-521a-453d-a70d-ece41e0a01d6.webp
- 6_special_action: N/A CONFIRMED — no special-action variant for this character in canon files
- 7_data: HAVE (this file)
- 8_atlas_64x64_manifest: HAVE this segment: in-game-sheets/announcer-atlas-64x64.png (256x256, 14 cells) + announcer-atlas-manifest.json, cut with cut_atlas_generic.py run detection (bands [[19,555],[579,1101]]), world 0:0,0:2,1:0,1:2, steps 0:1,0:3,1:1,1:3, battle=front v1, portrait=v1
- On main: cleaned battle back ONLY (`battle-backs-2026-10-26/announcer-battle-back-2026-10-26.webp`). Atlas, manifest, step-8 JSON, walk, front, portrait, staff (Castagnoli only): NOT on main.

### castagnoli
- Step-8 JSON: `castagnoli-step8-2026-10-26.json`, status: STAGED, SHOW-FIRST, NOT PR'd, NOT WIRED, NOT LIVE
- Counted (verbatim, abridged): Castagnoli 1/8 -> 8/8 this segment (+7: world views derived from walk row 1, walk frames, battle front, portrait, special HAVE via staff battle-front special, data, atlas+manifest). Battle back NOT generated — boss is fo
- 1_model_sheet: HAVE (v5 rose, pre-existing, current regular default; v4 staff is dramatic-only)
- 2_world_views: HAVE this segment — derived from walk sheet row 1 idle views (front/back/left/right), same method as prior trainer atlases
- 3_walk_frames: HAVE this segment: in-game-sheets/media-generation-castagnoli-walk-frames-v1-2026-0-784bc9c5-d8e7-4629-8183-4a82ce93b8b2.webp — 2 bands x 4 runs (top: front idle, front step, back idle, back step; bottom: left idle, left step, right idle, right step)
- 4_battle_front_back: HAVE (front) this segment: in-game-sheets/media-generation-castagnoli-battle-front-v1-202-0-f3b64f5e-f209-4cd6-85ed-acec398d3040.webp. BACK owed only if he becomes a playable/swappable battler
- 5_portrait: HAVE this segment: in-game-sheets/media-generation-castagnoli-portrait-v1-2026-10-0-2ece7c9d-9941-4fa7-a813-7612d8c979a4.webp
- 6_special_action: HAVE this segment (staff battle-front special): in-game-sheets/media-generation-castagnoli-battle-front-staff-0-22536097-c9d4-4578-9518-2a315ed411dc.webp — tall dark staff with gold trim, dramatic-only beats
- 7_data: HAVE (this file)
- 8_atlas_64x64_manifest: HAVE this segment: in-game-sheets/castagnoli-atlas-64x64.png (256x256, 14 cells) + castagnoli-atlas-manifest.json, cut with cut_atlas_generic.py run detection (bands [[20,558],[578,1100]]), world 0:0,0:2,1:0,1:2, steps 0:1,0:3,1:1,1:3, battle=front v1 (rose), portrait=v1; staff special is a separate file, NOT an atlas cell
- On main: cleaned battle back ONLY (`battle-backs-2026-10-26/castagnoli-battle-back-2026-10-26.webp`). Atlas, manifest, step-8 JSON, walk, front, portrait, staff (Castagnoli only): NOT on main.

### champion-mythar
- Step-8 JSON: `champion-mythar-step8-2026-10-26.json`, status: STAGED, SHOW-FIRST, NOT PR'd, NOT WIRED, NOT LIVE
- Counted (verbatim, abridged): Champion Mythar (human) 1/8 -> 8/8 on art steps this segment (+7: world views derived from walk row 1, walk frames, battle front, portrait, special N/A confirmed, data, atlas+manifest). Battle back NOT generated — champi
- 1_model_sheet: HAVE (v1, pre-existing)
- 2_world_views: HAVE this segment — derived from walk sheet row 1 idle views (front/back/left/right), same method as prior trainer atlases
- 3_walk_frames: HAVE this segment: in-game-sheets/media-generation-champion-mythar-walk-frames-v1-0-7f868f26-69bb-47aa-a06a-00626282426a.webp — 2 bands x 4 runs (top: front idle, front step, back idle, back step; bottom: left idle, left step, right idle, right step)
- 4_battle_front_back: HAVE (front) this segment: in-game-sheets/media-generation-champion-mythar-battle-front-v-0-fa8d1d17-d9bd-4122-8941-549560961d11.webp. BACK owed only if she becomes a playable/swappable battler
- 5_portrait: HAVE this segment: in-game-sheets/media-generation-champion-mythar-portrait-v1-20-0-3342eae0-8b17-4c8e-a200-53001aef19a0.webp
- 6_special_action: N/A CONFIRMED — no separate special-action variant for this character in canon files (orb presentation is her standard battle pose, not a separate variant sheet)
- 7_data: HAVE (this file)
- 8_atlas_64x64_manifest: HAVE this segment: in-game-sheets/champion-mythar-atlas-64x64.png (256x256, 14 cells) + champion-mythar-atlas-manifest.json, cut with cut_atlas_generic.py run detection (bands [[9,556],[573,1100]]), world 0:0,0:2,1:0,1:2, steps 0:1,0:3,1:1,1:3, battle=front v1, portrait=v1
- On main: cleaned battle back ONLY (`battle-backs-2026-10-26/champion-mythar-battle-back-2026-10-26.webp`). Atlas, manifest, step-8 JSON, walk, front, portrait, staff (Castagnoli only): NOT on main.

### cowboy
- Step-8 JSON: `cowboy-step8-2026-10-26.json`, status: STAGED, SHOW-FIRST, NOT PR'd, NOT WIRED, NOT LIVE
- Counted (verbatim, abridged): Cowboy Farmer Kid 1/8 -> 8/8 this segment (+7: world views derived from walk row 1, walk frames, battle front, portrait, special N/A confirmed, data, atlas+manifest). Battle back NOT generated — cowboy is fought front-fa
- 1_model_sheet: HAVE (pre-existing)
- 2_world_views: HAVE this segment — derived from walk sheet row 1 idle views (front/back/left/right), same method as prior trainer atlases
- 3_walk_frames: HAVE this segment: in-game-sheets/media-generation-cowboy-walk-frames-v1-2026-10-0-211ca64c-c627-4c14-a133-fa581bc73e0e.webp — 2 bands x 4 runs (top: front idle, front step, back idle, back step; bottom: left idle, left step, right idle, right step)
- 4_battle_front_back: HAVE (front) this segment: in-game-sheets/media-generation-cowboy-battle-front-v1-2026-10-0-2c6780d0-6838-48a2-a1db-2a2b44977138.webp. BACK owed only if he becomes a playable/swappable battler
- 5_portrait: HAVE this segment: in-game-sheets/media-generation-cowboy-portrait-v1-2026-10-26-0-1f8e288b-8559-4d4a-a803-be5be4413ceb.webp
- 6_special_action: N/A CONFIRMED — no special-action variant for this character in canon files
- 7_data: HAVE (this file)
- 8_atlas_64x64_manifest: HAVE this segment: in-game-sheets/cowboy-atlas-64x64.png (256x256, 14 cells) + cowboy-atlas-manifest.json, cut with cut_atlas_generic.py run detection (bands [[13,559],[571,1112]]), world 0:0,0:2,1:0,1:2, steps 0:1,0:3,1:1,1:3, battle=front v1, portrait=v1
- On main: cleaned battle back ONLY (`battle-backs-2026-10-26/cowboy-battle-back-2026-10-26.webp`). Atlas, manifest, step-8 JSON, walk, front, portrait, staff (Castagnoli only): NOT on main.

### flame-tee
- Step-8 JSON: `flame-tee-step8-2026-10-26.json`, status: STAGED, SHOW-FIRST, NOT PR'd, NOT WIRED, NOT LIVE
- Counted (verbatim, abridged): Flame Tee 1/8 -> 8/8 this segment (+7: world views derived from walk row 1, walk frames, battle front, portrait, special N/A confirmed, data, atlas+manifest). Battle back NOT generated — townsperson is a non-battle secon
- 1_model_sheet: HAVE (v1, pre-existing)
- 2_world_views: HAVE this segment — derived from walk sheet row 1 idle views (front/back/left/right), same method as prior trainer atlases
- 3_walk_frames: HAVE this segment: in-game-sheets/media-generation-flame-tee-walk-frames-v1-2026-0-0ad65411-f12b-4b15-98ee-968dc09a1def.webp — 2 bands x 4 runs (top: front idle, front step, back idle, back step; bottom: left idle, left step, right idle, right step)
- 4_battle_front_back: HAVE (front) this segment: in-game-sheets/media-generation-flame-tee-battle-front-v1-2026-0-e81e8ec6-fa81-41ff-9314-6b6120cc3883.webp. BACK owed only if she becomes a battler
- 5_portrait: HAVE this segment: in-game-sheets/media-generation-flame-tee-portrait-v1-2026-10-0-79345c51-334f-42e3-bd5f-414141bdd5e2.webp
- 6_special_action: N/A CONFIRMED — no special-action variant for this character in canon files
- 7_data: HAVE (this file)
- 8_atlas_64x64_manifest: HAVE this segment: in-game-sheets/flame-tee-atlas-64x64.png (256x256, 14 cells) + flame-tee-atlas-manifest.json, cut with cut_atlas_generic.py run detection (bands [[11,561],[585,1106]]), world 0:0,0:2,1:0,1:2, steps 0:1,0:3,1:1,1:3, battle=front v1, portrait=v1
- On main: cleaned battle back ONLY (`battle-backs-2026-10-26/flame-tee-battle-back-2026-10-26.webp`). Atlas, manifest, step-8 JSON, walk, front, portrait, staff (Castagnoli only): NOT on main.

### garden-race-official
- Step-8 JSON: `garden-race-official-step8-2026-10-26.json`, status: STAGED, SHOW-FIRST, NOT PR'd, NOT WIRED, NOT LIVE
- Counted (verbatim, abridged): Garden Race Official 1/8 -> 8/8 this segment (+7: world views derived from walk row 1, walk frames, battle front, portrait, special N/A confirmed, data, atlas+manifest). Battle back NOT generated — official is a non-batt
- 1_model_sheet: HAVE (v2, pre-existing, current)
- 2_world_views: HAVE this segment — derived from walk sheet row 1 idle views (front/back/left/right), same method as prior trainer atlases
- 3_walk_frames: HAVE this segment: in-game-sheets/media-generation-garden-race-official-walk-fram-0-19b76f01-fb74-43b9-b485-459cd4d9e2a0.webp — 2 bands x 4 runs. LAYOUT CAVEAT (flagged, not hidden): top row is front idle, front step, back idle, right-side step; bottom row is left idle, left step, right idle, right step. There is NO true back-step frame in this sheet
- 4_battle_front_back: HAVE (front) this segment: in-game-sheets/media-generation-garden-race-official-battle-fr-0-dd92f13c-03c7-4c3d-8178-31b96a769738.webp. BACK owed only if she becomes a battler
- 5_portrait: HAVE this segment: in-game-sheets/media-generation-garden-race-official-portrait-0-19e814be-8899-4ac2-ac8d-3196f837aaa3.webp
- 6_special_action: N/A CONFIRMED — no special-action variant for this character in canon files
- 7_data: HAVE (this file)
- 8_atlas_64x64_manifest: HAVE this segment: in-game-sheets/garden-race-official-atlas-64x64.png (256x256, 14 cells) + garden-race-official-atlas-manifest.json, cut with cut_atlas_generic.py run detection (bands [[22,569],[583,1099]]), world 0:0,0:2,1:0,1:2, steps 0:1,0:3,1:1,1:3, battle=front v1, portrait=v1. CAVEAT carried into atlas: the cell named walk_back_step actually shows a right-side step (see step 3); a clean back-step redraw is owed if the game needs a true back step
- On main: cleaned battle back ONLY (`battle-backs-2026-10-26/garden-race-official-battle-back-2026-10-26.webp`). Atlas, manifest, step-8 JSON, walk, front, portrait, staff (Castagnoli only): NOT on main.

### hacker-grunt
- Step-8 JSON: `hacker-grunt-step8-2026-10-26.json`, status: STAGED, SHOW-FIRST, NOT PR'd, NOT WIRED, NOT LIVE
- Counted (verbatim, abridged): Hacker Grunt 1/8 -> 8/8 this segment (+7: world views derived from walk row 1, walk frames, battle front, portrait, special N/A confirmed, data, atlas+manifest). Battle back NOT generated — grunt is fought front-facing; 
- 1_model_sheet: HAVE (v1, pre-existing)
- 2_world_views: HAVE this segment — derived from walk sheet row 1 idle views (front/back/left/right), same method as prior trainer atlases
- 3_walk_frames: HAVE this segment: in-game-sheets/media-generation-hacker-grunt-walk-frames-v1-20-0-6bf08830-4062-4e43-a520-8ab95427873a.webp — 2 bands x 4 runs (top: front idle, front step, back idle, back step; bottom: left idle, left step, right idle, right step)
- 4_battle_front_back: HAVE (front) this segment: in-game-sheets/media-generation-hacker-grunt-battle-front-v1-2-0-886456c6-c9b0-4be6-a8fb-e06c67220727.webp. BACK owed only if he becomes a playable/swappable battler
- 5_portrait: HAVE this segment: in-game-sheets/media-generation-hacker-grunt-portrait-v1-2026-0-e96614c1-1e24-4d8e-aeb3-7d13a39e1c11.webp
- 6_special_action: N/A CONFIRMED — no special-action variant for this character in canon files
- 7_data: HAVE (this file)
- 8_atlas_64x64_manifest: HAVE this segment: in-game-sheets/hacker-grunt-atlas-64x64.png (256x256, 14 cells) + hacker-grunt-atlas-manifest.json, cut with cut_atlas_generic.py run detection (bands [[14,559],[574,1102]]), world 0:0,0:2,1:0,1:2, steps 0:1,0:3,1:1,1:3, battle=front v1, portrait=v1
- On main: cleaned battle back ONLY (`battle-backs-2026-10-26/hacker-grunt-battle-back-2026-10-26.webp`). Atlas, manifest, step-8 JSON, walk, front, portrait, staff (Castagnoli only): NOT on main.

### hoshino
- Step-8 JSON: `hoshino-step8-2026-10-26.json`, status: STAGED, SHOW-FIRST, NOT PR'd, NOT WIRED, NOT LIVE
- Counted (verbatim, abridged): Hoshino 1/8 -> 8/8 this segment (+7: world views derived from walk row 1, walk frames, battle front, portrait, special N/A confirmed, data, atlas+manifest). Battle back NOT generated — Hoshino is fought front-facing; bat
- 1_model_sheet: HAVE (pre-existing)
- 2_world_views: HAVE this segment — derived from walk sheet row 1 idle views (front/back/left/right), same method as prior trainer atlases
- 3_walk_frames: HAVE this segment: in-game-sheets/media-generation-hoshino-walk-frames-v1-2026-10-0-b366b527-70fc-4be8-ba49-a82550b9b935.webp — 2 bands x 4 runs (top: front idle, front step, back idle, back step; bottom: left idle, left step, right idle, right step)
- 4_battle_front_back: HAVE (front) this segment: in-game-sheets/media-generation-hoshino-battle-front-v1-2026-1-0-d2b5ac0c-9a14-44d2-9e2d-6baf2f3d362e.webp. BACK owed only if he becomes a playable/swappable battler
- 5_portrait: HAVE this segment: in-game-sheets/media-generation-hoshino-portrait-v1-2026-10-26-0-23d0d0c5-365e-4e10-95a1-072a339b1e30.webp
- 6_special_action: N/A CONFIRMED — no special-action variant for this character in canon files (stage showmanship is his battle pose, not a separate variant sheet)
- 7_data: HAVE (this file)
- 8_atlas_64x64_manifest: HAVE this segment: in-game-sheets/hoshino-atlas-64x64.png (256x256, 14 cells) + hoshino-atlas-manifest.json, cut with cut_atlas_generic.py run detection (bands [[17,566],[584,1107]]), world 0:0,0:2,1:0,1:2, steps 0:1,0:3,1:1,1:3, battle=front v1, portrait=v1
- On main: cleaned battle back ONLY (`battle-backs-2026-10-26/hoshino-battle-back-2026-10-26.webp`). Atlas, manifest, step-8 JSON, walk, front, portrait, staff (Castagnoli only): NOT on main.

### junkyard
- Step-8 JSON: `junkyard-step8-2026-10-26.json`, status: STAGED, SHOW-FIRST, NOT PR'd, NOT WIRED, NOT LIVE
- Counted (verbatim, abridged): Junkyard 1/8 -> 8/8 this segment (+7: world views derived from walk row 1, walk frames, battle front, portrait, special N/A confirmed, data, atlas+manifest). Battle back NOT generated — townsperson is a non-battle second
- 1_model_sheet: HAVE (v1, pre-existing)
- 2_world_views: HAVE this segment — derived from walk sheet row 1 idle views (front/back/left/right), same method as prior trainer atlases
- 3_walk_frames: HAVE this segment: in-game-sheets/media-generation-junkyard-walk-frames-v1-2026-1-0-8eeaba09-c0bb-428a-84ce-c466db7237a1.webp — 2 bands x 4 runs (top: front idle, front step, back idle, back step; bottom: left idle, left step, right idle, right step)
- 4_battle_front_back: HAVE (front) this segment: in-game-sheets/media-generation-junkyard-battle-front-v1-2026-0-66e9481a-d3d0-4f1a-9ec2-f559073c0c2a.webp. BACK owed only if he becomes a battler
- 5_portrait: HAVE this segment: in-game-sheets/media-generation-junkyard-portrait-v1-2026-10-2-0-3b0e3f3c-af8e-499e-a73a-640497b36967.webp
- 6_special_action: N/A CONFIRMED — no special-action variant for this character in canon files
- 7_data: HAVE (this file)
- 8_atlas_64x64_manifest: HAVE this segment: in-game-sheets/junkyard-atlas-64x64.png (256x256, 14 cells) + junkyard-atlas-manifest.json, cut with cut_atlas_generic.py run detection (bands [[24,557],[582,1096]]), world 0:0,0:2,1:0,1:2, steps 0:1,0:3,1:1,1:3, battle=front v1, portrait=v1
- On main: cleaned battle back ONLY (`battle-backs-2026-10-26/junkyard-battle-back-2026-10-26.webp`). Atlas, manifest, step-8 JSON, walk, front, portrait, staff (Castagnoli only): NOT on main.

### lab-assistant
- Step-8 JSON: `lab-assistant-step8-2026-10-26.json`, status: STAGED, SHOW-FIRST, NOT PR'd, NOT WIRED, NOT LIVE
- Counted (verbatim, abridged): Lab Assistant 1/8 -> 8/8 this segment (+7: world views derived from walk row 1, walk frames, battle front, portrait, special N/A confirmed, data, atlas+manifest). Battle back NOT generated — assistant is a non-battle sec
- 1_model_sheet: HAVE (pre-existing)
- 2_world_views: HAVE this segment — derived from walk sheet column-1 idle views (front/back/left/right), same run-detection method as prior atlases
- 3_walk_frames: HAVE this segment: in-game-sheets/media-generation-lab-assistant-walk-frames-v1-2-0-beaded29-e3a8-487d-bad7-614b88df3d20.webp — 4 bands x 2 runs (band 0: front idle, front step; band 1: back idle, back step; band 2: left idle, left step; band 3: right idle, right step)
- 4_battle_front_back: HAVE (front) this segment: in-game-sheets/media-generation-lab-assistant-battle-front-v1-0-98fdca8f-6318-4c13-83ee-db7101da8a2b.webp. BACK owed only if she becomes a battler
- 5_portrait: HAVE this segment: in-game-sheets/media-generation-lab-assistant-portrait-v1-2026-0-35966e39-d1b9-49ab-a093-cee5a308405f.webp
- 6_special_action: N/A CONFIRMED — no special-action variant for this character in canon files (her signature jacket is her standard look, not a special variant sheet)
- 7_data: HAVE (this file)
- 8_atlas_64x64_manifest: HAVE this segment: in-game-sheets/lab-assistant-atlas-64x64.png (256x256, 14 cells) + lab-assistant-atlas-manifest.json, cut with cut_atlas_generic.py run detection (bands [[28,503],[507,943],[949,1400],[1407,1885]]), world 0:0,1:0,2:0,3:0, steps 0:1,1:1,2:1,3:1, battle=front v1, portrait=v1
- On main: cleaned battle back ONLY (`battle-backs-2026-10-26/lab-assistant-battle-back-2026-10-26.webp`). Atlas, manifest, step-8 JSON, walk, front, portrait, staff (Castagnoli only): NOT on main.

### lin
- Step-8 JSON: `lin-step8-2026-10-26.json`, status: STAGED, SHOW-FIRST, NOT PR'd, NOT WIRED, NOT LIVE
- Counted (verbatim, abridged): Lin 1/8 -> 8/8 this segment (+7: world views derived from walk row 1, walk frames, battle front, portrait, special N/A confirmed, data, atlas+manifest). Battle back NOT generated — Lin is fought front-facing as a dojo le
- 1_model_sheet: HAVE (v2, pre-existing, current; v1 superseded)
- 2_world_views: HAVE this segment — derived from walk sheet row 1 idle views (front/back/left/right), same method as prior trainer atlases
- 3_walk_frames: HAVE this segment: in-game-sheets/media-generation-lin-walk-frames-v1-2026-10-26-0-50583379-6a6e-47a1-8716-cc4f7a957ea8.webp — 2 bands x 4 runs (top: front idle, front step, back idle, back step; bottom: left idle, left step, right idle, right step)
- 4_battle_front_back: HAVE (front) this segment: in-game-sheets/media-generation-lin-battle-front-v1-2026-10-26-0-8440ef88-4061-4756-989e-348e112733b7.webp. BACK owed only if he becomes a playable/swappable battler
- 5_portrait: HAVE this segment: in-game-sheets/media-generation-lin-portrait-v1-2026-10-26-0-560340e2-d97f-4f9b-aa6e-b445ebb01241.webp
- 6_special_action: N/A CONFIRMED — no special-action variant for this character in canon files
- 7_data: HAVE (this file)
- 8_atlas_64x64_manifest: HAVE this segment: in-game-sheets/lin-atlas-64x64.png (256x256, 14 cells) + lin-atlas-manifest.json, cut with cut_atlas_generic.py run detection (bands [[11,567],[586,1104]]), world 0:0,0:2,1:0,1:2, steps 0:1,0:3,1:1,1:3, battle=front v1, portrait=v1
- On main: cleaned battle back ONLY (`battle-backs-2026-10-26/lin-battle-back-2026-10-26.webp`). Atlas, manifest, step-8 JSON, walk, front, portrait, staff (Castagnoli only): NOT on main.

### logo-tee
- Step-8 JSON: `logo-tee-step8-2026-10-26.json`, status: STAGED, SHOW-FIRST, NOT PR'd, NOT WIRED, NOT LIVE
- Counted (verbatim, abridged): Logo Tee 1/8 -> 8/8 this segment (+7: world views derived from walk row 1, walk frames, battle front, portrait, special N/A confirmed, data, atlas+manifest). Battle back NOT generated — townsperson is a non-battle second
- 1_model_sheet: HAVE (v1, pre-existing)
- 2_world_views: HAVE this segment — derived from walk sheet row 1 idle views (front/back/left/right), same method as prior trainer atlases
- 3_walk_frames: HAVE this segment: in-game-sheets/media-generation-logo-tee-walk-frames-v1-2026-1-0-df5ebbc3-3e1f-4f3c-af9d-b56fc7b0127f.webp — 2 bands x 4 runs (top: front idle, front step, back idle, back step; bottom: left idle, left step, right idle, right step)
- 4_battle_front_back: HAVE (front) this segment: in-game-sheets/media-generation-logo-tee-battle-front-v1-2026-0-9125b71c-3974-4ca2-a585-dc4fd5f659a2.webp. BACK owed only if he becomes a battler
- 5_portrait: HAVE this segment: in-game-sheets/media-generation-logo-tee-portrait-v1-2026-10-2-0-34486cb4-aa52-49b1-a268-239b1702afd6.webp
- 6_special_action: N/A CONFIRMED — no special-action variant for this character in canon files
- 7_data: HAVE (this file)
- 8_atlas_64x64_manifest: HAVE this segment: in-game-sheets/logo-tee-atlas-64x64.png (256x256, 14 cells) + logo-tee-atlas-manifest.json, cut with cut_atlas_generic.py run detection (bands [[17,569],[588,1103]]), world 0:0,0:2,1:0,1:2, steps 0:1,0:3,1:1,1:3, battle=front v1, portrait=v1
- On main: cleaned battle back ONLY (`battle-backs-2026-10-26/logo-tee-battle-back-2026-10-26.webp`). Atlas, manifest, step-8 JSON, walk, front, portrait, staff (Castagnoli only): NOT on main.

### pc-clerk
- Step-8 JSON: `pc-clerk-step8-2026-10-26.json`, status: STAGED, SHOW-FIRST, NOT PR'd, NOT WIRED, NOT LIVE
- Counted (verbatim, abridged): PC Clerk 1/8 -> 8/8 this segment (+7: world views derived from walk row 1, walk frames, battle front, portrait, special N/A confirmed, data, atlas+manifest). Battle back NOT generated — clerk is a non-battle secondary; b
- 1_model_sheet: HAVE (v1, pre-existing)
- 2_world_views: HAVE this segment — derived from walk sheet row 1 idle views (front/back/left/right), same method as prior trainer atlases
- 3_walk_frames: HAVE this segment: in-game-sheets/media-generation-pc-clerk-walk-frames-v1-2026-1-0-916fc8a7-ebc8-454f-bbab-5c606dec3908.webp — 2 bands x 4 runs (top: front idle, front step, back idle, back step; bottom: left idle, left step, right idle, right step)
- 4_battle_front_back: HAVE (front) this segment: in-game-sheets/media-generation-pc-clerk-battle-front-v1-2026-0-3784b13b-ee36-41e3-abbe-f7266ca57312.webp. BACK owed only if she becomes a battler
- 5_portrait: HAVE this segment: in-game-sheets/media-generation-pc-clerk-portrait-v1-2026-10-2-0-4e741f6b-590b-4ed0-8f06-e9a8360f3068.webp
- 6_special_action: N/A CONFIRMED — no special-action variant for this character in canon files
- 7_data: HAVE (this file)
- 8_atlas_64x64_manifest: HAVE this segment: in-game-sheets/pc-clerk-atlas-64x64.png (256x256, 14 cells) + pc-clerk-atlas-manifest.json, cut with cut_atlas_generic.py run detection (bands [[21,554],[582,1095]]), world 0:0,0:2,1:0,1:2, steps 0:1,0:3,1:1,1:3, battle=front v1, portrait=v1
- On main: cleaned battle back ONLY (`battle-backs-2026-10-26/pc-clerk-battle-back-2026-10-26.webp`). Atlas, manifest, step-8 JSON, walk, front, portrait, staff (Castagnoli only): NOT on main.

### racing
- Step-8 JSON: `racing-step8-2026-10-26.json`, status: STAGED, SHOW-FIRST, NOT PR'd, NOT WIRED, NOT LIVE
- Counted (verbatim, abridged): Racing 1/8 -> 8/8 on STEP-8 this segment (+7: world views derived from walk row 1, walk frames, battle front, portrait, special N/A confirmed, data, atlas+manifest). Battle back NOT generated — townsperson is a non-battl
- 1_model_sheet: HAVE (kanji v3 design; v2 file is the approved shirt design reference)
- 2_world_views: HAVE this segment — derived from walk sheet column-1 idle views (front/back/left/right), same run-detection method as prior atlases
- 3_walk_frames: HAVE this segment: in-game-sheets/media-generation-racing-walk-frames-v1-2026-10-0-53c8d4e4-00d2-4c9c-964b-b41c32251872.webp — 4 bands x 2 runs (band 0: front idle, front step; band 1: back idle, back step; band 2: left idle, left step; band 3: right idle, right step)
- 4_battle_front_back: HAVE (front) this segment: in-game-sheets/media-generation-racing-battle-front-v1-2026-10-0-41054b49-37e7-4467-af6a-6bce177eeacd.webp. BACK owed only if he becomes a battler
- 5_portrait: HAVE this segment: in-game-sheets/media-generation-racing-portrait-v1-2026-10-26-0-547691b8-c89c-4227-990f-3f8025b9e398.webp
- 6_special_action: N/A CONFIRMED — no special-action variant for this character in canon files
- 7_data: HAVE (this file)
- 8_atlas_64x64_manifest: HAVE this segment: in-game-sheets/racing-atlas-64x64.png (256x256, 14 cells) + racing-atlas-manifest.json, cut with cut_atlas_generic.py run detection (bands [[39,566],[585,1089],[1117,1627],[1651,2189]]), world 0:0,1:0,2:0,3:0, steps 0:1,1:1,2:1,3:1, battle=front v1, portrait=v1
- On main: cleaned battle back ONLY (`battle-backs-2026-10-26/racing-battle-back-2026-10-26.webp`). Atlas, manifest, step-8 JSON, walk, front, portrait, staff (Castagnoli only): NOT on main.

### terra
- Step-8 JSON: `terra-step8-2026-10-26.json`, status: STAGED, SHOW-FIRST, NOT PR'd, NOT WIRED, NOT LIVE
- Counted (verbatim, abridged): Terra 1/8 -> 8/8 this segment (+7: world views derived from walk row 1, walk frames, battle front, portrait, special N/A confirmed, data, atlas+manifest). Battle back NOT generated — Terra is fought front-facing; battle 
- 1_model_sheet: HAVE (Warp A, pre-existing, current)
- 2_world_views: HAVE this segment — derived from walk sheet row 1 idle views (front/back/left/right), same method as prior trainer atlases
- 3_walk_frames: HAVE this segment: in-game-sheets/media-generation-terra-walk-frames-v1-2026-10-2-0-8fbc5ab4-9d56-4b27-8f9b-a2d34429253a.webp — 2 bands x 4 runs (top: front idle, front step, back idle, back step; bottom: left idle, left step, right idle, right step)
- 4_battle_front_back: HAVE (front) this segment: in-game-sheets/media-generation-terra-battle-front-v1-2026-10-0-0fc43ccb-8791-47f3-b776-fabe23f7b7cd.webp. BACK owed only if she becomes a playable/swappable battler
- 5_portrait: HAVE this segment: in-game-sheets/media-generation-terra-portrait-v1-2026-10-26-0-fb673e8c-419f-4f9e-ac0b-ef9e9d34a8cb.webp
- 6_special_action: N/A CONFIRMED — no special-action variant for this character in canon files
- 7_data: HAVE (this file)
- 8_atlas_64x64_manifest: HAVE this segment: in-game-sheets/terra-atlas-64x64.png (256x256, 14 cells) + terra-atlas-manifest.json, cut with cut_atlas_generic.py run detection (bands [[13,557],[570,1106]]), world 0:0,0:2,1:0,1:2, steps 0:1,0:3,1:1,1:3, battle=front v1, portrait=v1
- On main: cleaned battle back ONLY (`battle-backs-2026-10-26/terra-battle-back-2026-10-26.webp`). Atlas, manifest, step-8 JSON, walk, front, portrait, staff (Castagnoli only): NOT on main.

### ferry-captain (two step-8 JSONs: partial + complete)
- `ferry-captain-step8-2026-10-26.json`: 1/8 → 4/8 (battle front/back, portrait, data). Steps 2/3/8 OWED in that file. SUPERSEDED by the b-file below — do NOT ship this partial as the data file.
- `ferry-captain-step8-2026-10-26b.json`: 4/8 → 8/8 (world views, walk frames, atlas+manifest, special N/A confirmed). THIS is the canonical data file to ship.
- 1_model_sheet: HAVE (v1, pre-existing)
- 2_world_views: HAVE this segment: in-game-sheets/media-generation-ferry-captain-world-views-v1-2-0-2e911a23-6c02-46e6-931e-1a7632169c15.webp — front/back/left/right, eye-check PASS as draft
- 3_walk_frames: HAVE this segment: in-game-sheets/media-generation-ferry-captain-walk-frames-v1-2-0-83556323-76ff-4119-8662-92f89d9f98cb.webp — 2 bands x 4 runs (top: front idle, front step, back idle, back step; bottom: left idle, left step, right idle, right step), eye-check PASS as draft
- 4_battle_front_back: HAVE (draft v1, prior segment): front media-generation-ferry-captain-battle-front-v1-0-e0386a19-4539-4241-8059-999b45e8597f.webp; back media-generation-ferry-captain-battle-back-v1-0-f5850078-fdbb-4ec4-bddd-969b8647a6a7.webp. Atlas battle cell uses the FRONT; back staged separately
- 5_portrait: HAVE (draft v1, prior segment): media-generation-ferry-captain-portrait-v1-0-8331a266-e930-4743-9f1f-5d1a19805645.webp
- 6_special_action: N/A CONFIRMED — no special-action variant for this character in canon files; step counted complete as N/A
- 7_data: HAVE (this file)
- 8_atlas_64x64_manifest: HAVE this segment: in-game-sheets/ferry-captain-atlas-64x64.png (256x256, 14 cells) + ferry-captain-atlas-manifest.json, cut with cut_atlas_generic.py run detection (bands [(22,555),(576,1098)]), world 0:0,0:2,1:0,1:2, steps 0:1,0:3,1:1,1:3, battle=front v1, portrait=v1. Atlas visually checked: all 14 cells populated, 2 blank trailing cells as in prior atlases
- On main: NOTHING. Full-tree grep for 'ferry' at b79529fc returns zero paths — 0 files on main, confirmed. Ferry is the only one of the 16 with a separate world-views file and a raw battle-back file still staged (no cleaned `ferry-captain-battle-back-2026-10-26.webp` exists locally or on main).

## §2 What is already on main (do NOT re-upload)

- 15 cleaned battle backs (PR #245 pattern): `src/assets/human-characters/in-game-sheets/battle-backs-2026-10-26/<slug>-battle-back-2026-10-26.webp` for announcer, castagnoli, champion-mythar, cowboy, flame-tee, garden-race-official, hacker-grunt, hoshino, junkyard, lab-assistant, lin, logo-tee, pc-clerk, racing, terra. All 15 verified present on main; all 15 verified present locally with identical basenames.
- Raw `media-generation-*-battle-back-*.webp` files in the local `battle-backs-2026-10-26/` staging folder for those 15 were NOT shipped by #245 and must NOT be shipped now (cleaned versions already on main). Exception: Ferry's raw back has no cleaned counterpart — see §7.
- Generation sidecar JSONs (`media-generation-*.json`, incl. `media-generation-last-upload-handles.json`): NOT shipped by #234/#245, NOT in this upload list. Step-8 JSONs carry provenance instead.
- Old Tamsin files: ZERO paths containing 'tamsin' anywhere on main (full-tree check). Locally 16 files (atlas, manifest, show, step-8 JSON, 6 sheets + model JSON, 5 generation sidecars) are DO NOT USE / superseded. NEVER ship them; only `admin-tamsen-redesign-*` (already on main) is current.

## §3 Upload list — Tier A (art-ship PR scope: staged segment files, #234/#238/#245 destination patterns)

Destination pattern verified from main: `src/assets/human-characters/in-game-sheets/<basename>` — the same directory #234 (dojo `gin-atlas-64x64.png`, `gin-atlas-manifest.json`, `gin-step8-2026-10-26.json`; core100 `*-atlas-core100-2026-10-26.png`) and #238 (admin `admin-*-atlas-64x64-2026-10-26.png` + `media-generation-admin-*-*.webp` source sheets) used. Back-only/Ferry local basenames already match that pattern, so NO rename is needed for any Tier A file. Every Tier A basename was checked against the full main tree: 0 collisions. Local root for every Tier A file: `~/workspace/mochiichao-work/human-characters/in-game-sheets/`.

### announcer — 6 files
- [8_atlas_64x64_manifest] `announcer-atlas-64x64.png` (127718 bytes) → `src/assets/human-characters/in-game-sheets/announcer-atlas-64x64.png`
- [8_atlas_64x64_manifest] `announcer-atlas-manifest.json` (1784 bytes) → `src/assets/human-characters/in-game-sheets/announcer-atlas-manifest.json`
- [7_data] `announcer-step8-2026-10-26.json` (2262 bytes) → `src/assets/human-characters/in-game-sheets/announcer-step8-2026-10-26.json`
- [4_battle_front_back] `media-generation-announcer-battle-front-v1-2026-0-cf45f93d-fd3e-49cd-be86-5174f183bb44.webp` (368136 bytes) → `src/assets/human-characters/in-game-sheets/media-generation-announcer-battle-front-v1-2026-0-cf45f93d-fd3e-49cd-be86-5174f183bb44.webp`
- [5_portrait] `media-generation-announcer-portrait-v1-2026-10-0-37dae204-521a-453d-a70d-ece41e0a01d6.webp` (254394 bytes) → `src/assets/human-characters/in-game-sheets/media-generation-announcer-portrait-v1-2026-10-0-37dae204-521a-453d-a70d-ece41e0a01d6.webp`
- [3_walk_frames] `media-generation-announcer-walk-frames-v1-2026-0-43646007-f666-4337-baba-d267aea49505.webp` (448244 bytes) → `src/assets/human-characters/in-game-sheets/media-generation-announcer-walk-frames-v1-2026-0-43646007-f666-4337-baba-d267aea49505.webp`

### castagnoli — 7 files
- [8_atlas_64x64_manifest] `castagnoli-atlas-64x64.png` (99927 bytes) → `src/assets/human-characters/in-game-sheets/castagnoli-atlas-64x64.png`
- [8_atlas_64x64_manifest] `castagnoli-atlas-manifest.json` (1785 bytes) → `src/assets/human-characters/in-game-sheets/castagnoli-atlas-manifest.json`
- [7_data] `castagnoli-step8-2026-10-26.json` (3378 bytes) → `src/assets/human-characters/in-game-sheets/castagnoli-step8-2026-10-26.json`
- [6_special_action] `media-generation-castagnoli-battle-front-staff-0-22536097-c9d4-4578-9518-2a315ed411dc.webp` (202836 bytes) → `src/assets/human-characters/in-game-sheets/media-generation-castagnoli-battle-front-staff-0-22536097-c9d4-4578-9518-2a315ed411dc.webp`
- [4_battle_front_back] `media-generation-castagnoli-battle-front-v1-202-0-f3b64f5e-f209-4cd6-85ed-acec398d3040.webp` (174800 bytes) → `src/assets/human-characters/in-game-sheets/media-generation-castagnoli-battle-front-v1-202-0-f3b64f5e-f209-4cd6-85ed-acec398d3040.webp`
- [5_portrait] `media-generation-castagnoli-portrait-v1-2026-10-0-2ece7c9d-9941-4fa7-a813-7612d8c979a4.webp` (260438 bytes) → `src/assets/human-characters/in-game-sheets/media-generation-castagnoli-portrait-v1-2026-10-0-2ece7c9d-9941-4fa7-a813-7612d8c979a4.webp`
- [3_walk_frames] `media-generation-castagnoli-walk-frames-v1-2026-0-784bc9c5-d8e7-4629-8183-4a82ce93b8b2.webp` (258172 bytes) → `src/assets/human-characters/in-game-sheets/media-generation-castagnoli-walk-frames-v1-2026-0-784bc9c5-d8e7-4629-8183-4a82ce93b8b2.webp`

### champion-mythar — 6 files
- [8_atlas_64x64_manifest] `champion-mythar-atlas-64x64.png` (116861 bytes) → `src/assets/human-characters/in-game-sheets/champion-mythar-atlas-64x64.png`
- [8_atlas_64x64_manifest] `champion-mythar-atlas-manifest.json` (1792 bytes) → `src/assets/human-characters/in-game-sheets/champion-mythar-atlas-manifest.json`
- [7_data] `champion-mythar-step8-2026-10-26.json` (2788 bytes) → `src/assets/human-characters/in-game-sheets/champion-mythar-step8-2026-10-26.json`
- [4_battle_front_back] `media-generation-champion-mythar-battle-front-v-0-fa8d1d17-d9bd-4122-8941-549560961d11.webp` (431682 bytes) → `src/assets/human-characters/in-game-sheets/media-generation-champion-mythar-battle-front-v-0-fa8d1d17-d9bd-4122-8941-549560961d11.webp`
- [5_portrait] `media-generation-champion-mythar-portrait-v1-20-0-3342eae0-8b17-4c8e-a200-53001aef19a0.webp` (284822 bytes) → `src/assets/human-characters/in-game-sheets/media-generation-champion-mythar-portrait-v1-20-0-3342eae0-8b17-4c8e-a200-53001aef19a0.webp`
- [3_walk_frames] `media-generation-champion-mythar-walk-frames-v1-0-7f868f26-69bb-47aa-a06a-00626282426a.webp` (359406 bytes) → `src/assets/human-characters/in-game-sheets/media-generation-champion-mythar-walk-frames-v1-0-7f868f26-69bb-47aa-a06a-00626282426a.webp`

### cowboy — 6 files
- [8_atlas_64x64_manifest] `cowboy-atlas-64x64.png` (107169 bytes) → `src/assets/human-characters/in-game-sheets/cowboy-atlas-64x64.png`
- [8_atlas_64x64_manifest] `cowboy-atlas-manifest.json` (1782 bytes) → `src/assets/human-characters/in-game-sheets/cowboy-atlas-manifest.json`
- [7_data] `cowboy-step8-2026-10-26.json` (2592 bytes) → `src/assets/human-characters/in-game-sheets/cowboy-step8-2026-10-26.json`
- [4_battle_front_back] `media-generation-cowboy-battle-front-v1-2026-10-0-2c6780d0-6838-48a2-a1db-2a2b44977138.webp` (258172 bytes) → `src/assets/human-characters/in-game-sheets/media-generation-cowboy-battle-front-v1-2026-10-0-2c6780d0-6838-48a2-a1db-2a2b44977138.webp`
- [5_portrait] `media-generation-cowboy-portrait-v1-2026-10-26-0-1f8e288b-8559-4d4a-a803-be5be4413ceb.webp` (235570 bytes) → `src/assets/human-characters/in-game-sheets/media-generation-cowboy-portrait-v1-2026-10-26-0-1f8e288b-8559-4d4a-a803-be5be4413ceb.webp`
- [3_walk_frames] `media-generation-cowboy-walk-frames-v1-2026-10-0-211ca64c-c627-4c14-a133-fa581bc73e0e.webp` (299394 bytes) → `src/assets/human-characters/in-game-sheets/media-generation-cowboy-walk-frames-v1-2026-10-0-211ca64c-c627-4c14-a133-fa581bc73e0e.webp`

### flame-tee — 6 files
- [8_atlas_64x64_manifest] `flame-tee-atlas-64x64.png` (117342 bytes) → `src/assets/human-characters/in-game-sheets/flame-tee-atlas-64x64.png`
- [8_atlas_64x64_manifest] `flame-tee-atlas-manifest.json` (1783 bytes) → `src/assets/human-characters/in-game-sheets/flame-tee-atlas-manifest.json`
- [7_data] `flame-tee-step8-2026-10-26.json` (2481 bytes) → `src/assets/human-characters/in-game-sheets/flame-tee-step8-2026-10-26.json`
- [4_battle_front_back] `media-generation-flame-tee-battle-front-v1-2026-0-e81e8ec6-fa81-41ff-9314-6b6120cc3883.webp` (234042 bytes) → `src/assets/human-characters/in-game-sheets/media-generation-flame-tee-battle-front-v1-2026-0-e81e8ec6-fa81-41ff-9314-6b6120cc3883.webp`
- [5_portrait] `media-generation-flame-tee-portrait-v1-2026-10-0-79345c51-334f-42e3-bd5f-414141bdd5e2.webp` (276864 bytes) → `src/assets/human-characters/in-game-sheets/media-generation-flame-tee-portrait-v1-2026-10-0-79345c51-334f-42e3-bd5f-414141bdd5e2.webp`
- [3_walk_frames] `media-generation-flame-tee-walk-frames-v1-2026-0-0ad65411-f12b-4b15-98ee-968dc09a1def.webp` (345590 bytes) → `src/assets/human-characters/in-game-sheets/media-generation-flame-tee-walk-frames-v1-2026-0-0ad65411-f12b-4b15-98ee-968dc09a1def.webp`

### garden-race-official — 6 files
- [8_atlas_64x64_manifest] `garden-race-official-atlas-64x64.png` (120197 bytes) → `src/assets/human-characters/in-game-sheets/garden-race-official-atlas-64x64.png`
- [8_atlas_64x64_manifest] `garden-race-official-atlas-manifest.json` (1796 bytes) → `src/assets/human-characters/in-game-sheets/garden-race-official-atlas-manifest.json`
- [7_data] `garden-race-official-step8-2026-10-26.json` (2739 bytes) → `src/assets/human-characters/in-game-sheets/garden-race-official-step8-2026-10-26.json`
- [4_battle_front_back] `media-generation-garden-race-official-battle-fr-0-dd92f13c-03c7-4c3d-8178-31b96a769738.webp` (363746 bytes) → `src/assets/human-characters/in-game-sheets/media-generation-garden-race-official-battle-fr-0-dd92f13c-03c7-4c3d-8178-31b96a769738.webp`
- [5_portrait] `media-generation-garden-race-official-portrait-0-19e814be-8899-4ac2-ac8d-3196f837aaa3.webp` (387354 bytes) → `src/assets/human-characters/in-game-sheets/media-generation-garden-race-official-portrait-0-19e814be-8899-4ac2-ac8d-3196f837aaa3.webp`
- [3_walk_frames] `media-generation-garden-race-official-walk-fram-0-19b76f01-fb74-43b9-b485-459cd4d9e2a0.webp` (371596 bytes) → `src/assets/human-characters/in-game-sheets/media-generation-garden-race-official-walk-fram-0-19b76f01-fb74-43b9-b485-459cd4d9e2a0.webp`

### hacker-grunt — 6 files
- [8_atlas_64x64_manifest] `hacker-grunt-atlas-64x64.png` (115328 bytes) → `src/assets/human-characters/in-game-sheets/hacker-grunt-atlas-64x64.png`
- [8_atlas_64x64_manifest] `hacker-grunt-atlas-manifest.json` (1788 bytes) → `src/assets/human-characters/in-game-sheets/hacker-grunt-atlas-manifest.json`
- [7_data] `hacker-grunt-step8-2026-10-26.json` (2409 bytes) → `src/assets/human-characters/in-game-sheets/hacker-grunt-step8-2026-10-26.json`
- [4_battle_front_back] `media-generation-hacker-grunt-battle-front-v1-2-0-886456c6-c9b0-4be6-a8fb-e06c67220727.webp` (239220 bytes) → `src/assets/human-characters/in-game-sheets/media-generation-hacker-grunt-battle-front-v1-2-0-886456c6-c9b0-4be6-a8fb-e06c67220727.webp`
- [5_portrait] `media-generation-hacker-grunt-portrait-v1-2026-0-e96614c1-1e24-4d8e-aeb3-7d13a39e1c11.webp` (312676 bytes) → `src/assets/human-characters/in-game-sheets/media-generation-hacker-grunt-portrait-v1-2026-0-e96614c1-1e24-4d8e-aeb3-7d13a39e1c11.webp`
- [3_walk_frames] `media-generation-hacker-grunt-walk-frames-v1-20-0-6bf08830-4062-4e43-a520-8ab95427873a.webp` (304470 bytes) → `src/assets/human-characters/in-game-sheets/media-generation-hacker-grunt-walk-frames-v1-20-0-6bf08830-4062-4e43-a520-8ab95427873a.webp`

### hoshino — 6 files
- [8_atlas_64x64_manifest] `hoshino-atlas-64x64.png` (114103 bytes) → `src/assets/human-characters/in-game-sheets/hoshino-atlas-64x64.png`
- [8_atlas_64x64_manifest] `hoshino-atlas-manifest.json` (1783 bytes) → `src/assets/human-characters/in-game-sheets/hoshino-atlas-manifest.json`
- [7_data] `hoshino-step8-2026-10-26.json` (2734 bytes) → `src/assets/human-characters/in-game-sheets/hoshino-step8-2026-10-26.json`
- [4_battle_front_back] `media-generation-hoshino-battle-front-v1-2026-1-0-d2b5ac0c-9a14-44d2-9e2d-6baf2f3d362e.webp` (362998 bytes) → `src/assets/human-characters/in-game-sheets/media-generation-hoshino-battle-front-v1-2026-1-0-d2b5ac0c-9a14-44d2-9e2d-6baf2f3d362e.webp`
- [5_portrait] `media-generation-hoshino-portrait-v1-2026-10-26-0-23d0d0c5-365e-4e10-95a1-072a339b1e30.webp` (323360 bytes) → `src/assets/human-characters/in-game-sheets/media-generation-hoshino-portrait-v1-2026-10-26-0-23d0d0c5-365e-4e10-95a1-072a339b1e30.webp`
- [3_walk_frames] `media-generation-hoshino-walk-frames-v1-2026-10-0-b366b527-70fc-4be8-ba49-a82550b9b935.webp` (326650 bytes) → `src/assets/human-characters/in-game-sheets/media-generation-hoshino-walk-frames-v1-2026-10-0-b366b527-70fc-4be8-ba49-a82550b9b935.webp`

### junkyard — 6 files
- [8_atlas_64x64_manifest] `junkyard-atlas-64x64.png` (121331 bytes) → `src/assets/human-characters/in-game-sheets/junkyard-atlas-64x64.png`
- [8_atlas_64x64_manifest] `junkyard-atlas-manifest.json` (1784 bytes) → `src/assets/human-characters/in-game-sheets/junkyard-atlas-manifest.json`
- [7_data] `junkyard-step8-2026-10-26.json` (2263 bytes) → `src/assets/human-characters/in-game-sheets/junkyard-step8-2026-10-26.json`
- [4_battle_front_back] `media-generation-junkyard-battle-front-v1-2026-0-66e9481a-d3d0-4f1a-9ec2-f559073c0c2a.webp` (334488 bytes) → `src/assets/human-characters/in-game-sheets/media-generation-junkyard-battle-front-v1-2026-0-66e9481a-d3d0-4f1a-9ec2-f559073c0c2a.webp`
- [5_portrait] `media-generation-junkyard-portrait-v1-2026-10-2-0-3b0e3f3c-af8e-499e-a73a-640497b36967.webp` (263706 bytes) → `src/assets/human-characters/in-game-sheets/media-generation-junkyard-portrait-v1-2026-10-2-0-3b0e3f3c-af8e-499e-a73a-640497b36967.webp`
- [3_walk_frames] `media-generation-junkyard-walk-frames-v1-2026-1-0-8eeaba09-c0bb-428a-84ce-c466db7237a1.webp` (303758 bytes) → `src/assets/human-characters/in-game-sheets/media-generation-junkyard-walk-frames-v1-2026-1-0-8eeaba09-c0bb-428a-84ce-c466db7237a1.webp`

### lab-assistant — 6 files
- [8_atlas_64x64_manifest] `lab-assistant-atlas-64x64.png` (121963 bytes) → `src/assets/human-characters/in-game-sheets/lab-assistant-atlas-64x64.png`
- [8_atlas_64x64_manifest] `lab-assistant-atlas-manifest.json` (1877 bytes) → `src/assets/human-characters/in-game-sheets/lab-assistant-atlas-manifest.json`
- [7_data] `lab-assistant-step8-2026-10-26.json` (2778 bytes) → `src/assets/human-characters/in-game-sheets/lab-assistant-step8-2026-10-26.json`
- [4_battle_front_back] `media-generation-lab-assistant-battle-front-v1-0-98fdca8f-6318-4c13-83ee-db7101da8a2b.webp` (261458 bytes) → `src/assets/human-characters/in-game-sheets/media-generation-lab-assistant-battle-front-v1-0-98fdca8f-6318-4c13-83ee-db7101da8a2b.webp`
- [5_portrait] `media-generation-lab-assistant-portrait-v1-2026-0-35966e39-d1b9-49ab-a093-cee5a308405f.webp` (262738 bytes) → `src/assets/human-characters/in-game-sheets/media-generation-lab-assistant-portrait-v1-2026-0-35966e39-d1b9-49ab-a093-cee5a308405f.webp`
- [3_walk_frames] `media-generation-lab-assistant-walk-frames-v1-2-0-beaded29-e3a8-487d-bad7-614b88df3d20.webp` (263306 bytes) → `src/assets/human-characters/in-game-sheets/media-generation-lab-assistant-walk-frames-v1-2-0-beaded29-e3a8-487d-bad7-614b88df3d20.webp`

### lin — 6 files
- [8_atlas_64x64_manifest] `lin-atlas-64x64.png` (119680 bytes) → `src/assets/human-characters/in-game-sheets/lin-atlas-64x64.png`
- [8_atlas_64x64_manifest] `lin-atlas-manifest.json` (1775 bytes) → `src/assets/human-characters/in-game-sheets/lin-atlas-manifest.json`
- [7_data] `lin-step8-2026-10-26.json` (2366 bytes) → `src/assets/human-characters/in-game-sheets/lin-step8-2026-10-26.json`
- [4_battle_front_back] `media-generation-lin-battle-front-v1-2026-10-26-0-8440ef88-4061-4756-989e-348e112733b7.webp` (370292 bytes) → `src/assets/human-characters/in-game-sheets/media-generation-lin-battle-front-v1-2026-10-26-0-8440ef88-4061-4756-989e-348e112733b7.webp`
- [5_portrait] `media-generation-lin-portrait-v1-2026-10-26-0-560340e2-d97f-4f9b-aa6e-b445ebb01241.webp` (261250 bytes) → `src/assets/human-characters/in-game-sheets/media-generation-lin-portrait-v1-2026-10-26-0-560340e2-d97f-4f9b-aa6e-b445ebb01241.webp`
- [3_walk_frames] `media-generation-lin-walk-frames-v1-2026-10-26-0-50583379-6a6e-47a1-8716-cc4f7a957ea8.webp` (354280 bytes) → `src/assets/human-characters/in-game-sheets/media-generation-lin-walk-frames-v1-2026-10-26-0-50583379-6a6e-47a1-8716-cc4f7a957ea8.webp`

### logo-tee — 6 files
- [8_atlas_64x64_manifest] `logo-tee-atlas-64x64.png` (120888 bytes) → `src/assets/human-characters/in-game-sheets/logo-tee-atlas-64x64.png`
- [8_atlas_64x64_manifest] `logo-tee-atlas-manifest.json` (1785 bytes) → `src/assets/human-characters/in-game-sheets/logo-tee-atlas-manifest.json`
- [7_data] `logo-tee-step8-2026-10-26.json` (2226 bytes) → `src/assets/human-characters/in-game-sheets/logo-tee-step8-2026-10-26.json`
- [4_battle_front_back] `media-generation-logo-tee-battle-front-v1-2026-0-9125b71c-3974-4ca2-a585-dc4fd5f659a2.webp` (238936 bytes) → `src/assets/human-characters/in-game-sheets/media-generation-logo-tee-battle-front-v1-2026-0-9125b71c-3974-4ca2-a585-dc4fd5f659a2.webp`
- [5_portrait] `media-generation-logo-tee-portrait-v1-2026-10-2-0-34486cb4-aa52-49b1-a268-239b1702afd6.webp` (291856 bytes) → `src/assets/human-characters/in-game-sheets/media-generation-logo-tee-portrait-v1-2026-10-2-0-34486cb4-aa52-49b1-a268-239b1702afd6.webp`
- [3_walk_frames] `media-generation-logo-tee-walk-frames-v1-2026-1-0-df5ebbc3-3e1f-4f3c-af9d-b56fc7b0127f.webp` (286682 bytes) → `src/assets/human-characters/in-game-sheets/media-generation-logo-tee-walk-frames-v1-2026-1-0-df5ebbc3-3e1f-4f3c-af9d-b56fc7b0127f.webp`

### pc-clerk — 6 files
- [4_battle_front_back] `media-generation-pc-clerk-battle-front-v1-2026-0-3784b13b-ee36-41e3-abbe-f7266ca57312.webp` (202312 bytes) → `src/assets/human-characters/in-game-sheets/media-generation-pc-clerk-battle-front-v1-2026-0-3784b13b-ee36-41e3-abbe-f7266ca57312.webp`
- [5_portrait] `media-generation-pc-clerk-portrait-v1-2026-10-2-0-4e741f6b-590b-4ed0-8f06-e9a8360f3068.webp` (243634 bytes) → `src/assets/human-characters/in-game-sheets/media-generation-pc-clerk-portrait-v1-2026-10-2-0-4e741f6b-590b-4ed0-8f06-e9a8360f3068.webp`
- [3_walk_frames] `media-generation-pc-clerk-walk-frames-v1-2026-1-0-916fc8a7-ebc8-454f-bbab-5c606dec3908.webp` (260428 bytes) → `src/assets/human-characters/in-game-sheets/media-generation-pc-clerk-walk-frames-v1-2026-1-0-916fc8a7-ebc8-454f-bbab-5c606dec3908.webp`
- [8_atlas_64x64_manifest] `pc-clerk-atlas-64x64.png` (108907 bytes) → `src/assets/human-characters/in-game-sheets/pc-clerk-atlas-64x64.png`
- [8_atlas_64x64_manifest] `pc-clerk-atlas-manifest.json` (1783 bytes) → `src/assets/human-characters/in-game-sheets/pc-clerk-atlas-manifest.json`
- [7_data] `pc-clerk-step8-2026-10-26.json` (2231 bytes) → `src/assets/human-characters/in-game-sheets/pc-clerk-step8-2026-10-26.json`

### racing — 6 files
- [4_battle_front_back] `media-generation-racing-battle-front-v1-2026-10-0-41054b49-37e7-4467-af6a-6bce177eeacd.webp` (242068 bytes) → `src/assets/human-characters/in-game-sheets/media-generation-racing-battle-front-v1-2026-10-0-41054b49-37e7-4467-af6a-6bce177eeacd.webp`
- [5_portrait] `media-generation-racing-portrait-v1-2026-10-26-0-547691b8-c89c-4227-990f-3f8025b9e398.webp` (170442 bytes) → `src/assets/human-characters/in-game-sheets/media-generation-racing-portrait-v1-2026-10-26-0-547691b8-c89c-4227-990f-3f8025b9e398.webp`
- [3_walk_frames] `media-generation-racing-walk-frames-v1-2026-10-0-53c8d4e4-00d2-4c9c-964b-b41c32251872.webp` (238718 bytes) → `src/assets/human-characters/in-game-sheets/media-generation-racing-walk-frames-v1-2026-10-0-53c8d4e4-00d2-4c9c-964b-b41c32251872.webp`
- [8_atlas_64x64_manifest] `racing-atlas-64x64.png` (115086 bytes) → `src/assets/human-characters/in-game-sheets/racing-atlas-64x64.png`
- [8_atlas_64x64_manifest] `racing-atlas-manifest.json` (1868 bytes) → `src/assets/human-characters/in-game-sheets/racing-atlas-manifest.json`
- [7_data] `racing-step8-2026-10-26.json` (3650 bytes) → `src/assets/human-characters/in-game-sheets/racing-step8-2026-10-26.json`

### terra — 6 files
- [4_battle_front_back] `media-generation-terra-battle-front-v1-2026-10-0-0fc43ccb-8791-47f3-b776-fabe23f7b7cd.webp` (259048 bytes) → `src/assets/human-characters/in-game-sheets/media-generation-terra-battle-front-v1-2026-10-0-0fc43ccb-8791-47f3-b776-fabe23f7b7cd.webp`
- [5_portrait] `media-generation-terra-portrait-v1-2026-10-26-0-fb673e8c-419f-4f9e-ac0b-ef9e9d34a8cb.webp` (177764 bytes) → `src/assets/human-characters/in-game-sheets/media-generation-terra-portrait-v1-2026-10-26-0-fb673e8c-419f-4f9e-ac0b-ef9e9d34a8cb.webp`
- [3_walk_frames] `media-generation-terra-walk-frames-v1-2026-10-2-0-8fbc5ab4-9d56-4b27-8f9b-a2d34429253a.webp` (259114 bytes) → `src/assets/human-characters/in-game-sheets/media-generation-terra-walk-frames-v1-2026-10-2-0-8fbc5ab4-9d56-4b27-8f9b-a2d34429253a.webp`
- [8_atlas_64x64_manifest] `terra-atlas-64x64.png` (102663 bytes) → `src/assets/human-characters/in-game-sheets/terra-atlas-64x64.png`
- [8_atlas_64x64_manifest] `terra-atlas-manifest.json` (1780 bytes) → `src/assets/human-characters/in-game-sheets/terra-atlas-manifest.json`
- [7_data] `terra-step8-2026-10-26.json` (2402 bytes) → `src/assets/human-characters/in-game-sheets/terra-step8-2026-10-26.json`

### ferry-captain — 8 files
- [8_atlas_64x64_manifest] `ferry-captain-atlas-64x64.png` (121682 bytes) → `src/assets/human-characters/in-game-sheets/ferry-captain-atlas-64x64.png`
- [8_atlas_64x64_manifest] `ferry-captain-atlas-manifest.json` (1783 bytes) → `src/assets/human-characters/in-game-sheets/ferry-captain-atlas-manifest.json`
- [7_data] `ferry-captain-step8-2026-10-26b.json` (2858 bytes) → `src/assets/human-characters/in-game-sheets/ferry-captain-step8-2026-10-26b.json`
- [4_battle_front_back] `media-generation-ferry-captain-battle-back-v1-0-f5850078-fdbb-4ec4-bddd-969b8647a6a7.webp` (203396 bytes) → `src/assets/human-characters/in-game-sheets/media-generation-ferry-captain-battle-back-v1-0-f5850078-fdbb-4ec4-bddd-969b8647a6a7.webp`
- [4_battle_front_back] `media-generation-ferry-captain-battle-front-v1-0-e0386a19-4539-4241-8059-999b45e8597f.webp` (256790 bytes) → `src/assets/human-characters/in-game-sheets/media-generation-ferry-captain-battle-front-v1-0-e0386a19-4539-4241-8059-999b45e8597f.webp`
- [5_portrait] `media-generation-ferry-captain-portrait-v1-0-8331a266-e930-4743-9f1f-5d1a19805645.webp` (201528 bytes) → `src/assets/human-characters/in-game-sheets/media-generation-ferry-captain-portrait-v1-0-8331a266-e930-4743-9f1f-5d1a19805645.webp`
- [3_walk_frames] `media-generation-ferry-captain-walk-frames-v1-2-0-83556323-76ff-4119-8662-92f89d9f98cb.webp` (294416 bytes) → `src/assets/human-characters/in-game-sheets/media-generation-ferry-captain-walk-frames-v1-2-0-83556323-76ff-4119-8662-92f89d9f98cb.webp`
- [2_world_views] `media-generation-ferry-captain-world-views-v1-2-0-2e911a23-6c02-46e6-931e-1a7632169c15.webp` (323098 bytes) → `src/assets/human-characters/in-game-sheets/media-generation-ferry-captain-world-views-v1-2-0-2e911a23-6c02-46e6-931e-1a7632169c15.webp`

**Tier A total: 99 files, 16431868 bytes** (back-only 15: 14 x 6 + Castagnoli 7 = 91 files; Ferry: 8 files).

Steps covered by Tier A files: back-only steps 2–8 per character (step 2 world has no separate file — it is inside the atlas; step 6 is N/A with no file except Castagnoli's staff file) = 105 steps; Ferry steps 2, 3, 4, 5, 7, 8 (step 4 = 2 files, front + back; step 6 N/A, no file) = 7 steps. Tier A file-backed steps = 112 steps total. Ferry step 1 (model) is Tier B; Ferry step 6 is N/A (no file anywhere).

## §4 Upload list — Tier B (OPTIONAL, parent decision: step-1 model sheets)

All 16 step-1 model files exist locally (source_reference in each step-8 JSON). None is on main. They were pre-existing before the step-8 segment (each back-only/Ferry character was already 1/8), which is why they sit outside the claimed 105+8 — but strictly by file presence they are also absent from main (see §6). If the parent wants the art-ship PR to make these characters truly 8/8 ON MAIN, ship Tier B too. Proposed destination follows the admin-model pattern on main (models shipped into `in-game-sheets/` root, e.g. `media-generation-admin-voss-model-*.webp`): `src/assets/human-characters/in-game-sheets/<basename>`. This destination is pattern-following, NOT previously used for these 16 characters — flag for parent confirmation. Do NOT rename any model file (see Hoshino note in §7).

- announcer: local `townspeople/media-generation-npc-arena-announcer-v1-0-50ca636b-3b18-4d42-a1ec-d6453755548a.webp` exists=True (329534 bytes) → proposed `src/assets/human-characters/in-game-sheets/media-generation-npc-arena-announcer-v1-0-50ca636b-3b18-4d42-a1ec-d6453755548a.webp`
- castagnoli: local `antagonists/media-generation-media-generation-castagnoli-v5-0-11ebd7b8-c2f3-4f77-b612-951ed3151d85.webp` exists=True (171712 bytes) → proposed `src/assets/human-characters/in-game-sheets/media-generation-media-generation-castagnoli-v5-0-11ebd7b8-c2f3-4f77-b612-951ed3151d85.webp`
- champion-mythar: local `antagonists/media-generation-antagonist-champion-mythar-v1-0-1a44cf2c-5848-43a2-9463-bc1f4303c6fa.webp` exists=True (380938 bytes) → proposed `src/assets/human-characters/in-game-sheets/media-generation-antagonist-champion-mythar-v1-0-1a44cf2c-5848-43a2-9463-bc1f4303c6fa.webp`
- cowboy: local `designs/media-generation-clothing-diverse-cowboy-flanne-0-d2b1fcef-59d3-4935-850e-7a8e20e8cc95.webp` exists=True (226930 bytes) → proposed `src/assets/human-characters/in-game-sheets/media-generation-clothing-diverse-cowboy-flanne-0-d2b1fcef-59d3-4935-850e-7a8e20e8cc95.webp`
- flame-tee: local `townspeople/media-generation-townsperson-flame-tee-v1-0-e2f169eb-6838-44d1-9f88-7daca7e65650.webp` exists=True (206532 bytes) → proposed `src/assets/human-characters/in-game-sheets/media-generation-townsperson-flame-tee-v1-0-e2f169eb-6838-44d1-9f88-7daca7e65650.webp`
- garden-race-official: local `townspeople/media-generation-npc-garden-race-official-v2-di-0-4a0aaa55-120d-4fac-a889-7fcf900b391b.webp` exists=True (406590 bytes) → proposed `src/assets/human-characters/in-game-sheets/media-generation-npc-garden-race-official-v2-di-0-4a0aaa55-120d-4fac-a889-7fcf900b391b.webp`
- hacker-grunt: local `antagonists/media-generation-antagonist-hacker-grunt-v1-0-fa8bcb7c-c50c-4be5-aa8a-569fdccada8a.webp` exists=True (223374 bytes) → proposed `src/assets/human-characters/in-game-sheets/media-generation-antagonist-hacker-grunt-v1-0-fa8bcb7c-c50c-4be5-aa8a-569fdccada8a.webp`
- hoshino: local `townspeople/media-generation-character-fat-elvis-pompadour-0-baf7b84f-9f3c-4d3c-a87e-efceb2be7ad8.webp` exists=True (364528 bytes) → proposed `src/assets/human-characters/in-game-sheets/media-generation-character-fat-elvis-pompadour-0-baf7b84f-9f3c-4d3c-a87e-efceb2be7ad8.webp`
- junkyard: local `townspeople/media-generation-townsperson-junkyard-v1-0-4bab525b-c5a2-4c4f-be1a-d9984f3498b6.webp` exists=True (298910 bytes) → proposed `src/assets/human-characters/in-game-sheets/media-generation-townsperson-junkyard-v1-0-4bab525b-c5a2-4c4f-be1a-d9984f3498b6.webp`
- lab-assistant: local `designs/media-generation-fashion-deconstructed-white-v1-0-b793712c-5700-4da1-b94a-e0121b0a609f.webp` exists=True (205914 bytes) → proposed `src/assets/human-characters/in-game-sheets/media-generation-fashion-deconstructed-white-v1-0-b793712c-5700-4da1-b94a-e0121b0a609f.webp`
- lin: local `trainers/media-generation-canon-master-lin-v2-layered-0-09db850c-3c9f-4b32-9639-c46a1a7efa75.webp` exists=True (385186 bytes) → proposed `src/assets/human-characters/in-game-sheets/media-generation-canon-master-lin-v2-layered-0-09db850c-3c9f-4b32-9639-c46a1a7efa75.webp`
- logo-tee: local `townspeople/media-generation-townsperson-logo-tee-v1-0-2fde7fd3-fe5e-4056-882e-9203f9233bc6.webp` exists=True (170056 bytes) → proposed `src/assets/human-characters/in-game-sheets/media-generation-townsperson-logo-tee-v1-0-2fde7fd3-fe5e-4056-882e-9203f9233bc6.webp`
- pc-clerk: local `townspeople/media-generation-npc-pc-clerk-v1-0-58b996fa-2efe-4748-9d83-6e88ae53b3e4.webp` exists=True (191612 bytes) → proposed `src/assets/human-characters/in-game-sheets/media-generation-npc-pc-clerk-v1-0-58b996fa-2efe-4748-9d83-6e88ae53b3e4.webp`
- racing: local `townspeople/media-generation-townsperson-racing-stripes-v2-0-a9512a54-4da8-442b-8313-140a0a09c630.webp` exists=True (186654 bytes) → proposed `src/assets/human-characters/in-game-sheets/media-generation-townsperson-racing-stripes-v2-0-a9512a54-4da8-442b-8313-140a0a09c630.webp`
- terra: local `trainers/media-generation-canon-master-terra-waist-warp-A-TEST.webp` exists=True (118870 bytes) → proposed `src/assets/human-characters/in-game-sheets/media-generation-canon-master-terra-waist-warp-A-TEST.webp`
- ferry-captain: local `townspeople/media-generation-npc-ferry-captain-v1-0-5973361d-6fd3-4645-958b-48ebf3bd4545.webp` exists=True (246286 bytes) → proposed `src/assets/human-characters/in-game-sheets/media-generation-npc-ferry-captain-v1-0-5973361d-6fd3-4645-958b-48ebf3bd4545.webp`

**Tier B total: 16 files. Tier A + Tier B = 115 files.**

## §5 Atlas verification — 38 atlas characters on main, none missing

Verified by atlas PNG + atlas-manifest JSON presence in the main tree at b79529fc (some characters have two atlas variants — baseline + core100 — counted once per character):

- Core atlas characters, 19: Player A (baseline atlas only — see gap below), Player B, Player C, Player D, Hex, Aeon, Mochiko, Mom Black, Mom East Asian, Mom Latina, Mom White, Dojo Student, Garden Keeper, Tech Tinkerer, Shopkeeper, Krix, Syndicate Grunt, Liberation Front, Lark.
- Dojo/elite, 9: Tetsu, Kenji, Phantom, Shizuku, Homura, Umi, Gin, Hono, Yoru.
- Admin, 10: Voss, Ferren, Marlow, Tamsen (redesign only), Corvin, Ilsa, Aldous, Mireille, Cassian, Soren.
- Total: 19 + 9 + 10 = 38 atlas characters x 8 = 304 slots. No atlas character is missing on main.
- Naming note: the task brief's "18 core100 characters" is the #234 closing-delta group (Player B/C/D + Hex + Aeon + Mochiko + 4 Moms + Dojo Student + Garden Keeper + Tech Tinkerer + Shopkeeper + Krix + Syndicate Grunt + Liberation Front + Lark = 18). Player A is the 19th core atlas character (baseline, pre-#234). 18 + 1 + 9 + 10 = 38 — the brief's arithmetic holds once Player A is counted.
- Atlas-group data gaps (NOT part of this art-ship; flagged, not fixed here): Player A has an atlas + manifest on main but NO `player-a-step8-*.json` on main. Tetsu has an atlas + manifest on main but NO individual `tetsu-step8-*.json` on main — his entry lives in the aggregate `dojo-elite-step8-2026-10-26.json` (also on main). All other 36 atlas characters have individual step-8 JSONs on main.
- All 16 staged atlases in this inventory parse as JSON manifests with 14 cells each (256x256, 64x64 cells), matching the dojo/core atlas shape.

## §6 Recount discrepancy — read this before quoting any staged-only number

Three definitions, three answers. The brief's claimed 113 matches NONE of the two consistent conventions; it is off by 1 from one and by 15 from the other. Do NOT force it.

1. Segment-delta (steps completed in the 2026-10-26 step-8 segment, staged, not on main): **112 steps = 16 characters x 7**. Each of the 16 step-8 JSONs records a +7 move (back-only: 1/8 → 8/8; Ferry: 4/8 → 8/8 in the b-file, after 1/8 → 4/8 in the first file). File-backed subset: 99 Tier A files.
2. Claimed staged-only: **113 steps = 105 (15 x 7) + 8 (Ferry)**. This counts Ferry's FULL 8 (including its step-1 model) while counting only steps 2–8 for the back-only 15 (excluding their step-1 models). That asymmetry is exactly +1 over the segment-delta. No file evidence justifies treating Ferry's model differently from the back-only models: Ferry's model is local-only, and so are all 15 back-only models.
3. Strict file-absence (every step whose file is absent from main): **128 steps = 112 + 16 step-1 models**. All 16 model files (§4) are absent from main. Under this definition, art-on-main by strict file presence would be 304 (wired only) — but the established 432 accounting counts a character's steps as on-main once its atlas is on main (atlases embed world/walk/battle/portrait cells; e.g. most core100 walk/front source files are NOT separately on main either). So the claimed 319 (304 + 15 backs) is consistent WITH the atlas convention, while the claimed 113 is consistent with NEITHER convention for the model steps.
- What the art-ship PR actually closes depends on the parent's convention call: Tier A alone (99 files) ships the 112 segment-delta steps' files; Tier A + Tier B (115 files) ships every file absent from main for these 16 characters. Either way, shipping Tier A does NOT by itself make these characters wired — wiring is a separate code step (cf. PR #265 for the 38), and the 15 cleaned backs already on main stay unwired until that wiring lands.
- Step 4 split (applies to all 15 back-only characters): the battle step is HALF on main — the cleaned battle BACK is on main (PR #245), the battle FRONT is staged (Tier A). Counting step 4 as either fully staged or fully on-main would be wrong; it is staged-front + on-main-back.
- Percentages (PERCENTAGE RULE — counts behind every figure): art on main 319/432 = 73.8%; wired 304/432 = 70.4%; not in game 128/432 = 29.6%; segment-delta staged 112/432 = 25.9%; strict file-absence staged 128/432 = 29.6% of steps have at least one file absent from main for these 16 characters (note: 128 here coincides numerically with not-in-game 128 but is a DIFFERENT 128 — do not conflate them).

## §7 Gaps, ambiguities, and DO-NOT-SHIP flags

1. Ferry step-8 partial vs complete: ship ONLY `ferry-captain-step8-2026-10-26b.json` (8/8). The first `ferry-captain-step8-2026-10-26.json` (4/8, steps 2/3/8 owed) is a superseded checkpoint — do not ship it as a second data file, and do not overwrite the b-file with it.
2. Ferry cleaned battle back DOES NOT EXIST: no `ferry-captain-battle-back-2026-10-26.webp` locally or on main. Tier A ships Ferry's RAW back (`media-generation-ferry-captain-battle-back-v1-0-f5850078-fdbb-4ec4-bddd-969b8647a6a7.webp`) into `in-game-sheets/` under its own basename (the admin-model pattern on main, where backs sit under `media-generation-admin-*-battle-back-*.webp`). A #245-style cleaned Ferry back would be a NEW file — this inventory does not create it; parent call if one is wanted.
3. Garden Race Official atlas caveat (from its own step-8 JSON, carried forward, not hidden): the walk sheet has NO true back-step frame — top row is front idle, front step, back idle, RIGHT-side step; the atlas cell named `walk_back_step` actually shows a right-side step. Ship as-is; a clean back-step redraw is owed only if the game needs a true back step. Do NOT re-render here.
4. Castagnoli — rose-default ONLY: the atlas battle cell uses the v1 rose battle front. The staff battle-front special (`media-generation-castagnoli-battle-front-staff-*.webp`) is a SEPARATE Tier A file, dramatic-only (mansion arrival, battle, one-time beats), NOT an atlas cell and NOT the default. The staff variant is NOT a second default and must not replace the rose default. No other Castagnoli variant ships.
5. Champion Mythar capsule-fox flag (unresolved Mars-only question, from its step-8 JSON): the glowing teal orb with a small fox-like creature inside is in the v1 model sheet and was carried into all three new sheets. Whether the capsule fox companion stays is NOT decided by this inventory — art follows the model sheet.
6. Racing three-quarter set: SEPARATE from the 432 and NOT in this upload list. Its step-8 sheets here are independent (walk/battle/portrait, not three-quarter). The local `racing-threequarter-v2-reference-local-copy-2026-10-26.webp` is a reference copy only — do NOT ship. Racing step-8 model note: kanji v3 design, v2 file is the approved shirt design reference.
7. Flame hoodie v2 is a second version of Flame, NOT a new character, NOT counted in the 432, NOT shipped. Only Flame Tee v1 ships.
8. Lin v1 superseded, v2 current — only the v2-derived step-8 set ships. Lab Assistant and Racing walk sheets use 4-band x 2-run layout (not 2-band x 4-run); their atlases still cut to the standard 14 cells — no action, noted for the wiring worker.
9. Hoshino model filename contains a generator nickname that is NOT the canon name (per its step-8 JSON). Do NOT rename it: Tier B ships it under its existing basename if Tier B is approved; renaming would break the step-8 provenance link.
10. Mars-confirmation caveat: the brief states art on files is 432/432 Mars-confirmed, but the 15 back-only step-8 JSONs record eye-check as "PASS as draft" with "Mars eye-check still owed" (segment report: "draft PASS only"). Ferry 8/8 is recorded as locked 2026-10-26 17:34 CDT in the recount doc. This inventory does NOT re-adjudicate confirmation — the parent should confirm whether the back-only 15 carry a Mars confirmation beyond the draft PASS before the ship PR is described as confirmed.
11. Wiring NOT verified: "wired 304/432 via PR #265" is carried from the brief. This inventory verified atlas/manifest/back presence on main only, not `humanSheets.ts` imports or in-game wiring. The art-ship PR (files only) does not wire anything.
12. Nothing verified as missing: every Tier A and Tier B file listed above was confirmed to exist locally at the stated path with the stated byte size at inventory time, and every Tier A basename was confirmed absent from main. No staged file for these 16 characters was found to be unverifiable — except the two non-files noted above (Ferry cleaned back, which does not exist; and step-2 world / step-6 N/A steps, which have no separate file by design).
13. Scope respected: no PR created, merged, or published; no repo file modified; PRs #279, #282, #256, dialogue, town names, and all other lanes untouched; nothing uploaded. The dirty work clone `~/workspace/mochiichao-work/fresh-start` was not committed from.

## Method

- Main state: GitHub git trees API, recursive, at main head b79529fc (full tree 12,022 entries, truncated=false), via the read-only pattern in `gh_pr_check.py` (surrogate credential flow, api.github.com only; no credential printed or stored here). Human-characters paths on main: 372 (280 in `in-game-sheets/`, 28 in `battle-backs-2026-10-26/`, rest docs/named-canon/players).
- Local state: targeted `ls`/glob per character slug in `in-game-sheets/` (no recursive grep over the 103 MB tree), step-8 JSON parsing for exact filenames, byte-size existence checks for every listed file, atlas-manifest JSON parses (14 cells each).
- Destination patterns verified from main, not invented: #234 (263 files: sheets + atlases + manifests + step-8 JSONs + shows; sidecars excluded), #238 (Tamsen redesign, 10 files), #245 (28 files: 24 cleaned backs + queue doc + 3 manifests; raw backs and sidecars excluded).
