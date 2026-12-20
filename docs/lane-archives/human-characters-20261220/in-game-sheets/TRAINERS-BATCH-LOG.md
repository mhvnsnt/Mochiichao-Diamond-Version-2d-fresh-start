# Trainers step-8 batch log — local lane art only

Date: 2026-10-25. Work in `~/workspace/mochiichao-work/human-characters/in-game-sheets/`.
New files only, nothing overwritten. NOT in the repo, NOT merged, NOT wired.
Generation cap for this response: 4 images. Characters finished in order:
Dojo Student, Garden Keeper, Tech Tinkerer, Shopkeeper.

## Done — Dojo Student (3/3 sheets, step-8 sheets complete)

- [Walk frames v1](sandbox://workspace/mochiichao-work/human-characters/in-game-sheets/media-generation-dojo-student-walk-frames-v1-0-a30727c8-0752-4c9a-9c1c-cea992ec4aad.webp)
  Eye-check: PASS on identity — young Black woman, short black curls,
  white/red dojo gi, black belt, capsule on belt, chibi, same face/outfit
  across frames. Layout note: irregular grid, not a clean 4x2 —
  top row front idle, front step, back idle, back step; bottom row
  left idle, left step, right idle, right step. Atlas cut must use
  `cut_atlas.py` run detection, not a regular-grid assumption.
- [Battle front fullsize v1](sandbox://workspace/mochiichao-work/human-characters/in-game-sheets/media-generation-dojo-student-battle-front-full-0-30f18ee3-cdcd-4530-af34-d0f6697edc69.webp)
  Eye-check: PASS on identity, FLAG on props — short black curls,
  white/red gi, black belt, full size, front view correct. BUT the
  belt capsule is rendered red/white ball-like (Pokeball-like), not
  the cyan data-capsule used in the player battle backs, and red
  wristbands were added that are not in the locked description.
  Kept as v1, prop correction owed before wiring.
- [Portrait v1](sandbox://workspace/mochiichao-work/human-characters/in-game-sheets/media-generation-dojo-student-portrait-v1-0-6025a95e-02c9-45c7-9435-fad90389dbe5.webp)
  Eye-check: PASS — short black curls, brown anime eyes, freckles,
  white/red gi collar, readable at small size.

Dojo atlas cut: still owed (use cut_atlas.py).

## Partial — Garden Keeper (1/3 sheets, and that sheet is NOT locked-correct)

- [Walk frames v1](sandbox://workspace/mochiichao-work/human-characters/in-game-sheets/media-generation-garden-keeper-walk-frames-v1-0-6118eac1-da00-4d87-a764-fe4f5211ed3b.webp)
  Eye-check: PASS on role props — older Latina woman, green apron,
  watering can, data-fruit pouch, chibi, consistent across frames.
  FAIL on locked hair — the prompt for this sheet changed the hair
  to short silver curly hair with round glasses, instead of the locked
  grey-streaked braid. That hair/glasses combination also collides
  with Garden Race Official v2 (short silver curly hair, round glasses),
  which is the opposite of the older-Latina differentiation rule.
  Therefore this walk sheet is a VARIANT / draft only, NOT the locked
  Garden Keeper step-8 sheet. A braid version is owed in the next batch,
  with a face that is different from both Shopkeeper (grey bun) and
  Garden Race Official v2.
  Layout note: same irregular grid pattern as Dojo (top front/back
  idle+step, bottom left/right idle+step).

## Remaining — not generated in this response (4-image cap)

- Garden Keeper: battle front fullsize, portrait, AND a corrected walk
  sheet with the locked grey-streaked braid (see above).
- Tech Tinkerer (all 3): walk frames chibi, battle front fullsize,
  portrait. Locked: young East Asian man, teal hair streak, teal/grey
  workshop jacket, wrench + data-device.
- Shopkeeper (all 3): walk frames chibi, battle front fullsize,
  portrait. Locked: Latina older woman, grey bun, teal shop apron with
  large yellow sun print, white shirt, ledger.
- Atlases for Dojo, Garden, Tech, and Shopkeeper (via cut_atlas.py,
  with run mapping recorded per character).
- Battle backs for all four trainers (battle-pack rule: every character
  eventually gets front AND back, for swapping/character-option use).

## Counts

- Sheets generated this batch: 4/12 = 33%.
- Characters with all 3 step-8 sheets: 1/4 = 25% (Dojo Student only).
- Characters with a locked-correct step-8 set: 1/4 = 25%.
