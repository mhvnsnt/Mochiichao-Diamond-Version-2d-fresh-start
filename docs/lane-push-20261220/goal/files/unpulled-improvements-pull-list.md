# Unpulled Improvements — what has NOT been pulled yet, that will help

World Builder lane, 2026-10-25, Mars standing order:
keep researching anything not yet pulled in that
will help or improve the game, wire it up, pull it
in, and use it to build the game, until this lane
is 100% built.

This list is ONLY things not yet in the game or
not yet in the repo. Things already pulled are
listed at the bottom so main does NOT re-pull them.
Licences are as found in search on 2026-10-25 —
re-check the package LICENSE file at install time,
do not ship on a search snippet alone. No
commercial game's code, art, music, or dialogue
is in here.

## 1. inkjs — dialogue, PAST Pokemon's scripts.inc
- What: JavaScript port of Inkle Ink, a scripting
  language for interactive narrative. MIT (Ink
  itself, per search: MIT, 1,559 commits, 4,985
  stars on inkle/ink). inkjs: zero dependencies,
  works in browsers and Node, `npm install inkjs`,
  `new inkjs.Story(storyContent)`, `Continue()`,
  `currentChoices`.
- Why it helps, past Pokemon: Pokemon dialogue is
  linear scripts with flags (lock, msgbox, flag
  set, warp). Ink gives branching, variables,
  conditions, and choices in text a writer can
  author, with a compiler that catches dead ends.
  Our dialogue files today are lines + a "code
  slot" note — Ink turns them into a checked
  system: every knot has an exit, every flag set
  is read somewhere, no line repeats after its flag.
- Wire, in order: (a) install inkjs, (b) convert
  Region 1 dialogue (story-fill-region1.md) to
  one .ink file, knots per NPC, variables for
  clock_set / codex_get / sprint_boots_get /
  badges, (c) compile to JSON with inkjs-compiler,
  (d) adapter: Ink Continue → DialogueBox,
  choices → DialogueBox choices, variable set →
  gameStore flag, (e) script check in CI that
  fails the PR on a dead-end knot, (f) then
  Regions 2-5 dialogue, same pattern.
- Acceptance: Region 1 truck start plays end to
  end from Ink JSON, not from hard-coded arrays,
  and a dead-end test fails on purpose.

## 2. easystarjs — pathfinding, PAST Pokemon's scripted walks
- What: EasyStar.js, A* pathfinding for tile
  grids, MIT, commercial use allowed, ~7 kB,
  TypeScript support, `setGrid`, `setAcceptableTiles`,
  `findPath`, `calculate`, `setIterationsPerCalculation`,
  `avoidAdditionalPoint`, `setTileCost`, diagonals
  optional.
- Why it helps, past Pokemon: Pokemon NPC walks
  are scripted steps (walk_up, walk_right, etc.)
  in scripts.inc — if a tile changes, the script
  breaks. EasyStar finds a walkable path on the
  actual map grid, so Aeon leading the player to
  the lab, Mom walking to the truck, Hex walking
  to the lab, and follower creatures walking
  behind the player (Mars's Ranger takeaway:
  followers walking + fight-as-creature, NOT
  ring capture as default) all work even if a
  town layout changes.
- Wire, in order: (a) install easystarjs,
  (b) build a grid per map from FULL_WORLD
  walkable tiles, (c) adapter: path request →
  step list → existing movement animation,
  (d) use it first for Aeon lead-to-lab and
  Mom truck walk, then for followers, (e) test:
  path around a house wall, path with a blocked
  tile, path with no route returns null (not a
  crash).
- Acceptance: Aeon lead-to-lab works on the
  truck-start map without hard-coded steps.

## 3. PixiJS v8 — renderer, PAST CSS/emoji world
- What: PixiJS, MIT, npm `pixi.js`, v8.21.0
  cited in search, WebGPU preference with
  WebGL 2 fallback (v8.1 reversed WebGPU-first
  after browser inconsistencies — WebGPU is
  opt-in via preference, not default, record
  that), scene graph, batching, texture atlases,
  asset loader, pointer input. NOT a game engine
  — no physics, audio, or game rules in it.
- Why it helps, past Pokemon: Pokemon's world
  is tile + sprite on hardware; our world is
  CSS/emoji with fake perspective. Pixi turns
  it into a real 2.5D renderer (Y-sorting,
  particles, filters) without rewriting the game.
- Wire, in order: (a) install pixi.js,
  (b) adapter: WorldEngine rendering behind a
  Pixi adapter, Sector 0 throwaway scene first,
  60 fps + draw-call check, (c) migrate map
  by map, CSS fallback flag kept, (d) atlas
  per theme (town, cave, interior) loaded
  through Pixi Assets, not raw <img> tags.
- Acceptance: Sector 0 renders in Pixi, same
  tiles, same NPC positions, CSS fallback still
  works if WebGPU/WebGL fails.

## 4. Zustand + IndexedDB — save/state, PAST cartridge save
- What: Zustand (MIT, React state, small) +
  IndexedDB via `idb` (MIT, promise wrapper —
  verify LICENSE at install). Already in the
  2026 checklist, NOT yet pulled.
- Why it helps, past Pokemon: Pokemon save is
  one slot, fixed, no export, no migration.
  A five-region save needs versioned schema,
  backup slot, export/import, and migration
  tests, or one bad PR eats the whole game.
- Wire, in order: (a) split gameStore into
  ui / save / settings slices, no behaviour
  change, tests pass, (b) IndexedDB save store
  with versioned schema + backup + export/import,
  (c) migration test: old save + new build =
  migrated save, never blank.
- Acceptance: save/load from IndexedDB, old
  localStorage save migrates, export file
  re-imports.

## 5. Vitest + Playwright + axe-core — QA, PAST manual playtest
- What: Vitest (unit, MIT), Playwright (E2E,
  Apache-2.0 — verify at install), axe-core
  (MPL-2.0 — verify at install, WCAG 2.2 AA).
  Already in the 2026 checklist, NOT yet pulled.
- Why it helps, past Pokemon / past v5.2:
  v5.2 was manual, desktop only, phone NOT
  tested, 6 bugs found by hand. Automated gates
  turn "100%" from a claim into a test result.
- Wire, in order: (a) Vitest: battle-math
  (accuracy, priority, speed, STAB, type,
  crit, status), type chart, save migration,
  Garden tick, AI move pick, (b) Playwright:
  NEW GAME → Dojo 1, save/load, battle win/loss,
  Mom heal, Team panel, Bag Y/N keys, phone
  390x844 + desktop, (c) axe-core in CI:
  keyboard-only pass, aria-live battle
  announcements, reduced motion, text scale.
- Acceptance: a PR that breaks Mom heal or
  Team panel fails CI before merge.

## 6. Tone.js sequencer — jingles, PAST loop-only audio
- What: Tone.js, MIT (verify at install),
  Web Audio scheduling, step sequencer, synth.
- Why it helps: the delivered audio-system.ts
  does loops + crossfade + battle override,
  but jingles are still synth patterns in code.
  Tone gives jingles as DATA (notes + timing),
  testable, transposable, and reusable for
  badge, level-up, victory, and title.
- Wire, in order: (a) install Tone.js behind
  the existing audio manager interface (do NOT
  replace the manager), (b) convert victory /
  badge / level-up patterns to Tone sequences,
  (c) register title music already on main
  (PR #36: public/audio/mochiichao-title.wav,
  mochiichao-intro.wav, boot M1/M2/M3) via
  registerFile + 1000 ms fade, with the boot
  pick still unpicked — do NOT overwrite the
  UI Art lane boot A/B/C pick.
- Acceptance: title loop plays from the PR #36
  file, victory jingle plays from Tone data,
  mute silences both.

## 7. Tiled JSON — maps, PAST map.json + scripts.inc split
- What: Tiled Map Editor, open source, JSON
  export (TMJ), orthogonal maps, object layers,
  custom properties, terrain, tile animations.
  Already researched, NOT yet used as a tool.
- Why it helps: one file per map, layers for
  ground / objects / triggers / warps, custom
  properties for gate flag / tech / badge, and
  a script validator (every exit has a return,
  every gate names its flag, every town has
  heal + shop + sign, every map has a wild pool
  or a "no wild" note).
- Wire, in order: (a) define the TMJ → FULL_WORLD
  converter (script, not hand edits), (b) convert
  Sector 0 + house maps first, (c) validator
  in CI, (d) then Phase B maps, one by one.
- Acceptance: Sector 0 loads from TMJ JSON,
  validator passes, no hand-edited FULL_WORLD
  entry for that map remains.

## 8. WFC town generation — already pulled, now USE it
- What: WFC core + samples/tilesets already in
  repo tools/ (PR #7), plus FastNoiseLite and
  rot.js in the same tools batch. Original WFC
  by Max Gumin is MIT.
- Why it is on this list: it is pulled but NOT
  wired to world building. Use it, do not re-pull it.
- Wire: WFC for Data Isles / preserve / forest
  clearings only (hand-designed towns stay hand-
  designed), with a seed recorded per map so a
  generated map is reproducible, and a validator
  that a generated map has an entrance, an exit,
  and no softlock tile.
- Acceptance: one generated isle map, seeded,
  playable, validated.

## NOT pulled, on purpose
- Tuxemon code: GPL-3.0, animation system only
  as a study reference in PR #34 — do NOT vendor
  its code or art into the game without a licence
  decision in main.
- LPC / OpenGameArt share-alike art: reference
  only until a licence decision in main.
- Unreal / Unity / Phaser / Godot as a rewrite:
  does NOT fit a React/Vite web game (see 2026
  research § "does NOT fit") — pull libraries,
  not engines.
- Pokemon decomp code / dialogue / art / music:
  structure only, never copied — see the
  verified audit for the split.

## Already pulled — do NOT re-pull
- Kenney Tiny Town / Tiny City / Furniture Kit /
  UI Pack (CC0, restyled), 0x72 DungeonTileset II
  (CC0), game-icons (CC BY, attribution),
  hyperpixel + Tallbeard CC0 music (named, not
  downloaded), Quillbit / Vacuous credit-required
  (not shipped), WFC / rot.js / FastNoiseLite /
  DSDecmp / ndstool (tools/, PR #7), PokeAPI
  Gen 5+ reference data (local, not in roster),
  PR #35 fan mechanics (original code only,
  merged), PR #36 title music (5 files on main,
  wiring owed, not re-pulling).

## Lane-100% count, after this list
- Pulls in this list: 8 = 100% of the new
  pulls named here. Wired into the game: 0/8
  = 0% — that is main's next wiring batch,
  in the order above, PR by PR, build +
  playtest after each. A pull is not "done"
  when it is named here; it is done when its
  acceptance check in its section passes.
