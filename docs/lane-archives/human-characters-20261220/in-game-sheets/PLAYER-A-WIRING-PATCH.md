# Player A wiring patch — prepared, NOT yet applied to game code
## What this batch does (producer workflow, not new model sheets)
- Player A: model (done) → world 4-view (done) → walk frames (done
  14:12 CDT) → battle back (done) → portrait (done, eye-colour drift
  noted) → 64x64 atlas + JSON manifest (DONE 14:15 CDT).
- Atlas: in-game-sheets/player-a-atlas-64x64.png, 256x256, 14 cells
  of 64x64, transparent background.
- Manifest: in-game-sheets/player-a-atlas-manifest.json — cell map:
  0 world_front, 1 world_back, 2 world_left, 3 world_right,
  4-11 walk down/up/left/right idle+step, 12 battle_back, 13 portrait.

## Code swap (one slot only, main chat PR gate)
- In src/lib/humanSheets.ts, replace ONLY the Player A placeholder
  silhouette entry with this atlas + manifest, same format as
  creature sheets in spriteSheets.ts.
- Do NOT touch any other human slot in this batch. Do NOT touch
  sprites-2d/, ui/, or other lanes.
- Data alongside art (player character, not a trainer): selectable
  player, no party yet, no invented dialogue/party. Player data
  stays as the game already defines it — art swap only.

## Playtest gate (after PR, not claimed yet)
- Local build must pass, then playtest in world (walk 4 directions)
  and battle (battle back view) with Player A only.
- If walk/battle does not feel right, cut or fix that piece before
  doing D/B/C — do not keep stacking new characters on a broken loop.
- Netlify is still paused (verified 14:11 CDT, published still PR #11),
  so playtest is local build first, live deploy only when Netlify
  unpauses or a free fallback deploys.
