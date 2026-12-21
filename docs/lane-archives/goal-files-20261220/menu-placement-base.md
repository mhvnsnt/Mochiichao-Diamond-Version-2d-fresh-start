# Menu placement base — piece by piece, our art on real-game structure

Mars (2026-10-25): get the official menu stuff set up piece by piece, see how
they place their stuff, place ours on top of it, build ours on top so ours has
a good base and stops looking like terminal TypeScript.

Method: study placement/structure from the decomp and spec files we already
have, then build Mochiichao-original menus in that placement. Structure is
the reference; art, text, and code are ours. No official art/code is copied
into the game tree.

## Menu by menu (pass 1 order)

1. TITLE — full-screen, logo + PRESS ANY KEY. Reference: existing title
   concept (MOCHII STUDIOS / MOCHIICHAO / DIAMOND VERSION). No terminal frame.
2. MAIN MENU — vertical game menu, coloured panels, icons. Reference:
   Pokemon-style X-menu structure from decomp menu systems + HeartGold /
   Black-White style. Options: Continue / New Game / Roster / Save / Settings
   (placeholder). NOT bracket text links, NOT mono terminal.
3. PAUSE / IN-GAME MENU — overlay on top of the world, world visible behind
   dimmed, same panel style as main menu. NOT a separate terminal page.
4. BATTLE HUD — enemy name/HP top-left, player name/HP/numbers bottom-right,
   move menu as a bottom panel: 4 type-coloured move buttons + Bag/Cube +
   Flee. Battle log as game dialogue text, NOT mono log with timestamps and
   `>` prompts. HP bars in a UI layer above the PixiJS canvas, never moving
   with the camera. Reference: Arena spec (HP bars in UI layer, move menu,
   camera grammar) + BattleView's existing placement, restyled.
5. ROSTER — list on one side, detail panel on the other: sheet image, name,
   level, HP, elements, moves. NOT a text list. NO Grid Asset Forge panel.
   Reference: decomp roster/party structure + roster manifests.
6. SHOP — item list with CR prices, buy/sell, inventory count, same panel
   style as roster/battle. Reference: existing ShopView items + decomp shop
   structure.

## Placement rules (from the decomp / Arena reference, applied to our menus)

- Full-screen first: menus fill the viewport, panels are overlays or
  full-screen game screens, never a centred 800px terminal box.
- HUD is an overlay, not a page header: location, CR, party mini-bar sit on
  top of the world, not in a separate box above it.
- Battle: HP bars never move with the camera; move menu never obscures the
  creatures at impact; target marker readable without text.
- Consistency: one panel style, one game font, one button style across all
  six menus. If a new menu invents a different style, it is wrong.
- Touch first on mobile: buttons large enough to tap, D-pad and action
  buttons fully on-screen with safe-area padding, no clipped controls.

## What is NOT copied

Official menu art, sprites, music, code, or text from any Pokemon game.
If a placement reference is not in the decomp files we have, use the Arena
spec / HeartGold-Black-White style layout from the spec instead of inventing
a terminal layout, and say so in the build report.
