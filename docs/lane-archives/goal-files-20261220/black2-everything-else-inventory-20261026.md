# Black 2 — everything else: inventory, 2026-10-26

Source: pokebw2 submodule at e522642f9ec496783642df075f05fcd07d3cbc1b in
~/workspace/mochiichao-work/fresh-start/pokebw2/res/ (+ src/).
Main head at first check 2026-10-26 ~17:45 CDT: 94830083 (PR #222).
Main moved during the day (PR #223, #224 merged after that check) — any PR
from this lane MUST re-verify main head first, branch from that head, and
diff only its own new files via the GitHub API. Never git-commit from the
dirty work tree (feature/unified-data-sprites-2.5d, pre-PR #14).

Forbidden, and ONLY this list (per this lane's task): a Pokemon character
name, a Pokemon cry, a Pokemon logo, dialogue from the games, or a town
name straight from that game. Everything else is pulled as structure /
values / data shapes, then sifted and swapped for Mochiichao originals
where a proprietary bit is identified. No C/asm code, no official art
(.png/.pal), no audio, no dialogue text is copied into outputs.
Town/place names are stripped by using anonymous numeric IDs
(zone_000, encounter_set_000, facility_trainer_000) in sorted-file order.

## Already done — 100% on main (5 files, do NOT redo)

- species: 652/652 = 100%
- moves: 560/560 = 100%
- learnsets: 652 species, level 9,604 + TM/HM 20,604 + tutor 7,117 + egg 2,773 = 100%
- evolutions: 303 species / 321 evolutions = 100%
- trainers (main data): 814 trainers / 1,808 party members = 100%

On main: src/lib/generated/decomp_black2_{species,moves,learnsets,
evolutions,trainers}.json + tools/extract_black2*.py (8 black2 paths total).

## Remaining — counted, not yet extracted/wired: 0% at inventory time

Batch A — items / abilities / natures / types (data JSONs, art excluded)
— EXTRACTED 2026-10-26, local only, NOT PR'd, NOT wired into game code:
- items: 639/639 = 100% (640 dirs total; 640th is shared/ icon assets only,
  no data.json, not an item — excluded with reason, not silently dropped;
  1,665 files in res/items/ incl. .png/.pal art, excluded; item
  descriptions dropped 639/639 because 38 named a town/character/species;
  price/pockets/hold/fling/pluck/natural-gift/effects kept; 431 with value,
  208 with effects, 0 with both/neither)
- abilities: 165/165 = 100% (166 incl. schema; source JSON holds name +
  short description only — effect logic 0/165, lives in src, not copied,
  not invented; placeholder none/-- kept and flagged as "no ability")
- natures: 25/25 = 100% (26 incl. schema; source JSON holds name only —
  stat modifiers 0/25, NOT in the nature JSON, not invented)
- types: 17/17 = 100% (18 incl. schema; source JSON holds name only —
  effectiveness chart 0, NOT in the type JSON, not invented;
  TYPE_NULL constant recorded, no JSON file)
- Batch A total: 846/846 source JSONs = 100%, 0 unresolved constants,
  forbidden-string grep 0 hits, 0 bytes of icon art copied.
  Files: ~/workspace/mochiichao-work/black2-everything-else/batch-a/

Batch B — lighting / field zones / encounters (names stripped)
— EXTRACTED 2026-10-26, local only, NOT PR'd, NOT wired:
- lighting: 210/210 = 100% (field 200 + battle 10), 3,150 periods
  (15 per set), 12,600 lights (4 per period), full period schema kept
- zones: 615/615 = 100% (616 files incl. 1 schema file skipped),
  anonymous zone_000–zone_614, 14 numeric/boolean fields kept,
  area/place/matrix/script/text/music/encounter/parent constants dropped
- encounters: 135/135 = 100% (136 files incl. 1 schema file skipped),
  anonymous encounter_set_000–encounter_set_134, 7,136 slots
  (6,711 [species,min,max] + 425 with a 4th integer preserved verbatim),
  122 all-year (90.4%) + 13 seasonal (9.6%, 174 season blocks),
  253 versioned {black2,white2} groups + 965 plain lists
- Batch B forbidden grep: 0 hits after removing 1 draft note hit.
  Files: ~/workspace/mochiichao-work/black2-everything-else/batch-b/
- lighting field: 200 .json
- lighting battle: 10 .json
- lighting total: 210/210 files counted (211 incl. schema)
- zones: 616 .json — structure only (map_type, weather, projection,
  camera, transition, battle_bg, cycling, escape_rope, fly, cam_bound,
  name_icon, easy_level); area/place/matrix/scripts/text/bgm constants
  dropped because they carry place names
- encounters: 136 .json — rates per terrain + species constants + min/max
  levels; place name stripped, encounter_set numeric ID only
- field, counted only (content NOT extracted in this lane's first pass,
  file counts verified by a full recursive count):
  areas 410 files, matrices 417 files, scripts 1,289 files
  (dialogue triggers — content excluded), events 617 files,
  actors 2,952 files, props 21,321 files, trades 32 files,
  places 155 files, maps 39,377 files, zones 616 files,
  encounters 136 files, field total 67,322 files

Batch C — trainer facilities / classes / AI
— EXTRACTED 2026-10-26, local only, NOT PR'd, NOT wired:
- facilities: 6/6 = 100%, 1,285 trainer files (battle_subway 315,
  black_tower 661, pwt_leaders 120, pwt_masters 69, pwt_regular 120,
  pwt_rental 0 trainers), 6,000 set files (1,000 per facility,
  2,189 distinct contents), 28,246 pool refs, every set exactly 4 moves
  6,000/6,000 = 100%; dialogue counted only 942 messages / 314 trainers,
  0 copied; personal names replaced by sequential IDs, 964 distinct
  names checked, 0 in outputs
- classes: 237/237 = 100% classified, 151 kept generic/titled (64%),
  86 dropped named/boss (36%, count only, no names listed); class files
  hold only display name + article, no prize/money/effect fields, none
  invented
- AI: 14/14 = 100% specced from readable headers, 0 code copied;
  story trainers use 5/14 flags (36%), other 9/14 unused by story;
  facility trainers carry no ai_flags 0/1,285; 1 strategy held out as
  legacy/broken in its own header, must NOT be wired as-is
- Honest gaps, not invented: facility level range absent 0/1,285 and
  0/6,000 sets; battle-style absent 0/1,285; facility pool is a pick
  pool, not a fixed party size
  Files: ~/workspace/mochiichao-work/black2-everything-else/batch-c/
- facilities: 6 groups, 7,293 files total (7,291 in the 6 groups +
  2 schema files) —
  battle_subway 1,316, black_tower 1,662, pwt_leaders 1,121,
  pwt_masters 1,070, pwt_regular 1,121, pwt_rental 1,001
  (named leader/master entries are counted as dropped, names not listed)
- trainer classes: 237 .json (generic classes kept; named boss classes
  counted as dropped, names not listed)
- trainer AI: 14 .s files — spec only, 0 code copied
- trainers total in res/trainers/: 10,020 files (main 814 already done)

Batch D — src systems / graphics / sound / text (spec + counts only)
— INVENTORIED 2026-10-26, local only, NOT PR'd, NOT wired:
- src: 1,224 files (1,221 .c + 3 .h), 262 dirs, 16/16 systems specced
  in own words from filenames only (battle 84, party menu 16, bag 8,
  shop 2, PC/storage 16/29 wider, title+main menu 25, save/load 80 with
  43 savedata blocks, weather 9, camera 9, battle animation/effects 47,
  overworld movement/field 111, day/night/time/seasons 10,
  dialogue/message 22 count-only, sound/music code 26 count-only,
  system core/shared UI 48 + 79 UI-window matches)
- graphics: 110/110 dirs counted, 5,122 files, art extracted 0/110
- sound: 4/4 categories counted, 13,934 files (banks 1,949 +
  sequences 2,694 + streams 2 + wave archives 9,280 + descriptors 7),
  audio extracted 0%
- text: 2/2 categories counted, 1,171 files (script 676 + system 495),
  content extracted 0% (forbidden)
- Batch D value/code/art/audio/dialogue extraction: 0% by design.
- src: ~340+ overlay dirs + system/ (200 files) + gfl/ (56 files);
  systems to spec by filename/path only: battle, party menu, bag, shop,
  PC/storage, title, main menu, save/load, weather, camera,
  battle animation/effects, overworld movement, day/night
- graphics: 5,122 files — counts by system dir only, 0 art copied
- sound: 13,934 files — counts only (banks/sequences/streams/players),
  0 audio, 0 cries extracted
- text: 1,171 files — counts only, 0 dialogue extracted (forbidden)
- town_map: 87 .json — counts only, 0 names extracted (forbidden)
- pokemon subdirs beyond data.json (musical etc.): counted in
  res/pokemon/ 23,897 files, art/cry content excluded

## Overall remaining-work count (first-pass scope above)

Done categories: 5/5 = 100% (already on main).
Remaining first-pass categories (15 total): items, abilities, natures,
types, lighting, zones, encounters, facilities, classes, AI, src systems,
graphics inventory, sound inventory, text inventory (count only),
town_map inventory (count only) = 14/15 = 93% inventoried/extracted
(Batches A + B + C + D), 1/15 = 7% still owed (town_map content only,
which stays count-only by the forbidden rule — its 100% is count +
structure schema, no place names), and 0/15 = 0% wired into game code
or PR'd yet. Wiring to 100% is now the active phase: wiring worker
started for A + B + D, then updated 2026-10-26 to include Batch C —
no wiring % is claimed until a lookup module + view call site +
build gate exist for it.
Field maps/models, scripts content, events, actors,
trades, and pokemon art/cry content are explicitly out of the
first-pass extraction (counted, not copied) for the forbidden/art
reasons above — they are not silently counted as done.

## Wiring plan (after extraction, before any PR)

1. Extract batches A–D to ~/workspace/mochiichao-work/black2-everything-else/
   (local only, JSON parses, forbidden-string grep = 0 hits).
2. Verify counts against the source counts in this file, batch by batch.
3. Write a Mochiichao mapping doc: Black 2 system -> Mochiichao
   replacement in that exact spot -> HAVE / NEED TO MAKE, with
   percentages + counts, per the standing Pokemon-first rule.
4. Only then: clean-copy build gate (npm build + lint +
   validate:reference), PR via GitHub API from the then-current main
   head, additions only, 0 deletions, merge gate mergeable + CLEAN,
   then verify every uploaded file on main by SHA.
5. Show Mars the mapping + any swapped names/values before the PR lands
   if a swap changes a player-visible name or number — mundane
   reference-data additions with no player-visible change do not
   need a re-ask, per his 2026-10-25 mundane-work approval.

## Status at end of this turn

Inventory: 100% counted for the categories above.
Extraction Batches A + B + C + D: DONE local only 2026-10-26,
verified by parent (JSONs parse, counts match, forbidden grep 0 hits).
Wiring stage1: DONE staged 2026-10-26, 11/15 = 73% full lookup + map,
4/15 = 27% map-only (graphics, sound, text, town-map — counts/structure
only by forbidden/art rules), total mapped 15/15 = 100%.
Wiring stage2 (view call site + build gate, applied to main): 0/15 = 0%
at stage1 report time — stage2 PR worker started next, see below.
Wiring module gate: tsc strict PASS + validate-wiring.py PASS 62/0.
Wiring gaps, not invented: nature modifiers 0/25, type chart 0,
ability logic 0/165, facility level 0/1,285, facility battle-style
0/1,285, facility ai_flags 0/1,285, class prize/money 0/151;
AI wireable 13/14 = 93% (1 legacy/broken held out); src HAVE 15/16 = 94%
(network/link NEED, no file on main); wired classes 150/151 = 99%
(1 kept class held out as a character name, withheld from TS/map).
PR #240 MERGED (2026-10-27, fix-then-merge job, verified via API):
https://github.com/mhvnsnt/Mochiichao-Diamond-Version-2d-fresh-start/pull/240,
merge SHA b4136596bad751e072acc4102e30daab7736717b, main head same.
Gate fix PR #252 MERGED first (merge SHA e5832b60826047b54d248f1d1224aabd16e590b6,
3 files, +17/-5 lines, 0 files deleted): gameStore GardenCreature ->
GardenSaveRecord (3 GardenView tsc errors), validate §2 sheet geometry
from manifest (4 Dorowani/Gabu sheet errors), easystar.d.ts 1-line stub
(new PR #246 error, flagged as beyond the two named errors). Combined
gate (fix + PR240 layer) on clean clone: tsc exit 0, validate PASSED
(all 9 Black 2 counts OK), build exit 0 (4m08s). Main verification:
PR240 added files 12/12 exact SHA match on main; DexView on main has
panel import + render; validate on main has BOTH sheetWidth fix and
Black 2 §5. Stage 2-display 15/15 = 100% ON MAIN; stage 2-playable
0/15 = 0% (display only, not claimed playable). Redactions in #240
vs stage 1: classes 30 constants, black2Systems 29 constants,
facilities 2 class constants, items 2 names withheld; forbidden
grep 0 hits.
Files: ~/workspace/mochiichao-work/black2-everything-else/wiring/
Stage 2 staging: ~/workspace/mochiichao-work/black2-everything-else/stage2-pr/
AUTONOMOUS UNTIL 100% (Mars 2026-10-26 ~20:41 CDT, standing): keep
working this lane autonomously until 100% done, do not stop.
Next steps logged in MEMORY.md for the existing 10-minute
mochiichao-autonomous-continue cron — no duplicate cron created.
Scope: whole-game usable extraction (Black 2 + all gens + mod
files), opponent attack direction fix, wiring 100% combat-first,
private-repo conversion pipeline, PR #240 fix-then-merge, then
interchangeable start screens (background videos only).
Private Black 2 repo (2026-10-27, verified by parent via API):
mhvnsnt/pokebw2-private-reference, private=true, default main,
created 2026-10-27T00:31:30Z, tree 1 file (README.md provenance only).
Full tree pushed: 0 / ~100,000 files, 0 / 822 MB — blocked: git https
push fails in this VM, "could not read Username for
'https://github.com': terminal prompts disabled", exit 128; Contents
API file-by-file is not feasible for that size. Unblocker: a git
credential with repo scope through the approved secure flow, then
git push private from the submodule (local-only remote "private"
already added, upstream origin untouched, nothing pushed, nothing
made public).

## PUSH-AND-CLEAN RULE (Mars 2026-10-27 ~08:43-08:44 CDT, standing, broadcast to all lanes)
Get everything on disk into its repo, 100%, and only then clean disk. Sort before pushing: proprietary Pokemon/Sonic/Sonic Adventure -> PRIVATE repo/mirror ONLY, never public; game-usable -> public fresh-start repo, wired into game. Confirm ACTUALLY in repo (merge SHA + blob verified on main) before any disk cleanup; a claim is not confirmation. NEVER delete any of our work; cleanup only for files confirmed in their repo. PR-only, no force-push, no history rewrite, deletions named in PR. Private-repo routing hold for this lane (2026-10-27 ~08:59): mirror vs pokebw2-private-reference — Mars to confirm, do not push proprietary to either blindly.
Nuance relayed 2026-10-27 ~09:11 (Title Backgrounds): rebuildables (node_modules, dist output, clone .git objects duplicating a repo) are NOT "our work" and may be cleaned without a repo copy; any uncommitted change inside a worktree/clone IS our work and must be pushed first. Public repo scope includes original work, art, docs, builders, code, checkpoints, logs.
