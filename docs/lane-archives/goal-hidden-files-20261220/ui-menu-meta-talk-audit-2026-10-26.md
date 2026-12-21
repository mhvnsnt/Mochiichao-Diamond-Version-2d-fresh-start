# UI Menu Meta/Code-Talk Audit — Mochiichao fresh-start repo

- **Date:** 2026-10-26 (CDT)
- **Main head audited:** `22d0020de9e5672a41b482d00252438caaed7485` (PR #173 merge, verified read-only via `gh-check.py`)
- **Scope:** player-facing menu and menu-screen strings ONLY, UI Art lane only.
- **Show-first only:** NOTHING was removed, edited, or rewritten. This file is the list. Removal happens only after Mars approves the list in words.
- **No PR opened, no merge, no publish, no default title/menu change, no logo change, 0 deletions.** File deliverable only, per task.
- **Local clone note:** the work clone at `~/workspace/mochiichao-work/fresh-start` was stale (local HEAD `11e9a3b`, dirty tree, far behind main). All strings below were read from `origin/main` after `git fetch origin main` (read-only on the working tree; no checkout, no file changes). Every `file:line` below refers to that main revision, NOT the stale local checkout.

## How to read this

- **Tier 1 — clear meta/code talk (159 strings).** The string tells the player about development state (GAP/NEED/placeholder), implementation (file names, code constants, CSS variables, storage engines, PR numbers, batch labels), internal naming (decomp slots, component names), roadmap ("next pass", "later batch"), attribution/licence notes, or another lane's delivery status. Each entry quotes the exact string, gives file + line, says why it counts, and gives a recommended replacement or "needs Mars wording".
- **Tier 2 — internal vocabulary, Mars call (20 strings).** Strings built from the game's own "locked default / preset / v32" vocabulary, or borderline tool/fiction wording. They may be intentional product language. Listed so Mars can keep or cut each one; they are NOT counted as clear violations.
- **Allowed — Pokemon does it (12 entries: 19 verified label/value strings + 9 template/family entries).** Verified in the repo's own FireRed decomp (`pokefirered-leafgreen/src/strings.c`). Followed exactly, NOT listed for removal.
- **Counting rule:** one entry per distinct rendered string. Alternate renderings of one slot (e.g. a ternary's two branches) count as two strings. Template strings with `${...}` count once. Code comments, dead code, and strings never rendered are NOT counted (see "Not counted, and why").

## Summary counts (percentage rule)

- Menus/screens audited: **28/28 inventoried on main = 100%** (list below).
- Tier 1 flagged strings: **159**.
- Tier 2 borderline strings (Mars call): **20**.
- Allowed by Pokemon precedent: **12 entries — 19 individual label/value strings verified in `strings.c`, plus 9 template/family entries**.
- Screens with zero Tier 1 flags: **14/28 = 50%** (title/main menu panels, save-file select, Save menu, Bag, PC, Battle, Dialogue chrome, MenuList/StdWindow chrome, MochiiMind panel, App shell, Hub, Creature Mode, prof intro/name/gender, World save tab).
- Screens carrying Tier 1 flags: **14/28 = 50%**. Worst: Settings screens **70/159 = 44%** of all flags; creator screens (Intro Video + Start Screen) **39/159 = 25%**; title/intro playback **22/159 = 14%**.

## Menus/screens audited (28)

Title/main menu (v32 panels) · Classic intro · Prof intro + name entry + gender select · Save-file select + overwrite confirms · Pause menu · Settings + Menu Creator + Menu Customisation + Font Settings + Cursor Creator + Panel Frame Editor + Layout rows · Intro Video Creator · Start Screen Creator · Intro Video Player · Start Screen Player (Pixi + DOM fallback) · Title biome preview caption · Save menu · Bag · PC · Roster · Shop · Hub · Garden · Creature Mode · Ring Capture · Arena Battle · Battle · Cheat Console · Dialogue box chrome · MochiiMind panel · MenuList/StdWindow chrome · World save tab · App shell (MochiiMind toggle).

## NOT audited (counted as unaudited, not guessed)

- **NPC dialogue content** (dialogue lines in `src/world/GameData.ts`, `src/world/WorldEngine.tsx` story lines): NOT menu strings; a separate surface. Not counted in the 28, not scanned for meta talk here.
- **`src/components/SpriteGenerator.tsx` ("Grid Asset Forge"):** unreachable — no import of it anywhere on main. 0 player-facing strings. Excluded, not counted as a menu.
- **Open PR branches** (#151 skins, #153 day/night, #155 creator Phase 2, #157 title presets, #167 persona dialogue): NOT on main, NOT audited. They may add new menu strings; re-audit after merge.
- **Docs (`docs/**`, `*.md`):** not in-game text, out of scope.
- **Code comments:** never rendered; excluded even when they contain GAP/NEED/batch wording (e.g. `IntroVideoCreatorScreen.tsx:539-540`, `SettingsScreen.tsx:37`, `IntroSequence.tsx:316-320`).

## Not counted, and why (checked, deliberately excluded)

- `MochiiMindUI.tsx:24` — `Player context: ... Raw Dex data: ${JSON.stringify(dex)}` is sent to the AI service, never rendered. Not a menu string.
- `src/lib/startScreenPreset.ts` validation strings (`format must be mochiichao-start-screen-preset`, `version must be 1`, …): no UI on main calls `parseStartScreenPreset`, so they are never shown to the player. Code-only.
- `GardenView.tsx:150` — "Data Revert applied: Garden stats halved, colorway/parts kept." Gameplay effect feedback ("kept" = retained), not code talk. Not flagged. (Contrast SettingsScreen S08, where "kept options" is a dev annotation.)
- `GardenView.tsx:115` "none (needs a 20-point stat lead)", `GardenView.tsx:140` "No branch evolution ready yet (bond 50+ and a valid target needed).", `CreatureModeView.tsx` distance feedback: ordinary gameplay-rule feedback, same class as Pokemon showing numbers. Not flagged.
- `ShopView.tsx`/`BagView.tsx` item descriptions ("A sketchy syndicate-brand capture device.", etc.), HubView "System Hub / protocol directive", WorldEngine "Start Simulation": in-fiction voice, not dev talk. Not flagged.
- SettingsScreen `L330` Panel Colour note ("Per-menu colours live in the Panel Frame Editor…"): legitimate in-game cross-reference (names a real settings screen). Not flagged.
- SettingsScreen font status messages (`L472-473`, `L482-483` "Save with CANCEL / SAVE + BACK to persist"): instructions naming real on-screen rows. Not flagged (except the dated Mars annotations, flagged as S63/S64).

---

# TIER 1 — CLEAR META/CODE TALK (159)

## Settings + Menu Creator screens — `src/components/game/SettingsScreen.tsx` (70)

Help-line notes here render as the selected row's help panel (verified: `rows[safeCursor]?.note` renders in a `StdWindow` at the bottom of the screen), so every note below IS player-visible.

**S01** — `"Dialogue typewriter speed. SLOW 45ms / MID 18ms / FAST 6ms per character."` — `:262` (TEXT SPEED help) — Why: exposes implementation timings (ms per character); Pokemon shows only SLOW/MID/FAST. — Replace with: `"Dialogue typewriter speed. SLOW / MID / FAST."`

**S02** — `"Routed through Web Audio (audioRouting.ts): STEREO keeps left/right separate, MONO downmixes to one channel. Press A (Enter) on this row to hear the left/right preview. Boot = Option B, press-start = M3 chirp, both wired via bootAudio.ts (PR #79), not this graph. NEED, not wired here: music / SFX banks and fade/ducking — no tracks exist yet to route."` — `:265` (SOUND help) — Why: file names, PR number, NEED, "not wired here", "no tracks exist yet" — a dev status report. — Replace with: `"STEREO keeps left and right separate. MONO mixes them together. Press A on this row to hear the left/right preview."` (drop the rest until music exists; then describe what the player hears.)

**S03** — `" Q/E are the LR shoulders in list screens (Menu Creator pages, battle moves). NEED: dialogue LR, overworld LR, pause-menu keys, HELP toggle (no help system exists)."` — `:266` (BUTTON MODE help suffix; the `buttonModeNote()` prefix is a plain control description and is not flagged) — Why: NEED list + "no help system exists" is a build-status note. — Replace with: `" Q/E are the LR shoulders in list screens."`

**S04** — `"Original Mochiichao Y2K frames in Pokemon frame slots (1-10 FireRed base, 11-20 HeartGold/Platinum extra). Reloads live on return."` — `:267` (FRAME help) — Why: decomp slot provenance + "reloads live" implementation timing. — Replace with: `"Original Mochiichao Y2K frames."`

**S05** — `"Six independent placements (Mars font correction): MAIN / MENU / DIALOGUE / SMALL / BOLD / BATTLE, each cycles every font in fonts-settings-list.md independently, including Default — Trebuchet MS / system sans. Applies live on return. DIAMOND VERSION subtitle font is PINNED and never changes."` — `:268` (FONT SETTINGS help) — Why: names Mars's correction process, a repo doc file, and an internal PINNED rule. — Replace with: `"Six font placements: MAIN / MENU / DIALOGUE / SMALL / BOLD / BATTLE. Each cycles its own fonts."`

**S06** — `` `Per-menu Y2K skin preset (${m.presetFile}): Default / Pastel Day / Chrome Midnight / Bubblegum Pop. Applies live to ${m.label}; main menu and logo are never skinned.` `` — `:280` (skin row help; renders e.g. `docs/ui-art/menu-skins/party.y2k-skins.json`) — Why: shows the player a repo doc path. — Replace with: `"Per-menu Y2K skin: Default / Pastel Day / Chrome Midnight / Bubblegum Pop. Applies to this menu; the main menu and logo are never skinned."`

**S07** — `"Saves all rows to the save + localStorage and returns to the main menu."` — `:282` (CANCEL / SAVE + EXIT help) — Why: `localStorage` is a web storage engine name. — Replace with: `"Saves everything and returns to the main menu."`

**S08** — `"Preset only: OFFICIAL = Mars upload, V1/V2/V3 = kept options. Title logo art from a preset is NEED."` — `:288` (LOGO IMAGE help) — Why: "Mars upload", "kept options" (the kept-annotation pattern), NEED. — Replace with: `"Preset only: OFFICIAL, V1, V2, V3."` — or needs Mars wording if OFFICIAL needs explaining.

**S09** — `"Preset only on responsive screens. Locked v32 size is 900."` — `:289` (LOGO SIZE help) — Why: "responsive screens" is web-dev vocabulary + internal version tag. — Replace with: `"Preset only. The title logo size is fixed."`

**S10** — `"Batch B: themes, day/night colourways, animation, background, Sprite Proportions, text extras, camera shake, reduced motion, touch, safe area. Independent rows, live on return, presets never overwrite locked v32."` — `:295` (MENU CUSTOMISATION help) — Why: "Batch B" is an internal work-batch label. — Replace with: `"Themes, day/night colourways, animation, background, Sprite Proportions, text extras, camera shake, reduced motion, touch, safe area."`

**S11** — `"Full dedicated screen: scene list, timeline ruler, keyframes, presets. Presets only; locked default never overwritten. Playback from a saved preset is now live on main (PR #112). Still GAP: Phase 2 video export; painted backgrounds; creatures 1/10 ready with 9/10 GAP labels; music slot empty/name-only."` — `:296` (CREATE INTRO VIDEO help) — Why: PR number, "live on main", GAP inventory of other lanes' unfinished work. — Replace with: `"Full dedicated screen: scene list, timeline ruler, keyframes, presets."`

**S12** — `"Full dedicated screen: one scene, locked layout slots, creature / background / particles, SAVE AS PRESET + LOAD PRESET + EXPORT JSON. Playback from a saved preset and Phase 2 export are later batches (GAP)."` — `:297` (CREATE START SCREEN help) — Why: "later batches (GAP)" roadmap talk. — Replace with: `"Full dedicated screen: one scene, locked layout slots, creature / background / particles."`

**S13** — `"Locked v32: 300 symbols, golden angle 137.508°."` — `:301` (SYMBOLS help) — Why: design-spec numbers (symbol count, golden angle) the player never needs. — Replace with: `"Symbol count for this preset."` — or needs Mars wording if the count itself should show.

**S14** — `"Preset value, locked v32 animation: rise 5.5, sway 3, bob 2, seamless loop. Animation of the symbol layer in game is NEED."` — `:306` (RISE SPEED help) — Why: spec numbers + NEED. — Replace with: `"Rise speed for this preset."`

**S15** — `"Saves as a preset. It does NOT become the default until Mars locks it in."` — `:316` (SAVE PRESET help) — Why: names Mars and an internal lock process. — Replace with: `"Saves as a preset. It won't replace the title screen."` — needs Mars wording if presets can ever become default.

**S16** — `"Layout-as-data idea (Tuxemon idea, our own JSON, not Tuxemon code)."` — `:317` (EXPORT PRESET JSON help) — Why: attribution + format + "not X code" legal/dev assurance. — Replace with: `"Downloads this preset."`

**S17** — `"Applies to real windows on return, Pokemon FRAME pattern. A per-menu frame override (Panel Frame Editor) wins for that menu."` — `:329` (MENU UI — FRAME help) — Why: "real windows on return" is implementation timing talk (as opposed to preview). — Replace with: `"Frame for menu windows. A per-menu frame override wins for that menu."`

**S18** — `"BattleView selected-move line + per-button sub-line. FULL = type + PP (pre-existing); PP_ONLY / TYPE_ONLY / HIDDEN."` — `:334` (HUD — PP/TYPE help) — Why: "pre-existing" is dev history; "BattleView" is a component name. — Replace with: `"FULL = type + PP; PP_ONLY / TYPE_ONLY / HIDDEN."`

**S19** — `"DialogueBox + battle message panel. CLASSIC = pre-existing frame; ROUNDED / MINIMAL / GLOSS restyle the box only — position and 2-lines-per-page rules unchanged."` — `:335` (HUD — MESSAGE WINDOW STYLE help) — Why: component name + "pre-existing" + internal layout rule. — Replace with: `"CLASSIC / ROUNDED / MINIMAL / GLOSS change the message box style only."`

**S20** — `"BattleView floating damage number on impact (new in this batch — damage was HP-bar-only before). PLAIN / BOLD_POP / OUTLINE."` — `:336` (HUD — DAMAGE NUMBER help) — Why: "new in this batch" + changelog ("was HP-bar-only before"). — Replace with: `"Floating damage number on impact. PLAIN / BOLD_POP / OUTLINE."`

**S21** — `"Preset only on responsive screens. Locked v32 logo centre is (600, 454) on a 1200x1500 canvas."` — `:341` (LOGO X help) — Why: canvas pixel coordinates are implementation spec. — Replace with: `"Preset only. The title logo position is fixed."`

**S22** — `"2 / 19 / 27 / 4 (HeartGold)"` — `:344` (DIALOGUE X / Y / W / H row value) — Why: raw decomp field values shown as a setting. — Replace with: needs Mars wording (either hide the row or show it as `"Title layout"` — the numbers mean nothing to a player).

**S23** — `"Pokemon dialogue window fields, stored as the reference layout. Web dialogue is bottom full-width within safe margins."` — `:344` (same row's help) — Why: "stored as the reference layout" + "Web dialogue" implementation talk. — Replace with: `"Dialogue box position and size."`

**S24** — `"Pokemon base is the selector arrow (menu.c / list_menu.c, cursorPal + cursorShadowPal). Diamond/Star/Ring are Mochiichao extensions. Icon shapes: game-icons.net, CC BY 3.0, attribution — game-icons SVG files themselves are NOT shipped in this PR (NEED), current shapes are glyphs."` — `:349` (CURSOR SHAPE help) — Why: decomp source file names, palette symbol names, licence attribution, "NOT shipped in this PR (NEED)". — Replace with: `"Pokemon base is the selector arrow. Diamond / Star / Ring are Mochiichao shapes."`

**S25** — `"Batch A: text shadow under the cursor glyph (Pokemon cursorShadowPal slot, Mochiichao CSS)."` — `:351` (CURSOR SHADOW help) — Why: batch label + decomp slot name + CSS. — Replace with: `"Text shadow under the cursor."`

**S26** — `"Glow halo on the cursor glyph (pre-existing setting; now also drives the glyph drop-shadow, not just a stored flag)."` — `:352` (CURSOR GLOW help) — Why: "stored flag" implementation talk. — Replace with: `"Glow halo on the cursor."`

**S27** — `"Batch A: now sizes the cursor glyph on this screen (S 12px / M 16px / L 20px). Main-menu glyph sizing is a later main-menu batch — layout untouched here."` — `:353` (CURSOR SIZE help) — Why: batch label + roadmap + "layout untouched here" scope note. — Replace with: `"Cursor size on this screen. S / M / L."`

**S28** — `"Batch A: selected-row cursor glyph pulses (animate-pulse) instead of sitting static."` — `:354` (CURSOR BLINK help) — Why: batch label + a CSS class name (`animate-pulse`) shown to the player. — Replace with: `"Selected-row cursor pulses instead of sitting still."`

**S29** — `"Batch A: blink pulse duration. SLOW 1.2s / MID 0.7s / FAST 0.35s. Only applies while CURSOR BLINK is ON."` — `:355` (CURSOR BLINK SPEED help) — Why: batch label (the rest is a legitimate setting description). — Replace with: `"Blink pulse duration. SLOW / MID / FAST. Only applies while CURSOR BLINK is ON."`

**S30** — `"Batch A: outline colour of the selected row on this screen (was fixed yellow ring before)."` — `:356` (HIGHLIGHT ROW COLOUR help) — Why: batch label + changelog aside. — Replace with: `"Outline colour of the selected row on this screen."`

**S31** — `"Batch A, flag only: stored + preset-saved, but NEED — no audio engine in this build yet to play a move sound through (same precedent as the SOUND flag). Not faked with a browser beep."` — `:357` (SOUND ON MOVE help) — Why: batch label, flag/storage talk, NEED, "no audio engine in this build yet", "browser beep" implementation aside. — Replace with: `"Sound when the cursor moves."` — plus needs Mars wording on whether to show the row at all while it has no sound.

**S32** — `"Kenney CC0-style rounded/square panel shapes as options (existing in-repo panel SVGs: panel-main, panel-small, panel-title). No Kenney file is copied in here."` — `:362` (FRAME TYPE help) — Why: licence/source talk + repo file names + "no file is copied in here" assurance. — Replace with: `"Rounded / square panel shapes."`

**S33** — `"Batch A: gloss now renders as a top highlight on this screen's windows, not just a stored flag."` — `:367` (GLOSS help) — Why: batch label + "stored flag". — Replace with: `"Top highlight on this screen's windows."`

**S34** — `"Batch A: gradient now renders as a vertical panel gradient on this screen's windows."` — `:369` (GRADIENT help) — Why: batch label. — Replace with: `"Vertical panel gradient on this screen's windows."`

**S35** — `"Batch A: independent drop shadow on this screen's windows, separate from GLOW (glow = accent halo, shadow = dark drop). Battle healthboxes + dialogue box also pick it up."` — `:370` (SHADOW help) — Why: batch label (rest is legitimate). — Replace with: `"Independent drop shadow on this screen's windows. Battle healthboxes + dialogue box also use it."`

**S36** — `"Batch A: panel opacity 70–100% in 5% steps, applied to this screen's windows, the dialogue box, and the battle message panel."` — `:371` (OPACITY help) — Why: batch label. — Replace with: `"Panel opacity, 70–100% in 5% steps."`

**S37** — `"Batch A: which menu the next two rows edit. Selector only — not saved itself."` — `:372` (PER-MENU TARGET help) — Why: batch label + "not saved itself" implementation. — Replace with: `"Which menu the next two rows edit."`

**S38** — `"Batch A: accent colour for the target menu. Applied today to SETTINGS (this screen) and BATTLE (healthbox/message borders); other menus store the value for their per-menu skin batch — not silently applied to menus this batch does not touch."` — `:373` (PER-MENU PANEL COLOUR help) — Why: batch label + batch-scope disclaimer. — Replace with: `"Accent colour for the target menu."`

**S39** — `"Batch A: frame override for the target menu, 0 = FOLLOW GLOBAL (global FRAME row), else Frame 1–20. Applied today to SETTINGS; BATTLE healthboxes use the BATTLE accent colour, frame accent via the global row."` — `:374` (PER-MENU FRAME help) — Why: batch label + "applied today to" scope note. — Replace with: `"Frame override for the target menu. 0 = FOLLOW GLOBAL, else Frame 1–20."`

**S40** — `"Layout Editor path: stored in preset.layout.menuX + preset.custom.layout.x. Shifts this screen's container; other menus: NEED."` — `:406` (MENU X help) — Why: literal code paths (`preset.layout.menuX`) + NEED. — Replace with: `"Horizontal position of this screen's menus."`

**S41** — `"Layout Editor path: preset.layout.menuY. Vertical offset for this screen; other menus: NEED."` — `:407` (MENU Y help) — Why: code path + NEED. — Replace with: `"Vertical position of this screen's menus."`

**S42** — `"Panel width (px). Applies to this screen's container max-width on return. Locked v32 canvas width is 900 (spec, not a web pixel)."` — `:408` (MENU W help) — Why: CSS property name (`max-width`) + "spec, not a web pixel" dev distinction. — Replace with: `"Panel width for this screen's menus."`

**S43** — `"Panel height (px); 0 = AUTO (content height). Stored; fixed-height application to other menus is NEED."` — `:409` (MENU H help) — Why: "content height" CSS concept + "Stored" + NEED. — Replace with: `"Panel height for this screen's menus. 0 = AUTO."`

**S44** — `"Gap (px) between panels on this screen. Applies to this screen's container gap on return."` — `:410` (MENU SPACING help) — Why: CSS property name (`container gap`). — Replace with: `"Gap between panels on this screen."`

**S45** — `"Row order for menus. Stored + exported; real reordering of other menus is NEED — preview strip below shows the chosen order label only."` — `:411` (MENU ORDER help) — Why: "Stored + exported" + NEED + preview-strip limitation note. — Replace with: `"Row order for menus."`

**S46** — `"SINE = sine offset x amplitude (FireRed Sin method); FLOW = flowing symbol motion; RISE_FADE = rise + fade (locked v32 motion). Preview strip below uses real Motion-frame motion; in-game menu animation: NEED."` — `:416` (ANIMATION STYLE help) — Why: decomp method name ("FireRed Sin method"), "Motion-frame" internal term, NEED. — Replace with: `"SINE = gentle side-to-side motion; FLOW = flowing symbol motion; RISE_FADE = rise + fade."`

**S47** — `"Sine sway amplitude (px, locked v32 = 3). Drives the preview strip SINE/FLOW motion live; full sine motion on real menus: NEED."` — `:418` (SWAY help) — Why: spec value + "preview strip" vs "real menus" implementation split + NEED. — Replace with: `"Side-to-side sway amount."`

**S48** — `"NEED — menu wiring"` — `:421` (PAINTED BACKGROUND row value) — Why: a NEED tag as a setting value. — Replace with: needs Mars wording (hide the row until wiring lands, or show `"OFF"`).

**S49** — `"GAP for menus, labelled: painted title backgrounds now exist for 8/8 biomes (Title Backgrounds lane, complete) but they are NOT wired as menu backgrounds yet, so this row changes nothing. Do not claim painted menu backgrounds until that wiring lands."` — `:421` (same row's help) — Why: cross-lane delivery report + "Do not claim…" is a dev instruction to the builder, shown to the player. — Replace with: needs Mars wording (hide the row, or `"Painted menu backgrounds are not available yet."` if a label is wanted at all).

**S50** — `"Custom period used only when MODE = CUSTOM. Visual states MORN / DAY / EVE / NITE; LATE (0-3) renders as NITE, as in HeartGold's wild-param mapping."` — `:426` (DAY/NIGHT PERIOD help) — Why: "wild-param mapping" is a decomp internal. — Replace with: `"Custom period used only when MODE = CUSTOM. LATE (0-3) shows as NITE."`

**S51** — `"Read-only: GAME time is the device clock (no simulated in-game clock exists yet — NEED). Hours: LATE 0-3, MORN 4-9, DAY 10-17, EVE 18-20, NITE 21-23 (HeartGold gf_rtc). Visible in Settings; tint while pausing/playing is NEED — PauseMenu has no Settings entry yet."` — `:429` (GAME TIME NOW help) — Why: NEED ×2, decomp function name (`gf_rtc`), and a component name (`PauseMenu`) shown to the player. — Replace with: `"Game time follows the device clock. LATE 0-3, MORN 4-9, DAY 10-17, EVE 18-20, NITE 21-23."`

**S52** — `"Saves this custom block + settings as a named theme preset. It does NOT become the default until Mars locks it in."` — `:431` (SAVE THEME help) — Why: same as S15 (Mars + lock process). — Replace with: `"Saves this theme as a named preset. It won't replace the title screen."`

**S53** — `"Downloads the current preset (settings + custom block + layout record) as JSON. Layout-as-data, our own JSON."` — `:433` (EXPORT THEME JSON help) — Why: internal data-model terms ("custom block", "layout record", "our own JSON"). — Replace with: `"Downloads this theme."`

**S54** — `"Restores DEFAULT_SETTINGS + LOCKED_PRESET (v32) + these custom defaults. This is the only row that restores the locked default."` — `:434` (RESET TO LOCKED DEFAULT help) — Why: literal code constant names. — Replace with: `"Restores the locked default settings and theme."`

**S55** — `"TALL selected: display falls back to the chibi scale/art — NEVER blank, NEVER a missing sprite. Real tall rendering is NEED, not claimed."` — `:436` (SPRITE PROPORTIONS help, TALL branch) — Why: fallback-mechanics + NEED + "not claimed" honesty note to the builder. — Replace with: `"TALL uses the chibi art for now."` — or hide TALL until it renders, per Mars call.

**S56** — `"CHIBI (default): the only rendered sprite path in this build. TALL falls back to this path, never blank."` — `:436` (same help, CHIBI branch) — Why: "only rendered sprite path in this build" + fallback talk. — Replace with: `"CHIBI: the standard sprite style."`

**S57** — `"Menu/dialogue text size. Applies to DialogueBox text + this screen's row labels via --menu-text-size on return."` — `:438` (TEXT SIZE help) — Why: CSS variable name + component name. — Replace with: `"Menu and dialogue text size."`

**S58** — `"Dialogue box corner style: ROUNDED 14 / SQUARE 2 / GLOSS 18 / MINIMAL 8 (px radius). Applies to DialogueBox via --menu-dialogue-radius on return."` — `:442` (DIALOGUE BOX STYLE help) — Why: CSS variable name + component name. — Replace with: `"Dialogue box corner style. ROUNDED / SQUARE / GLOSS / MINIMAL."`

**S59** — `"Stored + exported. Camera-shake application in battle/world cameras is NEED — no camera in this build reads the flag yet, so this row claims storage only."` — `:444` (CAMERA SHAKE help) — Why: storage talk + NEED + "claims storage only" honesty note. — Replace with: `"Camera shake."` — plus needs Mars wording on whether to show the row while it does nothing.

**S60** — `"ON holds the preview strip static and sets --menu-reduced-motion=none on return; the strip is also static when the OS prefers-reduced-motion. Full motion suppression across battle/world animation is NEED."` — `:445` (REDUCED MOTION help) — Why: CSS variable name + NEED. — Replace with: `"ON keeps motion still. The preview is also still when your device prefers reduced motion."`

**S61** — `"Touch target height for rows. Default 48px (existing row height). Applies to this screen's row buttons immediately in this screen."` — `:446` (TOUCH SIZE help) — Why: "row buttons" implementation + "immediately in this screen" scope note. — Replace with: `"Touch target height for rows."`

**S62** — `"MAIN FONT (true starting default Yagiza) = titles, menus, headings, UI labels — via --game-font (body). "` — `:476` (MAIN FONT help, prefix; the font's own note suffix is separate) — Why: CSS variable name. — Replace with: `"MAIN FONT = titles, menus, headings, UI labels."`

**S63** — `"MENU FONT (readable default Pokemon Base, Mars 2026-10-26) = menu selection row text ONLY — main-menu CONTINUE / NEW GAME / SETTINGS rows and Settings rows follow this. Main menu layout/logo/cloud/panels/colours are otherwise UNCHANGED (locked v32). "` — `:477` (MENU FONT help, prefix) — Why: dated Mars annotation ("Mars 2026-10-26") + locked-version assurance. — Replace with: `"MENU FONT = menu selection row text only."`

**S64** — `"DIALOGUE FONT (readable default Pokemon Base, Mars 2026-10-26) = dialogue boxes, NPC talk, body text — via --dialogue-font in DialogueBox. "` — `:478` (DIALOGUE FONT help, prefix) — Why: dated Mars annotation + CSS variable + component name. — Replace with: `"DIALOGUE FONT = dialogue boxes, NPC talk, body text."`

**S65** — `"SMALL FONT (starting 01 Digitall, Pokemon FONT_SMALL slot) = small labels and notes — speaker names, Settings notes/help. "` — `:479` (SMALL FONT help, prefix) — Why: decomp font-slot name (`FONT_SMALL`). — Replace with: `"SMALL FONT = small labels and notes — speaker names, settings help."`

**S66** — `"BOLD FONT (starting Yagiza, FONT_BOLD slot) = bold headings and action buttons — Settings header, title logo, SAVE + BACK. "` — `:480` (BOLD FONT help, prefix) — Why: decomp font-slot name (`FONT_BOLD`). — Replace with: `"BOLD FONT = bold headings and action buttons."`

**S67** — `"Separate preset using non-proprietary open fonts (Bungee / Titan One / Fredoka style). Never a Pokemon font file. Save with CANCEL / SAVE + BACK to persist."` — `:484` (ORIGINAL DEFAULTS help) — Why: "Never a Pokemon font file" is a legal/dev assurance, not player information. — Replace with: `"Separate preset using open fonts (Bungee / Titan One / Fredoka). Save with CANCEL / SAVE + BACK."`

**S68** — `"Preset exported as JSON (layout-as-data, our own JSON)."` — `:251` (saved message after EXPORT PRESET) — Why: format-model talk in a confirmation. — Replace with: `"Preset downloaded."`

**S69** — `"Pokemon layout, Y2K skin — full screen, not a popup"` — `:590` (Settings screen header subtitle) — Why: "full screen, not a popup" is a dev-pattern assurance (the no-popups rule) shown to the player. — Replace with: `"Pokemon layout, Y2K skin"` — or drop the subtitle.

**S70** — `"Sprite: {proportion}{fallback ? ' — falls back to Chibi, never blank' : ' — chibi path'} · Order: … · Anchor: … · Biome: … · Day/night: … · Camera shake: {ON ? 'ON (stored only — NEED in cameras)' : 'OFF'}"` — `:631` (MENU_CUSTOM preview detail line) — Why: "falls back to Chibi, never blank" fallback talk + "stored only — NEED in cameras". — Replace with: `"Sprite: {proportion} · Order: … · Anchor: … · Biome: … · Day/night: … · Camera shake: ON / OFF"` (drop both meta fragments).

## Intro Video Creator — `src/components/game/IntroVideoCreatorScreen.tsx` (25)

**V01** — `` `Saved as preset "${name}" (localStorage key ${INTRO_VIDEO_PRESETS_KEY}). It plays when the Pixi intro player is selected below.` `` — `:222` (save confirmation) — Why: storage key name + engine name (`Pixi`). — Replace with: `` `Saved as preset "${name}".` ``

**V02** — `"Save failed (storage unavailable)."` — `:224` (save failure) — Why: "storage" implementation cause. — Replace with: `"Could not save."`

**V03** — `"Preset exported as JSON (our own format)."` — `:253` (export confirmation) — Why: format talk. — Replace with: `"Preset downloaded."`

**V04** — `"{c} {ready ? '✓ cutout' : '· GAP cutout'}"` — `:351` (scene creature row; the `· GAP cutout` branch) — Why: GAP status label. — Replace with: show only creatures with art, or needs Mars wording (hide unfinished creatures vs. label them).

**V05** — `"{scene.background === 'painted' ? 'Painted background · GAP' : `Biome: ${scene.background}`}"` — `:361` (scene summary; the GAP branch) — Why: GAP status label. — Replace with: needs Mars wording (hide the painted option until art exists, or show `"Painted background"` silently with the biome fallback).

**V06** — `"Painted background — GAP (Title Backgrounds lane, not yet delivered)"` — `:424` (background dropdown option) — Why: cross-lane delivery status. — Replace with: needs Mars wording (remove the option until delivered, or `"Painted background"` with silent fallback).

**V07** — `"GAP: painted backgrounds are not in the repo yet. Preview shows a placeholder gradient, never fake art."` — `:426` (painted-background warning) — Why: repo-status + placeholder + "never fake art" builder honesty note. — Replace with: needs Mars wording (prefer: no warning; preview shows the biome gradient silently).

**V08** — `"{c} {ready ? '✓ cutout' : '· GAP'}"` — `:457` (creature picker; the GAP branch) — Why: GAP status label. — Replace with: needs Mars wording (same call as V04).

**V09** — `"Music slot — original music only (name only; empty = GAP)"` — `:499` (music field label) — Why: "name only" + "empty = GAP" implementation status. — Replace with: `"Music"` — plus needs Mars wording if the slot should be hidden while empty.

**V10** — `"GAP — no original music shipped yet"` — `:500` (music field placeholder) — Why: delivery-status placeholder. — Replace with: needs Mars wording (empty placeholder, or hide the field).

**V11** — `"GAP: no music file is attached. Never Pokemon music or cries."` — `:502` (empty-music warning) — Why: "no music file is attached" + "Never Pokemon…" policy note. — Replace with: needs Mars wording (prefer: no warning; silence is the honest state).

**V12** — `"Classic 4 scenes are the default intro. Pixi player plays the most recently saved preset, else the locked default — selectable here, never the default."` — `:513` (player-mode explainer) — Why: engine name (`Pixi player`) as a player-facing mode name. — Replace with: `"Classic 4 scenes are the default intro. A saved intro plays only when you choose it here."`

**V13** — `"Pixi player (preset)"` — `:512` (player-mode button) — Why: engine name as a mode label. — Replace with: `"My intro (preset)"` — or needs Mars wording for the mode name.

**V14** — `"Yogiferno cutout: src/assets/title/yogiferno-walk-cutout.png. Other 9/10 rotation-pool cutouts are GAP (Title Creatures lane) — no fake art."` — `src/lib/introVideoCreator.ts:115-117`, rendered at `IntroVideoCreatorScreen.tsx:461` (cutout note) — Why: a repo file path + cross-lane GAP report. — Replace with: needs Mars wording (drop the note; the picker already shows which creatures have art).

**V15–V25 — import validation errors, surfaced via `"Import failed: {errors.join(' ')}"` at `:259`.** Each is shown to the player on a failed preset import. All are file-format validation messages, not player language:
- **V15** — `"format must be mochiichao-intro-video-preset."` — `:382` of `src/lib/introVideoCreator.ts`
- **V16** — `"version must be 1."` — `:383`
- **V17** — `"name is required."` — `:384`
- **V18** — `"At least one scene is required."` — `:386`
- **V19** — `` `{label}: unknown background '{s.background}'.` `` — `:395`
- **V20** — `` `{label}: duration must be > 0.` `` — `:396`
- **V21** — `` `{label}: unknown particle '{s.particle}'.` `` — `:397`
- **V22** — `` `{label}: unknown transition '{s.transition}'.` `` — `:398`
- **V23** — `` `{label}: unknown creature '{c}'.` `` — `:400`
- **V24** — `` `{label}: unknown font '{fid}'.` `` — `:404`
- **V25** — `` `{label}: keyframe '{k.id}' time out of scene range.` `` — `:409`
- Why (all): internal preset-schema field names and format identifiers. — Replace with (all): a single plain failure line, e.g. `"That intro file could not be used. Check it and try again."` — needs Mars wording if per-field errors should stay for creators.

## Start Screen Creator — `src/components/game/StartScreenCreator.tsx` (14)

**C01** — `` `Saved preset "${name}". Presets are selectable in the creator; the default TITLE phase stays the locked phi stage (restoration 2026-10-26) and is never overwritten by a preset.` `` — `:97` (save confirmation) — Why: "locked phi stage (restoration 2026-10-26)" is dated dev history. — Replace with: `` `Saved preset "${name}". The title screen itself is unchanged.` ``

**C02** — `"Preset exported as JSON (our own format, layout-as-data)."` — `:121` (export confirmation) — Why: format-model talk. — Replace with: `"Preset downloaded."`

**C03** — `"Pokemon layout, Y2K skin — full screen, not a popup · One scene · Presets only"` — `:130` (creator header subtitle) — Why: "not a popup" dev-pattern assurance (same as S69). — Replace with: `"Pokemon layout, Y2K skin · One scene · Presets only"`

**C04** — `"PAINTED — GAP (not shipped)"` — `:139` (background summary, painted branch) — Why: GAP/delivery status. — Replace with: needs Mars wording (hide painted until art exists, or `"PAINTED"` with silent biome fallback).

**C05** — `"Creature cutout: GAP — clean cutout not shipped yet (never fake art)"` — `:163` (creature summary, gap branch) — Why: GAP + "never fake art" builder note. — Replace with: needs Mars wording (show the creature name only, or hide creatures without art).

**C06** — `"Creature cutout: Yogiferno clean cutout (shipped)"` — `:163` (same slot, art branch) — Why: "(shipped)" is delivery-status vocabulary. — Replace with: `"Creature cutout: Yogiferno"` — or just the creature name.

**C07** — `"GAP: clean cutout not shipped for this creature yet. Yogiferno is the only pool name with shipped art."` — `:180` (creature row note, gap branch) — Why: GAP + delivery inventory. — Replace with: needs Mars wording (same call as C05).

**C08** — `"Yogiferno clean cutout shipped (PR #33)."` — `:180` (same row note, art branch) — Why: PR number as a status citation. — Replace with: `"Yogiferno clean cutout."` — or drop the note.

**C09** — `"GAP: painted backgrounds are not shipped. Pick a biome for a real background."` — `:184` (background row note, painted branch) — Why: GAP delivery status. — Replace with: needs Mars wording (same call as C04).

**C10** — `"Locked. Move it in the Layout Editor, restyle it in the UI Creator — no second system here."` — `:196` (LOGO SLOT note) — Why: "no second system here" is an architecture assurance to the builder. — Replace with: `"Locked. Move it in the Layout Editor, restyle it in the UI Creator."`

**C11** — `"DIAMOND VERSION subtitle font is PINNED and never changes — no font row touches it."` — `:197` (SUBTITLE SLOT note) — Why: PINNED internal rule + "no font row touches it" implementation. — Replace with: `"DIAMOND VERSION subtitle font never changes."`

**C12** — `"y 927 · blink 30/15"` — `:199` (PRESS ANY KEY row value) — Why: raw layout coordinate + frame timings as a value. — Replace with: `"PRESS ANY KEY"` (the value should be the label, not its spec).

**C13** — `"Locked. Blink is 30 frames on / 15 frames off."` — `:199` (same row's note) — Why: frame-timing spec. — Replace with: `"Locked. Blinking press prompt."`

**C14** — `"Start screen = one scene. Scene list / add / duplicate / delete belongs to CREATE INTRO VIDEO (separate batch)."` — `:203` (TIMELINE note) — Why: "(separate batch)" work-batch talk. — Replace with: `"Start screen = one scene. Scene lists live in CREATE INTRO VIDEO."`

## Intro Video Player — `src/components/game/IntroVideoPlayer.tsx` (3)

These render ON the intro playback itself (bottom overlay), so the player sees dev status during the movie.

**P01** — `"INTRO — {preset.name} ({saved preset | locked default}) · SCENE {n} / {N} · {scene.name} · {scene.background} · {scene.particle} · ANY KEY SKIPS"` — `:317` (playback HUD line) — Why: preset/source/scene/particle playback state is a debug HUD, not an intro caption. — Replace with: `"ANY KEY SKIPS"` only — or nothing (the skip hint can live in the creator, not on playback).

**P02** — `"Painted background: GAP — no painted art yet, slate fallback shown."` — `:320` (painted warning on playback) — Why: GAP + "slate fallback" implementation. — Replace with: nothing (show the fallback silently).

**P03** — `"Creature cutout GAP (no fake art): {names} — only Yogiferno has a clean cutout."` — `:323` (cutout warning on playback) — Why: GAP inventory on playback. — Replace with: nothing (show available art silently).

## Start Screen Player / title playback — `src/components/game/StartScreenPlayer.tsx` (7)

**T01** — `"Creature cutout failed to load — GAP, no fake art"` — `:230` (Pixi canvas label, art-available branch) — Why: GAP + "no fake art" builder note, drawn onto the title screen. — Replace with: nothing (a missing cutout should simply not draw).

**T02** — `"Creature cutout: GAP — clean cutout not shipped yet"` — `:231` (Pixi canvas label, gap branch) — Why: GAP delivery status on the title screen. — Replace with: nothing.

**T03** — `"BACKGROUND: PAINTED — GAP (not shipped): slate fallback shown. Pick a biome for a real background."` — `:258` (Pixi top/footer label) — Why: GAP + "slate fallback" + an instruction to pick a biome, on the title screen. — Replace with: nothing (fall back silently).

**T04** — `` `Preset field(s) fell back to Locked Default: ${resolved.fellBackFields.join(', ')}.` `` — `:261` (Pixi label) — Why: fallback-mechanics report on the title screen. — Replace with: nothing.

**T05** — `` `Preset: ${resolved.sourceName} (${most recently saved | locked default}) · Audio: per-preset music slot "${slot}" is name-only (empty); title music plays via the wired official title track · press-start chirp already wired on main (bootAudio) · Reset to Locked Default in Settings → Menu Creator → CREATE START SCREEN` `` — `:264-266` (Pixi label) — Why: "wired on main", a file name (`bootAudio`), "name-only (empty)" slot mechanics, and a settings-navigation instruction — a dev status block on the title screen. — Replace with: nothing (title music just plays).

**T06** — `"Creature cutout: GAP — clean cutout not shipped yet"` — `:353` (DOM fallback block, gap branch; the art branch `"Yogiferno cutout (shipped)"` is Tier 2, see B16) — Why: same as T02, in the DOM fallback title block. — Replace with: nothing (or just the creature name).

**T07** — `"Preset: {sourceName} · Background: {background} — PAINTED GAP (slate fallback) · Particles: {particles} · Music: official title track (wired); per-preset slot name-only · press-start chirp wired on main"` — `:358` (DOM fallback footer) — Why: "wired on main", "slate fallback", "name-only" slot mechanics on the title screen. — Replace with: nothing (or `"M HEAVENSENT STUDIOS"` alone, which is already above it).

## Title biome preview caption — `src/components/game/TitleScene.tsx` (2)

Rendered under the 180px title preview (used from the title/intro path).

**TS01** — `` `{bLabel(biome)} — {painted ? 'Painted background + Pixi' : 'Pixi'} scene: drifting background, foreground frame, weather, card effect ({kind}), figure{ + {name} action ({action})}, fire trail (where wired) + title systems: FireRed spawner, HeartGold flash, Ruby shine, Black 2 camera/blur, Platinum fades.` `` — `:779` (caption template) — Why: engine name, decomp system names per game ("FireRed spawner, HeartGold flash, Ruby shine, Black 2 camera/blur, Platinum fades"), and "(where wired)" implementation qualifier — a technical scene breakdown, not a caption. — Replace with: just the biome label, e.g. `"{Biome}"` — or needs Mars wording if a caption is wanted.

**TS02** — `" Figure: GAP — no figure shipped for this biome screen yet."` — `:779` (caption suffix, no-figure branch) — Why: GAP delivery status. — Replace with: nothing.

## Classic intro — `src/components/IntroSequence.tsx` (10)

The INTRO phase renders title + body + gap for each of 4 scenes, so the storyboard descriptions and GAP labels below are all player-visible (not just code).

**I01** — `"INTRO MOVIE — SCENE {n} / 4 · ANY KEY SKIPS"` — `:331` (scene header) — Why: "INTRO MOVIE — SCENE n / 4" is production/storyboard labelling. — Replace with: `"ANY KEY SKIPS"` only.

**I02** — `"Studio scene — star, sparkles, reveal, presents beat. Mochiichao wording only."` — `:322` (scene 1 body) — Why: a storyboard beat description + "wording only" production note, shown instead of the scene. — Replace with: needs Mars wording (either the real scene, or no body text — a storyboard note is not a substitute scene).

**I03** — `"Scene 1 — brief close-up of the Mochiichao world (grass/world close-up beat)."` — `:323` (scene 2 body) — Why: storyboard numbering/description shown to the player. — Replace with: needs Mars wording (same call as I02).

**I04** — `"Scene 2 — panning wide world shot, then close-ups of Mochii and partner creatures."` — `:324` (scene 3 body) — Why: storyboard description shown to the player. — Replace with: needs Mars wording (same call).

**I05** — `"Scene 3 — a creature fight beat: entrance, attack, recoil. No Pokemon art, music, or dialogue is used here."` — `:325` (scene 4 body) — Why: storyboard description + "No Pokemon…" policy assurance. — Replace with: needs Mars wording (same call).

**I06** — `"GAP: studio scene art — original art needed."` — `:322` (scene 1 gap line) — Why: GAP art-need note. — Replace with: nothing (drop the gap line; a missing scene should not announce itself).

**I07** — `"GAP: intro scene art — original art needed."` — `:323` (scene 2 gap line) — Why: same as I06. — Replace with: nothing.

**I08** — `"GAP: intro scene art — original art needed."` — `:324` (scene 3 gap line) — Why: same as I06. — Replace with: nothing.

**I09** — `"GAP: intro scene art — original art needed."` — `:325` (scene 4 gap line) — Why: same as I06. — Replace with: nothing.

**I10** — `"Intro music wired — official intro track. Any key or tap steps to the next scene."` — `:344` (intro footer) — Why: "wired" is dev-speak. — Replace with: `"Any key or tap steps to the next scene."`

## Cheat Console + pause-menu help — `src/components/views/CheatConsoleView.tsx`, `src/components/game/GameShell.tsx` (15)

Mars approved cheat codes and save states as features; what is flagged here is the *wording* (code identifiers, allowlist/spec talk, delivery notes), not the feature itself.

**H01** — `"Enter a native cheat code. Any successful code sets save.cheated = true."` — `CheatConsoleView.tsx:29` (initial message) — Why: literal code field assignment (`save.cheated = true`) shown to the player; "native" is implementation vocabulary (native vs. AR/GS). — Replace with: `"Enter a cheat code."`

**H02** — `"MOCHII-ALL: every species marked SEEN in the Dex (not caught). save.cheated = true."` — `:45` — Why: code field assignment appended to a result message. — Replace with: `"MOCHII-ALL: every species marked SEEN in the Dex (not caught)."` — or, if the cheated flag must be visible, needs Mars wording for a player-facing term (e.g. `"Cheats used"`).

**H03** — `"MAX-LVL: party raised to level 100 (decomp maximum; breaks the early-game curve — cheat only). save.cheated = true."` — `:56` — Why: "decomp maximum" (decomp provenance) + code field assignment. — Replace with: `"MAX-LVL: party raised to level 100."`

**H04** — `"SHINY-ON: shiny display flag on (palette swap is the next pass). save.cheated = true."` — `:64` — Why: "display flag" + "next pass" roadmap + code field assignment. — Replace with: `"SHINY-ON: shiny display on."`

**H05** — `"SHINY-OFF: shiny display flag off. save.cheated = true."` — `:68` — Why: "display flag" + code field assignment. — Replace with: `"SHINY-OFF: shiny display off."`

**H06** — `` `NOCLIP: ${next ? 'ON — walk through solid tiles (bounds and exits still apply).' : 'OFF.'} save.cheated = true.` `` — `:69` (message template) — Why: code field assignment appended. — Replace with: `` `NOCLIP: ${next ? 'ON — walk through solid tiles.' : 'OFF.'}` ``

**H07** — `"WARP-SECTOR0: warped to Sector 0 — Boot Harbor. save.cheated = true."` — `:73` — Why: code field assignment appended. — Replace with: `"WARP-SECTOR0: warped to Sector 0 — Boot Harbor."`

**H08** — `"MONEY-1000: +1000 CR (placeholder cheat amount, not canon; wallet clamped at 999,999). save.cheated = true."` — `:79` — Why: "placeholder cheat amount, not canon" + "wallet clamped" implementation + code field assignment. — Replace with: `"MONEY-1000: +1000 CR."`

**H09** — `` `Unknown code "${c}". Allowlist only: MOCHII-ALL, MAX-LVL, SHINY-ON, SHINY-OFF, NOCLIP, WARP-SECTOR0, MONEY-1000.` `` — `:81` (unknown-code message) — Why: "Allowlist" is implementation vocabulary. — Replace with: `` `Unknown code "${c}". Try: MOCHII-ALL, MAX-LVL, SHINY-ON, SHINY-OFF, NOCLIP, WARP-SECTOR0, MONEY-1000.` ``

**H10** — `` `Save state ${slot} saved (local only).` `` — `:87` — Why: "(local only)" storage-scope implementation note. — Replace with: `` `Save state ${slot} saved.` ``

**H11** — `"save.cheated: {TRUE | false} · Shiny: ON/OFF · Noclip: ON/OFF · Fast-forward: ON/OFF"` — `:107` (status line; label + value template) — Why: the label is a literal code field name (`save.cheated`) with a code-style `TRUE`/`false` casing split. — Replace with: `"Cheats used: YES / NO · Shiny: … · Noclip: … · Fast-forward: …"` — needs Mars wording for the player-facing term.

**H12** — `"Save states (4 slots, local only)"` — `:132` (section header) — Why: slot-count + "(local only)" implementation scope. — Replace with: `"Save states"`

**H13** — `"Real AR/GS codes cannot run here — this console is the native allowlist only, per the cheat spec. No code in this console touches battle speed or battle outcomes."` — `:145` (console footer) — Why: "native allowlist", "per the cheat spec", and an implementation-scope guarantee — spec talk. — Replace with: `"Only the codes listed here work in this console."`

**H14** — `"Enter native cheat codes and save states."` — `GameShell.tsx:43` (pause-menu help for CHEAT CONSOLE) — Why: "native" implementation vocabulary. — Replace with: `"Enter cheat codes and save states."`

**H15** — `` `Fast-forward (world only): ${ON ? 'ON — world movement repeats faster.' : 'OFF.'}` `` — `CheatConsoleView.tsx:128` (toggle message) — Why: "world movement repeats faster" describes the input-repeat implementation rather than the player effect. — Replace with: `"Fast-forward (world only): ON / OFF."`

## Garden — `src/components/views/GardenView.tsx` (8)

**G01** — `` `${quest.title} complete! (Quest rewards are placeholders — no stat effect until Mars sets them.)` `` — `:59` (quest-complete note) — Why: "placeholders" + "until Mars sets them" dev-process note appended to a celebration message. — Replace with: `` `${quest.title} complete!` ``

**G02** — `"PLACEHOLDER — lessons and training sessions will live here. For now, use the Data-Fruit buttons below."` — `:77` (Mochiko Academy panel) — Why: PLACEHOLDER banner + "for now" workaround pointer. — Replace with: needs Mars wording (hide the panel until it exists, or `"Mochiko Academy"` with no body).

**G03** — `"PLACEHOLDER — Data Shards, Garden Critters and fruit trading will live here. The Shop screen is the working shop for now."` — `:78` (Market panel) — Why: same as G02. — Replace with: needs Mars wording (same call).

**G04** — `"PLACEHOLDER — Garden races (sprint/glide/dives) will live here. Garden Stats above already feed race readiness."` — `:79` (Race Track panel) — Why: same as G02. — Replace with: needs Mars wording (same call).

**G05** — `"PLACEHOLDER — Dojo sparring will live here. Battle is the working sparring path for now."` — `:80` (Sparring Ring panel) — Why: same as G02. — Replace with: needs Mars wording (same call).

**G06** — `"PLACEHOLDER — Data-Fruit farming will live here. The fruit buttons below stand in for harvested fruit."` — `:81` (Farm Plots panel) — Why: same as G02. — Replace with: needs Mars wording (same call).

**G07** — `"Data-Fruit (placeholder harvest)"` — `:128` (section header) — Why: "(placeholder harvest)" implementation qualifier. — Replace with: `"Data-Fruit"`

**G08** — `` `Branch Evolution ready: ${cand.targetSpeciesId} (bond gate met). Evolution itself is the next pass.` `` — `:140` (branch-evolution note) — Why: "bond gate met" mechanics jargon + "next pass" roadmap. — Replace with: `` `Branch Evolution ready: ${cand.targetSpeciesId}.` ``

## Shop — `src/components/views/ShopView.tsx` (2)

**SH01** — `"Stores a captured creature's data. Swap it at the PC. (Placeholder price — not Mars canon.)"` — `:28` (Data Card description) — Why: "(Placeholder price — not Mars canon.)" dev annotation inside an item description. — Replace with: `"Stores a captured creature's data. Swap it at the PC."`

**SH02** — `"Shop prices are placeholders until Mars sets the CR economy — not canon. Tiers only: capture low, 50-HP heal mid, 50% revive high."` — `:129` (shop footer) — Why: placeholder + "until Mars sets…" + "not canon" + internal tier design. — Replace with: nothing (drop the footer) — or needs Mars wording if a price disclaimer is wanted.

## Roster — `src/components/views/RosterView.tsx` (1)

**R01** — `"Drawn from Mars's own models. Gen 2 starters, coming later — not choosable in the lab yet."` — `:229` (Gen 2 starters preview note) — Why: "Drawn from Mars's own models" (authoring provenance) + "coming later — not choosable in the lab yet" roadmap. — Replace with: `"Gen 2 starters — art preview"` (the header already says this; the note can go) — or needs Mars wording if a "coming later" label is wanted.

## Ring Capture — `src/components/views/RingCaptureView.tsx` (1)

**RG01** — `"PLACEHOLDER gameplay: hold-to-fill loop. Full Ranger circling on the world map is the next pass. This is NOT a Luigi Cube — no cube is used."` — `:93` (capture footer) — Why: PLACEHOLDER label + "next pass" roadmap + an internal-naming denial ("NOT a Luigi Cube"). — Replace with: nothing (drop the footer; the HOLD TO DRAW RING button already explains the loop).

## Arena Battle — `src/components/views/ArenaBattleView.tsx` (1)

**A01** — `"PLACEHOLDER VFX: scale + flash stand in for the full Arena camera timeline. Dorowani/Gabu opponents use sprite-test stats (not canon)."` — `:111` (arena header note) — Why: PLACEHOLDER VFX label + "stand in for the full Arena camera timeline" roadmap + "sprite-test stats (not canon)" test-data disclosure. — Replace with: nothing (drop the note).

---

# TIER 2 — INTERNAL VOCABULARY, MARS CALL (20)

These use the game's own locked-default / preset / v32 vocabulary or borderline tool/fiction wording. They are NOT counted as clear violations. Mars decides keep vs. cut for each.

**B01** — `"Reset to Locked Default (v32)."` — `SettingsScreen.tsx:240` (saved message) — Note: version tag only; "Reset to Locked Default" alone may be fine product language.
**B02** — `"Full screen: Logo / Background / Animation / Panels. Presets only, never overwrites v32."` — `SettingsScreen.tsx:269` (MENU CREATOR help) — Note: the "never overwrites v32" rule; keep the rule, drop the tag if cutting v32.
**B03** — `"Cannot delete the last scene — a preset needs at least one scene."` — `IntroVideoCreatorScreen.tsx:163` — Note: legitimate tool constraint, but phrased as a data-model rule.
**B04** — `"Locked Default can never be overwritten — pick another name."` — `IntroVideoCreatorScreen.tsx:216` — Note: locked-default vocabulary.
**B05** — `"Locked Default loaded (reset)."` — `IntroVideoCreatorScreen.tsx:234` (locked branch; the `Preset "X" loaded.` branch is plain and not listed).
**B06** — `"Reset to Locked Default."` — `IntroVideoCreatorScreen.tsx:242`.
**B07** — `"Preset: {name}{locked ? ' (LOCKED — never overwritten)' : ''} · {N} scene(s) · {T}s total"` — `IntroVideoCreatorScreen.tsx:307` (creator header).
**B08** — `"TIMELINE RULER — {fps} fps"` — `IntroVideoCreatorScreen.tsx:370` — Note: tool metadata (frame rate) in a creator tool; may be intentional for a video tool.
**B09** — `"SAVE AS PRESET · LOAD PRESET · EXPORT JSON"` — `IntroVideoCreatorScreen.tsx:508` (section header) — Note: creator-tool vocabulary; JSON is a file format the player exports to, so this may be intentional.
**B10** — `"{name}{locked ? ' (LOCKED)' : ''} — {N} scene(s)"` — `IntroVideoCreatorScreen.tsx:528` (load-preset dropdown option).
**B11** — `"Not saved: the locked default name is never overwritten. Pick another name."` — `StartScreenCreator.tsx:92`.
**B12** — `"Reset to Locked Default. The locked preset itself was never overwritten."` — `StartScreenCreator.tsx:110`.
**B13** — `"LOCKED LAYOUT — READ ONLY HERE"` — `StartScreenCreator.tsx:194` — Note: read-only notice for locked slots; may be intentional.
**B14** — `"SAVE AS PRESET"` — `StartScreenCreator.tsx:207` (button).
**B15** — `"EXPORT JSON"` — `StartScreenCreator.tsx:208` (button) — Note: same JSON-export consideration as B09.
**B16** — `"RESET TO LOCKED DEFAULT"` — `StartScreenCreator.tsx:209` (button).
**B17** — `"LOAD PRESET"` — `StartScreenCreator.tsx:212` (section label).
**B18** — `"Creature cutout: Yogiferno clean cutout (shipped)"` — `StartScreenPlayer.tsx:353` (DOM fallback, art branch; the GAP branch is Tier 1 T06) — Note: "(shipped)" delivery vocabulary, milder than the GAP branch.
**B19** — `"Choose GIRL to play as Player A (teal/chrome jacket)."` — `IntroSequence.tsx:804` (gender-select note) — Note: "Player A" is an internal character-slot designation; Pokemon names its protagonists, it does not label slots.
**B20** — `"Simulation states persisted to mainframe."` — `WorldEngine.tsx:1392` (COMMIT SAVE toast) — Note: in-fiction ("mainframe") but reads like a dev toast; `"Progress saved."` is the plain alternative if cut.

Tier 2 total: **B01–B20 = 20 strings**.

---

# ALLOWED — POKEMON DOES IT (12 entries: 19 verified label/value strings + 9 template/family entries)

Verified in the repo's own FireRed decomp, `pokefirered-leafgreen/src/strings.c`. These follow the real file exactly and are NOT listed for removal.

**A01** — Option row labels: `"TEXT SPEED"`, `"BATTLE SCENE"`, `"BATTLE STYLE"`, `"SOUND"`, `"BUTTON MODE"`, `"FRAME"` — `strings.c:865-870` (`gText_TextSpeed`, `gText_BattleScene`, `gText_BattleStyle`, `gText_Sound`, `gText_ButtonMode`, `gText_Frame`). The Settings rows use these exact labels; only their *help notes* are flagged (S01–S05 etc.), never the labels.
**A02** — Option values: `"SLOW"`, `"MID"`, `"FAST"`, `"ON"`, `"OFF"`, `"SHIFT"`, `"SET"`, `"MONO"`, `"STEREO"` — `strings.c:872-880` (`gText_TextSpeedSlow/Mid/Fast`, `gText_BattleSceneOn/Off`, `gText_BattleStyleShift/Set`, `gText_SoundMono/Stereo`). (Counted within A01's entry family in the summary? No — counted separately below.)
**A03** — Start-menu labels: `"NEW GAME"`, `"CONTINUE"`, `"OPTION"`, `"CANCEL"` — `strings.c:19-20, 864, 871`. The v32 panels (CONTINUE / NEW GAME / SETTINGS / BACK TO TITLE) and Settings CANCEL follow this pattern.
**A04** — Battle-message templates: `"A wild {name} appeared!"`, `"Go! {name}!"`, `"Gotcha! {name} was caught!"`, `"Oh no! The Mochiichao broke free!"`, `"You fled the battle!"`, `"{name} gained {n} EXP!"`, `"{name} grew to Level {n}!"`, `"You have no more Mochiichao. You blacked out!"` — `BattleView.tsx:159-270`. These mirror Pokemon's standard in-battle text templates (wild encounter, send-out, capture, flee, EXP/level, blackout); they are game text, not dev talk.
**A05** — Title press prompt: `"PRESS ANY KEY"` — title screens in Pokemon use a press prompt (`PRESS START` family); Mochiichao's `"PRESS ANY KEY"` (IntroSequence TITLE phase, StartScreenPlayer, StartScreenCreator slot) is the same class of prompt, not dev talk.
**A06** — Save/load vocabulary: `"SELECT A SAVE FILE"`, `"SLOT {n}"`, `"LOAD ►"`, `"NEW GAME ►"`, `"START OVER ►"`, `"Save Game"`, `"Load / Save Files"`, `"Loading this save will overwrite current unsaved progress. Are you sure?"` — standard save-flow language; Pokemon's save/continue flow uses the same concepts (continue, new game, overwrite confirm). Not flagged.
**A07** — PC/Roster/Bag/Shop labels: `"PC Storage"`, `"Deposit {name} to PC storage?"`, `"Shop"`, `"Roster"`-family labels — standard Pokemon menu vocabulary (PC storage, deposit, shop). Not flagged.
**A08** — `"SHIFT"` / `"SET"` battle style semantics: `"SHIFT = choose your next creature when one faints. SET = next creature sent automatically."` — `SettingsScreen.tsx:264` — the *meaning* is Pokemon's actual battle-style rule (verified: `gText_BattleStyleShift/Set`); the sentence itself is a plain rule explanation, not dev talk. Not flagged.
**A09** — `"ON = battle animations play. OFF = animations skipped, results applied directly."` — `SettingsScreen.tsx:263` — plain BATTLE SCENE rule explanation, same class as A08. Not flagged.
**A10** — Dialogue-box chrome (speaker name, advance prompt) and MenuList/StdWindow chrome: no meta strings found; Pokemon-style window chrome. Not flagged.
**A11** — `"You already have a save. Starting over will not erase it here — it is only replaced if you later save over a slot."` — `IntroSequence.tsx:637` — plain save-overwrite explanation, same class as Pokemon's save-overwrite confirm. Not flagged.
**A12** — `"Choose your next Mochiichao!"` / `"You have no Luigi Cubes!"` / item-use and capture feedback in `BattleView.tsx` — ordinary battle feedback, not dev talk. Not flagged.

Allowed count restated: **12 entries** (A01–A12). Strings covered: A01 (6) + A02 (9) + A03 (4) = 19 label/value strings, plus the template/family entries A04–A12.

---

# CLEAN SCREENS (0 Tier 1 flags)

Title/main menu panels + sublabels (IntroSequence TITLE phase, `lockedV32Menu.ts` labels CONTINUE / NEW GAME / SETTINGS / BACK TO TITLE) · Save-file select + overwrite confirms · Pause menu labels + help (except the Cheat Console help, H14) · Save menu (SaveMenu.tsx) · Bag · PC · Battle · Hub (in-fiction system vocabulary) · Creature Mode · Dialogue box chrome · MenuList / StdWindow chrome · MochiiMind panel (rendered strings only) · App shell · Title logo / DIAMOND VERSION subtitle (the subtitle itself is the locked logo text, not meta talk).

# What this audit does NOT decide

- Whether creator tools (Settings / Menu Creator / Intro Video Creator / Start Screen Creator) should keep *any* technical vocabulary: Tier 2 lists the candidates; Tier 1 lists only strings that are unambiguous dev talk even inside a tool. If Mars wants creator tools to stay technical, Tier 1 still needs his word-by-word approval — the task rule is show-first, and this file is the show-first list.
- Whether unfinished features (GAP/PLACEHOLDER panels, painted backgrounds, TALL sprites, camera shake, cursor sounds) should be hidden vs. labelled: several Tier 1 entries say "needs Mars wording" for exactly that call.
- Whether "preset / locked default" stays as product vocabulary at all: Tier 2 (B01–B20) is that decision list.
