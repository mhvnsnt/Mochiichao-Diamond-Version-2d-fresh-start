# Repo complete-versions audit — notepad vs. what is actually in the repo

Checked 2026-10-25 against the work clone `~/workspace/mochiichao-work/fresh-start`
(game code as on main before PR #9; PR #7/#8 only added tools/ + generated JSON, not game code).
Rule used: a notepad item counts as "in the repo" only if code or data for it exists
in `src/`, not if it was only described in a pasted prompt.

## CORRECTION (Mars, 2026-10-25 — supersedes the voxel/R3F direction in this audit)
- This game is NOT a voxel world and NOT a Minecraft-type world.
- It IS a Pokemon-style, Nintendo-based game: 2D / 2.5D, HeartGold / Black-White /
  X-Y style, tile-based top-down world, turn-based battles — the shape the
  current React/Vite game already has.
- The notepad prompts (voxel chunks, Minecraft digging/building, Red Faction
  terrain, React-Three-Fiber engine, MochiiCreate God Mode) are NOTES for
  direction, lore, and creature ideas only. They are NOT the engine plan.
- Consequences: the `voxel-world` art-set entry is superseded — do not build a
  voxel engine. The "3D engine" gap in section 2 is not a gap to fill with R3F;
  the correct Phase-2 renderer is the PixiJS 2.5D renderer already in stacks-50,
  keeping the tile-based Pokemon-style world. Batch 03 manifests (#032–#040)
  pasted after this correction are saved separately at
  `notepad-manifests-batch03-partial.md` (Gorokappa entry truncated in the paste;
  #035–#040 descriptions were not in that paste and were not invented).

## 1. What IS complete in the repo (build from these first)

### Roster: 001–046 + 331 — names, elements, stats, evolutions, search tags
- `src/lib/global_roster.json`: 47 entries, IDs 001–046 + 331 Mythar.
  Every canon-manifest creature is there, in order:
  001 Mochii, 002 Tiidebiite, 003 AquariiOS, 004 Razorgater, 005 Chromejaww,
  006 Reaperdile, 007 Tyrage, 008 Duneclaw, 009 Oblivirex, 010 Kittember,
  011 Pyropaw, 012 Manticlaw, 013 Pupbble, 014 Terradog, 015 Quakehound,
  016 Squirmite, 017 Cocoonode, 018 Mothrix, 019 Zephling, 020 Aerobeak,
  021 Stormtalon, 022 Finblade, 023 Megalochrome, 024 Floatcalf, 025 Astroleviathan,
  026 Inklet, 027 Toxitacle, 028 Krakenox, 029 Punchkid, 030 Strikechamp,
  031 Kickmaster, 032 Gearkid, 033 Mechapion, 034 Gorokappa, 035 Pebblefist,
  036 Cragarm, 037 Terrapod, 038 Sproutle, 039 Shellguard, 040 Dreadtoise,
  041 Pixilite, 042 Wispkin, 043 Duskfiend, 044 Ashemit, 045 Pyromonk,
  046 Yogiferno, 331 Mythar.
- Each entry has `elements`, `base_stats`, `evolution_reqs` (where applicable),
  and `api_search_tags` — that is the seed for the sprite/model manifests.
- Caveats (still true, do not skip): the file does NOT parse as JSON
  (Tiidebiite `"atk: 63` missing quote; Pebblefist `"hp": 4-5`), and
  Pebblefist HP 45 is an unconfirmed assistant guess — Mars has not confirmed it.

### Battle-ready species: 12
- `src/lib/species.ts`: Mochii, Tiidebiite, Aquari-OS, Razorgater, Chromedile,
  Reaperdile, Tyrage, Duneclaw, Oblivirex, Kittember, Sproutle, Dreadtoise.
  Note: Chromedile here is roster 005 Chromejaww under another name — another
  naming mismatch to resolve in the unify PR, not by renaming silently.

### GameData: starters + 17 + moves + the 12 True Elements
- `src/world/GameData.ts`: starters Mochii / Razorgater / Tyrage, plus 14 more
  (Squirmite, Zephling, Kittember, Pupbble, Inklet, Wispkin, Gearkid, Punchkid,
  Krakenox, Dreadtoise, Reaperdile, AquariiOS, Mythar, Cocoonode) and ~36 moves.
- `TYPE_COLORS` in the same file is exactly the notepad's 12 True Elements:
  Water, Chrome, Earth, Bug, Umbral, Aero, Core, Strike, Deep, Flame, Mythic, Normal.
- Warning: GameData IDs (1–17) are NOT roster IDs (e.g. GameData 4 = Squirmite,
  roster 016 = Squirmite). Do not merge by ID number.

### Landmarks: all six notepad landmarks ARE in the world
- `src/world/FullWorldMaps.ts`: Sector 0 — Boot Harbor, Binary Woods,
  Cave of Echoes — B1F, Neon City, The Scrap Junkyard, Mauveville Arena —
  The Gauntlet, plus Castagnoli Island and Luigi's Mansion.
- `src/world/Maps.ts` duplicates Sector 0 and Binary Woods — this is the
  two-map-systems mismatch, not two different worlds.

### Items and economy: mostly in
- In: Luigi Cube (Shop 250 CR, BattleView throw, store starts with 10, +5 on
  starter choice), Mend Patch (Shop 150 CR, restores 50 HP), Credits (CR).
- NOT in repo: System Overclocks (no match in `src/`). That item is notepad-only.

### Views that exist
- `src/App.tsx` ViewState: STARTER_SELECT, WORLD, BATTLE, ROSTER, SHOP, PC.
  Rendered views: WORLD (WorldEngine), BATTLE, ROSTER, SHOP.
  PC is declared in the type but has no rendered component — the notepad's
  "Party / PC box" screen is only half-built, and the "Flesh vs Digital rivalry
  in the same PC box" log has no PC-box code behind it.

### Mochiimind: chat only, not the background engine
- In: `src/components/MochiiMindUI.tsx` (MochiiMind Uplink toggle in App.tsx),
  `src/services/MochiiMindService.ts` — Gemini 2.5 Pro chat, prompt already states
  the 359 structure: 001–046 canon, 047–330 procedural (Spore Engine),
  331–359 lore legendaries, Mythar = 331, and the 2.5D pipeline split
  (Sketchfab 3D environments / Hugging Face 2D sprites via GridConnector).
- That prompt is the closest thing in the repo to the notepad's 359 cap rule —
  but it is a prompt, not enforced logic. Nothing in code checks roster length,
  halts species generation at 359, or switches to "National Geographic Mode".

## 2. What is NOT in the repo (notepad-only, do not claim it exists)

- Creation Engine loop: no "Observing the void / neon_city. Synthesizing new
  biome-specific traits..." loop, no biome observation, no trait synthesis.
- Ecology / Neural / Thought logs: no log tables, no Supabase, no SQLite queue,
  no background daemon, no Mochii-opedia UI, no "Recent Discoveries" feed.
  The notepad's log lines (Mochiimind Log 1528 / 1169 / 4544 / 9060, Nocturnal
  Logs, Global Ecology Logs 4:42–6:06 PM) are text only.
- Ecology-only creature names — zero matches in `src/`:
  Bloomflick, Driftpetal, Code-Crawler, Crag-Shell, Glimmerwing, Static-Spark,
  Whisperpuff, Sunpetal, Pixel-Stalker, Sync-weaver, Flicker-Mochiichao,
  Shimmerwasps, Dotpoint, G'Nork, Emburrn, Toggu Root.
  These are NOT roster entries (047–330 are empty) and must not be added to
  the roster as canon without Mars saying so.
- MochiiCreate / God Mode: no God Mode dashboard, no Visual Asset Editor,
  no Material Editor, no Advanced Scripting / Code-Touch terminal, no
  remove_item / modify_terrain intents, no chunk-based voxel engine, no
  weather particle system, no Red Faction-style digging/building.
- 3D engine: package.json has NO three / react-three-fiber / supabase.
  WorldRenderer is CSS fake perspective (tile scale 0.88–1.0), not WebGL.
  The notepad's React-Three-Fiber prompts cannot run until that stack is added.
- Modular Asset Vault / Socket System: no AssetManager.ts, no sockets, no .glb
  files, no geometric fallbacks in code. What exists instead: roster
  `api_search_tags`, `SpriteGenerator.tsx` (Hugging Face placeholder model
  name, no key), and PokeAPI sprite URLs in WorldEngine / RosterView / BattleView.
- Intent Engine / Omni-System: no intent field, no forage / hunt_target routing,
  no tap-to-dismiss bubble state, no combat phases (Windup / Execution / Impact /
  Recoil), no flinch / knockback / VFX library in BattleView (turn-based only).
- God Mode Debugging tabs as a full panel: only the MochiiMind toggle exists.
  Party, Trainer, Log, Dex, Logbook, Build, World, Neural Log tabs do not exist
  as a debug panel.

## 3. Conflicts between the notepad's own manifests (resolve, don't merge blindly)

- Pyropaw's evolution: first manifest (#004–#013) says Pyropaw → Embermane
  (Flame/Chrome, GPU-meltdown beast). Canon roster says Pyropaw 011 → Manticlaw 012.
  Roster wins for canon; Embermane is not in the roster at all.
- Mechapion: first manifest #005 is a Chrome/Umbral robotic scorpion.
  Canon roster #033 is Gearkid's evolution (robotic champion line).
  Roster wins; the scorpion version is not in the roster.
- First-manifest-only names, NOT in the roster: Embermane, Cryodisk, Glitchex,
  Aquarach, Aero-Bit, Terrabyte, Null-Hound. These were invented in that
  manifest, not canon entries. Options are: leave them as 047+ procedural
  candidates, or ask Mars whether any of them is canon — do not insert them
  into 001–046 or 331–359 on your own.
- Sproutle numbering: notepad batch 1 calls Sproutle #004; roster calls it #038
  and species.ts includes it as a battle species. The #004 slot in the roster
  is Razorgater. Roster numbering wins; the batch-1 numbering was draft numbering.
- Element vocabularies (three systems, confirmed again here):
  species.ts = Pokémon types (WATER, FIGHTING, STEEL, DRAGON…);
  GameData = the 12 True Elements; roster = 15 elements
  (Aqua, Beast, Bug, Chrome, Core, Earth, Flora, Flame, Mythic, Neon, Silk,
  Strike, Umbral, Aero, Wind). The unify PR must map roster elements onto the
  12 True Elements (Aqua→Water, Beast/Flora/Silk/Neon/Wind need Mars's mapping
  or a documented default) — it must not invent the mapping silently.

## 4. Everything already pulled in that the build can use

- Decomp reference JSON (on main via PR #7/#8): FireRed 386 species / 354 moves /
  4,052 level learnsets / 184 evolutions / 8,927 TM-HM / 2,388 tutor;
  HeartGold 507 species / 247 evolutions / 738 trainers;
  Black 2 652 species / 560 moves / level+TM+tutor+egg learnsets / 321 evolutions.
  Use: stat/move/learnset SHAPES only, never as the Mochiichao roster.
- `tools/` on main: rot.js, FastNoiseLite, WFC core + samples/tilesets,
  DSDecmp, ndstool, extractor scripts, `fetch-full-tools.sh`.
- Local / PR #9 (pending upload result): `src/lib/mochiichao-systems.ts`
  (Garden stats, alignment, colorway, type-variant, Ring Capture, Mochi Link,
  Branch Evolution, Data Revert), `src/lib/art-sets.ts` (50 art/dataset entries,
  SPEC unless marked WIRE), `src/lib/stacks.ts` (50 stacks, SPEC unless WIRE).
- Goal-file research: developer/producer methods, open-source pulls
  (Boids/fish-schooling rules are safe to port; ALIEN, Lenia, Swatchsmith,
  anyCreature, GPL code need licence checks before vendoring), Chao Garden
  conversion, proprietary systems doc, pull lists 1–3, art-datasets-50, stacks-50.
- Live playable build: https://mochiichao-fresh-start.netlify.app/ (main, PR #6
  commit at last verified deploy; PR #7/#8 deploys not yet verified).

## 5. Build order from the complete parts (next steps)

1. Unify PR (blocked only on Pebblefist HP confirmation): fix roster JSON syntax,
   map the three element systems onto the 12 True Elements, merge species.ts
   (12) + GameData (17) + roster (47) into one canonical roster by NAME, not ID.
2. Mochiimind 359-cap logic (code, not just prompt): roster-length check in a
   new `src/lib/mochiimind.ts` — under 359 = creation mode, at/over 359 =
   ecology-only mode — plus a local ecology-log store (no Supabase until Mars
   approves a backend). Ecology names from the notepad stay OUT of the roster.
3. Asset manifests in batches of 10, roster order, using the detailed
   descriptions Mars already pasted: start #001–#010 (Mochii through Kittember),
   then #011–#020, etc., as `src/lib/asset-manifests/*.json` with geometry,
   material/hex, appendages, VFX, and api_search_tags — original Mochiichao
   geometry only, no PokeAPI sprites, no official art.
4. Only after (1)–(3): PixiJS renderer (Phase-2, from stacks-50), then Garden
   mode using mochiichao-systems.ts, then Creature Mode, then MochiiCreate
   God Mode tools. Do not add Three.js / voxel chunks / weather particles
   before the roster unify — they would be built on broken data.
