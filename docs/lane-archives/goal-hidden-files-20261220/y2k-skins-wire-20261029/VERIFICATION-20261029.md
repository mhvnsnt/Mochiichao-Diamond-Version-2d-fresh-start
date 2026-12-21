# Y2K skins wiring verification — 2026-10-29 11:08–11:25 CDT
Task: wire PC / Party / Save / Battle / Dialogue skins, or verify already wired.
Main head checked: e3fd10159988c02ff296e859266f54addb73b303 (PR #103 merge, via GitHub API).

## VERDICT: ALREADY WIRED ON MAIN — no PR opened (redundant PR avoided)
5/5 menus wired, 3 flavours each + Default = 20 skin states, picker live in Settings.

## Evidence (all read from main via GitHub API, not local copies)
- src/lib/menuSkins.ts (sha cf1e555355668174d09b988050a05632a1c1f07e, 14,741 bytes):
  imports ./menuSkins.css; MENU_SKIN_MENUS pc/party/save/battle/dialogue; flavours
  default/pastel-day/chrome-midnight/bubblegum-pop; useMenuSkin(), menuSkinVars(),
  menuSkinPanelShadow(), setMenuSkin() (localStorage mochiichao-menu-skins-v1 + change event);
  default = null skin = no attribute, default look byte-identical; main menu deliberately NOT wired.
- src/lib/menuSkins.css (sha acf30e573f3750d286352b27ed010a3290aa02c7): [data-menu-skin] rules only.
- PcView.tsx:95 useMenuSkin('pc'), :137 data-menu-skin + menuSkinVars, :193 .skin-selected.
- RosterView.tsx:58 useMenuSkin('party'), :63 data-menu-skin, :89 .skin-selected.
- SaveMenu.tsx:24 useMenuSkin('save'), :71 data-menu-skin, :91 .save-skin-row.
- BattleView.tsx:107 useMenuSkin('battle'), :507 data-menu-skin, :527/:541/:581 panel shadow, :642 .skin-selected.
- DialogueBox.tsx:118 useMenuSkin('dialogue'), :220 data-menu-skin, :237 shadow, :272 text colour.
- SettingsScreen.tsx:197 skinChoices, :198-202 cycleSkin, :337-338 SKIN rows via MENU_SKIN_MENUS map
  ("SKIN — PC STORAGE / TEAM (PARTY) / SAVE FILES / BATTLE HUD / DIALOGUE").
- Value fidelity: 81/81 checks pass — every JSON variant fill/border/width/radius/text/cursor
  value present in the TS table; dialogue radius 14, battle bg #0b1526 all flavours, save chrome bg #050810.
- Open PRs on main: 4 (#102, #12, #11, #10) — none skins-related. No skins PR owed/open.
- Provenance caveat: main history for menuSkins.ts shows only restore commit 220850ee
  (PR #99, 2026-10-29), because the 2026-10-28 main reset flattened prior history; the module
  header and component comments credit "skins PR #151 presets" as the spec source. The wiring's
  presence on current main is verified regardless of that flattened history.

## NOT the wired file (do not confuse)
- docs/ui-art/menu-skins/menu-skins.css (sha 5ba6b0928...) is a PREVIEW mapping only; its own
  header says "NOT imported by any component". The wired stylesheet is src/lib/menuSkins.css.
  No action needed on the preview file for this item.

## Guards honoured
- 0 files changed, 0 deletions, no push, no merge, no default-title/menu change, no logo work,
  no publish/deploy, no other-lane pieces touched. Default untouched: null skin renders old look.
- Still owed for these five menus: NOTHING for wiring. Remaining skin-adjacent items are separate
  scope (preset assembly, day/night variants, fonts, painted backgrounds) and were NOT bundled.
