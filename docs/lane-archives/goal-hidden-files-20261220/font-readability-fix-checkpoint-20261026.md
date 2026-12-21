# Font readability fix — checkpoint (started 2026-10-26 ~11:20 CDT, Mars order 11:16 CDT)
## Segment 1 — research (game files first, no Nintendo font files shipped)
- Proof target viewed: ui-art/menu-perfect-verification-proof-20261026.gif (600x750, 1 frame) — panel labels clean bold sans, black, all-caps; sublabel plain smaller sans. NOT Yagiza, NOT 01 Digitall.
- FireRed (pokefirered-leafgreen/include/text.h, text_printer.c): font slots FONT_SMALL / FONT_NORMAL / FONT_BOLD (+Male/Female/Braille); TextPrinterTemplate carries fgColor/bgColor/shadowColor (4-bit each); glyphs render via GenerateFontHalfRowLookupTable(fg,bg,shadow) — 3-layer text: fg + bg + shadow. GBA menu helper widths: small 8px, normal 10px max letter width.
- HeartGold (pokeheartgold/src/font.c sFontInfos): all message/system fonts maxLetterWidth 0x0B = 11, maxLetterHeight 0x10 = 16, letterSpacing 0, lineSpacing 0, fg palette 0x01, bg 0x0F, shadow 0x02.
- Black 2 (pokebw2/src/gfl/systemfont.c): system font header carries per-glyph width table + height; bitmap system font (NARC data, not copied).
- Honest match statement: the proof font matches the game's EARLIER system-sans default stack ("Trebuchet MS", "Segoe UI", system-ui, sans-serif — also PINNED_SUBTITLE_FONT in fonts.ts), NOT a decomp font file. Decomp fonts are bitmap glyph data that cannot be shipped; their characteristics (11x16 DS metrics, fg/bg/shadow 3-layer rendering, bold panel weight) are what is matched, labelled as a match.
- Current main wiring (main 225b61a5): fonts.ts FONT_OPTIONS already has slot-normal/slot-bold/locked-default on Trebuchet stack; DEFAULT_SETTINGS menuFont=yagiza, dialogueFont=01-digitall; applyFontRoles sets --menu-font/--dialogue-font; IntroSequence MAIN_MENU panels use var(--menu-font) at labelSize 34/32; DialogueBox text uses var(--dialogue-font) 16px white, textShadow var(--menu-text-shadow, none).
## Plan
- fonts.ts: add 'pokemon-base' entry (Trebuchet stack, slot) as the Pokemon Base group head; both groups (Pokemon slots + our fonts) already cycle in every row.
- gameSettings.ts: DEFAULT_SETTINGS menuFont + dialogueFont -> 'pokemon-base'; other rows keep Mars's fonts (main yagiza, small digitall, bold yagiza, battle digitall).
- SettingsScreen.tsx: RESET FONTS -> menu/dialogue pokemon-base; add POKEMON BASE DEFAULT one-tap row in FONT_SETTINGS; update MENU/DIALOGUE row notes.
- IntroSequence.tsx MAIN_MENU: panel label + sublabel text-shadow layers (white shadow on pastel panels, Pokemon fg/bg/shadow pattern).
- DialogueBox.tsx: dialogue text shadow fallback -> Pokemon-style 1px dark shadow (white text on dark box).
- Verify: 390x844 renders before (current main build) vs after (edited build) for MAIN_MENU + PROF_INTRO_1 DialogueBox; then gate-checked PR (0 deletions) — publish is parent's sequencing, NOT claimed here.
- Existing saved settings note: changing DEFAULT_SETTINGS affects fresh profiles + RESET FONTS; a browser with saved Yagiza/Digitall rows keeps its pick until it taps POKEMON BASE DEFAULT or RESET FONTS. No forced migration (would override Mars's own choice mechanism).

## Segment 2 — Fresh-tree re-application + build (2026-10-26 ~11:55 CDT)
- Shared tree pages-build/menu-publish21 was being mutated by the perfect-menu
  rebuild worker (its lockedV32Menu fill/speeds). Moved to a private tree
  font-fix-tree (rsync excl. node_modules/dist, node_modules symlinked,
  package.json verified SAME as main). All 5 edits re-applied onto fresh main
  files; diff scope verified = only the edits.
- tsc --noEmit: 0 errors. Vite build --base ./ : PASS (JS index-DoJwoJPj.js).
- After renders (390x844, file:// + device metrics, button clicks only):
  menu probe --menu-font/--dialogue-font = Trebuchet stack, labels weight 700,
  shadow white 2px 2px; dialogue probe (PROF_INTRO_1, after 5s typewriter wait)
  Trebuchet, shadow rgba(0,0,0,0.6) 0px 2px 0px, 14px.
- Finding during verification: --menu-text-shadow was 'none' by default
  (index.css + menuCustom default false), so the DialogueBox fallback never
  fired. Fix: DEFAULT_MENU_CUSTOM textShadow false -> true (6th file,
  menuCustom.ts) — toggle still lets any player turn it OFF; saved settings
  keep their stored value. Rebuilt (JS index-CKpYIZLx.js), re-verified.
- Before renders built from a reverted tree (fresh main files, JS
  index-Ba_E8UqR.js): menu Yagiza/shadow none; dialogue 01 Digitall/shadow
  none/14px — the unreadable state, confirmed by probe.
- Proofs saved (dated, never overwrite shown versions):
  ui-art/font-fix-proof-20261026/ menu-before-yagiza, menu-after-pokemon-base,
  dialogue-before-digitall, dialogue-after-pokemon-base (all 20261026).

## Segment 3 — PR #171 opened, then rebased after PR #170 (2026-10-26 ~12:05 CDT)
- Branch feature/font-readability-pokemon-base-1 from main 98289c57; 6 files
  uploaded via Contents API, all SHAs verified against local git blob SHAs.
  PR #171 opened: https://github.com/mhvnsnt/Mochiichao-Diamond-Version-2d-fresh-start/pull/171
- First gate: mergeable False/dirty — main had moved: PR #170 (perfect-menu
  rebuild) merged (main ffa0a474), changing ONLY IntroSequence.tsx among my
  6 files. The rebuild already delivers the proof font + halo on the locked
  menu (lockedV32Menu.panelLabel: Trebuchet MS/Arial, weight 800, 8-way white
  halo 2px on CONTINUE/SETTINGS, 1px sublabels, NEW GAME/BACK TO TITLE plain).
  My drafted IntroSequence shadows would have doubled the halo and haloed
  the plain labels — DROPPED, not merged over.
- Rebase: IntroSequence on the branch reverted to post-#170 main (blob
  4a7578a5ea49a1d7c7fd7de2c15f8609927beb5f, verified equal to main blob;
  main head still ffa0a474). Other 5 files unchanged.
- Re-verified from rebased tree (font-fix-tree2, tsc 0 errors, vite PASS,
  390x844): --menu-font/--dialogue-font = Trebuchet stack; panel labels
  Trebuchet MS/Arial weight 700 computed, SETTINGS 8-way white 2px halo,
  NEW GAME/BACK TO TITLE plain — rebuild behavior unbroken. Proof:
  ui-art/font-fix-proof-20261026/menu-after-rebase-perfect-menu-20261026.png
- PR body corrected (IntroSequence section rewritten, file count corrected).
- Final gate: mergeable True, state clean. Files view still lists 6 files
  because GitHub compares against the PR's original base; the IntroSequence
  entry is #170's own diff, and the merge result for that file is exactly
  main's version (blob-verified). Effective change: 5 files, 0 file deletions.
- NOT merged here: deliverable was a gate-checked PR; merge + publish are the
  parent's call. Saved-settings caveat stands: a browser that already saved
  Yagiza/Digitall keeps its pick until one tap on POKEMON BASE DEFAULT or
  RESET FONTS.
