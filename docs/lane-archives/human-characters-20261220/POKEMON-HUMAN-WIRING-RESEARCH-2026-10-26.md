# Pokemon human-character wiring — research log for the Mochiichao wiring PR

Date: 2026-10-26. Research only. No code changed, no PR opened, no merge.
Audience: the wiring-PR worker that wires the 432 confirmed human art steps into
the game. This log is the map; it is not the wiring itself.

## 0. Scope and boundary (read first)

- **Human lane owns:** `src/lib/humanSheets.ts`, `src/assets/human-characters/**`,
  and the human consumers — BattleView's human figure, DialogueBox /
  HumanPortrait, PixiWorldCanvas human routing, WorldEngine dialogue routing
  (`slotForNpc`).
- **Out of scope here, do not duplicate:** the separate full combat / attack
  wiring coordinator (running since ~19:49 CDT 2026-10-26). That coordinator
  owns attack animations, origins, angles, and trajectories. This lane owns
  only how a human figure gets on screen (world, dialogue portrait, battle
  figure) and which art cell that figure uses. Attack files are out of scope
  here even when a battle figure and an attack share a screen.
- **Forbidden list, unchanged:** no Pokemon character names, dialogue, cries,
  logos, town names, sprites, music, or code verbatim in the public copy.
  This log cites only table / struct / field identifiers needed to locate a
  source (for example a table name), plus structure, order, values, and data
  shapes. No dialogue text is quoted anywhere below. No Pokemon art is
  reproduced. Mochiichao art and names go into Pokemon's slots.
- **Method note:** the local work clone
  (`~/workspace/mochiichao-work/fresh-start/`) is OLDER than main for
  `humanSheets.ts` (local: 108 lines, 1 sheet; main: 17,268 bytes with the
  PR #100 atlas batch). All Mochiichao "on main" statements below were
  checked against main via the GitHub API on 2026-10-26, not taken from the
  local clone. The wiring worker must re-check main at PR time; do not trust
  the local clone for `humanSheets.ts`.

## 1. Inventory first — every on-disk Pokemon source actually checked

### 1a. The three generations that are submodules of the fresh-start repo

All paths below are under `~/workspace/mochiichao-work/fresh-start/`.
Submodule hashes from `git submodule status` in the work clone:

| Gen (decomp) | Path | Submodule hash | Human-wiring material present |
|---|---|---|---|
| FireRed / LeafGreen (Gen 3) | `pokefirered-leafgreen/` | `ce6406d8c2eaf46d543c8a2606de0c3cb1951982` | Full: overworld object tables, trainer front/back tables, trainer data, map-event templates, script battle macros, palette/load code. Deep-read for this log. |
| HeartGold / SoulSilver (Gen 4) | `pokeheartgold/` | `6988158691eb6178cff697cda0428045ddcba5fb` | Partial: map-object structs, trainer data structs, trainer JSON tool data. Battle trainer-pic lookup NOT located in this pass (see §3.2 gap). |
| Black 2 / White 2 (Gen 5) | `pokebw2/` | `e522642f9ec496783642df075f05fcd07d3cbc1b` | Data-first: `res/trainers/` (data, classes, sprites), `res/field/` (events, actors). No ROM; `res/*.json` data only. Deep-read for structure/counts. |

### 1b. Other generations actually present on disk (workspace, NOT repo submodules)

All paths below are under `~/workspace/mochiichao-work/decomps/` unless noted.
These were inventoried and spot-checked for the same tables; they were NOT
deep-read to the same depth as FireRed / Black 2, and that difference is
stated plainly rather than smoothed over:

| Source | Path | What was checked |
|---|---|---|
| Emerald (Gen 3) | `decomps/pokeemerald/` | Same file layout as FireRed: `src/data/object_events/` (base_oam, graphics, graphics_info, graphics_info_pointers, pic_tables, anims), `src/data/trainer_graphics/` (front_pic_tables, back_pic_tables, front_pic_anims, back_pic_anims), `src/battle_gfx_sfx_util.c` trainer-pic load. Same Gen-3 pattern as §3.1; no separate wiring rule needed. |
| Ruby (Gen 3) | `decomps/pokeruby/` | `src/data/object_events/` + `src/data/trainer_graphics/` present with the same filenames as Emerald. Spot-checked only (directory listing + filenames). |
| Crystal (Gen 2) | `decomps/pokecrystal/` | Assembly-source layout (`data/`, `engine/`, `gfx/`, `maps/`). Human figures are assembly sprite data, not the Gen-3 C tables. NOT used as the wiring model; listed so the worker does not re-inventory it. |
| Gold (Gen 2) | `decomps/pokegold/` | Same Gen-2 assembly layout as Crystal. Listed, not used as the wiring model. |
| Yellow (Gen 1) | `decomps/pokeyellow/` | Same Gen-1/2 assembly layout. Listed, not used as the wiring model. |
| Diamond (Gen 4) | `decomps/pokediamond/` | DS layout (`arm7/`, `arm9/`, `files/`). Spot-checked only (top-level listing). Its trainer/field data lives in DS archives, not in the flat C tables FireRed uses; no Diamond-specific human table is cited in this log. |
| Platinum (Gen 4) | `decomps/pokeplatinum/` | DS/meson layout (`asm/`, `generated/`, `include/`, `lib/`). Spot-checked only. Same caveat as Diamond. |

### 1c. Derived / extracted data present (not decomps themselves)

- `fresh-start/src/lib/generated/` — 57 extracted JSON files, including
  trainer extractions for Black 2, Crystal, Diamond, Emerald, FireRed,
  HeartGold, Ruby, Yellow (for example `decomp_black2_trainers.json`,
  `decomp_heartgold_trainers.json`). These are extraction outputs, not
  source tables; the wiring worker should cite the decomp tables in §3,
  not these JSONs, as the authority.
- `fresh-start/tools/` — extraction scripts (`extract_firered_*`,
  `extract_heartgold*`, `extract_black2*`, `extract_crystal.py`,
  `extract_diamond.py`, `extract_emerald.py`, `extract_ruby.py`,
  `extract_yellow.py`) plus vendored open tools. No human sprite tables.
- `mochiichao-work/gen5plus/` — PokeAPI-derived JSON
  (`gen5plus_species.json`, `gen5plus_moves.json`, `gen5plus_learnsets.json`,
  `gen5plus_evolutions.json`) with a provenance note. This is API data, not
  a decomp and not a human-wiring source. Listed so it is not mistaken for one.
- `mochiichao-work/fan-reference/` — community arena projects (arena 2D
  fan projects and similar) plus a mechanics extract. Checked by listing
  only: they carry battle-arena mechanics notes, not human sprite tables,
  so they contribute no human-wiring table to this log. They belong to the
  combat coordinator's lane, not this one.
- `mochiichao-work/chao-modding-docs/` — documentation site files only.
  No human sprite tables.

### 1d. Plainly NOT present — do not invent these

- `decomps/pokerred/` exists as a directory name but is EMPTY on disk at
  check time. It is NOT a usable source.
- No Switch-generation decomp, no Gen 6/7/8/9 source, and no other
  submodule beyond the three in §1a is present in the fresh-start repo.
- No mod-community human sprite table (a ready-made human front/back
  table from a mod) was found in `tools/`, `docs/`, `src/lib/generated/`,
  or `fan-reference/`. If the wiring worker needs one, it must say so
  rather than citing one from this log.
- No Pokemon ROM is used or cited anywhere in this log. Black 2 material
  is `res/*.json` data, not a ROM.

## 2. Pokemon's own order (the order the wiring PR must follow)

Pokemon wires a human in this order, and the wiring PR should follow it
rather than wiring battle figures first:

1. **Overworld figure table** — one record per figure type: size, palette
   tag/slot, frame images, animation table (§3.1, §3.3, §3.4).
2. **Map-event routing** — a map event carries a figure id; the loader
   resolves id → figure record → sprite (§3.1, §3.4).
3. **Dialogue / script** — the map event's script references the battle
   opponent id and its intro/defeat text pointers; talking to the NPC is
   what starts the battle (§3.1).
4. **Battle setup** — the opponent id resolves to a trainer record, which
   carries a class, a picture id, and a party (§3.1, §3.2, §3.4).
5. **Battle figure load, side by side** — opponent side loads the FRONT
   picture + its palette; player side loads the BACK picture + its palette
   (§3.1, §3.4). The two sides are different tables, not one table flipped.
6. **Free / unload** — battle figure tiles and palette are freed by tag
   when the battle figure leaves (§3.1).

## 3. How Pokemon wires a human, per generation

### 3.1 FireRed / LeafGreen (Gen 3) — the full model, deep-read

**Overworld object sprite table + palette.**
File: `pokefirered-leafgreen/src/data/object_events/object_event_graphics_info.h`.
Each entry is a `struct ObjectEventGraphicsInfo` (defined in
`pokefirered-leafgreen/include/global.fieldmap.h`), with fields, in order:
`tileTag`, `paletteTag`, `reflectionPaletteTag`, `size`, `width`, `height`,
`paletteSlot` (plus packed `shadowSize`, `inanimate`,
`disableReflectionPaletteLoad`), `tracks`, `oam`, `subspriteTables`,
`anims`, `images`, `affineAnims`. Typical human entry: `size` 256,
`width` 16, `height` 32, `oam` = the 16x32 base OAM, `anims` =
`sAnimTable_Standard` (or a per-figure table), `images` = that figure's
`sPicTable_*` frame table.
- Frame tables: `src/data/object_events/object_event_pic_tables.h` —
  `struct SpriteFrameImage` entries built by `overworld_frame(pic, w, h, frame)`.
  The standard table orders frames as: facing frames first, then walk
  frames per direction. East is not a separate frame set in the standard
  table: the west frames are reused with horizontal flip
  (`.hFlip = TRUE` in `object_event_anims.h` — see the east-facing and
  east-walking anims, which mirror the west anims). This is the mirror
  rule Mochiichao already copies for old strips.
- Animation tables: `src/data/object_events/object_event_anims.h` —
  `ANIMCMD_FRAME(frame, duration)` sequences plus `ANIMCMD_JUMP(0)` loops;
  `sAnimTable_Standard` is the shared table most human figures use.
  Standing is a stay-still loop; walking alternates step frame / standing
  frame per direction.
- Palette: `src/data/object_events/object_event_graphics.h` — shared
  16-colour palettes loaded from `graphics/object_events/palettes/*.gbapal`
  (one palette per colour family, shared by many figures, NOT one palette
  per figure). A figure record points at a palette tag; the slot
  (`paletteSlot`, e.g. player slot vs numbered NPC slots) is separate
  from the tag. Reflection palettes are a second tag, loaded only when
  `disableReflectionPaletteLoad` is false.
- Index: `src/data/object_events/object_event_graphics_info_pointers.h` —
  an array indexed by figure id (308 lines in the file) mapping each
  figure id to its `gObjectEventGraphicsInfo_*` record. This pointer
  table IS the overworld routing table: id in, record out.

**Map event NPC routing to an overworld sprite.**
File: `pokefirered-leafgreen/include/global.fieldmap.h`, `struct ObjectEventTemplate`:
fields `localId`, `graphicsId`, `kind`, `x`, `y`, and a union whose normal
branch carries `elevation`, `movementType`, `movementRangeX`,
`movementRangeY`, `trainerType`, `trainerRange_berryTreeId`. The map's
event list is a list of these templates; `graphicsId` is the figure id
from the pointer table above. `trainerType` / `trainerRange_berryTreeId`
on the same template are what make that NPC a battler with a sight range,
rather than a talk-only NPC.
Loader: `pokefirered-leafgreen/src/event_object_movement.c` —
`CopyObjectGraphicsInfoToSpriteTemplate(graphicsId, callback, ...)` copies
`tileTag`, `paletteTag`, `oam`, `anims`, `images`, `affineAnims` from the
figure record into a sprite template (movement type selects the movement
callback via `sMovementTypeCallbacks`); `CreateObjectGraphicsSprite`
then calls `LoadObjectEventPalette(spriteTemplate.paletteTag)` (if the
tag is not none) and `CreateSprite`. Palette load is deduplicated:
`TryLoadObjectPalette` returns "already loaded" when the tag is already
in a sprite palette slot (`IndexOfSpritePaletteTag` check), so shared
palettes load once per map.

**Trainer battle sprite front/back pic tables + palettes.**
Files: `pokefirered-leafgreen/src/data/trainer_graphics/front_pic_tables.h`
and `back_pic_tables.h`.
- Opponent (front): `gTrainerFrontPicTable` — `struct CompressedSpriteSheet`
  entries `{data, size, tag}`, one per front-picture id, indexed by the
  front-pic enum in `include/trainer_front_sprites.h`
  (`TRAINER_FRONT_PIC_*`). Companion tables in the same file:
  `gTrainerFrontPicCoords` (`struct MonCoords` `{size, y_offset}` — the
  vertical placement offset per front pic, almost always 1, occasionally
  2) and `gTrainerFrontPicPaletteTable` (`struct CompressedSpritePalette`
  entries, one palette per front pic, via a `TRAINER_PAL` macro pairing
  pic id to palette data).
- Player (back): `gTrainerBackPicTable` — same `CompressedSpriteSheet`
  shape, but with only 6 entries in FireRed (player figures plus a few
  special back figures), versus the much larger front table.
  `gTrainerBackPicPaletteTable` is the matching per-back palette table,
  and `gTrainerBackPicCoords` gives `{size, y_offset}` per back pic
  (y_offset 4–5, i.e. backs sit lower/differently from fronts).
  Back frame sets live separately in `src/data.c`
  (`gTrainerBackPicTable_*` frame arrays, one per back figure).
- Front anims: `src/data/trainer_graphics/front_pic_anims.h` — each front
  pic's anim table is a single general frame (`sAnim_GeneralFrame0`);
  battle fronts are static poses, not walk cycles. Back anims:
  `back_pic_anims.h`, same shape.
- **The asymmetry is the point, and it is what the scope correction
  rests on:** Pokemon does NOT ship a back for every opponent. Fronts
  exist for every opponent class; backs exist only for figures that can
  stand on the player side (the playable figures and a handful of
  special cases). A missing back for an opponent is normal in Pokemon,
  not a wiring failure.

**Trainer class / trainer data linking opponent → pics AND party.**
Files: `pokefirered-leafgreen/src/data/trainers.h` (`gTrainers[]`) and
`pokefirered-leafgreen/include/battle.h` (`struct Trainer`).
`struct Trainer` fields, in order: `partyFlags`, `trainerClass`,
`encounterMusic_gender` (low bit = gender), `trainerPic` (the front-pic
id into `gTrainerFrontPicTable`), `trainerName[12]`, `items[]`,
`doubleBattle`, `aiFlags`, `partySize`, `party` (a `union TrainerMonPtr`
over four party shapes: no-item/default-moves, no-item/custom-moves,
item/default-moves, item/custom-moves, selected by `partyFlags` via the
`NO_ITEM_DEFAULT_MOVES` / `NO_ITEM_CUSTOM_MOVES` / `ITEM_DEFAULT_MOVES` /
`ITEM_CUSTOM_MOVES` macros). Party members themselves are in
`src/data/trainer_parties.h` (`sParty_*` arrays). So one record carries
class + pic + party together; the battle setup reads `trainerPic` for
the figure and `party` for the team from the same index. There is no
separate "opponent sprite" record: the pic id is a field on the trainer
record, and the class is a separate field on the same record (class
display text is resolved elsewhere, not stored as art).
Player back selection is NOT a field on the trainer record: back pics
are selected by player gender / save data at battle-controller level
(`battle_controller_player.c` loads
`gTrainerBackPicPaletteTable[playerGender]`), while opponent fronts are
selected by `trainerPic` (`battle_controller_opponent.c`).

**Dialogue script referencing the trainer / NPC.**
File: `pokefirered-leafgreen/asm/macros/event.inc`, macro `trainerbattle`
and its wrappers (`trainerbattle_single`, `trainerbattle_double`,
`trainerbattle_rematch`, `trainerbattle_no_intro`, and others). One
script command carries, in order: battle type, trainer id, local id,
intro-text pointer, defeat-text pointer, and (for double / continue
variants) further text / continuation-script pointers. The script does
not carry art: art arrives via the trainer id → `gTrainers` →
`trainerPic` chain above.
Battle setup: `pokefirered-leafgreen/src/battle_setup.c`,
`BattleSetup_ConfigureTrainerBattle` — reads the battle type, loads the
matching parameter set (`sOrdinaryBattleParams`, `sDoubleBattleParams`,
`sContinueScriptBattleParams`, and rematch variants), calls
`SetMapVarsToTrainer`, and returns the event script that runs the
battle (`EventScript_TryDoNormalTrainerBattle` and siblings).
`ConfigureAndSetUpOneTrainerBattle` ties a map object id to that setup
and locks player field controls while the battle runs.

**Sprite / palette loading code flow, in order.**
1. Map load / NPC spawn: `MakeObjectTemplateFromObjectEventTemplate` →
   `CopyObjectGraphicsInfoToSpriteTemplate_WithMovementType` →
   `CopyObjectGraphicsInfoToSpriteTemplate` (record → template) →
   `LoadObjectEventPalette` (tag → shared palette slot, deduped) →
   `CreateSprite` (+ subsprite tables).
2. Battle opponent figure: `battle_gfx_sfx_util.c`,
   `DecompressTrainerFrontPic(frontPicId, battlerId)` — decompress from
   `gTrainerFrontPicTable[frontPicId]` into the battler's sprite buffer,
   `LoadSpriteSheet` with that entry's tag/size,
   `LoadCompressedSpritePaletteUsingHeap(&gTrainerFrontPicPaletteTable[frontPicId])`.
   The battle controller then points the battler sprite at the loaded
   tiles/palette by tag (`battle_controller_opponent.c`: palette number
   from `IndexOfSpritePaletteTag`, tile start from
   `GetSpriteTileStartByTag`).
3. Battle player figure: `DecompressTrainerBackPalette(index, palette)` —
   palette only, from `gTrainerBackPicPaletteTable[index]`, into an
   object palette slot; back tiles come from the back frame tables in
   `src/data.c` via the player battle controller.
4. Battle end / figure leave: `FreeTrainerFrontPicPaletteAndTile` —
   `FreeSpritePaletteByTag` + `FreeSpriteTilesByTag` for the front pic.
   Overworld palettes are freed and re-reserved per map
   (`FreeAndReserveObjectSpritePalettes`).

### 3.2 HeartGold / SoulSilver (Gen 4) — what differs, and one gap

**Overworld.** File: `pokeheartgold/include/map_object.h`.
- `struct LocalMapObject` (runtime object): fields include `spriteId`,
  `movement`, `type`, `eventFlag`, `scriptId`, `initialFacing` /
  `currentFacing` / `nextFacing`, `param[3]`, position fields.
- `struct SavedMapObject` (saved form): `spriteId`, `type`, `eventFlag`,
  `script`, `param[3]`, initial/current positions. The map-event →
  figure link is `spriteId` on the object, exactly parallel to FireRed's
  `graphicsId`, but the record it points at is different (below).
- `struct ObjectEventGraphicsInfo` (same header) is SMALL: only
  `spriteId`, `mapModelId`, and packed unknown bitfields. Where FireRed
  stores size/palette/frames/anims in the record, HeartGold stores a
  model id: overworld figures are 3D models / model archives resolved
  through the map-model NARC (`MapObjectManager` field `mapModelNarc`,
  `MapObjectManager_SetMapModelNarc`), and `src/map_object.c` resolves
  a sprite id through `ObjectEvent_GetGraphicsInfo(spriteId)` and
  `FieldSystem_ResolveObjectSpriteID` (ids 101–117 are variable slots
  remapped through `FieldSystem_VarGetObjectEventGraphicsId`). Palette
  is therefore NOT a per-figure 16-colour tag in this struct at all —
  the Gen-3 palette-slot model does not carry over unchanged.
- **Mochiichao consequence:** the Gen-3 table (§3.1) is the correct
  wiring model for a 2D atlas game, not the Gen-4 model record. Do not
  copy the Gen-4 struct shape into `humanSheets.ts`; use it only as
  evidence that the id → record → figure indirection survives a
  generation change while the record contents change.

**Trainer data.** File: `pokeheartgold/include/trainer_data.h`.
- `struct TrainerData`: `trainerType`, `trainerClass`, `unk_2`, `npoke`,
  `items[4]`, `aiFlags`, `doubleBattle`. `struct Trainer` wraps it with
  a name field and win/lose message fields.
- Party shapes: `TRPOKE_NOITEM_DFLTMOVES` / `TRPOKE_NOITEM_CUSTMOVES` /
  `TRPOKE_ITEM_DFLTMOVES` / `TRPOKE_ITEM_CUSTMOVES` (fields: difficulty,
  gender/ability override, level, species, moves and/or item, capsule),
  unioned as `TRPOKE`. Tool data: `files/poketool/trainer/trainers.json`
  (`trainers[]` with `type`, `class`, `name`, `items`, `ai_flags`,
  `double`, `party[]`, `messages[]`).
- **Gap, stated plainly:** `TrainerData` / `Trainer` carry NO picture
  field, unlike FireRed's `trainerPic`. The HeartGold battle-pic lookup
  (class → picture) was NOT located in this pass — no HeartGold
  front/back pic table is cited in this log. The wiring worker must not
  claim a HeartGold pic table from this log; FireRed + Black 2 supply
  the pic tables, HeartGold supplies the trainer-data shape and the
  map-object indirection only.
- Dialogue: `src/trainer_data.c`, `GetTrainerMessageByIdPair(trainerIndex,
  msg_id, ...)` — messages are looked up by (trainer index, message id)
  pair, not stored on the trainer record as text. Same indirection
  principle as FireRed's script text pointers.

### 3.3 Black 2 / White 2 (Gen 5) — data-first model, deep-read for structure

All paths under `pokebw2/res/`. No code tables for human figures were
used here; the model is directories + JSON + binary sprite parts.

**Trainer data.** `res/trainers/data/*.json` — 815 files (814 trainers +
  one order list, per the standing extraction record; the file count
  observed here is 815 including that list file). Each trainer JSON has
  fields, in order: `$schema`, `name`, `class`, `battle_style`, `items`,
  `ai_flags`, `heals`, `money`, `reward`, `party[]`, `messages[]`.
  Party members carry `species`, `form`, `level`, `difficulty`,
  `gender`, `ability` (plus moves/items on the custom variants).
  Messages carry `type` (`TRMSG_START`, `TRMSG_LOSE`, and a numeric
  after-battle type) + `text`. Class display text lives separately:
  `res/trainers/classes/*.json` with `$schema`, `name`,
  `name_with_article`. So Gen 5 splits what FireRed keeps in one struct
  into three files: trainer record, class record, sprite directory —
  but the link chain is the same: trainer → class + party + messages,
  sprite resolved by class/name key, not by a numeric pic id on the
  record. The wiring worker should note this split: Mochiichao's slot
  key (a string id) is closer to the Gen-5 key model than to FireRed's
  numeric pic id.

**Battle sprites, front vs back — the asymmetry again, counted.**
- `res/trainers/sprites/front/` — 188 directories, one per front
  figure. Each holds `animations.nanr`, `cells.ncer`, `mcss.bin`,
  `multi_animations.nmar`, `multi_cells.nmcr`, `normal.pal`,
  `sheet.png`, `single.png`. Palette is a per-figure file
  (`normal.pal`) next to its sheet — unlike FireRed's shared palettes.
- `res/trainers/sprites/back/` — 31 directories only, with the same
  file set (`animations.nanr`, `cells.ncer`, `mcss.bin`,
  `multi_animations.nmar`, `multi_cells.nmcr`, `normal.pal`,
  `sheet.png`). 188 fronts vs 31 backs is the same rule as FireRed's
  large-front / 6-back split, at Gen-5 scale: backs are for player-side
  figures (playable variants, generic player figures, and a few
  special figures), not for every opponent. A back that does not exist
  for an opponent is expected, not missing.
- **Player-side vs opponent-side load rule (Gen 5):** front directories
  are the opponent presentation; back directories are the player
  presentation. There is no shared "trainer sprite" that gets flipped:
  front and back are separately authored sprite sets with separate
  cell/animation data.

**Map-event routing.** `res/field/events/*.json` — 617 files. Each has
`$schema`, `bg_events[]`, `npcs[]`, `warps[]`, `triggers[]`,
`init_scripts[]`. Each NPC entry has exactly: `id`, `model`, `movement`,
`type`, `flag`, `script`, `direction`, `params[3]`, `area{width,height}`,
`grid{x,z,y}`. `model` is an object-code key (for example an
`OBJ_CODE_*` value) — the Gen-5 equivalent of FireRed's `graphicsId`.
`script` is a numeric script id, parallel to FireRed's script pointer.
- Field-actor records: `res/field/actors/*/data.json` — 377 directories.
  Fields: `$schema`, `type`, `scene_node_type`, `shadow`,
  `footprint_type`, `reflections`, `billboard_size`,
  `sprite_atlas_size`, `sprite_controller_type`, `gender`,
  `collision{width,height}`, `offset{x,y,z}`. The schema note in
  `res/field/actors/field_actor.schema.json` states the record's
  graphics are the directory's `sprite.png` + `sprite.pal`, or a model
  file. So the Gen-5 chain is: event NPC `model` key → actor record →
  sprite/model + palette. That is the same three-step chain as FireRed
  (template → graphics-info record → images + palette), with the record
  contents changed to fit 3D/billboard presentation.

### 3.4 Other generations — what carries over, what does not

- Gen 3 (Emerald, Ruby): same C-table model as FireRed (§3.1). Emerald
  was spot-checked: `battle_gfx_sfx_util.c` has the same front-decompress
  / back-palette split, and `src/data.c` has the same per-back frame
  tables. No new wiring rule; FireRed is the citation.
- Gen 2 (Crystal, Gold) and Gen 1 (Yellow): assembly sprite data, no
  `ObjectEventGraphicsInfo` / `gTrainerFrontPicTable` equivalent in C
  form. Not a wiring model for this PR.
- Gen 4 DS (Diamond, Platinum): archive-based data, not flat C tables.
  No Diamond/Platinum human table is cited here; HeartGold (§3.2) is
  the Gen-4 citation.
- Net rule for the wiring worker: cite FireRed for the table shapes,
  Black 2 for the front/back counts and the split-file trainer model,
  HeartGold for the id-indirection surviving a model change. Do not
  cite a generation for a table this log did not locate in it.

## 4. Mochiichao's existing system (main, checked via GitHub API 2026-10-26)

File: `src/lib/humanSheets.ts` on main (17,268 bytes; sha prefix
`4c96796d`). Interface `HumanSlot`: `slotId`, `label`, `role`,
`sheetUrl` (null until a sheet exists), `frames: Record<HumanView,
number>` (x offsets of 64x64 cells; `front` 0, `back` 64, `left` 128,
`right` 192 on atlas slots), `walk?: HumanWalkFrames` (idle + step
cells per view), `battleCell?: number` (row-3 grid cell index; 12 =
column 0, row 3), `portraitCell?: number` (13 = column 1, row 3),
`sheetCols?`, `sheetRows?` (4/4 on atlas slots), `color` (silhouette
placeholder colour). Two walk layouts exist on main: `ROWS_WALK`
(idle cells 4–7, step cells 8–11) for the PR #100 batch, and `PAIRS_WALK`
(direction pairs) for the Player A atlas. Row 3 is the same on both
batches, so battle/portrait cells need no per-batch mapping.
Atlas layout (verified against manifests): cells 0–3 = world
front/back/left/right, cells 4–11 = walk idle/step, cell 12 = battle
figure, cell 13 = portrait. One staged manifest names cell 12
`battle_front` rather than battle-back — the cell's MEANING depends on
which consumer reads it (player side = back, opponent side = front),
not on the manifest's label; the worker must verify cell 12 from each
atlas's own manifest, not from its name.

Slots on main (23): player_boy, player_girl, hex, prof_aeon, mochiko,
mom (with `variantSheets` for four variants), dojo_trainer, dojo_student,
garden_keeper, tech_tinkerer, shopkeeper, academy_staff, market_staff,
race_staff, sparring_staff, hacker, syndicate, liberation, krix,
castagnoli, mythar, trainer_generic, townspeople.
Sheet-bearing slots on main (8): player_girl (Player A atlas) plus the
seven `atlasSlot` slots — dojo_student, garden_keeper, tech_tinkerer,
shopkeeper, syndicate, liberation, krix. Mom's four variant atlases are
imported but the mom slot's base `sheetUrl` is null (variant selection
is separate); mom counts as partial, not as a wired slot. All other
slots are `sheetUrl: null` → silhouette placeholder.
Helpers: `playerSlot(gender)` (boy → player_boy, girl → player_girl);
`slotForNpc(npc)` — substring routing in order: mom, aeon, mochiko,
hex, krix, castagnoli, mythar, hacker/grunt, syndicate, liberation,
shop (isShop), heal (→ academy_staff), dojo boss (→ dojo_trainer),
dojo acolyte / guard (→ dojo_student), trainer/battle (→
trainer_generic), fallback townspeople. Note: this is name/id substring
matching, NOT a numeric figure id like FireRed's `graphicsId` or
Black 2's `model` key — the worker should keep the routing function
but treat its inputs as the map event's id/name fields.

Consumers on main (checked via GitHub API 2026-10-26):
- `src/components/views/BattleView.tsx` line ~500: player figure =
  `<HumanPortrait slot={playerSlot(playerGender)} view="back" size={56}
  cell={battleCell != null ? cellPos(battleCell) : undefined} />`.
  The `cell` prop overrides the view, so a slot with `battleCell: 12`
  renders cell 12, not the row-0 back cell. The opponent corner is a
  creature portrait, NOT a human figure — there is no human opponent
  figure consumer in BattleView today.
- `src/components/game/DialogueBox.tsx` line ~185: speaker portrait =
  `<HumanPortrait slot={speakerSlot} view="front" size={56}
  cell={portraitCell != null ? cellPos(portraitCell) : undefined} />`.
  A slot with `portraitCell: 13` renders cell 13; otherwise row-0 front.
  Player A's portrait cell is deliberately WITHHELD on main (eye-drift
  flag): player_girl has `battleCell: 12` but no `portraitCell`, so her
  dialogue keeps the row-0 front. Do not "fix" that by wiring her
  portrait cell without a corrected portrait.
- `src/components/game/HumanPortrait.tsx`: `cell?: {col, row}`
  overrides `view`; without a cell, column = `frames[view] / 64`,
  row = 0. Left mirrors right ONLY when `frames.left ===
  frames.right` and no cell is given — the FireRed east-mirror rule,
  in web form.
- `src/components/game/PixiWorldCanvas.tsx`: NPCs via `slotForNpc`
  (lines ~267, ~297–317: NPC walk cells from `human.walk` when the NPC
  is moving, otherwise the standing frame; direction picks the view);
  player via `playerSlot` (lines ~403–431: `humanPlayer.walk` step/idle
  by `animWalk` parity, distinct-left handling, left mirroring only
  when left === right). NPCs use `frames.front` as their standing
  frame in the older local clone; on main the NPC path uses the view
  + walk cells. The worker must verify the exact NPC view selection
  on main at PR time.
- `src/world/WorldEngine.tsx` lines ~1660–1668: dialogue screen passes
  `speakerSlot={dialog.npc ? slotForNpc(dialog.npc) : null}` plus
  `speakerName` and `lines` into DialogueBox. Dialogue text itself
  lives on the NPC/event data (`dialog.lines`, `dialog.npc`), not in
  `humanSheets.ts` — parallel to FireRed's script text pointers being
  separate from the pic tables.
- Atlas files on main live in `src/assets/human-characters/in-game-sheets/`
  (for example `player-a-atlas-64x64.png`,
  `shopkeeper-atlas-64x64.png`, `syndicate-grunt-atlas-64x64.png`,
  `liberation-front-atlas-64x64.png`, `dojo-student-atlas-64x64.png`,
  `garden-keeper-atlas-64x64.png`, `tech-tinkerer-atlas-64x64.png`,
  `mom-black-atlas-64x64.png` and the other mom variants). Staging
  (not on main) lives in
  `~/workspace/mochiichao-work/human-characters/in-game-sheets/`
  (58 atlas PNGs at check time, including the 432-batch atlases).

## 5. Pokemon element → Mochiichao replacement → HAVE / NEED TO MAKE

One line per link. HAVE means the replacement exists on main and is
consumed by code today. NEED TO MAKE means the wiring worker must build
it (art import, slot field, routing branch, or consumer change). "No
equivalent" is stated where Pokemon has no Mochiichao counterpart.

1. FireRed `ObjectEventGraphicsInfo` record (size/palette/frames/anims
   in one record) → Mochiichao `HumanSlot` (sheetUrl + frames + walk +
   battleCell + portraitCell + sheetCols/sheetRows) → HAVE for the 8
   sheet-bearing slots; NEED TO MAKE for every other slot (sheet import
   + slot fields).
2. FireRed pointer table (`object_event_graphics_info_pointers.h`,
   figure id → record) → Mochiichao `HUMAN_SLOTS` record keyed by slot
   id → HAVE (structure); NEED TO MAKE for the 432-batch slot keys
   (new slot ids must be added, not just new files dropped in).
3. FireRed `ObjectEventTemplate.graphicsId` (numeric figure id on the
   map event) → Mochiichao map NPC `id`/`name` fed to `slotForNpc` →
   HAVE (routing function); NEED TO MAKE for 432-batch NPC ids/names
   (new `slotForNpc` branches, in the same order as the existing
   branches — specific matches before the trainer_generic fallback,
   fallback townspeople last).
4. FireRed `ObjectEventTemplate.trainerType` /
   `trainerRange_berryTreeId` (NPC is a battler + sight range) →
   Mochiichao NPC `battle` flag (already routed to trainer_generic by
   `slotForNpc`) + WorldEngine `triggerTrainerBattle` → HAVE (flag
   routing); NEED TO MAKE for a per-NPC trainer record (see link 8)
   — today the flag only picks a generic slot, it does not pick a
   team or a figure.
5. FireRed `sPicTable_*` frame tables + `sAnimTable_Standard`
   (facing frames, then walk frames; east = mirrored west) →
   Mochiichao `frames` (row-0 front/back/left/right) + `walk`
   (idle/step per view) + HumanPortrait left-mirror rule → HAVE for
   atlas slots; NEED TO MAKE for walk verification per 432-batch atlas
   (ROWS_WALK vs PAIRS_WALK layout must be checked against that
   atlas's own manifest — do not assume one layout for all).
6. FireRed shared 16-colour palettes (`gObjectEventPal_*` +
   `paletteTag`/`paletteSlot`) → Mochiichao full-colour atlas PNGs →
   NO EQUIVALENT, and none needed: web atlases carry their own colour,
   so there is no palette tag, palette slot, or palette-load step to
   wire. Do not invent a palette system for the wiring PR.
7. FireRed reflection palette (`reflectionPaletteTag`,
   `disableReflectionPaletteLoad`) → Mochiichao → NO EQUIVALENT.
   Do not wire reflections for human figures in this PR.
8. FireRed `struct Trainer` (`trainerClass`, `trainerPic`, `party`,
   `partySize`, `items`, `aiFlags`, `doubleBattle`) → Mochiichao →
   NEED TO MAKE: there is no trainer record in the human lane today.
   `humanSheets.ts` carries art only; class, party, items, and AI
   belong to a trainer/battle data record the wiring PR must either
   create or explicitly defer to the battle-data lane — but the link
   must be recorded, because without it a routed NPC cannot become a
   specific opponent with a specific team. Do NOT store a party on
   `HumanSlot` as a shortcut; keep art and trainer data as separate
   records joined by slot/trainer id, exactly as FireRed joins them by
   trainer index.
9. FireRed `gTrainerFrontPicTable` + `gTrainerFrontPicPaletteTable`
   (opponent front, per-pic palette) → Mochiichao cell 12 read as an
   OPPONENT front (BattleView opponent corner) → NEED TO MAKE: no
   human opponent figure consumer exists in BattleView today (the
   opponent corner is a creature portrait). This is a consumer change,
   not just an import: BattleView must gain a human-opponent branch
   that renders the opponent slot's cell 12 when the opponent is a
   human trainer.
10. FireRed `gTrainerBackPicTable` + `gTrainerBackPicPaletteTable`
    (player back, 6 entries) + `gTrainerBackPicCoords.y_offset` →
    Mochiichao `battleCell: 12` read by BattleView's player figure →
    HAVE for player_girl only (battleCell 12 wired, line ~500);
    NEED TO MAKE for player_boy (sheetUrl null → silhouette today).
    The y_offset concept has no separate field in Mochiichao: cell
    placement is the atlas cell itself, so no offset table is needed.
11. FireRed `gTrainerFrontPicCoords` (per-front size/y_offset) →
    Mochiichao → NO EQUIVALENT as a table: all atlas cells are 64x64
    and HumanPortrait/Pixi render at a fixed size. Do not add a coords
    table unless a specific atlas proves a cell needs one.
12. FireRed battle-front anims (single static frame) →
    Mochiichao battle figure (static cell 12) → HAVE (BattleView
    renders a static cell; battle-figure animation, if any, belongs
    to the combat coordinator, not this lane).
13. FireRed `CopyObjectGraphicsInfoToSpriteTemplate` +
    `CreateObjectGraphicsSprite` + `LoadObjectEventPalette` (record →
    template → sprite, palette deduped by tag) → Mochiichao Pixi
    `sheetTexture` / `sheetCellTextureXY` + HumanPortrait
    background-position rendering → HAVE (structure: URL + cell →
    texture, cached by key in PixiWorldCanvas); NEED TO MAKE for
    cache-key coverage of the 432-batch cells (walk cells and cell 12/13
    must get distinct keys, as the main Pixi code already does for
    player/NPC walk cells — extend, do not redesign).
14. FireRed `FreeTrainerFrontPicPaletteAndTile` (free by tag) →
    Mochiichao → NO EQUIVALENT needed: browser texture cache is not
    freed by tag in this codebase, and no free step is wired for human
    sheets today. Do not add one in this PR.
15. FireRed `trainerbattle` macro (type + trainer id + local id +
    intro/defeat text pointers) → Mochiichao WorldEngine dialogue +
    `triggerTrainerBattle(dialog.npc)` → HAVE (dialogue starts the
    battle path); NEED TO MAKE for per-trainer intro/defeat lines
    tied to the trainer record (link 8) rather than to generic NPC
    dialogue — today dialogue lines live on the NPC event, which is
    the right place for talk text but not a substitute for a trainer
    record's battle lines.
16. FireRed `BattleSetup_ConfigureTrainerBattle` (type → parameter set
    → battle script) → Mochiichao WorldEngine battle trigger →
    HAVE (trigger exists); NEED TO MAKE for double-battle /
    rematch / continue-script variants — no equivalent of those
    battle-type branches exists in the human lane today, and they are
    battle-system work, not human-art work. Record here, do not build
    here.
17. HeartGold `LocalMapObject.spriteId` + `SavedMapObject.spriteId` →
    Mochiichao NPC id → HAVE (same indirection, different key type).
18. HeartGold `ObjectEventGraphicsInfo` (spriteId + mapModelId only) →
    Mochiichao `HumanSlot` → NO DIRECT EQUIVALENT: do not copy the
    Gen-4 struct; it is evidence only that record contents change
    across generations while the id indirection survives.
19. HeartGold `TrainerData`/`Trainer` (class, npoke, items, aiFlags,
    doubleBattle, NO pic field) + `GetTrainerMessageByIdPair` →
    Mochiichao trainer record (link 8) → NEED TO MAKE, with the gap
    noted: HeartGold supplies no pic table for this log, so the pic
    side of the trainer record must come from FireRed/Black 2, not
    from HeartGold.
20. Black 2 trainer JSON (`class`, `battle_style`, `items`, `ai_flags`,
    `party[]`, `messages[]`) + class JSON (`name`, `name_with_article`)
    → Mochiichao trainer record (link 8) + slot `role`/`label` →
    NEED TO MAKE (trainer record); HAVE for the label/role half
    (`HumanSlot.label`/`role` already exist and already carry the
    class-like display role).
21. Black 2 front sprite directories (188, per-figure `normal.pal` +
    `sheet.png` + cells/anims) → Mochiichao cell 12 as opponent front
    → NEED TO MAKE (same consumer gap as link 9; the per-figure
    palette file has no Mochiichao equivalent — see link 6).
22. Black 2 back sprite directories (31, same file set) →
    Mochiichao `battleCell: 12` as player back → HAVE for player_girl;
    NEED TO MAKE for every queued back in §6 (art exists staged for
    the 432 batch, wiring queued).
23. Black 2 field-event NPC (`model`, `movement`, `type`, `flag`,
    `script`, `direction`, `params[3]`, `area`, `grid`) →
    Mochiichao map NPC (`id`, `name`, `x`, `y`, flags like `isShop` /
    `isHeal` / `isDojoBoss`, `battle`, `dialog`) → HAVE (structure);
    NEED TO MAKE for a `model`-like figure key that is NOT substring
    matching: today `slotForNpc` matches on name/id substrings, while
    Pokemon matches on an exact figure key. The worker should keep
    `slotForNpc`'s signature but add exact-key branches for the
    432-batch NPCs before the substring fallbacks.
24. Black 2 field-actor record (`type`, `scene_node_type`, `shadow`,
    `footprint_type`, `reflections`, `billboard_size`,
    `sprite_atlas_size`, `sprite_controller_type`, `gender`,
    `collision`, `offset`) → Mochiichao → PARTIAL: `sprite_atlas_size`
    maps to `sheetCols`/`sheetRows` (HAVE); `gender` maps to
    `playerSlot`'s boy/girl choice only for the player (HAVE, player
    only); `shadow`, `footprint_type`, `reflections`, `collision`,
    `offset` have NO equivalent in `HumanSlot` and are NOT needed for
    this PR (world collision/offset live in the map data, not the
    human sheet).
25. Black 2 / FireRed party member shape (level, difficulty, gender /
    ability override, moves, item) → Mochiichao → NEED TO MAKE as part
    of the trainer record (link 8); no party shape exists in the human
    lane today. Creature-party data in the game is separate and is not
    a substitute for a trainer record.
26. Dialogue portrait (all generations: speaker figure shown beside
    text; FireRed field message box, HeartGold message lookup) →
    Mochiichao DialogueBox `speakerSlot` + `portraitCell: 13` →
    HAVE for atlas slots with portraitCell; NEED TO MAKE for
    player_girl's portrait (WITHHELD on main for eye drift — needs a
    corrected portrait from the art lane, not a wiring override) and
    for every 432-batch slot's portraitCell.
27. Player gender → back pic (FireRed: back palette by player gender;
    Black 2: separate back directories per player figure) →
    Mochiichao `playerSlot(gender)` → HAVE (boy/girl slots); NEED TO
    MAKE for player_boy art and for any future player-variant picker
    (players beyond boy/girl have no picker UI today — the A/B/C/D
    and preset atlases in staging are NOT routed by `playerSlot`).
28. Opponent sight / approach trigger (FireRed map template
    `trainerType`/`trainerRange`, `ConfigureAndSetUpOneTrainerBattle`
    locking field controls) → Mochiichao NPC approach + dialogue +
    battle trigger → HAVE in outline (dialogue-gated trigger exists);
    NEED TO MAKE for a sight-range trigger if the game wants one —
    today battles start from dialogue, not from sight range, and that
    difference must be preserved, not papered over.

## 6. The two-way count (scope correction, 2026-10-26 ~20:05 CDT, still standing)

### 6a. Wired-now — what current game code actually needs

Pokemon's own rule (§3.1, §3.3) is that backs exist only for figures
that can stand on the player side. Mochiichao today follows the same
rule in code, whether or not it was deliberate:

- **Current-code back need: 1 figure.** BattleView's player figure is
  the only place in the game that loads a battle back today (line
  ~500, `battleCell`). Tutorial / watch / team views were audited by
  the consumer list in §4: no other view on main renders a player-side
  human back today. If a future audit finds one, it joins this list;
  it is not assumed here.
- **That need is met for girl, not for boy:** player_girl
  `battleCell: 12` = HAVE. player_boy = NEED TO MAKE (silhouette).
  So current-code backs: **1/1 met for the playable figure that has
  art (girl), 0/1 for boy** — reported here as a code need, not as a
  432-batch failure.
- **The 432 batch on main: 0/432 = 0% wired.** The 432 confirmed steps
  (core 280 + dojo/elite 72 + admin 80, per the standing human-lane
  record) live in staging and in draft PRs (draft #234 plus the
  Tamsen follow-up), not in `humanSheets.ts` on main. Their atlases
  are NOT imported by any slot on main, so no 432-batch world cell,
  walk cell, battle cell, or portrait cell is rendered by main code
  today. This 0/432 is a merge/routing fact, not a judgement on the
  art: the art is confirmed, the wiring is not done.
- **Main slots overall: 8/23 = 35% sheet-bearing** (player_girl + 7
  atlasSlots), plus mom partial (4 variant atlases imported, base
  sheetUrl null). The other 14 slots are silhouettes.
- **Human opponent front in battle: 0 consumers today.** BattleView's
  opponent corner is a creature portrait. A human opponent figure is
  therefore NOT counted as missing-now for wild battles (there is no
  human opponent to show), and NOT counted as done either: it is a
  NEED TO MAKE consumer change (link 9) that activates when trainer
  battles present a human opponent.

### 6b. Queued-for-character-select backs — NOT missing-now, NOT done-now

These backs are to be MADE as art (generated, staged, show-first) even
though their wiring is queued, not coded now. Each queued back below
carries two separate statuses: (1) art status, (2) wiring status.
Do not code them in the wiring PR's first pass, and do not count them
in §6a.

**Queued first: dojo/elite 9 characters (72 steps).** Art status for
all 9: atlas PNG + manifest exist in staging
(`human-characters/in-game-sheets/`), and the sampled manifest (gin)
carries cells 12 (battle) and 13 (portrait) in the same 4x4 layout.
Wiring status for all 9: QUEUED, not coded yet (no slot, no
`slotForNpc` branch, no import on main). Why a back will be needed for
each: each is a future playable / opponent figure in the
swappable-character / character-select system (opponent front when
faced as a dojo/elite opponent, player back when selected as the
playable character). The 9, by staging atlas stem:

| Character (staging atlas stem) | Art status | Wiring status | Why a back will be needed |
|---|---|---|---|
| gin | Exists staged (atlas + manifest) | Queued, not coded | Playable / opponent in character-select |
| homura | Exists staged (atlas + manifest) | Queued, not coded | Playable / opponent in character-select |
| hono | Exists staged (atlas + manifest) | Queued, not coded | Playable / opponent in character-select |
| kenji | Exists staged (atlas + manifest) | Queued, not coded | Playable / opponent in character-select |
| phantom | Exists staged (atlas + manifest) | Queued, not coded | Playable / opponent in character-select |
| shizuku | Exists staged (atlas + manifest) | Queued, not coded | Playable / opponent in character-select |
| tetsu | Exists staged (atlas + manifest) | Queued, not coded | Playable / opponent in character-select |
| umi | Exists staged (atlas + manifest) | Queued, not coded | Playable / opponent in character-select |
| yoru | Exists staged (atlas + manifest) | Queued, not coded | Playable / opponent in character-select |

**Queued next: the remaining 432-batch characters (360 steps).**
Core 35 characters (280 steps) + admin 10 characters (80 steps) = 45
characters. Art status: confirmed as part of the 432 batch (standing
record); this log re-verified the staging atlas/manifest shape only
for the sampled admin manifests, NOT every core/admin atlas file, so
the wiring worker must verify each atlas's cell 12 from its own
manifest before importing it. Wiring status: QUEUED, not coded yet.
Why a back will be needed: same character-select rule — a back is
needed only when a character IS playable, or is seen in a
battle/tutorial/watch moment, or is on the player's team. Until one
of those conditions is true for a given character, its back stays in
this queue and is not a wiring failure.

**Queued total: Y = 54 character backs** (9 dojo/elite first + 45
core/admin). In step units that is 54 backs out of 432 steps; the
other steps for those characters (world, walk, portrait) follow the
same queue when their slots are created, but they are not double-
counted here as backs.

**Also queued (outside the 432):** player_boy back (art NEED TO MAKE
— no boy atlas is routed on main; this one is a current-code need in
§6a, not a character-select queue item, and must not be hidden inside
the 54), player variants / presets in staging (atlases exist staged,
no picker UI, no `playerSlot` routing — queued for the character-
select system, art status exists-staged, wiring status queued),
and the mom-variant selection (atlases imported, selection routing
unverified — wiring worker to verify before counting mom as wired).

## 7. What the wiring PR must do, in Pokemon's order (§2)

1. Import the 432-batch atlases into `src/assets/human-characters/in-game-sheets/`
   on a branch (no direct main push; repo is PR-only).
2. Add one `HumanSlot` per 432-batch character (atlasSlot shape: frames
   row 0, walk per that atlas's manifest layout, battleCell 12,
   portraitCell 13, sheetCols/sheetRows 4/4) — except where a manifest
   proves a different cell, in which case use the manifest's cell and
   say so in the PR.
3. Add exact-key `slotForNpc` branches for the 432-batch NPC ids before
   the substring fallbacks; keep the trainer_generic fallback and the
   townspeople fallback last.
4. Wire BattleView's player figure for any newly playable slot
   (battleCell path already exists — extend the slot, not the
   component, unless a new consumer is needed).
5. Add the BattleView human-opponent branch (link 9) ONLY when trainer
   battles present a human opponent; until then it stays a recorded
   NEED, not a half-built branch.
6. Create or defer the trainer record (link 8) explicitly in the PR
   description: if deferred, name the lane that owns it. Do not silently
   leave a routed NPC without a team.
7. Verify per atlas: cell 12 differs from row-0 back cell 1, cell 13
   differs from row-0 front cell 0 (the PR #100 check, repeated for
   the 432 batch), walk idle cells vs step cells per manifest, and
   player_girl's portraitCell stays WITHHELD until the art lane
   delivers a corrected portrait.
8. Gate: build + lint + validate on a fresh clone at PR head, as with
   prior human PRs. A payload with no build-graph files cannot break
   the build by construction, but that is not a substitute for the
   gate when `humanSheets.ts` itself changes.

## 8. Gaps and things this log deliberately does not claim

- HeartGold battle-pic lookup: NOT located (§3.2). Do not cite it.
- Diamond / Platinum human tables: NOT located (spot-check only, §1b).
- Crystal / Gold / Yellow human tables: assembly layout, not used.
- A mod-community human sprite table: NOT found (§1d).
- Tutorial / watch / team views rendering a player back: none found on
  main in the consumer audit (§4, §6a). If one exists under a name
  this audit did not match, the wiring worker must add it to §6a and
  re-count current-code backs; it must not assume the count stays 1.
- The 432 denominator and the core/dojo/admin split are taken from the
  standing human-lane record (confirmed 2026-10-26), not re-counted
  file-by-file in this pass. The wiring worker's PR must recount from
  the staging manifests and report any mismatch.
- Local work-clone `humanSheets.ts` (108 lines, 1 sheet) is STALE
  relative to main and must not be used as the wiring base. Main
  (17,268 bytes, PR #100 batch) is the base.
