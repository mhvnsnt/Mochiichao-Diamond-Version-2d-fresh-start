# Draft manifest + queued prompts — Dojo / Elite step-8 — 2026-10-26

This is a DRAFT manifest, not a finished 64x64 atlas. It maps each
character to its panel in a model-sheet grid and lists every owed cell.
Do NOT present this as atlas-complete.

## Panel map (grid files in this folder)

- grid_a — media-generation-dojo-leaders-model-sheet-2026-10-26-a.webp
  left = Tetsu, middle = Kenji, right = Phantom
- grid_b — media-generation-dojo-leaders-model-sheet-2026-10-26-b.webp
  left = Shizuku, right = Homura
- grid_c — media-generation-elite-four-model-sheet-2026-10-26-a.webp
  left = Umi, right = Gin
- grid_d — media-generation-elite-four-model-sheet-2026-10-26-b.webp
  left = Hono, right = Yoru

Owed cells per character (identical set for all 9):
world front, world back, world left, world right, walk frames,
battle front (trainer view), portrait icon, 64x64 atlas + final manifest.
Special variants: N/A for all 9.

## Queued generation prompts (next turn, attributes only, no names)

Rule for every queued call: describe only visible attributes from the
character's entry in dojo-elite-step8-2026-10-26.json, in order —
face, skin, hair, eyes, jacket/coat, trousers/skirt, shoes, accessories.
Put NO character name and NO franchise character name in any prompt.
Use the character's own grid panel as the reference image for that
character's follow-up calls, so likeness stays consistent.

Suggested next-turn batching (one call per character per view-set,
subject to that turn's image cap — do not claim a full set until the
images actually exist and have been eye-checked):
1. World views (front/back/left/right, one sheet per character)
2. Walk frames (one sheet per character)
3. Battle front + portrait (one call per character, two views)
4. Atlas cut only AFTER world/walk/battle/portrait exist, using the
   lane's run-detection cutter (never a regular grid assumption),
   then a final per-character manifest with verified cell coordinates.

## Phantom note

Phantom's follow-up prompts must repeat the locked look every time:
red Japanese oni mask with gold horns covering the face, black and
deep-purple samurai armour plates over a dark robe, purple sash,
dark hakama trousers, black sandals, sheathed sword at the waist.
Never describe the face under the mask — the mask IS the face.
