# Monster-tamer pulls — canon + proprietary to Mochiichao (2026-10-25)

## Boundary, plainly (do not cross this to "get" the files)
- NOT pulled, NOT downloaded, NOT in any repo: Pocket Mortys modded APKs
  (the itch / third-party APK in the search paste), Cassette Beasts,
  Calamon, LumenTale, Wildkeepers Rising, Elestrals Awakened, Palworld,
  or any other commercial game's official files, art, music, or code.
  Those games are proprietary. Playing Pocket Mortys free on Play/App
  Store is legal; extracting its files, or using a modded APK, is not
  a pull route for Mochiichao.
- What IS pulled here: (a) public system descriptions of those games
  (how they play, from their public pages / the search paste), translated
  into Mochiichao mechanics, with Mochiichao art, names, stats, and code
  only; (b) actually open-source monster-tamer work, below, studied
  under its licence, no sprites copied in.
- Legal open-source pull: Tuxemon — free, open source monster-fighting
  RPG, GPL-3.0, github.com/Tuxemon/Tuxemon, original code written from
  scratch. Useful structure (not copied sprites): game data all in JSON,
  easy to modify/extend; maps in Tiled (TMX); simple story scripting;
  dialogs / NPC scripting; 183 monsters / 98 techniques in its data
  (its numbers, not Mochiichao's). Mochiichao already uses JSON data
  (species/moves/learnsets from decomps) — Tuxemon's lesson is: keep
  canon data in JSON, keep maps in a tile editor format, keep story
  as scriptable dialog, all of which Mochiichao's mod layer already
  does in TypeScript. Do NOT copy Tuxemon monsters, sprites, or story
  into Mochiichao — Mochiichao roster, canon, and sheets are its own.

## Mechanics pulled (as systems, not files) -> Mochiichao canon name
1. Cassette Beasts — record a monster, transform INTO it in battle;
   any two beasts fuse into a new form.
   -> Mochiichao: "Data Tape Transform" + "Data Fusion". Transform:
   in Creature Mode, play as a recorded creature (already a mode).
   Fusion: temporary battle fusion of two party creatures, stats =
   average of the two + a fusion bonus, form lasts one battle, then
   Data Revert (already a Mochiichao system) splits them back.
   No Cassette Beasts tapes, art, or names. UI: Fusion button in
   battle menu, fusion form uses the two creatures' sheets blended
   by the game (placeholder silhouette until a fusion sheet exists).
2. Pocket Mortys — Pokemon-style capture + battle, many variants of
   the same base across dimensions, campaign + multiplayer.
   -> Mochiichao: "Mainframe Variants". Same species, different
   Mainframe Sector variant (colour / type shift within the 12 True
   Elements, e.g. Umbral variant in the Umbral sector). Capture stays
   Luigi Cubes + Ring Capture (already Mochiichao systems), NOT
   Morty capture items, NOT Rick/Morty characters.
3. Calamon — card-capture, mythical beasts from the Classic of
   Mountains and Seas, 2.5D HD-2D world.
   -> Mochiichao: "Data Cards". A card item (in Shop, priced in CR)
   that stores a captured creature's data, swappable at the PC.
   This is a reskin of PC storage + Luigi Cubes in canon terms, NOT
   Calamon cards or beasts. Presentation stays "looks 3D, runs 2D".
4. LumenTale — befriend creatures, help a protagonist recover memories.
   -> Mochiichao: "Bonding / Memory Quests". Garden Bonding Season
   (already in chao-garden-conversion.md) + NPC memory quests from
   Prof. Aeon / Mochiko / Hex in the Mainframe Region. Befriending
   raises Garden Stats, it does NOT replace capture.
5. Wildkeepers Rising — tame monsters, train Guardian beasts, action
   bullet-heaven combat.
   -> Mochiichao: "Guardian Training" in Creature Mode. Real-time
   play-as-creature (already a mode) with dodge + 4 moves (already
   specced), Guardian = a creature assigned to defend a Garden.
   No bullet-heaven code copied; Creature Mode movement is Mochiichao's.
6. Elestrals Awakened — 2.5D monster capturing, Pokemon-style.
   -> Mochiichao: presentation rule already locked — 2.5D, tile-based
   top-down world, turn-based battles, shaded volumetric creatures
   delivered as 2D sheets. No Elestrals art, names, or code.

## Wiring order (main chat, do NOT clobber the running Pokemon-UI worker)
- Spec only in this file. Code wiring happens AFTER the running
  Pokemon-UI application worker finishes, in the same work tree,
  via the same gate (local build + lint + validate, then a PR worker
  diffing against main 2b645f1f via GitHub API, additions only where
  possible, 0 deletions unless explicitly named).
- Order: (1) Data Fusion + Data Tape Transform in BattleView /
  PixiBattleCanvas (battle menu button, fusion form placeholder),
  (2) Mainframe Variants in species/roster data (variant field, no
  new species IDs), (3) Data Cards in Shop + PC, (4) Bonding /
  Memory Quests in Garden + NPC dialogue, (5) Guardian Training in
  Creature Mode. Each step build-verified before the next.
- UI Art lane: no new likenesses for any of these — fusion/variant
  forms use existing sheets + silhouette placeholders until Sprite
  Art lane makes a sheet for that form, under the LIKENESS-RULE.
