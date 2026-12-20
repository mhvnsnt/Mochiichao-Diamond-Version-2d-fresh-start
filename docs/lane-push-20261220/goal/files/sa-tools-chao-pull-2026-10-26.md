# SA Tools + Chao modding docs — actual files pulled into workspace, 2026-10-26

This is the pull step the user asked for in this lane. It is NOT a
commercial game download, and it does NOT contain a Sonic game file.

## What was pulled, verified by count

- `~/workspace/mochiichao-work/tools/sa_tools` — X-Hax/sa_tools, cloned
  2026-10-26, shallow clone: 2,669 files, 71 MB, 0 game binaries
  (0 .gdi, 0 .iso, 0 .cdi, 0 .gcm found). Tool source only: SA1Tools,
  SA2Tools, SALVL, SAMDL, TextureEditor, GameConfig, Libraries.
  CLEANUP 2026-10-27 (push-then-clean audit): this clone was a verified
  duplicate of `~/workspace/mochiichao-work/sa-tools-pull` — same HEAD
  59b173c, same 2,639 non-.git files, same SHA for EditorChao.cs — and
  was removed, freeing 71 MB. The other clone and the upstream repo
  remain, so no work was deleted; use `sa-tools-pull` for SA Tools
  paths from now on.
  Licences in `Licenses/` (Assimp etc.). No Sega game code, art,
  sound, dialogue, or character files are in this clone.
- `~/workspace/mochiichao-work/chao-modding-docs` — Chao World Modding
  Documentation, 11 MB, docs/ includes ChaoDataStruct.md, FruitModding.md,
  TreeModding.md, AnimalModding.md, CharacterChaoModding.md, and more.
  Public documentation, not game files.
- SA Tools' own wiki states the boundary plainly: getting the correct
  game version is up to the user, and "Please do not ask us for copies
  of the games or ripped assets from them." That is why no game file
  is pulled here, and none is claimed.

## Chao files actually read in this pull

- `SA1Tools/VMSEditor/EditorChao.cs` — Chao editor form, garden save
  handling, slots, garden location, happiness, reincarnations.
- `SA1Tools/VMSEditor/VMS_ChaoGardenSave.cs` — garden save structure:
  5 race course name/time sets (Pearl / Amethyst / Sapphire / Ruby /
  Emerald), unknown flag bytes, and `GardenChao: List<VMS_Chao>`
  at 24 slots x 512 bytes = 12,288 bytes.
- `SA1Tools/VMSEditor/VMS_Chao.cs` — single Chao save entry.
- `SA1Tools/VMSEditor/EditorChaoRaceData.cs` — race data editor.
- `Libraries/SAEditorCommon/ChaoPalettes.cs` — palette handling in
  the editor (tool code, not Sega art).
- `GameConfig/` — 128 files matching *chao* (case-insensitive),
  including garden/stage ini files for SA1, SA2, SADX, SA2B
  (e.g. ChaoStgGarden, ChaoStgRace, ChaoStgKinder, ChaoStgBlackmarket).
- `chao-modding-docs/docs/ChaoDataStruct.md` — `ChaoDataBase` struct,
  17 fields, in full:
  Name char[7]; StatGrades char[8] D-S; StatLevels char[8] 0-99;
  StatPoints int16[8] 0-9999; Type; Garden char; Happiness int16;
  InKindergarten int16; lifespan int16; lifespan2 int16;
  Reincarnations int16; PowerRun float (- Power, + Run);
  FlySwim float (- Fly, + Swim); Alignment float (-1 / 0 / 1);
  EvolutionProgress float (Magnitude); HideFeet char; DNA struct.
  Related structs named in that doc: ChaoType, ChaoEmotions,
  ChaoCharacterBond, ChaoDNA.

## Chao element -> Mochiichao replacement in that exact spot

- Garden save, 24 slots -> Mainframe Garden placement slots
  (Mochiichao slot count is a Mochiichao decision, not copied as 24
  unless Mars confirms it; the structure is slots + a garden field).
- StatGrades D-S -> Garden grades E-S (already in spec).
- StatLevels 0-99 -> Garden Stats 0-99 (already in systems).
- StatPoints 0-9999 -> Garden Stat points (already in spec).
- Happiness -> Bond 0-100 (already in systems).
- Reincarnations -> Rebirths (already in spec).
- PowerRun slider -> Sprint<->Might slider (already in spec).
- FlySwim slider -> Dive<->Glide slider (already in spec).
- Alignment -1 / 0 / 1 -> Umbral / Neutral / Bright (already in spec).
- EvolutionProgress / Magnitude -> Garden Form progress to Form I/II
  (already in spec, thresholds 150 / 300 total).
- ChaoDNA -> inherited grades (already in spec).
- ChaoCharacterBond -> Bond with caretaker NPCs (already in spec).
- InKindergarten -> Mochiko Academy enrollment (already in spec).
- Lifespan / lifespan2 -> Garden Years, life approx. 5 years,
  in-game time only (already in spec).
- Garden field -> Mainframe Garden (Plaza / Aeon Spire / Deep Sector).
- Race course names/times (5 courses) -> Garden Race tiers/courses,
  Mochiichao names only, not copied course names.
- Editor hint, structure only, NOT adopted as a Mochiichao value
  without Mars's call: SA editor hints say reincarnation needs at
  least 67 Happiness, and 91 for a Chaos-type evolution. Mochiichao
  spec already uses Bond >50 for Rebirth. Do NOT overwrite the
  Mochiichao threshold with 67/91 on the basis of this pull.

## What was NOT pulled, on purpose

No Sonic Adventure / SA2 game binary, ISO, GDI, CDI, GCM, model,
texture, sound, dialogue, character name, creature design, logo,
or town name from either game. No game file is in the public repo
from this pull, and none is claimed to be. The only private route
for an actual game file remains the one already recorded: a copy
Mars uploads himself, kept private and local, never in the public
repo — and that route has not happened in this lane.

## Pull percentage update for this lane

- Chao garden file pull (tool + docs, structure): previously
  mapping-only, now files in workspace — Chao tool/docs pull
  100% for the sources listed above, game-binary pull 0% by
  design, not by omission.
- This does NOT change the wiring percentage: Garden wiring in
  game remains 1/7 loops = 14%, gap 86%, art remains 0% and held
  until wiring is 100%, per the order set in this lane.
- Next pull step, if Mars wants it: SA2 Chao struct fields from
  SA2Tools / SA2Structs references in the docs, and the Tiny Chao
  Garden / Sonic Advance link docs — public documentation only,
  same boundary as above.
