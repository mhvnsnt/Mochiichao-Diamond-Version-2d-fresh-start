# Title black-screen investigation — post-intro black screen, UNVERIFIED observation

Read-only investigation, 2026-10-25/26. No repo file edited, no PR opened, no Pages
build touched. Work clones fresh-start / v53-clone / pages-build/main-clone were NOT
touched; all code was read via the GitHub API (read-only).

Status of the observation: UNVERIFIED, NOT a proven bug. It was reported from a browser
session (not retested after the stop instruction): a Space press from intro Scene 3/4
allegedly skipped the intro but landed on a FULLY BLACK screen with no interactive
elements and no text; Enter and ArrowDown changed nothing; a later reload returned to
the boot screen. This report finds, from code, what SHOULD render, and what could
plausibly render black. It does NOT claim a game bug — see §5 for the evidence that
would be needed.

## Builds checked

- Playtested build: Pages from main `22e526ac` (PR #56, v5.3).
- Latest main at investigation time: `73b32a66e8fb5254195867a425776c494ca9fd41`
  ("Merge pull request #87 … creature-mode-pass4").
- `src/components/IntroSequence.tsx` is BYTE-IDENTICAL between `22e526ac` and
  `73b32a66` (677 lines, 35,313 bytes in both). Every IntroSequence finding below
  therefore applies exactly to the playtested build.

## 0. Scene-numbering discrepancy in the observation itself — read first

Displayed "SCENE 3 / 4" is index 2, "WORLD PAN + CREATURE CLOSE-UPS"
(`IntroSequence.tsx` scenes array, INTRO render). A SINGLE Space (keydown only)
from displayed SCENE 3/4 should go to displayed SCENE 4/4 ("CREATURE FIGHT BEAT",
button "TO TITLE ►") — it should NOT reach TITLE at all, let alone a black screen.
A single Space from displayed SCENE 4/4 (index 3) should go to TITLE.
A single mouse CLICK from displayed SCENE 4/4 goes further by the known
double-advance quirk: mousedown → TITLE, then click → TITLE fade → MAIN_MENU
after 350 ms. So the observation as literally worded ("one Space from Scene 3/4
skipped the intro to black") contradicts the code twice over: wrong destination
for that scene, and a black textless screen matches no IntroSequence phase.
Either the press count / displayed scene in the report is imprecise, or the screen
seen was not a live IntroSequence phase at all. That is why §5's manual
re-verification must record the exact displayed scene and the exact key/click
count before anything is called a bug.

## 1. TITLE phase: what it renders, and the TITLE → MAIN_MENU step

`src/components/IntroSequence.tsx`, TITLE render (the `if (phase === "TITLE")` block):

- NOT `TitleScene.tsx` as a full screen. TITLE is rendered inside IntroSequence
  itself: root `game-screen bg-[#050810]`, an external stardust pattern div
  (`https://transparenttextures.com/patterns/stardust.png`, opacity 20%), a
  teal gradient band, a CSS shine sweep, and a centred column containing:
  - "MOCHIICHAO" (white, large) + "✦ DIAMOND VERSION ✦" (teal),
  - "FEATURED: <creature> [#dex]" + vibe line + "Title creature art: clean
    cutout wired (10/10)",
  - a Pixi figure strip (see §3) — Yogiferno via `YogifernoTitleWalk`, all
    other pool creatures via `TitleCreatureFigure` → `TitleScene` (180 px tall),
  - blinking "PRESS ANY KEY",
  - the M Heavensent Studios logo image + "M HEAVENSENT STUDIOS · TITLE
    COPYRIGHT SLOT" + "Title background scene art: GAP — original art needed ·
    Title music: GAP".
- TITLE → MAIN_MENU (`advanceIntro()`, ~lines 198-210): if phase is TITLE and
  `titleFading` is false, set `titleFading` true, which renders a WHITE
  full-screen overlay (`absolute inset-0 bg-white z-50`), then a 350 ms
  `setTimeout` sets `titleFading` false and phase MAIN_MENU. A stuck fade would
  therefore be WHITE, not black, and a 350 ms timer cannot strand the screen
  unless the tab's timers are throttled (background tab) — and even then the
  overlay is white, and the underlying TITLE text is still in the DOM.
- TITLE has no asset wait and no GAP gate: the GAP lines are static text, the
  logo image has `onError` hiding it, and no code awaits an audio file. A
  missing title/intro audio file (Boot B + press-start M3 still unwired, held
  pending Title Music v2) cannot blacken TITLE.
- TITLE's own throw candidates are all guarded: `pickRotation()` always
  returns a pool entry (fallback first entry); the TITLE effect's
  `setTitleCreature` re-pick excludes at most 2 of 10 names; `TitleCreatureFigure`
  returns `null` for an unknown name (figure strip empty, text remains);
  `primaryCardForCreature()` returning null falls back to biome `'snow'`.
  No TITLE code path found returns null/empty for the whole screen, and the
  final `return null` in IntroSequence is unreachable for any phase this flow
  sets (BOOT, INTRO, TITLE, SETTINGS, MAIN_MENU, SAVE_SLOTS, PROF_INTRO_1/2,
  GENDER_SELECT, NAME_ENTRY, RIVAL_NAME are all handled).

## 2. App.tsx flow after introCompleted — and why the black screen is NOT the world

`src/App.tsx` (67 lines):

- While `!introCompleted`, App renders ONLY `<IntroSequence />`
  (lines 26-35). `introCompleted` is set ONLY by `completeIntro()` /
  `onEnterWorld()`, which IntroSequence calls from PROF_INTRO_2 completion
  (new game) or SAVE_SLOTS load — NOT from TITLE → MAIN_MENU.
- So a black screen immediately after the intro movie CANNOT be the
  overworld/WorldEngine: the player has not passed TITLE → MAIN_MENU →
  SAVE_SLOTS → (new-game Prof intro / load) yet. It must be TITLE itself,
  MAIN_MENU itself, a crashed/unmounted React tree (§4), or a browser
  capture/load failure (§5).
- MAIN_MENU render (`if (phase === "MAIN_MENU")`): same `#050810` background
  + stardust pattern + gradient, header "MOCHIICHAO / ✦ DIAMOND VERSION ✦",
  then separate StdWindow framed windows — CONTINUE (tall, with latest-save
  stats: player, caught, team, dojos, CR, map, saved time) IF any save exists,
  else NEW GAME + SETTINGS; plus "◄ BACK TO TITLE (B)" and a help line.
  Its key handler (registered only in MAIN_MENU) moves selection on
  ArrowUp/ArrowDown and activates on Enter/Space; Escape/B returns to TITLE.
- MAIN_MENU's slot data comes from an effect: on entering MAIN_MENU,
  `setSlots(getSlotSummaries())` (`src/lib/saveSystem.ts`). That function
  reads `mochii_saves_1/2/3` from localStorage and, for each non-empty slot,
  returns `player: latest.data.playerName || "Netrunner"`,
  `map: latest.data.currentMap`, `hms: latest.data.badges.length`.
  This is the ONE unguarded spot on the TITLE → MAIN_MENU path: if a slot's
  latest saved entry has `data` null/undefined, or a `data` object with no
  `badges` array, `latest.data.badges.length` (or `.playerName`) THROWS
  inside the effect. A normal save made by this game carries `badges: []`
  from the store's initial state (`src/store/gameStore.ts:86`), so this
  throw needs a malformed/foreign/older save in that browser profile's
  localStorage — possible, but NOT verified, and not something code alone
  can confirm. See §5 for the check.

## 3. TitleScene.tsx: canvas, assets, and why Pixi/asset failure cannot give a textless black screen

- `TitleScene` is NOT a standalone title screen in this flow. It is used
  ONLY inside TITLE, via `TitleCreatureFigure` (9 pool creatures) and
  `YogifernoTitleWalk` (Yogiferno), as a `w-full h-[180px]` canvas strip
  under the FEATURED line. (A GitHub code-search for "TitleScene" returned
  0 hits, but that search result is unreliable — the imports in
  `TitleCreatureFigure.tsx` and `YogifernoTitleWalk.tsx` prove the wiring.)
- Canvas: PixiJS v8 `Application`, `backgroundAlpha: 0` (transparent —
  the `#050810` page background shows through, it is not a black canvas),
  `resizeTo: host`. Layers: painted biome background (bundled imports in
  `src/lib/titleBiomes.ts`, one per biome) with a Pixi-drawn sky/ground
  fallback, figure sprite, foreground frame, weather/particles, card
  effect, action burst, plus a Platinum entry overlay that fades from
  black over 48 frames (~0.8 s) at scene start — i.e. the strip starts
  dark and fades in, it does not stay black.
- Failure handling: painted-background load is in try/catch (falls back to
  drawn sky/ground, comment: "never a blank"); figure load is in try/catch
  (`figure = null`, "scene still renders, caption labels the gap"); the
  water DisplacementFilter is in try/catch. The one uncaught path is
  `app.init(...).then(...)` with no `.catch`: if Pixi init itself rejected
  (e.g. no WebGL in a headless capture), the canvas would simply never be
  appended — but ALL the TITLE DOM text (MOCHIICHAO, FEATURED, PRESS ANY
  KEY, copyright slot) is plain React DOM outside the canvas and would
  still render. Pixi failure alone therefore CANNOT produce a fully black,
  textless screen.
- Pages base path: bundled images/JS/CSS are hashed Vite assets. If the JS
  bundle or CSS 404'd on the project Pages path, NOTHING would render from
  the start — but boot and intro DID render in this session, so a bundle
  404 is ruled out for this observation. The external stardust pattern
  failing only removes a faint pattern; Google Fonts failing only changes
  the font. Neither removes DOM text.
- Conditional render returning null/empty for a fresh profile: none found.
  TITLE does not branch on saves at all (MAIN_MENU does, and a fresh
  profile there still renders NEW GAME + SETTINGS windows). No
  `prefers-reduced-motion` path blanks TITLE either (TitleScene's reduced
  path only zeroes overlays inside the strip).

## 4. The one code mechanism that DOES look exactly like "fully black, no text, dead keys"

`src/index.css:138-142`: `html, body, #root { background: #050810; }`, and
`.game-screen` is also `#050810` (with `color: #fff`). If the React tree
unmounts (a render/effect throw with no error boundary — none exists in
`src/main.tsx` or `src/App.tsx`), the page is an empty `#root` on a
`#050810` body: visually a fully black screen, no text, no interactive
elements, and Enter/ArrowDown doing nothing — exactly the reported
observation. That is a mechanism, not a diagnosis: it needs a throw, and
the only concrete throw candidate found on this path is the
`getSlotSummaries()` malformed-save case in §2 (which additionally
requires that a second input actually reached MAIN_MENU — a single Space
from displayed SCENE 3/4 does not). A startup throw is RULED OUT for this
session, because boot and intro rendered (so `main.tsx`'s settings/font
code and the bundle were alive).

## 5. Ranking, and what would distinguish browser-capture failure from a game render

Ranked by code evidence:

1. **Browser capture / page-load failure — most plausible.** Every
   automated action in this browser session's history reported "not
   started (browser_error)" / connection-control failure, i.e. inputs
   repeatedly never reached the page. A stale/blank capture of a page
   still loading its bundle (body `#050810` before React paints), or of
   a backgrounded/throttled tab, looks exactly like the reported black
   screen, and "a later reload returned to the boot screen" fits a
   load-state capture, not a game state. Dead Enter/ArrowDown is also
   expected here: in EVERY IntroSequence phase, any key advances
   (window keydown handler, key ignored) — a screen where Enter AND
   ArrowDown both do nothing is not any IntroSequence phase; it is a
   page whose JS is not running, a crashed tree, or a stale capture.
2. **React unmount via a MAIN_MENU save-summary throw — plausible but
   conditional and unverified.** Requires (a) a second input reaching
   MAIN_MENU, and (b) a malformed save in that profile's localStorage
   (`mochii_saves_*` entry with missing `data` or missing `badges`).
   Neither is established by the observation.
3. **TITLE misread as black — weak.** TITLE's background IS near-black
   (`#050810`) and its pattern is external, so a poor/low-contrast
   capture could look dark — but the white MOCHIICHAO / PRESS ANY KEY /
   FEATURED DOM text should survive any such capture. It does not
   explain dead keys.
4. **Pixi canvas or asset 404 — ruled out as sole cause.** Canvas is a
   180 px strip with transparent background and guarded loads; DOM text
   is independent of it. Bundle 404 is ruled out because boot/intro
   rendered.

Evidence that would distinguish them (capture BEFORE any reload — a reload
destroys the evidence):

- Live DOM: does `#root` contain any text ("MOCHIICHAO", "PRESS ANY KEY",
  "CONTINUE")? Text present = capture/rendering artefact, not a blank
  game state. Empty `#root` = unmounted tree or bundle not executed.
- Live console: a React error naming `getSlotSummaries` / `badges` /
  `playerName` points at cause 2; a Pixi/WebGL error with DOM text
  present points at cause 4 (strip only); no errors + empty DOM points
  at cause 1.
- Network: JS/CSS 200 vs 404; stardust/fonts failures are cosmetic only.
- localStorage: `mochii_saves_1/2/3` — does any latest entry lack
  `data.badges` (array)? If all have badges, cause 2 is ruled out.
- The white fade: a TITLE → MAIN_MENU transition shows a WHITE overlay
  for 350 ms. A capture showing white at any point proves the transition
  ran; a capture showing only black with dead keys proves it did not
  reach a live phase.

## Expected sequence (what SHOULD appear)

Displayed SCENE 3/4 (WORLD PAN + CREATURE CLOSE-UPS, "NEXT SCENE ►")
→ one key/click → displayed SCENE 4/4 (CREATURE FIGHT BEAT, "TO TITLE ►")
→ one KEY → TITLE (MOCHIICHAO, ✦ DIAMOND VERSION ✦, FEATURED creature +
vibe + Pixi figure strip, blinking PRESS ANY KEY, M Heavensent logo,
TITLE COPYRIGHT SLOT, GAP line)
→ one KEY → white fade 350 ms → MAIN_MENU (CONTINUE tall if saves exist,
else NEW GAME + SETTINGS windows, BACK TO TITLE, help line)
→ Enter/Space on CONTINUE → SAVE_SLOTS; Enter/Space on NEW GAME →
SAVE_SLOTS (with overwrite confirm if saves exist).
Note: one mouse CLICK from SCENE 4/4 skips the visible TITLE step by the
double-advance quirk (mousedown → TITLE, click → fade → MAIN_MENU), so
manual verification must state key vs click, or the expected screen
will be misjudged by one step.

## Smallest verification step (manual, no code change)

From the tab left open on displayed SCENE 3/4, WITHOUT reloading first:
1. Press ONE key. Expect SCENE 4/4 (CREATURE FIGHT BEAT). Record the
   exact displayed scene text.
2. Press ONE key. Expect TITLE with MOCHIICHAO + PRESS ANY KEY visible.
   If the screen is textless black HERE, capture (before reloading):
   DOM text of `#root`, console errors, network JS/CSS status, and
   localStorage `mochii_saves_1/2/3` (badges present?).
3. Press ONE key. Expect a brief WHITE fade, then MAIN_MENU windows.
   ArrowDown must visibly move the selection; Enter must activate.
4. Only if steps 1-3 reproduce a textless black screen with dead keys
   AND the console/DOM evidence shows an empty `#root` with a React
   error (not a stale capture) should this be called a game bug — and
   then the fix belongs in the MAIN_MENU save-summary path (guard
   `badges`/`data`) and/or an error boundary, as a gate-checked PR.
   Do NOT code that fix from this report alone.
