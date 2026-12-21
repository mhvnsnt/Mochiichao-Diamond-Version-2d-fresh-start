# Open-Source World Art Pull — buildings, interiors, items, world art

World Builder lane, 2026-10-25. Researched by web search today.
This file pulls OPEN-SOURCE and CC0 art and tools only. It does
NOT pull any commercial game's art, maps, sprites, music, or
code, renamed or not. Renaming a commercial file does not make
it open source, and it does not make it Mochiichao's.

Rule for every item below: check the licence file in the actual
download before it goes in the build. A search snippet saying
"free" is not a licence check. If the licence is CC BY, credit
it in the build. If it is CC BY-SA / GPL, do not mix it into
Mochiichao's code/art without a licence decision in main —
share-alike terms travel with the work.

## 1. Town exteriors — first, because towns are the playable build

### Kenney — CC0, no attribution required
- Source: kenney.nl, 200+ packs, 60,000+ assets in the All-in-1
  listing, PNG spritesheets, many packs with vector sources.
- Use for Mochiichao: Tiny Town, Tiny City (new, 2026, 16x16,
  130+ files, tilemap with/without margin), Tiny Farm,
  Tiny Dungeon, Nature Kit (trees, rocks, grass), Furniture Kit
  (indoor props, see §2), UI Pack (already used as structural
  reference for the game's SVG UI, not as raw art).
- Why first: one author, one clean style, CC0, game-ready
  sheets. A town built from one family looks like one game.
- Map to Mochiichao, in order:
  - Sector 0 / Boot Harbor: Tiny Town houses + Nature Kit
    trees/rocks + Tiny City street tiles for the harbour path.
  - Silicon Town: Tiny City buildings + market stalls for
    the town square, MochiiPlex exterior as a large building
    tile, not a single sprite.
  - Binary Woods: Tiny Dungeon / Nature Kit forest floor,
    tall-grass tiles, cave entrance tiles.
  - Neon City: Tiny City night palette — recolour the CC0
    tiles in Mochiichao's neon palette in our own palette
    pass, do not ship a second, clashing city pack.
  - Cave of Echoes: Tiny Dungeon cave walls, floor, stairs
    tiles, matching the existing STAIRS_UP / STAIRS_DOWN tiles.
- Do NOT do: drop raw Kenney art in and call the style done.
  The game's existing style lock is Mochiichao's own sheets
  (64x64-based atlas + JSON manifest). Kenney tiles are the
  greybox / base, then recolour / restyle to the lock, or
  keep them as clearly-marked placeholders until the
  Mochiichao reskin lands.

### Free Pixel Top-down Town Tileset (reodesuxz, itch.io) — free, credit not required, no redistribution of the pack itself
- 92 assets, 16x16 native + 64x64, spritesheet PNG + JSON,
  terrain tileset, sample scene. Roads, cobblestone, rooftops
  (red, blue, gray, green, brown, yellow), walls (brick,
  plaster, wood, stone, timber), 50 props: doors, windows,
  awnings, lamp posts, benches, fountain, statue, market
  stalls, cars, bicycle, trees, flowers, fences, signs,
  hydrant, mailboxes.
- Use for: Silicon Town and Neon City street props, market
  stalls, signs, benches — the small props Kenney Tiny Town
  does not cover.
- Licence flag: "free for personal and commercial projects,
  credit not required, no redistribution or resale of the
  pack itself" — using the tiles in the game is allowed on
  that wording, re-uploading the pack as-is is not. Check
  the README in the download before vendoring, and do not
  put the raw pack ZIP in the public repo.

### LPC / OpenGameArt top-down sets — use with care, not first
- Liberated Pixel Cup sets on OpenGameArt are commonly
  CC-BY-SA + GPL. That includes house, interior, forest,
  and town tiles that look right for this game.
- Licence flag: CC-BY-SA means derivatives must be shared
  alike, GPL means code terms can travel. Do NOT vendor LPC
  art into Mochiichao until main makes a licence decision.
  For now, LPC is design reference only: how a house,
  interior, and forest tile set is structured, not art to
  copy in.
- OpenGameArt generally: filter to CC0 only for anything
  that goes in the build. "Free" on OpenGameArt does not
  mean CC0 — every file's licence must be checked.

## 2. Building interiors — second, using the game's own interior templates

The game already has interior maps that work, and they are
the template. Do not build interiors as new code — build
them as new map data in the same shape.

Existing interior templates, verified in FullWorldMaps.ts:
- aeon_lab: 13x14, interior, Prof. Aeon + Mochiko + starter balls.
- mochiiplex_1: 15x12, interior, nurse (isHeal) + clerk (isShop),
  doors back to Silicon Town.
- dojo_1: interior, acolytes + Master Lin boss.
- luigi_mansion: 11x14, interior, boss NPC.

New interiors, in order, each as a new map key + a door from
its town map, in the same `doors` format as mochiiplex_1:
1. Sector 0 house (Mom's house): small interior, Mom NPC,
   bed / table / kitchen props, door back to sector0.
   This is the first interior a player sees — build it first.
2. Silicon Town shop interior: separate from MochiiPlex,
   clerk + shelves, door back to binary_fields.
3. Silicon Town Garden house / MochiiPlex Garden room:
   Garden branch, Data-Fruit / Garden Stat props, door back
   to binary_fields. This is where Garden mode first opens
   in the story.
4. Dojo interiors for Dojos 3–8: same shape as dojo_1,
   one boss + acolytes, different True Element theme per dojo.
5. Neon City interiors: shop, arcade / market hall, ferry
   office — each a small interior with a door, not a whole
   new town grid.
6. Tower / HQ interiors (Pale Tower, Central HQ): multi-floor
   interiors are separate map keys per floor, linked by
   STAIRS tiles, in the same shape as cave_of_echoes B1F.

Interior art to use, in order:
- Kenney Furniture Kit (CC0): beds, tables, chairs, shelves,
  counters, lab equipment shapes — reskinned to Mochiichao
  palette.
- "Modern Houses" Tileset TopDown (OpenGameArt, Ritpop, CC0):
  house + interiors in one tile, credited as CC0 in its
  listing, credit appreciated but not required — check the
  file's licence note in the download before vendoring.
- Modern Town sample (Chucky Assets, itch.io, free sample):
  hospital / supermarket / subway interior props — exam bed,
  shelves, soda endcap, checker floor, clock, map stand.
  Use as a style check for MochiiPlex / shop interiors, and
  only vendor the free sample tiles whose licence in the
  download allows commercial use.

## 3. Items and item art — third, after towns and interiors work

- Game-icons.net: 4,000+ icons in one style, vector, CC BY 3.0.
  Attribution REQUIRED. If item icons from here go in the
  build, the attribution must go in the build's credits, and
  the icons must be recoloured to the Mochiichao palette.
  Do not ship CC BY icons unattributed.
- Kenney UI Pack / item icons (CC0): use first for Capture
  Cubes, healing items, badges / fragments, and tech items,
  because CC0 needs no attribution and matches the UI style
  already in the game.
- Mochiichao's own item icons (from the UI Art lane's 48 SVG
  set, already on main via PR #14): status icons, revive_core,
  and UI slots are the style lock for new item art. New item
  art should be drawn / generated in that SVG style, not
  pasted from a mixed pack.
- Item list to wire, in order, from the game's existing
  ShopView / BagView slots (check those files at apply time,
  do not invent a new item system here):
  Capture Cubes, healing items, Garden Data-Fruit, tech
  items (Data-Cut, Wave-Ride, etc. as earned items, not just
  flags), badges / fragments (Core Fragment, Wind Fragment,
  and Dojos 3–8 fragments), and ferry / ticket items
  (Region 2 ferry ticket, Data Isles pass).

## 4. Tools — decoding, modding, and map tools that are actually open

Use these, in this order, for the work above. None of them
are commercial game files.

- Tiled Map Editor (map format lesson, from Tuxemon, GPL-3.0):
  Tuxemon is a free, open-source monster-taming RPG, GPL-3.0,
  game data in JSON, maps in Tiled, NPC scripting, 183
  monsters, 98 techniques, 221 NPC sprites in its own art.
  Pull the LESSON, not the art or code: maps as data
  (tiles / zones / NPCs / encounters / trainers), not as
  code. Mochiichao stays React / Vite / PixiJS. Do not
  vendor Tuxemon sprites, story, or code into Mochiichao.
  GPL note: if Tuxemon code were vendored, GPL terms would
  travel — so do not vendor it.
- WFC, rot.js, FastNoiseLite: already in tools/ in the
  fresh-start repo (PR #7). Use for procedural route /
  cave / Garden data generation, not for hand-built towns.
  Hand-built towns stay hand-built; procedural tools fill
  routes, caves, and Garden areas.
- Blender (free): the bridge tool already in the direction
  doc — load a Tripo GLB, render front/back/side/walk/
  battle, bake to sprite sheets. That is how creature art
  becomes game art, and it is the same pipeline for
  building / interior prop renders if a 3D master exists.
- PKHeX / pkNX study clones: already in the repo as
  reference templates for trainer / encounter DATA SHAPES
  only (see the Slice 1 audit). Do not vendor their code,
  do not use them to extract commercial game files into
  the build, and do not use modded APKs or ROMs.
- DSDecmp, ndstool: already in tools/ (PR #7). Reference
  tools for studying decomps that are already in the repo
  as submodules. They do not, by themselves, make a
  commercial game's files Mochiichao's, and they do not
  authorise putting those files in the public repo.

## 5. What is NOT pulled in, and why it matters for the playable build

- No commercial game's town maps, building interiors,
  item art, world art, music, dialogue, or code — renamed
  or not. A renamed copy is still that game's work, and
  putting it in a public repo is a takedown risk for the
  playable build Mars actually wants to ship. That is not
  a style preference, it is what would stop the build
  from staying up.
- No leaked internal files, no ROM dumps, no official
  sprites / music, no purchased game files in the public repo.
- No modded APKs, no "unlock everything" packs.
- No CC BY-SA / GPL art or code vendored without a licence
  decision in main, and no CC BY art shipped without credit.

## 6. Build order, all of it, in order

1. Phase A patch (region1-phaseA-patch.md): Cave → Neon,
   Neon return. Build + playtest the existing chain.
2. Phase B maps (region1-wiring.md §3): route_2 through
   region2_arrival, one map at a time, exits + gates first,
   NPCs / trainers / wild second, story scripts third.
3. Town exteriors: Kenney Tiny Town / Tiny City base,
   reskinned to Mochiichao palette, swapped in map by map.
4. Interiors: Sector 0 house → Silicon shop → Garden room
   → Dojo interiors → Neon interiors → Tower / HQ floors.
5. Items: Kenney CC0 icons first, Mochiichao SVG style
   second, game-icons.net CC BY only with attribution.
6. PR gate: additions only, build passes, mergeable clean,
   then Netlify Pages deploy check on the fresh-start site,
   then end-to-end playtest, named failing step if any.
