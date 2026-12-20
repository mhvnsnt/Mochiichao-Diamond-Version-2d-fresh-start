# Mochiichao Pull List Part 2 — 50 More Things To Wire Up

Second list, 2026-10-25. These are mostly NEW vs Part 1: not more creature
games, but the engines, tools, libraries, data systems, audio, UI, online,
testing and research that actually wire Part 1 into a playable game.
Part 1 = what to copy/convert. Part 2 = how to build it.

## A. Engine / Renderer / Performance (1-10)
1. PixiJS v8 — WebGL 2D renderer, sprite batching, texture atlases, AnimatedSprite, WebGPU fallback. Use for world + battle canvas only, React for menus/HUD.
2. spryte (new, immediate-mode WebGL renderer) — research alternative to PixiJS, much smaller bundle, bulk sprite path. Benchmark before switching, do not rewrite twice.
3. Phaser 4 — full game framework (physics, input, audio, tilemaps) if a full rewrite is ever accepted. Heavier than PixiJS, only if Creature Mode needs its physics.
4. Three.js / Babylon.js — ONLY if true 3D ground / rotating camera is required. Not for v1 HD-2D.
5. Tiled Map Editor — tilemap authoring, layers, object layers for NPCs/encounters, export JSON for the web game. Lock tile size first.
6. TexturePacker / free atlas packers — pack 47 creature atlases into few draw calls, JSON atlas format PixiJS reads.
7. Web Workers for world generation — generate chunks / WFC maps off the main thread, stream in, no frame drops.
8. IndexedDB + localStorage save system — save slots, save-states 1-4, export/import JSON, backup before destructive codes.
9. Vite + TypeScript strict build — already in repo, keep build green, code-split the 600 kB JS bundle (chunk warning from 2026-10-25 build).
10. Netlify + GitHub Actions CI — deploy preview per PR, guard workflow (no-deletion), build check on every PR.

## B. Sprite / Art Pipeline (11-20)
11. Aseprite — $19.99, industry pixel editor, timeline, onion skin, palette control, Lua scripting, sprite sheet + JSON export.
12. LibreSprite — free open-source Aseprite fork, same fundamentals, for contributors who cannot buy Aseprite.
13. Pixelorama — free, open-source, browser + desktop, frame tags, onion skin, good for hand-drawn starters.
14. Piskel — free, browser, fast learning, PNG sheet + GIF export, good for first drafts.
15. Krita — free painted art, for concept art / portraits / UI, not pixel placement.
16. Spine / DragonBones — skeletal animation if any creature needs smooth (non-pixel) animation later. Research only for v1.
17. Pixel AI draft tools (Sprite AI, PixelLab, LlamaGen PixelBox) — AI draft ONLY, with locked palette + reference frame, human QA in Aseprite after. Never ship raw AI output uncleaned, never train on other games' sprites.
18. Palette + style guide — one locked palette per element, ground line, origin, cell 64x64, walk 3 frames + idle, battle front/back, attack/hurt. Write it down before drawing creature #2.
19. Sprite QA checklist — back view, hands/feet, multi-frame walk drift, palette bleed, transparent background, origin at feet, shadow ellipse.
20. Original concept art workflow — sketch → silhouette → palette → reference frame → walk → battle → QA → atlas → manifest. One creature fully through this loop proves the pipeline before doing 47.

## C. Data / Procedural / World (21-30)
21. FastNoiseLite / FastNoise2 — Perlin / Simplex / OpenSimplex2 noise, SIMD, for terrain, biomes, encounter density.
22. ROT.js — roguelike generation in JavaScript, dungeon maps, FOV, pathfinding, for Dungeon Mode.
23. WFC implementations (mxgmn, @daemon/wfc-tiles, Fast WFC) — tile-based map generation from hand-made examples, for Binary Woods / Quartz Caverns.
24. Poisson disk sampling — even, non-clustered placement for trees, items, wild spawns.
25. Voronoi diagrams — organic region shapes for sectors, garden plots, route zones.
26. Seed + deterministic RNG (mulberry32 / PCG) — same seed = same world, shareable seeds, daily seeded dungeons.
27. JSON Schema / Zod validation — validate every generated species/move/encounter file before a PR: IDs resolve, no duplicates, sane ranges.
28. Data provenance file — decomp_provenance.json: source file, source constant, commit SHA, conversion notes, effectUnmapped counts.
29. Tile / encounter tables from decomps — FireRed wild_encounters.h, HeartGold zonedata/areadata, Black 2 zonedata — translate ONLY encounter lists onto Mochiichao maps.
30. Chunk + streaming maps — load only visible map chunks, unload distant ones, for open-world performance on mobile.

## D. Audio / UI / Feel (31-38)
31. Web Audio API + Howler.js — music / SFX, adaptive battle music (calm → boss), volume/mute, no commercial tracks.
32. Procedural SFX (jsfxr / RfxGen style) — bleeps, hits, captures, UI clicks generated, not sampled from other games.
33. Chiptune / tracker music workflow — original compositions in a tracker, loopable, day/night variants.
34. Juice / game feel — screen shake on hits, hit-stop, flash, particles, damage numbers, dodge i-frame visual, telegraph colours. This is what makes real-time combat feel good.
35. UI system — React + Zustand menus, HUD, party, Mochiidex, garden, market, academy. Keep UI in React, game in canvas, one state store.
36. Accessibility — touch controls, remappable keys, colour-blind palettes, readable fonts, reduced motion option, screen-reader labels for menus.
37. Mobile / PWA — touch virtual stick + buttons for Creature Mode, loop drawing for Ranger Mode, offline play, installable app.
38. Localisation ready — all text in JSON, no hard-coded English in game logic, for later languages.

## E. Online / Social / Live Ops (39-44)
39. Netlify hosting + preview deploys — main branch = live game, PR branch = preview link for testing before merge.
40. Kaggle GPU notebooks — sprite training / data processing only, original art dataset only, no notebook/train/pay without approval. Sign-in check in progress 2026-10-25.
41. Hugging Face Inference — replace placeholder model with a real original-art model, or remove runtime generation entirely and use offline pipeline. Dev-only if kept.
42. Trading / sharing codes — seed codes, garden genome codes, friend codes, shareable world seeds. No account system in v1, codes first.
43. Community / modding — data files in JSON, sprite manifest public, mod packs as folders, no code execution from mods.
44. Analytics (privacy-respecting, opt-in) — which mode is played, where players quit, crash reports. No personal data, no tracking without consent.

## F. Testing / Quality / Research (45-50)
45. Playtest checklist — golden path: walk, encounter, catch, battle, save, reload, dojo boss, garden feed, breed, race. Run it on every PR that touches gameplay.
46. Automated tests — unit tests for damage formula, evolution gates, breeding inheritance, WFC generation (no unsolvable maps), save migration.
47. Balance spreadsheet — BST, move power/accuracy/PP, Garden Stat bonuses capped at +9%, Burst +30% for 3 turns, Perfect Dodge refund 1-1.5s. Tune from playtests, not guesses.
48. University / experimental research to keep reading — artificial life (Creatures/Norns, Tierra), procedural generation (PCG book, WFC papers), game feel (Juice), HD-2D rendering, neural companions (research only, not in v1).
49. Game design docs to write — GDD (one page per mode), canon doc, sprite style guide, balance doc, QA doc. All in docs/, all in the repo, all versioned.
50. Roadmap / milestones — M1 vertical slice (1 town, 1 route, starter, catch, battle, save, boss, build, deploy), M2 Garden, M3 Creature Mode, M4 Ranger, M5 Hub, M6 Open World, M7 Polish + audio + mobile. No M3 before M1 is 100%.

## What this list does NOT do
It does not implement 50 new systems at once. It is the wiring kit for Part 1.
Next implementation order stays: M1 vertical slice → Garden → Creature Mode →
Raising → Ranger → Hub → Open World, with Part 2 items pulled in only when
their milestone needs them (e.g. PixiJS at M1 renderer, WFC at M6, trading
codes after M1).
