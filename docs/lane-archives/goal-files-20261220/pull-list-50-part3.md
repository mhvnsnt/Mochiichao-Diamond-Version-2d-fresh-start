# Mochiichao Pull List Part 3 — 50 MORE Things To Pull In and Wire Up

Third list, 2026-10-25. Checked against Part 1
(`pull-list-50.md`) and Part 2 (`pull-list-50-part2.md`) — these 50 are
distinct from both. Part 1 = what games/systems to convert. Part 2 = the
wiring kit (PixiJS, Phaser, Tiled, FastNoise, ROT.js, WFC, Howler,
Zod, etc.). Part 3 = the next layer down: the actual extractors,
decoders, modding suites, engines, academic projects, public standards
and workflow tools that make Parts 1–2 real.

Rules that still apply, carried over from Parts 1–2 and from Mars's own
instructions:
- Study + convert, do not ship other games' art, music, code or ROMs
  verbatim as Mochiichao. Mochiichao art, names and canon are original.
- No tool below extracts a playable ROM, official sprites, or
  commercial music for you. Tools parse *formats*; they do not supply
  the commercial content. Anything that needs a game file needs a dump
  Mars uploads himself, kept private and local, never in the public
  fresh-start repo. Only small scripts, notes and JSON produced from
  study go in `tools/` in the repo — never tool binaries, never ROMs,
  never save files.
- Milestones: M1 vertical slice, M2 Garden, M3 Creature Mode,
  M4 Ranger, M5 Hub, M6 Open World, M7 Polish/audio/mobile.
  Wire each item only when its milestone needs it — same rule as Part 2.

## A. Extractors / decoders / deciphering tools and file-format specs (1–10)

1. **nitro (Go library, magical's Nitro-format work)** — Go parsers for
   DS Nitro formats: NARC archives (FAT/FNT/FIMG), NCGR graphics,
   NCLR palettes, NCER cells, NANR animations, BTX0 textures with
   BGR555 colour conversion. Why Mochiichao: this is the cleanest
   reference for *how* a DS archive is laid out, so the HeartGold /
   Black 2 parsers can be cross-checked without guessing at bytes.
   Free/open source. Milestone: M1 (decomp parsing).
   Source: https://deepwiki.com/magical/pokemon-sprites-rby/4.4-archive-file-extraction
2. **knarc / o2narc / nitrogfx / msgenc / jsonproc (pret pokeheartgold
   build tools)** — knarc packs a directory into a NARC; o2narc turns
   compiled data objects into NARCs; nitrogfx converts PNG to
   NCGR/NCLR/NSCR; msgenc encodes text into message data; jsonproc
   generates code/data from JSON (trainers, evolutions). Why
   Mochiichao: they show the *forward* direction too — how a decomp
   turns JSON back into game data — which is exactly the direction
   Mochiichao needs for its own generated JSON. Free/open source, in
   the submodule already. Milestone: M1.
   Source: https://deepwiki.com/pret/pokeheartgold/2.2-asset-pipeline-and-narc-archives
3. **NTRGhidra** — Ghidra loader + plugin for Nintendo DS binaries:
   parses the NDS header, FAT and overlay tables, decompresses
   ARM9/ARM7 code, labels hardware registers and memory regions.
   Why Mochiichao: the Ghidra half of the research plan — use it to
   cross-check a decomp table by finding where the original code reads
   it, not to lift code. Limit: it loads a binary for analysis; it
   does not create a playable game and it does not belong in the repo.
   Free/open source, Apache 2.0. Milestone: M1 (research only).
   Source: https://deepwiki.com/pedro-javierf/ntrghidra/1-home
4. **dsd-ghidra** — Ghidra loader and scripts for DS decompilation
   projects, powered by `dsd`, with a sync script that keeps Ghidra
   analysis aligned with a decomp project instead of running a blind
   auto-analysis. Why Mochiichao: the practical workflow for the
   HeartGold/Black 2 work — decomp first, Ghidra as a check, never the
   other way round. Free/open source. Milestone: M1 (research only).
   Source: https://github.com/AetiasHax/dsd-ghidra
5. **PKSav (savaughn/pksav)** — Small, fast, pure-C library for parsing
   and manipulating creature save files, Gen I–II and GBA complete, no
   external dependencies, wrappable from other languages. Why
   Mochiichao: the *save-format* reference for how a creature record
   (stats, moves, OT, ribbons) is packed into bytes — the model for
   Mochiichao's own compact save/export format and for its
   import/export validation. It edits saves; it does not supply a
   game. Free/open source. Milestone: M1 (save format study) → M7
   (export/import). Source: https://github.com/savaughn/pksav
6. **PKTool (pioacosta/PKTool)** — Save editor that runs on the DS
   itself: edit, legality-check and legalise Gen I–V saves, keep an
   SD-card bank, move creatures between games via Pal Park /
   Poké Transfer, plus GBA cartridge backup on DS/DS Lite. Why
   Mochiichao: the on-device workflow Mars actually has hardware
   for — it shows what a trustworthy save tool does (backups first,
   legality report, write only on confirm), which is the template for
   Mochiichao's own save-state safety rules. Free/open source,
   GPLv3. Milestone: M7 (save safety). Source: https://github.com/pioacosta/PKTool
7. **PKHeX.Core / PKMDS-Blazor** — PKHeX.Core is the .NET library
   behind PKHeX that reads/writes saves and creature entities across
   generations and converts between formats; PKMDS-Blazor is a free
   web front-end over it. Why Mochiichao: the *conversion-table*
   reference — how one creature record maps across format versions
   without losing fields — which is the exact problem in Mochiichao's
   save migration (v1 → v2 saves must not corrupt a garden). Study
   the mapping logic, do not copy creature data. Free/open source.
   Milestone: M7 (save migration). Source: https://github.com/codemonkey85/PKMDS-Blazor
8. **nds-savecraftr** — Python tool that converts DS save files
   between formats (raw .sav, DeSmuME .dsv, NO$GBA, TWiLight
   Menu++), auto-detecting size and smart-trimming to the real data
   length. Why Mochiichao: the boring-but-critical lesson that the
   same save in two containers is *not* the same file — Mochiichao's
   export/import must validate size and checksum, not just extension.
   Free/open source (PyPI). Milestone: M7 (export/import).
   Source: https://pypi.org/project/nds-savecraftr/1.0.0/
9. **unarc-cli (unarc-rs)** — Rust command-line tool for listing and
   extracting many legacy/retro archive formats in one binary, no
   external clients. Why Mochiichao: a general archive-handling
   reference for the study workspace — when a research archive
   arrives in an odd format, unpack it here, outside the repo, and
   keep only notes/JSON from it. Free/open source, MIT/Apache.
   Milestone: M1 (study workspace). Source: https://lib.rs/crates/unarc-cli
10. **GBA LZ77 / 15-bit colour / sprite-untiling specs (as implemented
    in ROM Asset Extractor)** — GBA graphics are stored LZ77-
    compressed, in 15-bit BGR555 colour, tiled rather than linear;
    this project documents the decompression, colour conversion,
    untiling and pointer-resolution steps. Why Mochiichao: the
    FireRed/LeafGreen side of the decomp work — understanding why a
    GBA sprite looks scrambled until it is untilled is the same
    knowledge needed to *author* correct Mochiichao sheets. Study
    only; no ROM is needed or wanted. Free/open source.
    Milestone: M1.
    Source: https://deepwiki.com/tjtwl/ROM-Asset-Extractor/2-architecture

## B. Modding communities / tool suites — tools, not game files (11–18)

11. **SkyTemple** — Open-source Mystery Dungeon modding suite: dungeon
    and script editing, data tables, sprite handling for the
    Explorers-style games. Why Mochiichao: the closest existing suite
    to Mochiichao's Dungeon Mode — how a community wires dungeon
    generation, recruitment and script triggers into editable data
    instead of hard code. Free/open source. Milestone: M6 (Dungeon
    Mode, after M1).
12. **Tinke** — NDS file browser/editor: open a DS filesystem, view
    and replace NARC contents, graphics and text. Why Mochiichao:
    the fastest way to *look* at what a NARC actually contains when
    a parser disagrees with the decomp — a visual check before
    writing conversion code. Tool only; it needs a file the user
    supplies and it ships none. Free/open source. Milestone: M1
    (research).
13. **SDSME (Spiky's DS Map Editor)** — DS map editor: edit maps,
    headers, events, wild encounters and scripts for Gen IV games.
    Why Mochiichao: the map-data model — header → events → encounters
    — is directly reusable as the shape of Mochiichao's own map JSON,
    even though Mochiichao maps are hand-authored, not extracted.
    Free, community tool. Milestone: M1 (map JSON shape) → M6.
14. **PPRE (Pokémon Platinum ROM Editor)** — Map, script, encounter
    and text editing suite for Gen IV. Why Mochiichao: its script
    editor shows how event scripts (talk → flag → battle → reward)
    are stored as small opcodes — the model for Mochiichao's own
    quest/event script format in JSON, not bytecode. Free,
    community tool. Milestone: M1 (event format).
15. **AdvanceMap / Advance Series (GBA map editors)** — The classic
    GBA map, event and connection editors: place tiles, warps, NPCs
    and wild-encounter tables on a grid. Why Mochiichao: the
    connection model (how Route A links to Town B, with matching
    warp coordinates) is the part Mochiichao's FullWorldMaps.ts
    currently does by hand and gets wrong in places. Free,
    community tools. Milestone: M1 (map connections) → M6.
16. **Universal Pokémon Randomizer ZX** — Open-source randomizer:
    shuffles starters, encounters, trainers, moves and evolutions
    from a supplied game file, with a seed and a full change log.
    Why Mochiichao: the *seeded-variation* engine to study — how to
    vary encounters per seed while keeping the game beatable
    (starter balance, boss solvability) — which is Mochiichao's
    daily-dungeon and seeded-world problem, solved without touching
    a ROM here. Free/open source. Milestone: M6 (seeded worlds).
17. **pokeemerald-expansion (RHH / pret community expansion)** —
    Community expansion of the Emerald decomp: new battle engine
    features, expanded species/move/item capacity, modern mechanics
    on a Gen 3 base. Why Mochiichao: proof that a decomp can be
    *extended* with new systems (not just copied) — the template for
    how Mochiichao's own data layer grows past 47 species without
    breaking old saves. Free/open source. Milestone: M2 (data
    growth) → M6.
18. **Project Pokémon tool hub (projectpokemon.org)** — The community
    archive Mars already pointed at: PKHeX releases, save tools,
    distribution research, tutorials (e.g. Managing GBA Saves), and
    forums where tool authors publish. Why Mochiichao: the
    *distribution channel* for tools — new versions, checksums and
    warnings (e.g. brick warnings on save tools) live here, so the
    study workspace should check here before trusting a random
    mirror. Tools only; no game files are pulled from it.
    Free/community. Milestone: M1 (tool sourcing, ongoing).

## C. Open-source games / engines / libraries not in Lists 1–2 (19–30)

19. **Tilengine** — Open-source 2D retro graphics engine (C99, MPL
    2.0): tilemaps, sprites, palettes, raster effects, scaling and
    rotation, pixel-accurate collision, CRT emulation, 60 fps on a
    Raspberry Pi 3. Why Mochiichao: the *reference renderer* for how
    real 2D hardware did depth, layers and raster tricks — the
    checklist for judging whether Mochiichao's HD-2D canvas is
    actually doing HD-2D or just CSS scaling. Free/open source.
    Milestone: M1 (renderer benchmark). Source: https://gitea.com/Apotris/Tilengine
20. **Matter.js** — 2D rigid-body physics for the browser: bodies,
    constraints, joints, built-in renderer for prototyping, ~82 kB.
    Why Mochiichao: Creature Mode does not need full physics, but
    garden toys, bouncing data-fruit, knockback and arena debris do
    — Matter is the cheap, well-documented way to get those without
    a framework rewrite. Free/open source. Milestone: M3 (arena
    physics) → M2 (garden toys). Source: https://learnwithhasan.com/js-libraries/matter-js/
21. **Planck.js** — Box2D rewritten in pure JavaScript: deterministic
    simulation, rich joint system, no WASM startup step. Why
    Mochiichao: the *deterministic* option — if a race or sparring
    result ever needs to be replayable from a seed (for disputes,
    replays, or shared seeds), Planck's determinism beats a
    frame-rate-dependent hack. Free/open source. Milestone: M3.
    Source: https://learnwithhasan.com/js-libraries/planck-js/
22. **Rapier.js** — Rust physics engine exposed to JavaScript via
    WASM: 2D and 3D, continuous collision detection, much faster
    than pure-JS engines at hundreds of bodies. Why Mochiichao:
    the scale ceiling — if Creature Mode ever has 5 fighters plus
    destructible blocks plus particles, Rapier is the upgrade path
    from Matter/Planck, not a day-one dependency. Free/open source.
    Milestone: M3 (only if arena scale demands it).
23. **Behavior3JS** — Behaviour-tree library for JavaScript, MIT:
    JSON-serialisable trees, one tree instance driving many agents,
    visual editor, custom nodes. Why Mochiichao: NPCs, wild
    creatures, garden critters and bosses all need *readable* AI —
    a tree ("if hurt → flee, else if player near → chase, else
    wander") beats a nested if-else swamp and can be stored as
    data, like the rest of the game. Free/open source. Milestone:
    M3 (boss/wild AI) → M5 (NPC routines).
    Source: https://deepwiki.com/behavior3/behavior3js
24. **Tone.js** — Open-source Web Audio framework, MIT: scheduling,
    synths, effects, loops, transport — a DAW-like toolkit in the
    browser. Why Mochiichao: List 2 covered playback (Howler) and
    generated bleeps (jsfxr style); Tone.js is the *music* layer —
    original adaptive loops (calm → battle → boss) synthesised in
    code, so Mochiichao ships zero commercial tracks. Free/open
    source. Milestone: M7 (audio). Source: https://SourceForge.Net/projects/tone-js.mirror/
25. **Ink (inkle)** — Lightweight open-source narrative scripting
    language: branching dialogue with variables, knots and stitches,
    designed to be embedded in a game. Why Mochiichao: Prof. Aeon,
    Hex, dojo masters and the Syndicate plot need branching
    dialogue that a writer can edit without touching React code —
    Ink files compile to JSON, which fits Mochiichao's
    data-as-JSON rule. Free/open source. Milestone: M1 (canon/doc
    dialogue) → M5.
26. **Yarn Spinner** — Open-source node-based dialogue system:
    conversations written as plain-text nodes with options,
    commands (`<<setsprite …>>`) and variables (`$spoken_to_sally`).
    Why Mochiichao: the *alternative* dialogue shape to Ink — nodes
    map 1:1 onto Mochiichao's NPC conversations, and its command
    mechanism is exactly how a line of dialogue should trigger a
    sprite change, a flag, or a battle. Pick Ink *or* Yarn, not
    both, at M1. Free/open source. Milestone: M1 → M5.
    Source: https://v1.yarnspinner.dev/docs/tutorial/
27. **Twine** — Free, open-source visual branching-story editor:
    no-code story graphs that export to HTML. Why Mochiichao: the
    *prototyping* tool for the story before any code — write the
    Mainframe plot as a Twine graph, play it, fix the dead ends,
    then convert the winning graph into Ink/Yarn. No engine lock-in.
    Free/open source. Milestone: M1 (story prototype).
    Source: https://kineticharbor.com/en/articles/mastering-interactive-fiction-tools-and-techniques-84da37
28. **GSAP** — JavaScript animation library: timelines, easing,
    scroll/trigger support, animates CSS, SVG and JS values with one
    API. Why Mochiichao: the UI juice layer — menu transitions,
    Mochiidex reveals, garden-form transformations and battle
    intro sweeps — without hand-rolling easing curves in React.
    Free (standard licence) for this use. Milestone: M7 (feel).
29. **Pathfinding.js** — JavaScript pathfinding library: A*,
    Dijkstra, BFS, jump-point search on grids, with diagonal and
    weight options. Why Mochiichao: NPCs walking to their posts,
    wild creatures wandering without walking through walls, and
    Ranger-mode targets fleeing along real paths all need the same
    grid pathfinder — one library, not three hand-rolled ones.
    Free/open source. Milestone: M3 (Creature Mode movement) →
    M5 (NPC routines).
30. **LittleJS** — Tiny open-source JavaScript game engine: small
    bundle, tilemaps, sprites, particles, sound, input, built for
    game-jam-sized web games. Why Mochiichao: the *prototype*
    engine — prove a Creature Mode or Ranger loop in a weekend in
    LittleJS before committing it to the main Pixi canvas, so a
    bad idea costs a prototype, not a rewrite. Free/open source.
    Milestone: M3 (prototypes only).

## D. University / academic / experimental projects (31–38)

31. **Primordial Life (TimSC port)** — Artificial-life world where
    "biots" with genetic codes survive, multiply, battle for the
    environment and evolve new shapes and behaviours over time;
    originally 1996–98, ported to C++/Qt5. Why Mochiichao: the
    long-term garden experiment in miniature — what happens to a
    population left to breed for generations, and which genes win?
    Free/open source. Milestone: M2 (garden experiment, research).
    Source: https://github.com/TimSC/primordial/
32. **Karpathy Canvas artificial-life simulation (Stanford)** —
    Browser evolution demo: each creature has two "eyes" sensing
    food, a tiny neural network brain, and reproduces with slight
    weight mutations when it eats enough. Why Mochiichao: the
    simplest possible proof that a brain + food + mutation loop
    produces learning — the teaching model for Mochiichao's garden
    AI before any real neural net is considered. Free, academic
    demo. Milestone: M2 (research). Source: https://cs.stanford.edu/~karpathy/canvas/evolve.html
33. **Lenia** — Continuous cellular-automata artificial life:
    smooth, gliding "life forms" that move, eat and reproduce in a
    continuous field, published as "Lenia: Biology of Artificial
    Life" with open-source implementations in JS/Python. Why
    Mochiichao: the *visual* inspiration for corrupted-data /
    Umbral creatures — life that looks organic without being a
    sprite — and a research source for Garden Form II's gradual
    change. Research only, not a game system. Free/open source.
    Milestone: M2 (research).
34. **ALIEN (Artificial Life Environment)** — CUDA-powered artificial
    life simulator: soft-body particle creatures with sensors,
    muscles, constructors and neural-network orchestration, genomes
    passed to offspring, winner of the ALIFE 2024 Virtual Creatures
    Competition. Why Mochiichao: the high end of the same idea —
    what a genome *could* encode if Mochiichao ever grows past its
    simplified stat/personality genes. Research only; CUDA is not
    a web-game dependency. Free/open source. Milestone: M2
    (research, long-term).
35. **project-origin (Noogenesis)** — Artificial-life simulator for
    investigating how intelligence emerges: a grid universe with
    physics, time and evolution, creatures defined by DNA with
    senses and actions per race, reinforcement-learning friendly.
    Why Mochiichao: the research framing for garden learning —
    intelligence as something that *emerges* from rules, not
    something scripted per creature — which is how garden
    personalities should feel. Free/open source, academic.
    Milestone: M2 (research). Source: https://kourgeorge.github.io/project-origin/
36. **Evolution Simulator (Ricardo Antunes)** — TypeScript/WebGL
    evolution toy: generations of creatures swim to food, the best
    half reproduces, neural networks are shown live, camera follows
    the best creature. Why Mochiichao: the *web-native* version of
    item 32 — TypeScript + WebGL, the same stack as Mochiichao —
    so its code is the most directly readable of the alife set.
    Free/open source. Milestone: M2 (research).
    Source: http://riscadoa.com/portfolio/evolution-simulator/
37. **Tanner Helland artificial-life simulator (university
    bioinformatics final project)** — Creatures with pseudo-DNA
    for size, speed and sight range compete for limited resources;
    mutations shift gene frequencies over hundreds of thousands of
    cycles; results export to a spreadsheet. Why Mochiichao: the
    *balance* lesson — speed vs range vs size is a three-way trade
    that maps directly onto Mochiichao's Dive/Glide/Sprint/Might
    trade-offs, and the spreadsheet export is the model for
    Mochiichao's balance sheet. Free/open source, academic.
    Milestone: M2 (balance research). Source: https://tannerhelland.com/2009/12/22/artificial-life-simulator-vb6
38. **Open-ended co-evolution (initial-state-evolution) + Boids
    flocking** — Two populations of cellular-automata fields evolve
    via genetic algorithms with fitness that *emerges* from
    co-evolution (no fixed fitness function), paired with Reynolds'
    classic Boids rules (separation, alignment, cohesion) for flock
    movement. Why Mochiichao: co-evolution is the model for wild
    populations that adapt to the player over seasons, and Boids is
    the cheap way to make wild herds move believably in Creature
    Mode. Research + one tiny algorithm, not a system. Free/open
    source. Milestone: M6 (wild populations).

## E. Free public APIs / data standards / industry-standard formats (39–45)

39. **Gamepad API (W3C / MDN)** — Browser standard: `gamepadconnected`
    / `gamepaddisconnected` events, polled buttons (pressed + analog
    value) and axes (-1…1), with dead zones needed because sticks
    rarely rest at exactly 0. Why Mochiichao: Creature Mode and
    Ranger Mode on a controller with no install, no account and no
    library — plus the standard's own quirk (gamepads stay hidden
    until a button is pressed, for fingerprinting defence) must be
    taught in the UI ("press any button"). Free, built into
    browsers. Milestone: M3 (controller support) → M7.
    Source: https://udn.realityripple.com/docs/Web/API/Gamepad_API/Using_the_Gamepad_API
40. **WebGPU compute shaders (W3C)** — Browser GPU API: request an
    adapter/device, run massively parallel compute shaders, much
    lower CPU overhead than WebGL, with an explicit pipeline model.
    Why Mochiichao: the *future* performance path — seeded-world
    generation and particle work that currently runs on the CPU
    could move to compute, but only after M1 works on plain WebGL;
    WebGPU is not a v1 requirement. Free, built into modern
    browsers. Milestone: M6 (performance, later).
    Source: https://dev.to/0012303/webgpu-has-a-free-api-youve-never-heard-of-43lh
41. **glTF 2.0 + KTX 2.0 / Basis Universal (Khronos)** — Royalty-free
    3D transmission format plus the GPU texture container with
    Basis Universal supercompression: textures near JPEG size that
    transcode at runtime to each GPU's native format, cutting
    download size and GPU memory. Why Mochiichao: if Mochiichao
    ever adds a true 3D element (a rotating hub, a 3D garden
    diorama), glTF/KTX is the *standard* way to ship it — and the
    same discipline (one compressed texture, transcoded per device)
    applies to the 2D atlas pipeline today. Free/open standard.
    Milestone: M7 (only if 3D is ever added).
    Source: https://www.khronos.org/news/permalink/khronos-ktx-2.0-textures-enable-compact-visually-rich-gltf-3d-assets
42. **WebP / AVIF image standards** — Modern web image formats:
    WebP for lossy/lossless with alpha, AVIF for still better
    compression at the same quality, both natively decoded by
    browsers. Why Mochiichao: sprite atlases and UI art ship smaller
    and load faster than PNG-only, with PNG kept as the
    authoring/lossless master — a pure pipeline win, no gameplay
    change. Free, open standards. Milestone: M1 (asset pipeline).
43. **WCAG 2.2 + ARIA (W3C accessibility standards)** — The
    industry accessibility standard: contrast, keyboard operation,
    focus order, names/roles/values for custom controls, reduced
    motion. Why Mochiichao: List 2 said "accessibility" in general;
    WCAG is the *testable* version — every menu, battle prompt and
    garden control gets a pass/fail check, including colour-blind
    palettes and a reduced-motion mode for Creature Mode.
    Free/public standard. Milestone: M7 (audit) → back-ported to
    M1 menus.
44. **WebRTC DataChannel (W3C)** — Peer-to-peer data channels in the
    browser: two players exchange seed codes, genome codes and
    trade offers directly, with no game server and no account.
    Why Mochiichao: List 2's trading *codes* plus a transport —
    a friend code becomes a real peer connection for a trade, and
    the game still works if no server ever exists. Free, built
    into browsers. Milestone: M5 (trading, after M1) — research
    only until then.
45. **Open Font License (OFL) fonts + variable fonts** — Freely
    licensed typefaces (e.g. via Google Fonts) with variable
    weight/width axes in a single file. Why Mochiichao: the UI,
    Mochiidex and dialogue need a readable, game-appropriate font
    that can be *shipped* — OFL means no licence fee and no
    attribution trap, and a variable font replaces several static
    weights. Free. Milestone: M7 (UI polish) → M1 (base font).

## F. Workflow / dev tools that wire all this together (46–50)

46. **Sharp + SVGO asset pipeline** — Sharp (Node image library)
    resizes, converts and compresses raster art; SVGO optimises
    SVG icons/UI. Why Mochiichao: the *automated* half of the
    sprite pipeline — every atlas that lands in `public/assets/`
    passes through Sharp (WebP/AVIF variants, size caps) and every
    icon through SVGO in CI, so a 10 MB hand export never reaches
    the player. Free/open source. Milestone: M1 (pipeline).
47. **Vitest + Playwright** — Vitest for fast unit tests (damage
    formula, evolution gates, breeding inheritance, save migration)
    and Playwright for real-browser end-to-end tests (walk →
    encounter → catch → battle → save → reload). Why Mochiichao:
    List 2 said "automated tests" in general; these are the two
    *specific* tools that run in the existing Vite + GitHub Actions
    setup with no new infrastructure. Free/open source.
    Milestone: M1 (golden-path test first, then every PR).
48. **Storybook** — Isolated UI component workshop: render each menu,
    HUD element, garden card and battle prompt on its own, with
    states (empty party, full garden, low HP) as stories. Why
    Mochiichao: React + Zustand UI is half the game, and Storybook
    lets a UI change be reviewed without playing to that screen —
    which is how the 47-creature RosterView gets checked without
    catching 47 creatures. Free/open source. Milestone: M1 (UI
    components).
49. **Docusaurus / MkDocs docs site (from `docs/`)** — Static docs
    generators that build a searchable site from the Markdown
    already in the repo (canon doc, sprite guide, balance doc, QA
    doc, QUEUE/WORKLOG). Why Mochiichao: design docs that live only
    as repo files get lost; a generated docs site makes the canon
    and the queue readable by contributors and by future Mars
    without digging through git. Free/open source. Milestone:
    M1 (docs site from existing docs).
50. **Sentry (self-hosted, open-source option) + Dependabot /
    Renovate** — Sentry captures opt-in crash reports with
    stack traces (self-hosted = no third-party data sharing);
    Dependabot/Renovate open PRs for dependency updates. Why
    Mochiichao: List 2's opt-in analytics says *where* players quit;
    Sentry says *why the game crashed*, and automated dependency
    PRs keep the Vite/React/Pixi stack patched without a manual
    audit day. Free/open-source self-hosted tier; hosted Sentry
    has a free tier. Milestone: M7 (live ops) — Sentry opt-in
    only, never on by default.

## What this list does NOT do

It does not add 50 new systems to build at once, and it does not
unlock any commercial content. Extractors parse formats; modding
suites edit data; engines run code; academic projects teach design;
standards are free to use; workflow tools keep the repo honest.
Each item wires in at its milestone, after M1's vertical slice is
100% — the same rule as Parts 1 and 2. Next step: Mars picks the
first batch (suggested first 10: 1, 2, 3, 5, 19, 23, 25, 39, 46, 47 —
parsers, Ghidra check, save format, renderer benchmark, behaviour
trees, dialogue, gamepad, asset pipeline, tests).
