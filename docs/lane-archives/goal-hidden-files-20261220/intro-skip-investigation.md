# Intro-skip investigation — why the intro movie blocks automated playtests

Read-only investigation, 2026-10-25. No repo file was edited, no PR opened, no Pages build touched.
Work clones fresh-start / v53-clone / pages-build/main-clone were NOT touched; all code was read
via the GitHub API (read-only).

## Builds checked

- Playtested build: Pages from main `22e526ac` (PR #56, v5.3).
- Latest main at investigation time: `a26a1968` ("Merge pull request #85 … Title card water ripple batch 4").
- `src/components/IntroSequence.tsx` is BYTE-IDENTICAL between `22e526ac` and `a26a1968`
  (677 lines in both, empty diff). Every finding below therefore applies exactly to the
  playtested build, not just to latest main.

## Where the intro lives

- `src/App.tsx:26-35` — if `!introCompleted`, App renders ONLY `<IntroSequence … />`.
  No other view, no MochiiMind toggle, no competing intro is mounted during BOOT/INTRO/TITLE.
- `src/components/IntroSequence.tsx` — the whole BOOT → INTRO → TITLE → MAIN_MENU flow.
  The playtest screenshots match this file exactly (SCENE x/4, StdWindow panel, NEXT SCENE ►,
  GAP lines). `src/components/game/TitleScene.tsx` is a separate title-scene component and is
  NOT the intro movie that blocked the playtests.
- `src/components/game/StdWindow.tsx` — plain `<div>`, no `pointer-events: none`, no overlay,
  and in the INTRO render it is given NO onClick. It cannot swallow clicks.

## 1. What advances the intro (exact citations, IntroSequence.tsx)

State (lines ~101-107): `phase` starts `"BOOT"`, `introScene` starts `0`, `titleFading` starts `false`.

`advanceIntro()` (lines ~198-210):
- `phase === "BOOT"` → `setPhase("INTRO")`
- `phase === "INTRO"` → if `introScene < 3`, `setIntroScene(s => s + 1)`, else `setPhase("TITLE")`
- `phase === "TITLE" && !titleFading` → `setTitleFading(true)`, then after 350 ms
  `setPhase("MAIN_MENU")`.

Input handler effect (lines ~218-227):
- Active only while `phase` is `"BOOT"`, `"INTRO"`, or `"TITLE"`.
- Registers BOTH `window.addEventListener("keydown", handler)` and
  `window.addEventListener("mousedown", handler)`, where `handler = () => advanceIntro()`.
- Cleanup removes both listeners; the effect re-runs on `[phase, introScene, titleFading]`,
  so the closure always sees the current scene.
- The keydown handler ignores `e.key` entirely: ANY key advances (Space, Enter, Tab, letters —
  no key is filtered, no `preventDefault` that could matter here). There is NO focus
  requirement: the listener is on `window`, not on an input, not on a focused element.
- Any mousedown ANYWHERE on the page advances (the whole INTRO root div is `cursor-pointer`).
  Clicking the panel, the background, or empty space all count, not just the button.

NEXT SCENE button (lines ~270-275):
- A real `<button>`, label `NEXT SCENE ►` while `introScene < 3`, `TO TITLE ►` on the last scene.
- `onClick={(e) => { e.stopPropagation(); advanceIntro(); }}`.

Timer:
- BOOT auto-advances: effect on `phase === "BOOT"` sets a 2,500 ms timeout to `INTRO`
  (lines ~212-217). Boot cannot stick forever.
- INTRO has NO timer and NO auto-advance. The only interval in the file is an 800 ms pulse
  that toggles the prompt blink (`showPrompt`); it does not change scene or phase.
  So the intro movie genuinely requires input to leave INTRO — that is design, not a crash.

Scene list (lines ~254-257, index 0-3, displayed as SCENE 1-4):
0 = M HEAVENSENT STUDIOS, 1 = WORLD CLOSE-UP, 2 = WORLD PAN + CREATURE CLOSE-UPS,
3 = CREATURE FIGHT BEAT. First playtest stuck on displayed SCENE 2/4 (= index 1);
retry stuck on displayed SCENE 1/4 (= index 0). Both are ordinary INTRO states.

## 2. Could ANY KEY / NEXT SCENE do nothing? (code conditions)

Searched for: focus requirements, overlays, scene-state guards, boot gating, audio gating,
modals, disabled buttons, conditional listener registration. Findings:

- NO focus requirement. Window-level listeners fire for any keydown/mousedown regardless of
  which element has focus (there is no input element on the BOOT/INTRO screens at all).
- NO overlay intercepting clicks. No `pointer-events: none` layer, no modal, no z-index
  overlay above the INTRO root during INTRO. The only full-screen overlay in the file is
  the white title-fade div, and it renders only in TITLE phase while `titleFading` is true.
- NO scene-state guard that freezes advance. `advanceIntro` has no `if (introScene === x) return`,
  no "waiting for asset" branch, no disabled state on the button.
- NO boot gating of intro. BOOT auto-advances after 2.5 s AND any key/click advances it
  immediately; the playtests demonstrably got past BOOT (they saw INTRO scenes).
- NO audio GAP gating. See §4: GAP strings are plain rendered text, never read as a condition.
- NO modal swallowing keys. No other keydown handler is registered during BOOT/INTRO/TITLE
  (the MAIN_MENU key handler is registered only when `phase === "MAIN_MENU"`).
- Handler re-registration is safe: cleanup + re-register on every scene change means the
  handler cannot go stale after the first advance.

One REAL quirk (not a block, but real): DOUBLE-ADVANCE on a button click.
A click on NEXT SCENE fires `mousedown` first (window handler → advance #1) and then `click`
(button onClick → advance #2; `stopPropagation` on click cannot undo the mousedown that
already fired, and there is no window `click` listener to stop). So one button click moves
TWO scenes, not one — e.g. SCENE 1/4 → SCENE 3/4 in a single click, and from the last scene
a click goes TITLE and then, via the TITLE handler, toward MAIN_MENU. A key press advances
exactly one scene. This quirk makes the intro go FASTER under clicks, never slower, and it
cannot explain a stuck scene.

Touch-device note (unproven, not claimed as cause): a tap normally synthesises a
compatibility `mousedown` in mobile browsers, so taps should also advance. If some embedded
webview suppressed compatibility mouse events, a tap might not advance — but no evidence in
the playtest reports supports that, and the playtests were desktop, not touch.

## 3. Skip path that bypasses the intro entirely?

NONE exists in the code. Searched IntroSequence.tsx and App.tsx for: URL flags
(`searchParams`, `URLSearchParams`, query strings), settings flags, localStorage intro flags,
a "Skip intro" control, and a specific skip key. Results:
- No URL parameter is read anywhere in the intro flow.
- No settings flag skips BOOT/INTRO (Settings is only reachable from MAIN_MENU, which is
  AFTER the intro).
- `introCompleted` in App.tsx is a store flag set by `completeIntro()`, which is only called
  from IntroSequence's own `onComplete`/`onEnterWorld` paths (prof-intro / enter-world) —
  there is no external setter, no dev bypass, no stored "already seen intro" shortcut that a
  fresh browser profile would hit, and no way for a playtest URL to set it.
- The only "skip" in the file is per-scene advance itself ("ANY KEY SKIPS" = advance one
  scene, not jump to title) plus, later in the new-game flow, an `onEnterWorld()` path that
  skips the Prof intro and goes direct to overworld (line ~526) — that is AFTER the title/
  main-menu/new-game flow, not an intro-movie bypass.

Smallest fix proposal (PROPOSAL ONLY — do not code from this file; a coding PR must gate it):
1. Fix the double-advance: remove `advanceIntro()` from the button's onClick OR guard the
   window `mousedown` handler so a mousedown that lands on the button does not also fire
   (e.g. in the window handler, ignore events whose target is inside the NEXT SCENE button).
   Either change alone makes one click = one scene.
2. Add an explicit, always-visible "Skip intro ►" control in the INTRO render that calls
   `setPhase("TITLE")` directly (or `onComplete` path), separate from NEXT SCENE, so a
   playtest and a human both have one unambiguous skip target that does not depend on
   key/mousedown plumbing.
3. Add `pointerdown` alongside `mousedown` in the window handler (touch/pen inputs that do
   not synthesise mousedown would then advance), and optionally a `touchstart` fallback.
   Keep `keydown` as-is.
4. Optional, only if Mars wants it: auto-advance INTRO scenes on a timer (e.g. 5 s per scene)
   so the movie cannot strand a player whose input path is broken — but that changes the
   "ANY KEY SKIPS" design, so it needs Mars's word, not a silent addition.
None of 1-3 changes any scene text, art, music, or flow order; they only make the existing
advance inputs reliable and countable.

## 4. GAP labels: gates or labels only?

LABELS ONLY. Confirmed from code:
- BOOT render (lines ~230-248): "Boot sound: GAP — original sound needed · Press any key to skip"
  is a `<div>` of static text; the comment above it says "no file invented, no Pokemon chime
  copied". No audio element, no `await`, no file-existence check, no conditional render.
- INTRO render (lines ~254-275): each scene's `gap` string ("GAP: studio scene art — original
  art needed.", "GAP: intro scene art — original art needed.") is rendered as a `<p>` inside
  StdWindow; "Intro music: GAP — original music needed. Any key skips and stops the intro."
  is a static footer `<div>`. None of these strings is read back as a condition anywhere.
- TITLE render: "Title background scene art: GAP — original art needed · Title music: GAP" is
  likewise static text.
- Therefore: Boot B + press-start M3 wiring being still owed, and title/intro being held
  pending Title Music v2 approval, do NOT block the intro in code. When B/M3 are wired, the
  GAP text should be replaced by the real sound wiring; until then the labels are honest
  placeholders, not gates. A missing audio file cannot freeze a scene, because no code waits
  for one.

## Verdict

**Browser-tool failure — with evidence; NOT a proven game bug.** Evidence:
- Both playtests report every input action as "not started (browser_error)" /
  "browser connection-control failure" / "browser_control_check_failed", and the screen
  recovered to the SAME unchanged scene after each attempt. An action that never started
  never reached the page, so it cannot have been swallowed by game code.
- The code path those inputs would have hit is unconditionally advancing: window keydown
  (any key, no focus requirement) + window mousedown (anywhere) + a real button, with no
  guard, overlay, modal, timer wait, or audio/file gate in the way. A human key press or
  click on that page, in a working browser, advances the intro — that is what the code says,
  and the two stuck points (SCENE 2/4, then SCENE 1/4) are exactly what you get when zero
  inputs arrive.
- The one genuine code issue found (button double-advance) pushes the intro FORWARD, so it
  cannot explain a stuck scene, and it is worth fixing only so playtest step-counting is exact.
- The one genuine design gap is that INTRO has no timer, no explicit Skip control, and no
  URL/settings bypass — so if the input path itself is broken (as the browser tool's was),
  there is no second way through. That gap is why a tool failure looks exactly like a game
  freeze, and it is what the §3 proposal closes.

**What would flip this verdict:** if a HUMAN (Mars's takeover of the retry tab, or a phone
test) presses a key / taps NEXT SCENE on the live Pages build and the scene STILL does not
advance, that result is not explainable by the code above and the intro itself becomes the
prime suspect — re-investigate then with a live console/network capture, not from this
static read. Until such a manual result exists, do NOT claim the intro is buggy, and do NOT
claim the 7 v5.3 playtest steps passed or failed on game behaviour — they were never reached.
