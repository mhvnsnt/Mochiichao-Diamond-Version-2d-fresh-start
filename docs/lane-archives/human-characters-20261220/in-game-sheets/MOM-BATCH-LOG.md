# Mom variant set — batch A log (checkpoint)

Date: 2026-10-25. Local lane art ONLY — nothing here is in the repo,
merged, or wired into the game.

Rule followed: Mom is VARIABLE by player pick, not fixed. No new
named-canon look was invented, and no outfit/personality was changed:
every variant keeps the grey shirt, teal apron, and warm mug.
Differentiation is by face, hairstyle, age lines, and build — not by
repeating one default face/hair.

## Files made (all new, nothing overwritten)

All in `~/workspace/mochiichao-work/human-characters/in-game-sheets/`,
chibi, world/walk use. Each generation also wrote a `.json` sidecar
with the same stem.

1. Black Mom — walk frames v1
   - `media-generation-mom-black-walk-frames-v1-0-5737f730-e493-4c1a-9f91-88cac6d97bd7.webp`
   - Pairs with Player A. Short silver curly afro, warm dark brown
     skin, round face, freckles, smile lines, large brown eyes.
   - Eye-check: PASS. Grey shirt, teal apron, steaming mug in all
     views. Caveat: layout is 2 columns x 4 rows (front/back/left/
     right, idle+step per row), NOT a 4x2 grid — atlas cut must use
     `cut_atlas.py` run detection, not a regular-grid cut. Feet are
     minimal/bare-looking in this sheet; shoes are not clearly
     defined.

2. East Asian Mom — walk frames v1
   - `media-generation-mom-east-asian-walk-frames-v1-0-df076ff7-3fee-471d-8156-eeadca2cfbe5.webp`
   - Pairs with Player B. Chin-length black bob with grey streaks,
     round glasses, narrow oval face, forehead and eye age lines.
   - Eye-check: PASS. Clean 4x2 layout (front/back/left/right,
     idle+step). Grey shirt, teal apron, mug throughout. Minor note:
     back views show the apron skirt but the straps read faintly.

3. White Mom — walk frames v1
   - `media-generation-mom-white-walk-frames-v1-0-4ded2009-eee2-405c-b277-3ad693481a4c.webp`
   - Pairs with Player D. Low blonde-grey bun, pale freckled skin,
     long face, laugh lines, blue eyes.
   - Eye-check: PASS with a STYLE CAVEAT. This sheet came out in a
     pixel-art style, unlike the clean cel style of the other three
     walk sheets. Face, bun, grey shirt, teal apron, and mug are all
     correct, and the 4x2 layout is clean, so it is kept as v1 — but
     a clean-cel redraw is owed if the set must match the other
     variants stylistically. Front hair reads loose; the bun is
     clearest in side/back views.

4. Latina Mom — walk frames v1
   - `media-generation-mom-latina-walk-frames-v1-0-cb7fff35-d5ea-4fb8-8ebf-0e09319832df.webp`
   - Pairs with Player C. Low dark bun with loose face-framing
     strands, warm brown skin, round soft face, smile lines, large
     brown eyes.
   - Eye-check: PASS. Clean 4x2 layout, grey shirt, teal apron, mug
     throughout. This is the step-8 walk companion to the existing
     Latina/Mexican model sheet
     (`named-canon/media-generation-mom-v2-mexican-0-d538d78b-…webp`),
     which was model-sheet-only. Note: the chibi walk face reads
     rounder/younger than the full-size model sheet — acceptable
     as the chibi world set, not a new look.

## Pre-existing files NOT touched

- `named-canon/media-generation-mom-v1-0-b996d5bc-…webp` (original
  pale/white model sheet, superseded as fixed canon by the variable
  set — kept, not deleted).
- `named-canon/media-generation-mom-v2-mexican-0-d538d78b-…webp`
  (Latina/Mexican model sheet, now the Latina variant's model).

## Owed — next segment, NOT dropped

Media generation is capped at 4 images per response, so a full
3-sheet step-8 set (walk + battle front + portrait = 12 images for
4 variants) could not be completed in this one batch. This batch is
checkpoint 1: all four walk sheets. Owed, in order:

- Battle front, full size, for Black, East Asian, white, Latina Mom
  (4 images).
- Portrait for Black, East Asian, white, Latina Mom (4 images).
- Atlas cut per variant via `cut_atlas.py` (world = walk row 1 /
  detected runs, battle, portrait), with a per-variant manifest.
- Only after those: any main-chat swap/wiring — not claimed here.
