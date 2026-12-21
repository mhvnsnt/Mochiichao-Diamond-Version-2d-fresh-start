# UI LANE — SHOW-FIRST INDEX: PAINTED BACKGROUNDS (2026-10-26)

Worker D, preparation ONLY. No wiring, no default change, no PR, no Pages
publish, no logo change. Nothing in this index was repainted, rebuilt, or
hand-tooled by this worker — every painting below is an existing file
from the Title Backgrounds lane.

## The count discrepancy, stated plainly (do not quote the stale denominator)

- Task brief said: menu backgrounds 0/10 wired, title backgrounds 0/8 wired.
- The 0/8 title denominator is STALE. It predates PR #99 (merged,
  merge 0481c5a6), which added Mythar and Kittember as their own cards.
  The current set is 10, not 8.
- The 0/10 figure is the CURRENT figure for MENU use: all 10 paintings
  exist, but 0/10 are wired as MENU backgrounds. That is the show-first
  blocker: Mars must see the actual PNGs before any of them becomes a
  menu background (Menu Customisation row `backgroundPainted` stays
  false; see wiring-tracker notes for PR #60 / PR #80).
- Title-scene use is a DIFFERENT wiring question and is NOT the blocker
  here: verified at main 99789c1c (PR #152 merge), `src/lib/titleBiomes.ts`
  already imports all 10 v2 paintings and sets `backgroundImage` for all
  10 biomes, and TitleScene draws them as layer 0. So "title backgrounds
  found" and "title backgrounds wired into TitleScene" are both 10/10;
  "paintings wired as MENU backgrounds" is 0/10. Conflating those two
  is how the stale 0/8 got repeated.

## Counts (honest, with the count behind each percentage)

- Painted backgrounds FOUND as files: 10/10 = 100%
  (original 8/8 = 100% + expanded 2/2 = 100%).
- Painted backgrounds ON MAIN (repo): 10/10 = 100% (v2 files, see table).
- Painted backgrounds in workspace STAGING (same v2 files): 10/10 = 100%.
- Painted backgrounds WIRED AS MENU BACKGROUNDS: 0/10 = 0% — BLOCKED on
  show-first, by design. No menu assignment is invented below: no source
  maps a specific painting to a specific menu (Pause/Bag/Shop/PC/Party/
  Save/Battle/Dialogue). The proposed menu slot for every row is the
  same: the Menu Customisation PAINTED BACKGROUND row, after Mars has
  seen the PNG and approved it in words.
- Painted backgrounds MISSING (no file anywhere): 0/10 = 0%. Nothing is
  owed by another lane for this set. Superseded v1 files are not counted
  as missing — they exist in staging but are NOT the show version.
- Extra file on main, NOT counted in the 10: `title-bg-key-art-v2.png`
  (see "Extra, not counted" below). It is not in `titleBiomes.ts`, not
  in staging, and has no biome/creature mapping in any source found —
  do not show it as an 11th background unless the Title Backgrounds
  lane confirms what it is.

## How to show Mars (parent: use these files, not descriptions)

- Workspace staging copies (open directly, all verified 1600x900 PNG):
  `~/workspace/mochiichao-work/ui-art/title-backgrounds/title-bg-<biome>-v2.png`
- Repo copies on main (same v2 filenames):
  `src/assets/title/title-bg-<biome>-v2.png`
  in `mhvnsnt/Mochiichao-Diamond-Version-2d-fresh-start`, verified at main 99789c1c.
- Show the v2 file for each biome. Do NOT show v1 files as the current
  version — v1 is superseded for all 8 original biomes. Mythar and
  lantern have no v1 at all (they arrived as v2 in PR #99).
- All paintings carry no baked-in text (per
  `title-backgrounds-layer-map.md`); the logo / PRESS line are game UI
  layers drawn over them, and the logo stays a PNG, never font text.
- No Pokemon art, music, or dialogue is in any of these files; they are
  original procedural paintings from
  `~/workspace/mochiichao-work/ui-art/title-backgrounds/paint_title_backgrounds.py`,
  restyled Y2K (teal/pink/gold edge glows).

## Table — one row per background

| # | Biome / card | Title slot (creature, sourced) | Workspace staging path (v2, verified) | Dimensions | Staging size | On main? | Menu-background wired? |
|---|---|---|---|---|---|---|---|
| 1 | snow | Title card: Yogiferno | `~/workspace/mochiichao-work/ui-art/title-backgrounds/title-bg-snow-v2.png` | 1600x900 | 366,379 bytes | YES — `src/assets/title/title-bg-snow-v2.png`, imported in `titleBiomes.ts` | NO — 0/10, show-first blocked |
| 2 | grass | Title card: Sproutle | `~/workspace/mochiichao-work/ui-art/title-backgrounds/title-bg-grass-v2.png` | 1600x900 | 453,056 bytes | YES — `src/assets/title/title-bg-grass-v2.png`, imported in `titleBiomes.ts` | NO — 0/10, show-first blocked |
| 3 | water | Title card: Dorowani | `~/workspace/mochiichao-work/ui-art/title-backgrounds/title-bg-water-v2.png` | 1600x900 | 434,193 bytes | YES — `src/assets/title/title-bg-water-v2.png`, imported in `titleBiomes.ts` | NO — 0/10, show-first blocked |
| 4 | sand | Title card: Tyrage | `~/workspace/mochiichao-work/ui-art/title-backgrounds/title-bg-sand-v2.png` | 1600x900 | 406,784 bytes | YES — `src/assets/title/title-bg-sand-v2.png`, imported in `titleBiomes.ts` | NO — 0/10, show-first blocked |
| 5 | stone | Title card: Razorgater | `~/workspace/mochiichao-work/ui-art/title-backgrounds/title-bg-stone-v2.png` | 1600x900 | 268,622 bytes | YES — `src/assets/title/title-bg-stone-v2.png`, imported in `titleBiomes.ts` | NO — 0/10, show-first blocked |
| 6 | forest | Title card: Gabu (Mars-confirmed 2026-10-26 ~00:15 CDT: "Gabu is good for forest") | `~/workspace/mochiichao-work/ui-art/title-backgrounds/title-bg-forest-v2.png` | 1600x900 | 290,118 bytes | YES — `src/assets/title/title-bg-forest-v2.png`, imported in `titleBiomes.ts` | NO — 0/10, show-first blocked |
| 7 | rain | Title card: Mochii | `~/workspace/mochiichao-work/ui-art/title-backgrounds/title-bg-rain-v2.png` | 1600x900 | 381,265 bytes | YES — `src/assets/title/title-bg-rain-v2.png`, imported in `titleBiomes.ts` | NO — 0/10, show-first blocked |
| 8 | night | Title card: Wispkin (night keeps Wispkin only since PR #99) | `~/workspace/mochiichao-work/ui-art/title-backgrounds/title-bg-night-v2.png` | 1600x900 | 359,741 bytes | YES — `src/assets/title/title-bg-night-v2.png`, imported in `titleBiomes.ts` | NO — 0/10, show-first blocked |
| 9 | mythar | Title card: Mythar (own card since PR #99; pearlescent diamond pearl) | `~/workspace/mochiichao-work/ui-art/title-backgrounds/title-bg-mythar-v2.png` | 1600x900 | 675,390 bytes | YES — `src/assets/title/title-bg-mythar-v2.png`, imported in `titleBiomes.ts` | NO — 0/10, show-first blocked |
| 10 | lantern | Title card: Kittember (own card since PR #99; lantern night) | `~/workspace/mochiichao-work/ui-art/title-backgrounds/title-bg-lantern-v2.png` | 1600x900 | 310,863 bytes | YES — `src/assets/title/title-bg-lantern-v2.png`, imported in `titleBiomes.ts` | NO — 0/10, show-first blocked |

Creature mapping source: UI Art wiring-tracker correction (PR #99):
snow Yogiferno, grass Sproutle, water Dorowani, sand Tyrage, stone
Razorgater, forest Gabu, rain Mochii, night Wispkin, mythar Mythar,
lantern Kittember. The old "8 cards, night holds 3" model from PR #90 is
superseded — do not quote it.

Proposed menu slot (all 10 rows, identical, no invented per-menu map):
Menu Customisation (Settings > Menu Creator > MENU CUSTOMISATION)
PAINTED BACKGROUND row — `backgroundPainted` currently false — applied
as a menu background only after Mars sees the PNG above and approves
that painting for menu use in words. No specific menu (Pause, Bag,
Shop, PC, Party, Save, Battle, Dialogue) is assigned to any painting
in any source found; assigning one now would be invented.

## Superseded v1 files (staging only, NOT the show version, NOT on main)

All 1600x900, staging only, `~/workspace/mochiichao-work/ui-art/title-backgrounds/`:
`title-bg-forest-v1.png` 210,443 bytes; `title-bg-grass-v1.png` 252,189;
`title-bg-night-v1.png` 214,352; `title-bg-rain-v1.png` 247,232;
`title-bg-sand-v1.png` 236,076; `title-bg-snow-v1.png` 236,917;
`title-bg-stone-v1.png` 117,327; `title-bg-water-v1.png` 140,421.
Mythar and lantern have no v1. Do not show v1 to Mars as current art.

## Extra, not counted

- `src/assets/title/title-bg-key-art-v2.png` — present in the main
  `src/assets/title/` listing (58 files), 1,117,237 bytes on main,
  NOT imported in `titleBiomes.ts`, and with no biome/creature mapping
  in any source found. Staging copy found (not in the
  title-backgrounds dir): `~/workspace/mochiichao-work/sprite-art/title/title-bg-key-art-v2.png`,
  1280x1920, 1,117,237 bytes — byte-size identical to main, and
  portrait-shaped, unlike the 1600x900 landscape biomes, which is
  consistent with it being key art rather than a biome background.
  Counted as neither a found background nor a missing one.
  Owning lane if it needs a decision: Title Backgrounds lane.
- `title-layout-preview-v2.png` (staging, 1600x1800, 1,456,023 bytes)
  is a layout preview composite, not a background — not counted.
- `mochi-leaf-32.png` (staging, 64x64, 492 bytes) is a particle/leaf
  asset, not a background — not counted.

## Missing items

None for this set: menu backgrounds missing 0/10, title backgrounds
missing 0/8 original and 0/10 current. The only outstanding item is the
DECISION, not a file: Mars seeing the 10 v2 PNGs and approving (or
rejecting) each for menu-background use. Until that happens, menu
wiring stays 0/10 = 0% by design, and that is correct — it is not a
production gap to be filled by this worker.

## Verification notes (2026-10-26, this worker)

- Main verified live via GitHub API at main 99789c1c (PR #152 merge; later merges, e.g. skins #151, do not change the title-bg file set verified here),
  `src/assets/title/` listing contains all 10 v2 filenames, and
  `src/lib/titleBiomes.ts` on main imports all 10 and sets
  `backgroundImage` for all 10 biomes (comment: "all 10 now set").
- Staging dimensions/sizes verified locally from PNG headers + file
  sizes (table above); all v2 files are 1600x900.
- The local work clone at `~/workspace/mochiichao-work/fresh-start`
  is stale (old branch, pre-PR #152) and was NOT used as evidence for
  main — main evidence is the API listing + `titleBiomes.ts` above.
- No repo change was made by this worker: no PR, no wiring, no
  default change, no Pages publish, no Netlify change, no logo touch,
  no file deletions, no force-push. A no-PR outcome is correct for
  this preparation item.
- Copy for showing: this same index is also saved at
  `~/workspace/goals/mochiichao-fresh-start-repo/files/ui-lane-show-first-index-2026-10-26.md`.
