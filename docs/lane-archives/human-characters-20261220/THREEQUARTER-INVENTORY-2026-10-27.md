# Three-quarter inventory — 2026-10-27 (STAGED ONLY, no PR, no repo edit, no wiring)

## Re-verified state (do not trust the old claim at face value)
- Main head verified via GitHub API (api.github.com only): 60b5e62d475664d3cca8edc43b44641e742ae574.
- PR #286: closed/merged, 16 step8 characters, 116 files — NO three-quarter files in it.
- PR #288: open, 1 file (src/lib/humanSheets.ts) — wiring only, no art.
- Main tree (12,431 entries) contains ZERO human three-quarter files; only creature cuts
  (dorowani-player-threequarter-right-cut, gabu-threequarter-left-cut).
- The 26-set universe = the 26 distinct three-quarter generation records (JSON, status ok)
  in in-game-sheets/. Counting LOCAL IMAGE FILES (webp), not JSON records:
  - Before today: 16/26 = 62%
  - After today: 20/26 = 77%
- Correction to THREEQUARTER-BATCH-2026-10-26.md ("25/26, owed racing only"):
  that matches JSON-record count, NOT local webp count. Racing v2 stripes webp did land,
  but 10 sets were JSON-only (remote CDN URL in the JSON, no local webp).
  Those JSON-only sets were NOT re-rendered today unless listed under "New today".

## Orientation convention verified from existing sets
Existing full sets (Hex, Aeon, Krix, Hoshino) are single-image 4-view sheets,
left to right: back three-quarter facing right, back three-quarter facing left,
front three-quarter facing right, front three-quarter facing left.
That sheet therefore contains both facing directions; no new orientation was invented.
Single-pose sets (Logo, Junkyard, Castagnoli, Racing) are one front three-quarter pose.
New sets today follow the 4-view full-sheet format.

## Per-character inventory (local webp = EXISTS; JSON-only = MISSING as a file)
EXISTS (16 before today):
Player A is separate (4 battle-3q files, not counted in the 26).
Aeon, Cowboy, Dojo, Garden, Hex, Hoshino, Krix, Lin, Mochiko, PC Clerk, Tech, Terra,
Castagnoli, Junkyard, Logo, Racing.
MISSING before today (10, JSON-only):
Announcer, Champion Mythar, Ferry Captain, Flame Hoodie, Flame Tee, Garden Race,
Lab Assistant, Liberation, Shopkeeper, Syndicate.

## Producer-order next sets
- Shopkeeper: was MISSING -> NEW TODAY
- Krix: EXISTS (not re-rendered)
- Syndicate: was MISSING -> NEW TODAY
- Liberation: was MISSING -> NEW TODAY
- Lin: EXISTS (not re-rendered)
- Terra: EXISTS (not re-rendered)
- Hoshino: EXISTS — corrected: file media-generation-media-generation-hoshino-three-0-efcb2e71-*.webp
  was missed by earlier "threequarter" greps because the name is truncated to "three".
  NOT re-rendered.
- Cowboy: EXISTS (not re-rendered)
- Lab Assistant: was MISSING -> NEW TODAY
- Named producer sets after today: 9/9 = 100% with a local webp.
- Secondary, still MISSING (6): Announcer, Champion Mythar, Ferry Captain,
  Flame Hoodie, Flame Tee, Garden Race. All have a locked reference (below);
  none were generated this run because the media tool allows at most 4 image
  calls per response and the 4 primary missing sets used that budget.
  They are the next segment, in that order.

## New today (2026-10-27, dated files, no Mars-seen version overwritten)
Prompts: reference image first, then visible attributes only in order
(face, skin, hair, eyes, outfit layers, accessories, pose), framing/style separate.
No character name in any prompt. No nameplate baked in. No real brand names.
No baked shadows. Standalone files, NOT atlases — no atlas/cell layout applies.
1. Shopkeeper
   - Art: media-generation-threequarter-shopkeeper-2026-1-0-aca659c2-e514-4457-ad50-407cf815a708.webp
   - Show sheet: show-sheet-threequarter-shopkeeper-2026-10-27.png
   - Reference: trainers/media-generation-npc-shopkeeper-sun-apron-v1-0-8b5763bf-*.webp
   - Eye-check: PASS draft. 4 views, silver top-bun, teal sun apron, notebook, brown shoes.
     Minor: the two back views read similarly; Mars to confirm back-left panel is distinct enough.
2. Syndicate
   - Art: media-generation-threequarter-syndicate-2026-10-0-d3d1a3ab-24b8-4517-a752-126c9543229f.webp
   - Show sheet: show-sheet-threequarter-syndicate-2026-10-27.png
   - Reference: antagonists/media-generation-enemy-syndicate-grunt-v1-0-a7146565-*.webp
   - Eye-check: PASS draft. Navy uniform jacket, black top, cargo trousers, cyan-screen device,
     red ponytail streak, blank chest patch/badge (no text baked in, by design).
     Minor: red streak absent from the first back view's ponytail; present in the others.
3. Liberation
   - Art: media-generation-threequarter-liberation-2026-1-0-378ba3bb-87c4-4b51-b17f-1d2e0ed26cfa.webp
   - Show sheet: show-sheet-threequarter-liberation-2026-10-27.png
   - Reference: antagonists/media-generation-enemy-liberation-front-grunt-v-0-de10503e-*.webp
   - Eye-check: PASS draft. Olive patched jacket, yellow arm band with no text baked in,
     ripped patched jeans, megaphone device, blue-streaked spiky hair, cheek scar.
     Minor: front two panels are near-duplicates; back panels differ correctly.
4. Lab Assistant
   - Art: media-generation-threequarter-lab-assistant-202-0-afd0556a-9c45-4746-9a22-09af72a5c734.webp
   - Show sheet: show-sheet-threequarter-lab-assistant-2026-10-27.png
   - Reference: in-game-sheets/media-generation-lab-assistant-battle-front-v1-0-98fdca8f-*.webp
   - Eye-check: PASS draft with a flag. White patched coat (red chest patch, grey patches,
     stitched seams, frayed hem/cuffs), dark grey tee, grey trousers, white shoes, curly
     brown hair, freckles, hoop earrings.
     FLAG: second back view shows much longer curly hair than the reference (chin-length)
     and a red patch on the upper back; Mars to confirm or request a fix before wiring.

## Wiring need per new set (NOT done — sequenced through parent only)
- No src/lib/humanSheets.ts or any code file was touched.
- Each new set is a standalone single-image file (not an atlas): ship the webp to
  src/assets/human-characters/in-game-sheets/ under its dated filename at PR time,
  and add one slot per character in src/lib/humanSheets.ts.
- Panel layout for wiring (left to right, as in the existing full sheets):
  panel 1 back three-quarter facing right, panel 2 back three-quarter facing left,
  panel 3 front three-quarter facing right, panel 4 front three-quarter facing left.
  Both facing directions are present in the file, so player/opponent panel choice
  needs no re-render; the wiring agent picks panels 3/4 (front) and 1/2 (back) as the
  lane's battle layout requires.

## Secondary still owed — locked references ready (no gap without a reference)
- Announcer: in-game-sheets/media-generation-announcer-battle-front-v1-2026-0-cf45f93d-*.webp
- Champion Mythar: in-game-sheets/media-generation-champion-mythar-battle-front-v-0-fa8d1d17-*.webp
- Ferry Captain: in-game-sheets/media-generation-ferry-captain-battle-front-v1-0-e0386a19-*.webp
- Flame Hoodie: townspeople/media-generation-townsperson-flame-hoodie-v2-0-806e29d0-*.webp
- Flame Tee: in-game-sheets/media-generation-flame-tee-battle-front-v1-2026-0-e81e8ec6-*.webp
- Garden Race: in-game-sheets/media-generation-garden-race-official-battle-fr-0-dd92f13c-*.webp

## Not touched
PRs #279/#282/#256, dialogue, town names, other lanes, already-done sets, code files.
