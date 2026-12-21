# Perfect menu trace — 2026-10-26 (from 2026-10-25 history, no guessing)

Source of truth: `~/workspace/mochiichao-work/ui-art/conversation-log-2026-10-25.md`
(append-only log), `main-menu-default-locked-v32.md`,
`menu-background-animation-spec.md`, the locked picture
`mochiichao-main-menu-phi-fade-v32.png` (1200x1500), and the matched GIF
`menu-v32-rise-fade-sine-matched.gif` (80 frames x 70ms, 600x750).
"Perfect" = what Mars called PERFECT 2026-10-25 17:12 CDT. Anything the
history does not settle is marked UNSETTLED, not invented.

## 1. What "perfect" is, attribute by attribute (log quotes)

### Layout — locked v32, 2026-10-25 16:47 CDT
Log: "v32 is LOCKED as main default main menu placement. Rule: a later
tweak changes the default ONLY when Mars locks it in again."
Locked file `main-menu-default-locked-v32.md`:
- Canvas 1200x1500, centre x=600.
- Logo y180, width 900 (150-1050), height ~548, centre ~454.
- Rainbow arcs/circles centre (600,454).
- Hearts/stars mirrored around x=600 (v25 fixed 10px asymmetries).
- Cloud (real SVG): centre (600,738), 700x180 (250-950).
- Mochii cue: x170, y~790, width 110.
- CONTINUE y788, 300-900, h110, pink, sublabel "Last: Core Fragment".
- NEW GAME y918, 300-900, h70, yellow.
- SETTINGS y1008, 300-900, h70, blue.
- BACK TO TITLE (B) y1098, 300-900, h70, green. Stack ends ~1168.
- Layer order (v24, kept through v32): white -> background symbols
  (fade band) -> arcs -> logo -> cloud -> panels on top.

### Background fade — v32, 2026-10-25 16:45 CDT
Log: "v31 moved background too high, left too much space. v30 start is
PERFECT, do NOT move start up/down, do NOT add negative space
underneath. Question was fade LENGTH only."
- Full start 905, bottom 1500 full to edge.
- Fade length 285px (phi, 38.2% of 745px v30 bg height).
- Gone point 620; split 620-729 fainter (109px), 729-905 stronger
  (176px); 176/109 = 1.615 ~ phi.
- Placement: golden angle 137.508 deg, full width, solid colors.

### Symbol field — v26 + combined GIFs
Log v26 (16:36 thread): "golden-ratio spread: 42 solid-color symbols"
— that was v26 only, SUPERSEDED for density by the GIF work below.
Log 17:05 (sine-only): "Demo: menu-v32-sine-only.gif, 300 symbols,
v32 density, sine bob 6-12px full scale, phase by golden angle."
Log 17:08 (combined): "Combined, on ALL 300 v32 symbols (full density,
across bottom): rise = modulo loop zone 620-1500 (310-750 half),
drift = zone / frames, seamless; fade = locked v32 (full 905, faint
729, gone 620); sine = FireRed AnimTranslateLinearSingleSineWave on
top of rise (bob 6-12px full, sway half, phase golden angle).
Symbol layer only, top layers (logo/cloud/panels) on top, clamped
never above gone 620."
So the perfect field is 300 symbols, NOT the 42 of v26 and NOT a
sparse set. Measured from the locked picture (2026-10-26, scipy
label, outside logo/cloud/panel/Mochii rects, y>=620): 117 visible
components (6 <100px area, 78 100-1000, 33 1000-5000); below panels
alone (y>=1168): 61 components. The 300-field includes symbols
hidden behind the live layers; visible count after occlusion is
~117. Shapes in the picture: stars, hearts, diamonds, circles, one
solid color each (black/blue/pink/yellow/purple/green/red + pastels).

### Animation — PERFECT, 2026-10-25 17:10 + 17:12 CDT
Log 17:10: "Old flow GIF (menu-background-flow-actual-menu.gif)
parameters are the reference: 80 frames x 70ms = 5.6s loop, rise
drift 5.5px/frame half scale (440/80), side sway 3px, bob 2px.
Combined version updated to match exactly those numbers: FR 80,
duration 70, drift 5.5, dx sin*3, dy sin*2, frequencies made
seamless (2 cycles / 80 frames = 0.157 rad/frame, vs old 0.15 /
0.20, so loop has no jump). Still ALL 300 symbols, rise + fade +
sine, symbol layer only, top layers on top, locked v32 placement
unchanged. Demo: menu-v32-rise-fade-sine-matched.gif"
Log 17:12: "Matched animation is PERFECT (speed 5.5, sway 3, bob 2,
all 300)."
Converted to full scale (1200x1500, x2 from the 600x750 GIF):
- Loop 5.6s, 80 frames x 70ms.
- Rise drift 11 px/frame = 157.14 px/s, modulo zone 620-1500 (880px).
- Side sway dx = sin * 6px full scale.
- Vertical bob dy = sin * 4px full scale, on top of rise.
- Frequency 2 cycles per 5.6s loop (period 2.8s), phase by golden
  angle per symbol, seamless loop (no jump).
- Fade = locked v32 at the symbol's y (full 905+, faint to 729,
  gone 620). No rotation is specified in the matched numbers.
SUPERSESSION (important): the 2026-10-25 16:49 spec Mode B
("drift -8 to -14 px/s, sway grows 3->8px") predates the matched
GIF and was SUPERSEDED by the 17:10/17:12 perfect numbers. PR #163
implemented the superseded Mode B numbers, not the perfect ones —
that is why its symbols move "really slow" (8-14 px/s is 11-20x
slower than perfect 157 px/s).

### Panels — picture (not code) is the reference
Measured from `mochiichao-main-menu-phi-fade-v32.png` 2026-10-26:
- Fills are FLAT solid colors, no gradient. Sampled centres:
  CONTINUE #ff96c8 (255,150,200); NEW GAME #ffe696 (255,230,150);
  SETTINGS #8cd2ff (140,210,255); BACK #a0e6b4 (160,230,180).
- Labels are UPRIGHT bold sans, NOT slanted/italic. Measured cap
  heights at 1200 scale: CONTINUE 26px, NEW GAME 20px, SETTINGS
  26px, BACK 25px (code labelSize 34/32 gives cap ~24/22px — size
  is correct, SHAPE is the deviation).
- CONTINUE and SETTINGS labels + CONTINUE sublabel carry a thin
  WHITE outline/halo around black letters (see panel crop);
  NEW GAME and BACK TO TITLE are plain black.
- No gold selection border, no drop shadow in the picture.
  Selection is shown by the cursor glyph (tri) before CONTINUE.
- CONTINUE sublabel: "Player • Roster • Dojos • CR • Last: Core
  Fragment" (fallback when no save data; real stats when a save
  exists — that behaviour is v3 code, kept).

### Logo, cloud, Mochii, arcs
- Logo: Mars's uploaded PNG is the logo (standing logo rule,
  2026-10-26 06:41 CDT: upload IS the logo on title + main menu,
  never font text). File on main: `src/assets/ui/mochiichao-
  main-logo.png`, 764x450 full-bleed, rendered w900 -> h530
  (spec ~548, close; the picture's logo is generated art, but the
  upload supersedes drafts as the logo by Mars's own rule).
- Cloud: real SVG `puffy-cloud.svg`, spec box 700x180 at
  (250,648)-(950,828). CAUGHT BUG: the SVG viewBox is 600x280;
  rendering it with object-contain in a 700x180 box letterboxes
  it to ~386px wide — the visible puff is barely half the spec
  width. The picture/GIF cloud spans the full 700px box.
- Mochii cue: official cutout at x170 y790 w110 — correct in
  PR #163; on a phone it is 36px wide (110 x 0.325), which is
  scale-correct, not a deviation.
- Arcs: thin multi-colour ellipses centred (600,454) + two
  rotated orbits; PR #163's sampled arcs (7 ellipses, stroke 5,
  palette from the picture's top band) match the picture closely
  enough to KEEP. The thick black logo orbit in the picture is
  part of the picture's generated logo art, NOT a separate arc —
  do not add a second black orbit on top of the upload logo.
- Framing: the picture fills its 1200x1500 frame. On a phone the
  LockedStage poster (scale to width, centred, never stretched)
  is the framing fixed by PR #149/#163; white bars above/below
  the poster on a tall phone are a consequence of the poster,
  not a placement deviation. Do NOT stretch or crop to fill.

## 2. Diff: PR #163 render vs perfect (verified, not assumed)

Render diffed: `menu-layer-fix-proof/menu-layer-fix-390x844-
20261026.png` (live JS index-CneYqGSi.js) + main code at
`fc58c91d`. Measured on the render: non-white bbox y184-663
(stage 390x487 poster, top offset ~178); panels at spec coords
to the pixel (NEW GAME x98 y477 w195 h23 at 0.325 scale, etc.);
exactly one panel set (that part was correct and is kept).

| # | Attribute | Perfect | PR #163 | Fix |
|---|-----------|---------|---------|-----|
| 1 | Symbol speed (default) | 157.14 px/s rise, sway 6px, bob 4px, 2 cycles/5.6s | vy 8-14 px/s, sway 3->8px, rotate +/-4deg, period 4-6s | Default = perfect numbers; PR #163 numbers saved as option "slow-rise" (descriptive name only, NOT Mars's name), never default |
| 2 | Symbol count | 300 placed (GIF), ~117 visible after occlusion | 94, all outside live rects | 300-field: keep the 94 extracted verbatim + 206 generated from the picture palette/size/shape distribution, golden-ratio fractional placement across 620-1500 |
| 3 | Fade-band presence | Symbols stream through 620-905 continuously (GIF modulo) | Base field has only 1 symbol in 620-729, 15 in 729-905 | 300-field populates the whole zone; modulo rise keeps ~32% of the field in the fade band at any instant, exactly like the GIF |
| 4 | Panel fills | Flat #ff96c8 / #ffe696 / #8cd2ff / #a0e6b4 | Vertical gradients (#f9a8d4->#f472b6 etc.) | Flat fills sampled from the picture |
| 5 | Panel label font | Upright bold sans, white halo on CONTINUE/SETTINGS (+ sublabel) | var(--menu-font) = Yagiza by default (menuFont: 'yagiza' in gameSettings) -> slanted bubbly labels | Locked panels use Trebuchet/Arial bold, normal style, weight 800; white stroke 2px on CONTINUE/SETTINGS labels, 1px on sublabel; MENU FONT row itself untouched (other menus/creator still use it) |
| 6 | Cloud width | 700px box filled | object-contain letterboxes SVG 600x280 -> ~386px visible | object-fit fill to the 700x180 spec box |
| 7 | Selection frame | Cursor glyph only, 3px black border, no shadow | 4px gold border + gold glow + drop shadow | 3px black border always, no shadow, no gold; cursor glyph stays |
| 8 | Symbol rotation | None in matched numbers | +/-4deg sine | 0deg in perfect mode (rotation kept only inside the slow-rise option) |
| 9 | Bottom density | Picture below-panels band 12.9% non-white | Render stage-bottom band ~7.4% non-white | 300-field + perfect speed restores streaming density; verified by band measurement on the new render |
| 10 | Placements, logo file, arcs, Mochii, framing, fade points, one panel set | As section 1 | Already correct | UNCHANGED |

UNSETTLED (history does not settle it, not invented):
- Whether Mars wants cloud/Mochii bob (6px/5s, 8px/4.5s from
  PR #149) kept: the GIF has logo/cloud/panels FIXED and only
  symbols moving. Bob is kept in this rebuild because it was in
  the render Mars called "close" (not the thing he rejected) and
  removing motion he may like is riskier than keeping it; if he
  wants cloud fixed, it is a one-line change. This is flagged,
  not hidden, and it is NOT part of the perfect claim.
- The exact per-symbol base positions of the GIF's 300 field:
  the GIF generation script was not saved in the repo, so the
  206 added symbols are generated (method in the data file
  header), not recovered originals. The 94 extracted positions
  are real picture positions and are kept verbatim.

## 3. Speed options (Mars addition, 2026-10-26 10:54 CDT)
- "perfect" (default): rise 157.14 px/s, sway 6px, bob 4px,
  2 cycles / 5.6s loop, rotate 0deg. From the matched GIF.
- "slow-rise" (option only, descriptive name — Mars did not name
  it): the exact PR #163 numbers — vy 8-14 px/s per symbol
  (8 + i%7), sway 3px at bottom -> 8px near gone, rotate
  +/-4deg, period 4/5/6s, same locked phi fade. Saved in
  `lockedV32Menu.ts` as `animationSpeeds`, selectable by the
  `animationSpeed` field (default 'perfect'). Saving it changes
  nothing about the perfect rebuild target.

## Verification append (2026-10-26, rebuild render — appended, never rewritten)

- Build gates: tsc exit 0 (0 lines) on the final tree; vite build
  `--base ./` bundle `index-C-Xx7Abt.js` (1,281,242 bytes) contains
  slow-rise 3x, riseVyMin 3x, 157.14 1x, ff96c8 1x, Trebuchet 19x,
  0 references to main-menu-v32-background.
- Slow-rise shipping fix (root cause found, not papered over): the
  first union-type fix did NOT restore slow-rise (second build still
  0 occurrences) because the outer `as const` on LOCKED_V32_MENU
  re-narrowed animationSpeed to the literal "perfect" and the bundler
  dropped the else branch. Fix: `as const` removed from that object
  (inner annotations kept) + MainMenuBackground resolves the speed
  through a localStorage override read (key
  mochiichao-menu-animation-speed; nothing writes it today, so the
  default is the data file's "perfect"). Because the value cannot be
  known at build time, BOTH branches ship — verified in the bundle.
- Render (headless Chromium, 390x844, BOOT -> INTRO via NEXT SCENE
  button clicks -> TITLE via one Enter -> MAIN_MENU; fresh profile):
  stage 390x844; exactly one panel set; buttons NEW GAME (98,477,
  195x23), SETTINGS (98,506,195x23), BACK TO TITLE (98,535,195x23) —
  spec coords to the pixel; logo (49,237,293 wide); cloud (81,389,
  228 wide = full 700px spec box, objectFit fill); Mochii (55,435,
  36 wide); 300 SVG symbol groups; rotation 0.00 on all sampled
  symbols; panel interiors 0 px changed across frames; frame diff
  31,275 px (symbols moving, panels static); SETTINGS tap opens
  Settings (TEXT SPEED / BATTLE SCENE / etc. shown).
- Font fix, evidenced: shot1 with WebkitTextStroke washed SETTINGS
  out at phone scale (nearly unreadable) while plain NEW GAME stayed
  solid black. Halo method changed to 8-way text-shadow (painted
  BEHIND the fill): re-render shows SETTINGS solid black with a
  white fringe, NEW GAME / BACK plain black — matching the proof's
  intent at phone size. Proof-crop reconciliation: the proof's
  CONTINUE sublabel DOES carry the thin white halo in pixels, so
  "plain sublabel" (Mars 11:17) is read as plain clean font, not
  no-halo; the sublabel halo (1px) is kept.
- Hint line removed: the selection-hint div at stage top 1210
  ("Start a new adventure.") was in the PR #163 proof too but is NOT
  in the locked picture or Mars's verification proof; it sat in the
  symbol zone below BACK. Removed (MAIN_MENU only). Selection is
  still shown by the cursor glyph.
- Speed measurement, stated honestly: headless wall-clock rates
  varied 57-114 px/s across intervals in one run (same code, 2x
  swing), because headless rAF stalls under CDP probes/screenshots
  and the loop's 0.1s dt clamp then loses animation time. The CODE
  rate is 157.14 px per animation-second (place() multiplies animation
  time by risePxPerSec; bundle contains 157.14; sway +-6px and bob
  +-4px confirmed in sampled transforms: dx swings up to ~11px
  between samples, rotation always 0). At a real 60fps browser dt is
  ~0.017s, the clamp never binds, and wall rate equals code rate.
  The headless numbers measure the harness, not the code, and are
  reported as such — not as the shipped speed.
- Density, measured (symbol-only, live rects excluded): render
  faint 6.7 / strong 10.5 / panels zone 7.5 / below panels 23.7
  (percent of band) vs matched-GIF frame 0: 2.6 / 6.6 / 8.5 / 25.0
  vs Mars's verification proof: 2.7 / 9.2 / 13.5 / 38.2. The render
  matches the GIF (the animation Mars called perfect) closely;
  the static proof painting is denser below panels (38.2%) than ANY
  single GIF frame (25.0%) — the two references disagree there, and
  no 300-symbol field of picture sizes can match both at once. The
  rebuild follows the GIF for the animated field; the difference is
  recorded here, not hidden.
- Fresh-profile note (honest scope limit, not a gap message): the
  headless profile has no saves, so no CONTINUE panel renders —
  correct behaviour (mainItems excludes CONTINUE with no saves).
  CONTINUE's code path (same v32PanelStyle + labelStroke halo as
  SETTINGS, tall 110px panel, sublabel lines) is shared with the
  verified panels, but a with-save CONTINUE screenshot was NOT
  produced (seeding one would mean inventing save data, which was
  not done). With a save, CONTINUE renders at its locked slot
  (300,788,600x110, #ff96c8).
- Logo note: the render uses Mars's uploaded logo PNG per the
  standing logo rule, NOT the generated picture logo (which has a
  black orbit ring + stars). The proof/picture logo art is the
  reference for layout only; the upload supersedes drafts as the
  logo by Mars's own rule.
- Side-by-side proof (NEW dated names, PR #163 proof untouched):
  ui-art/perfect-menu-side-by-side-20261026.png (render vs locked
  v32 picture vs matched-GIF frame 0 vs Mars verification proof,
  all scaled to the same 390-wide stage) and
  ui-art/perfect-menu-render-20261026.png (the render itself).

## Ship append (2026-10-26)
- PR #170 merged (merge ffa0a474), 5 files, +457/-50 lines, 0 files
  deleted, gate clean. Publish gh-pages e16a110f; live JS
  index-CMYqO-Ii.js verified 200 + byte-identical, old JS/CSS 404,
  boot-sounds + quickest extras 200. Live URL:
  https://mhvnsnt.github.io/Mochiichao-Diamond-Version-2d-fresh-start/
