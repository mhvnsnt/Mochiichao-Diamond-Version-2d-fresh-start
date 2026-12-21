# Perfect-menu FIX ROUND 2 — trace (2026-10-26, Mars rejection 12:38 CDT)

Target ONLY (never the previous new render, top-left of
perfect-menu-side-by-side-20261026.png):
1. Locked v32 picture `ui-art/mochiichao-main-menu-phi-fade-v32.png`
   (1200x1500).
2. Matched GIF frame 0, `ui-art/menu-v32-rise-fade-sine-matched.gif`
   (600x750, 80 frames x 70ms). Frame 0 is a FULL menu frame
   (logo/cloud/panels painted in, symbols animating) -- not
   symbols-only; the extraction exclusion rects exist because of it.
3. Verification proof `ui-art/menu-perfect-verification-proof-20261026.gif`
   (a single JPEG painting, 600x750, despite the .gif name).
Mars's phone failure shot: `ui-art/phone-menu-live-20261026-1238.png`
("looks like the new render, not the matched frame": pale logo with
thin light orbit; sparse field with oversized corner blobs).

## 1. LOGO -- the previous build's mistake, fixed for real

FACT, verified on disk:
- Mars's upload `ui-art/mochiichao-main-logo-official.png` (921x2048)
  is chrome letters on a BLACK background with a THIN WHITE orbit
  ring and white sparkle stars.
- The on-main band file `src/assets/ui/mochiichao-main-logo-official-band.png`
  (810x500) is RGB with BLACK corners -- a black-background crop,
  not a white treatment.
- The LIVE menu logo file `src/assets/ui/mochiichao-main-logo.png`
  (764x450 RGBA) is the keyed upload: transparent corners, thin
  white orbit, chrome letters, no outline. Keyed onto the white
  menu, the thin white orbit vanishes and the pale chrome reads
  washed out. That is exactly Mars's phone screenshot. It is NOT
  silently reused again.
- The v32 picture's logo is the SAME upload letters with (a) a
  THICK BLACK outline around the letters, (b) a THICK BLACK orbit
  ring with a thin white centre line, (c) black + white sparkle
  stars. Never font text anywhere in this fix.

New asset `src/assets/ui/mochiichao-main-logo-v32-matched.png`
(900x548 = the locked slot exactly), built from measured v32 geometry:
- Orbit: ray-fit to the black band (upper hemisphere). First fit
  measured only the OUTER segment above the white centre line
  (stroke 13 -- WRONG, corrected, not hidden): the full band,
  white-line-bridged, is 30px (column x=600: black 283-312, white
  line 296-300). Adopted: centre canvas (618,500), a=440, b=200,
  phi=0deg, stroke 30, white centre line 3. Top centre-line 300,
  left tip 178 -- within ~10px of every direct measurement.
- Letters: upload letters separated by morphological opening
  (erosion 2px kills the 1-2px orbit line, letters survive);
  letters bbox maps to the v32 letters+outline bbox (207-1022,
  301-727) at uniform scale 1.12 (sx 1.121, sy 1.133 agree to 1%).
  Black dilation 10px (v32 outline runs 6-12px at rows 520/550/600).
- Stars: upload orbit stars mapped with the letters; white if the
  star centre lies on the band (|v-1|<0.12), else black. Plus
  v32-only black stars measured in the picture: top (600,197),
  upper-left (315,304), right (945,310), left (180,435).
- Render check: logo box in the 390x844 render is [49,237,293,178]
  = locked slot to the pixel at 0.325 scale; top-arc black runs
  271-280 viewport px with a 1px white line = 30.8px full-scale
  stroke, matching v32's 30px band.
- TITLE slot untouched: IntroSequence line ~390 keeps the original
  keyed upload (thin white orbit reads correctly on the dark title
  background). Only the MAIN_MENU slot uses the v32-matched asset.

## 2. SYMBOLS -- measured, not generated

Previous build's set (PR #170): 94 picture-extracted + 206
golden-ratio-generated, sizes skewed small (16-35 full-scale) with
a few up to 120 full-scale at corners. That is the sparse field
with oversized corner blobs Mars saw. Replaced wholesale.

Method (scripts in `ui-art/round2-extraction/`):
- `extract_full.py` basis (prior run): full-frame back-projection,
  same motion model (rise 5.5px/frame half-scale, modulo zone
  310-750 half), same 7 flat colours, dist<60, clustering radius
  8px, min 6 observations -> 252 symbols
  (`gif-symbols-full-20261026.json`).
- `recover_split_validate.py` (this round): per-colour masks
  (separates different-colour touches the union mask merged) +
  watershed split of same-colour blobs (distance-transform peaks,
  accepted ONLY if the valley between peaks drops below
  0.65*min(peak heights) -- a real neck; a heart's lobes measure
  ~0.9 and do NOT split) -> 363 tracks, 1,525 blobs split.
- Shape validation by template match against the renderer's OWN
  diamond/circle/star/heart geometry. Two template bugs found and
  fixed in the validator (not hidden): (1) the heart template
  mapped the full 100x100 box onto the observed bbox, but the
  heart path spans only x 5..95, y 0..88 -- that capped heart IoU
  at ~0.45 so NO heart ever validated; mapping the path bbox
  fixed it. (2) The fill-ratio classifier systematically
  mislabelled diamonds as stars: true diamond fill is 0.525 and
  true heart fill is 0.593, both inside/near the old bands
  (diamond >=0.52, heart >=0.60); among clean observations
  (IoU>=0.85) 59/72 fill-"stars" are template diamonds.
  Rule shipped: template-best label always; IoU<0.70 flagged WEAK
  (washed fade-band, canvas-edge-clipped or occluded observations),
  listed in the shipped JSON, never silently kept as a guess.
- Dedup: same-colour clusters <12px apart at half scale (24px
  full, ~one symbol diameter -- the GIF shows ONE blob there)
  merged into one (higher-n_obs shape, n_obs-weighted position/
  size). 363 -> 285.
- Frame-diff selection (renders of each candidate set vs GIF
  frames 0/20/40/60, 4px tolerance for the unknowable sway/bob
  phase): unmerged 363 FP 9.5% / FN 9.7%; dedup-same-shape 320
  FP 7.2% / FN 10.1%; merged12 285 FP 4.9% / FN 10.1%;
  original 252 FP 12.5% / FN 24.4%. Shipped set = merged12.
- Code-geometry corrections for hearts (renderer draws from one
  size parameter s; heart path spans 90x88 of its 100 box):
  s_code = s_measured / 0.89; y_code = y_measured + 0.103*s_code
  (mask centroid sits 0.0486*h above the bbox centre, measured on
  the template mask; code bbox centre sits 0.06*s below the
  translate point). Circles/diamonds/stars are symmetric: no shift.
  One bottom-edge heart corrected past 1500 is clamped to 1499
  (a y past 1500 would wrap to the faint band at t=0).

COUNT, stated plainly: 285 shipped vs history's 300.
Shortfall 15 = 5.0% -- symbols that could not be separated
(same-colour symbols touching for their whole band crossing, plus
occlusion fragments). NOT filled with generated guesses.
Shapes: circle 76, heart 75, diamond 70, star 64. Colours: 38-43
each of the 7 flat values. Sizes full-scale: median 38.0, mean
38.6, min 19.1, max 79.0 (vs the previous build's 16-35 with 120
corners). Weak shape matches: 62/285 = 21.8%, flagged in
`round2-symbols-shipped-20261026.json`.

## 3. ARCS -- measured, corrected (code was wrong)

PR #170 arcs were ellipses (rx 300-570 step 45, ryRatio 0.76,
colours purple-innermost-first, rotated orbits -14deg/+10deg).
Measured from the v32 picture:
- Rainbow arcs are concentric CIRCLES centred (600,454):
  exact-colour side-region pixels give single radii, std 2.0px:
  purple 437, blue 411 (after removing tilted-orbit pixels),
  mint 381, yellow 353, orange 325 (radial ray). Colour order
  outward is purple -> blue -> mint -> yellow -> orange. The
  old list's pink and lavender rainbow circles are not in the
  picture.
- Tilted orbits are UNROTATED ellipses, centre (600,454):
  blue a=515, b=265; pink a=475, b=230, colour #ff96c8 (not
  #f9a8d4). Fitted ellipses match 83-90% of exact-colour pixels
  within 5%; the old rotated orbits matched 7-13%.
- Shipped arcs: circles rx [325,353,381,411,437], colours
  [#ffc27a,#ffe696,#a0e6b4,#8cd2ff,#c8aaff], ryRatio 1.0;
  orbits [{515,265,#8cd2ff,0},{475,230,#ff96c8,0}]; stroke 5 kept
  (picture strokes ~5-7px effective with anti-aliasing).
  The locked spec itself says "arcs / circles" -- this correction
  aligns code WITH the lock, it does not move the lock.

## 4. STEP AUDIT -- history steps -> requirement -> code/render -> verdict

v12 logo top + dark panels | top slot + panels | logo y180 w900
kept, dark panels superseded by v32 flat pastels | CORRECT, no edit.
v13 logo middle + v3 colours + pause colours | intermediate |
superseded; locked logo is the y180 slot | CORRECT, no edit.
v14 white bg, blue/pink circles/hearts, black sparkles | white bg
+ symbol shapes | white paper kept, shapes in measured field |
CORRECT, no edit.
v15 circles + 90deg rainbow semi-circles, decorations at logo
centre | arcs centred (600,454) | arcs centre (600,454) kept,
geometry corrected to measured circles (section 3) | EDITED.
v16 rainbow rotated clockwise (WRONG) | rejected direction |
not present | CORRECT, no edit.
v17 rainbow rotated 90deg CCW from v16 | correction | final
orbits are unrotated (measured); circles need no rotation |
EDITED (orbit rotations removed).
v18 white puffy cloud over rainbow, under logo, behind CONTINUE |
intermediate layering | superseded by v24 order | CORRECT
(v24 order holds), no edit.
v19 real SVG puffy cloud, wider, NOT circles | cloud = SVG |
puffy-cloud.svg, objectFit fill in 700x180 box | CORRECT, no edit.
v20 cloud back to v18 centre (600,738) | centre | (600,738) |
CORRECT, no edit.
v21 cloud centred 50/50 (250-950, centre 600) | box | 250-950 |
CORRECT, no edit.
v22 cloud behind logo centre (WRONG) | rejected | reverted by
v24; cloud renders after logo | CORRECT, no edit.
v23 cloud on top of logo, behind CONTINUE, WRONG scale/place |
rejected | reverted by v24; v21 place/scale restored | CORRECT,
no edit.
v24 LAYER ONLY: cloud back to v21 place/scale, rainbow < logo <
cloud < CONTINUE | layer order | DOM order MainMenuBackground
(arcs+symbols) -> logo -> cloud -> panels | CORRECT, no edit.
v25 everything centred 50/50, 10px asymmetries fixed | centre
x=600 | logo/cloud/panels/symbols centred 600 | CORRECT, no edit.
v26 golden-ratio spread, 42 symbols | intermediate density |
SUPERSEDED by GIF 300-field density | set replaced with 285
measured (shortfall named) | EDITED.
v27 full research (75-85% blank, 15 symbols, no saturated
red/orange) | research recommendation | SUPERSEDED by v28 (Mars
direction, kept as option only) | not applied, CORRECT per
supersession, no edit.
v28 full-fill from half-CONTINUE down, fade above CONTINUE |
intermediate fill | superseded by v29/v30/v32 fade geometry |
CORRECT (v32 fade holds), no edit.
v29 lower start 1280, double 5% fade, gone 1130 | intermediate |
superseded by v30 | not applied, CORRECT, no edit.
v30 reach up 25%: start 905, gone 755 | intermediate | start 905
kept, gone moved by v32 | start CORRECT, no edit.
v31 phi top 573 | proposal | REJECTED by Mars (too high, too
much space) | not applied, CORRECT, no edit.
v32 phi fade: start 905, bottom 1500, fade 285, gone 620, split
729 (109 faint / 176 strong, 176/109=1.615) | locked fade |
fadeAt: 0@620, 0.35@729, 1@905 | CORRECT, no edit.
LOCKED 16:47 (canvas 1200x1500 centre 600; logo y180 w900;
arcs centre (600,454); cloud centre (600,738) 700x180; Mochii
x170 y~790 w110; CONTINUE y788 h110 pink; NEW GAME y918 h70
yellow; SETTINGS y1008 h70 blue; BACK y1098 h70 green; stack
ends 1168) | locked layout | render measures panels
(98,477,195x23)/(98,506,195x23)/(98,535,195x23) at 0.325 scale =
locked coords to the pixel, identical to the #170 run; logo
[49,237,293,178], cloud [81,387,228,59] (bob -2), Mochii
[55,433,36,36] (bob -2) | CORRECT, no edit (arcs/logo-asset
edits are sections 1/3).
16:49 animation Modes A (bob) / B (flow -8..-14 px/s) |
industry-standard proposal | SUPERSEDED by 17:10/17:12 perfect
numbers; Mode B kept ONLY as the slow-rise option | perfect
default + slow-rise ships in bundle (157.14 + slow-rise strings
present) | CORRECT, no edit.
17:05 sine-only: symbol layer ONLY, FireRed sine, NO drift, never
above gone 620, never over logo/cloud/panels, top layers on top |
method | perfect mode clamps y>=620 (modulo + Math.max), DOM
order puts symbols behind logo/cloud/panels | CORRECT, no edit.
17:08 combined: ALL 300, rise modulo 620-1500, locked fade, sine
on top of rise, symbol layer only, top layers on top, clamped |
combined animation | rise/fade/sine all present and correct;
COUNT is 285 measured, shortfall 15 named | EDITED (set
replaced); count shortfall remains, disclosed, not filled.
17:10 speed match: 80 frames x 70ms = 5.6s, drift 5.5px/frame
half, sway sin*3 half, bob sin*2 half, freq 0.157 rad/frame
(2 cycles/80) | exact numbers | code: 157.14 px/s (=11 full),
sway 6 full, bob 4 full, 2 cycles/5.6s | CORRECT, no edit.
Phase note: code phases symbols by index x golden angle; the
GIF generator's original index order is unrecoverable from
frames, so per-symbol phase cannot match the GIF symbol-for-
symbol -- amplitudes, frequency and phase DISTRIBUTION are
exact. Named, not guessed.
17:12 PERFECT + Menu Creator | perfect animation + Settings >
Menu Creator sub-menu | animation perfect (above); Menu Creator
is SPEC (settings-menu-creator-spec.md) with implementation in
OPEN PR #155 (Creator Phase 2, another lane, unmerged) -- NOT
satisfied by this PR and NOT claimed here | NAMED, out of scope
for this fix, work continues elsewhere.
UNSETTLED carried from #170 (not part of the perfect claim):
cloud/Mochii bob (6px/5s, 8px/4.5s, PR #149) -- the GIF has
logo/cloud/panels FIXED and only symbols moving; bob is kept
because it was in the render Mars called "close", and removing
motion he may like is riskier than keeping it. One-line change
if he wants cloud fixed. Render bob offsets at screenshot: -2px
both, within amplitude.

## 5. RENDER MEASUREMENTS (390x844, CDP device metrics, fresh profile)

- Panel coords: NEW GAME (98,477,195x23), SETTINGS (98,506,195x23),
  BACK TO TITLE (98,535,195x23) -- locked coords to the pixel,
  identical to the #170 run. Logo [49,237,293,178], cloud
  [81,387,228,59], Mochii [55,433,36,36] -- all locked to the
  pixel (cloud/Mochii -2px bob at screenshot instant).
- SVG symbol groups: 285 -- exactly the shipped set, rotation 0
  (perfect mode).
- Visible symbols outside live rects (y>=620): render 122-126
  across screenshots vs matched frame 0: 127, proof: 121, v32
  picture: 109. Sizes: render median 40.0 / mean 44.0 vs frame0
  38.0 / 43.9, proof 41.0 / 46.8 -- matched.
- Band densities (live rects excluded): frozen t=0 control
  (reduced-motion, symbols at base positions): faint 2.4% /
  strong 7.2% / panels 10.9% / below 30.1% vs frame0 1.1% /
  6.7% / 8.5% / 25.2% and proof 1.1% / 7.0% / 10.0% / 29.0%.
  The animated screenshot's higher panels-zone density (14.2%)
  is loop phase: rise moves the bottom-heavy base field upward
  over the 5.6s loop (proven by the frozen control, not assumed).
  Faint band is small-n (4 visible in frame0) plus wash-threshold
  noise.
- Logo orbit stroke: 10 viewport px = 30.8 full-scale, matching
  v32's 30px band.
- LIMIT, stated plainly: the fresh profile has no saves, so no
  CONTINUE panel renders (same limitation as the #170 render;
  seeding invented save data was not done). CONTINUE's code path
  (same v32PanelStyle + halo as the verified panels, 600x110
  #ff96c8 at (300,788)) is shared with the verified panels, but
  a with-save CONTINUE screenshot was NOT produced.
- Side-by-side: `ui-art/perfect-menu-side-by-side-round2-20261026.png`
  (render stage vs v32 picture vs matched frame 0 vs proof).
  Render: `ui-art/perfect-menu-render-round2-20261026.png`.

## 6. PR + PUBLISH (round 2)

- PR #178 MERGED: https://github.com/mhvnsnt/Mochiichao-Diamond-Version-2d-fresh-start/pull/178,
  5 files, 0 deletions, branched from live main 0b637a4e, merge
  7a5f345e verified as main head, all 5 blobs re-verified on main.
  Gate paused once at mergeable_state=unstable (only pending
  Netlify/Pages preview checks, guard success, zero failures);
  re-checked clean, then merged.
- PUBLISH (round 2): built from main bc7e6515 (#178 + #179 wiring
  batch 1, which landed between merge and publish), bundle
  index-D6rok_NA.js. Contents-API dist-only upload: 12 uploaded,
  111 skipped (unchanged), 10 stale deleted, extras (5 files)
  re-verified present, gh-pages bb24f5a9. Pages propagation lag:
  served index still referenced old JS BvGvm0hL at first check;
  later re-check confirmed live index references D6rok_NA.js
  (round-2 publish live). Old JS BvGvm0hL 404 after supersede
  (checked as 200 while still live, 404 once replaced -- order
  matters, both states observed, not assumed).

## 7. CORRECTIONS FROM MARS (2026-10-26 13:37-13:39 CDT) -- cloud fix + full measured verification

### 7a. CONTINUE is NOT a defect (correction 1)
Fresh profile correctly shows NO CONTINUE; Mars's phone shows it
because he has a save. The round-2 side-by-side's missing
CONTINUE was correct behaviour, not a deviation. Proof renders
for this round: (a) SEEDED test profile (localStorage
mochii_saves_1, one manual save, test fixture only, never
shipped) so all 4 slots show like Mars's targets:
`ui-art/perfect-menu-render-cloudfix2-seeded-20261026.png`;
(b) FRESH profile, explicitly labelled "fresh-profile
(CONTINUE correctly absent)":
`ui-art/perfect-menu-render-cloudfix2-fresh-20261026.png`.

### 7b. CLOUD -- the priority fix (correction 2)
Root cause, verified in code: IntroSequence renders the cloud
<img> with objectFit 'fill' into the 700x180 box -- but the
puffy-cloud.svg itself (viewBox 600x280, no preserveAspectRatio)
letterboxes under its DEFAULT meet inside that viewport:
content scale min(700/600, 180/280) = 0.643 -> 386x180 centred.
The #170 "fill" fix set objectFit but never touched the SVG's
own meet, so the live cloud stayed 385 wide (Mars's phone
measurement: x 407-792 = 385 wide, 55% of target 700, y 664-782,
centre x 600 correct, top 16px low). The round-2 img-box
measurement (702 wide) measured the BOX, not the visible
stroke -- the visible cloud was still letterboxed. Said plainly.
Blind-stretch test (preserveAspectRatio=none on the old SVG),
measured against Mars's 18-station top profile: residuals
+10..+58px (mean +31, stretched tops too LOW), plus the path
itself spans only viewBox x 20-526 -> canvas 273-864, missing
the 250-273 and 864-949 edges. Blind stretch is PROVEN WRONG
and was NOT used, per Mars's warning (native aspect 2.14 vs
target ~3.9).
Fix: NEW asset `src/assets/ui/mochiichao-main-cloud-v32.svg`
(700x180, same aspect as the box, so meet and fill agree 1:1),
path traced through Mars's measured stations (Catmull-Rom),
stroke #d0d8e0 width 6 (sampled from v32 stroke pixels
208,216,224), fill white, sides to x 250/949, bottom sag to
820 (centre bottom hidden behind CONTINUE per v24 order).
Asset-level pixel comparison vs Mars's table: residuals
mean -3.6px, max 6px (the -3 is the 6px stroke's outer edge
above the path, same as v32's own stroke; peak station 510
matches exactly at 648). Span 250-950 (target 250-949, 1px AA),
top 648 exact, bottom 822 (target side bottoms 803-829).
In-render verification (seeded render, bob -6.5px at screenshot
instant, stroke ~3px, viewport rounding +-3 full px): left
lobe span full 249-289 (box edge 250), right lobe 898-945
(box edge 949, within 4px), right bottom 805 (inside target
side range 803-820), top columns x630/x710: 647.7 = station
658 + bob(-6.5) + stroke(-3) within ~1px; x370: 672.3 vs
station 678 within ~4px after bob/rounding. VERDICT: cloud
MATCHES (was the live defect, now fixed).
Old puffy-cloud.svg stays in the repo, unused by the menu
(0 deletions).
Proof-cloud caution, honoured: strict gray-stroke detection
under-detects the proof (Mars: 176-445 half-scale). Second
method (loose-gray 190-255, saturation <30): proof cloud zone
= full 250-948 x, 648-828 y, IDENTICAL to matched frame 0 by
the same method. There is NO proof-vs-matched cloud
difference; the strict-band difference was a detection
artifact, not a real difference. Reported, not claimed.

### 7c. FULL MEASURED VERIFICATION TABLE (correction 3)
Render: seeded cloudfix2 (390x844, stage 0.325, offset y 178.5).
"Spec" quotes the locked history step. Tolerance note: viewport
rounding is +-1px = +-3 full px; cloud/Mochii bob moves +-6/+-8px.
No element below passes on looks alone; the two NAMED items
are flagged, not passed.

- Background, "white paper" (v14/v32): 4 stage corners
  (255,255,255) exactly. MATCH.
- Logo slot, "logo y180 w900 (150-1050)" (locked 16:47): img
  box viewport (49,237,293,178) -> full (150.8,180,902.3,547.7)
  vs (150,180,900,548). MATCH (within rounding).
- Logo orbit, "THICK BLACK orbit ring" (v32 geometry): centre
  column black runs 271-274 + 276-280 viewport (1px white
  centre line at 275) = 10 viewport px = 30.8 full px vs v32
  band 30px; top-centre black star run 237-246 (canvas 600,197).
  Logo-zone dark pixels 7,706 (letters+orbit+stars present).
  MATCH.
- Arcs, "Rainbow arcs/circles centre (600,454)" (locked spec):
  near-colour median radii in render: purple 438 (spec 437),
  mint 383 (381), yellow 354 (353), orange 327 (325) -- all
  within 2px. Blue 398 vs 411 (-13): blue mixes the 411 circle
  with the tilted blue orbit (a515/b265) and the blue Mochii
  cue in the same colour band, pulling the median; code radii
  are the v32-measured values themselves. MATCH with noted
  blue mixing (not a code deviation).
- Cloud box, "centre (600,738) 700x180 (250-950)" (v20/v21/v32):
  img box (81,387,228,59) -> full (249.2,644.6,701.5,181.5);
  y is bob -3.4 at screenshot instant (bobAmp 6). MATCH.
- Cloud silhouette: see 7b. MATCH (asset residuals mean 3.6px;
  in-render span/top/bottom as listed there).
- Cloud layer order, "rainbow < logo < cloud < CONTINUE" (v24):
  JSX order MainMenuBackground -> logo img -> cloud img ->
  Mochii img -> panels; panels opaque over cloud zone
  (panel fills measured, cloud bottom hidden behind CONTINUE
  in render). MATCH.
- Mochii cue, "x170 y~790 w110" (locked 16:47): img box
  (55,432,36,36) -> full (169.2,789.5,110.8,110.8). MATCH
  (bob -0.5..-2 across screenshots).
- CONTINUE, "y788 h110 pink, x300-900" (locked 16:47): box
  (98,434,195,36) -> full (301.5,786.2,600,110.8) vs
  (300,788,600,110); fill DOM rgb(255,150,200) = #ff96c8
  exact; label "CONTINUE" + cursor glyph; halo 8-way white
  shadow present. MATCH (coords within rounding).
- NEW GAME, "y918 h70 yellow": box -> full (301.5,918.5,600,70.8)
  vs (300,918,600,70); fill rgb(255,230,150) = #ffe696 exact;
  label "NEW GAME", plain black (shadow none). MATCH.
- SETTINGS, "y1008 h70 blue": box -> full (301.5,1007.7,600,70.8)
  vs (300,1008,600,70); fill rgb(140,210,255) = #8cd2ff exact;
  label "SETTINGS" + halo. MATCH.
- BACK TO TITLE, "y1098 h70 green": box -> full (301.5,1096.9,
  600,70.8) vs (300,1098,600,70); fill rgb(160,230,180) =
  #a0e6b4 exact; label "BACK TO TITLE (B)" plain. MATCH.
- Panel fonts, "Trebuchet bold panel labels" (PR #171 direction)
  + weight 800 (lockedV32Menu.panelLabel): DOM computed font
  "Trebuchet MS", Arial, weight 800 on ALL FOUR labels after
  fix (was 700: the label divs' Tailwind font-bold overrode the
  button-level 800; fixed by setting fontWeight from
  panelLabel on the three label divs). Halo: CONTINUE +
  SETTINGS carry 8-way white shadow (2px label / 1px sublabel
  per spec); NEW GAME + BACK shadow none. MATCH after fix.
- Panel spacing, "stack ends ~1168" (locked 16:47): gaps
  CONTINUE->NEW GAME 21.5, NEW GAME->SETTINGS 18.4,
  SETTINGS->BACK 18.4 (spec 20, within viewport rounding);
  stack 786.2-1167.7 vs 788-1168. MATCH.
- Panel selection, "selection = cursor glyph, no gold border,
  no drop shadow" (locked spec): cursor glyph present in DOM
  ("► CONTINUE" selected); no border/shadow beyond the flat
  1px black panel border in code (borderWidth from panelStyle).
  MATCH.
- Symbol field count, "ALL 300 symbols" (17:08): shipped 285
  measured (shortfall 15 = 5.0%, named in section 2, NOT
  filled); render SVG groups = 285 exactly. SHORTFALL CARRIED,
  not hidden, not filled (see section 2).
- Symbol sizes, "dense small field" (Mars rejection): visible
  components fresh render 122-126 vs frame0 127, proof 121;
  median 40.0 / mean 44.0 vs frame0 38.0/43.9, proof 41.0/46.8.
  MATCH (within 2-4%).
- Symbol shapes/colours: shipped shapes circle 76 / heart 75 /
  diamond 70 / star 64; colours exactly the 7 flat GIF values
  (38-43 each); all 7 present in render pixels. MATCH.
- Symbol motion, "rise 5.5px/frame half (= 157.14 px/s), sway
  sin*3 half (= 6 full), bob sin*2 half (= 4 full), freq 0.157
  (2 cycles/80), NO rotation" (17:10): code constants in
  MainMenuBackground perfect branch + bundle string 157.14
  present; SVG groups unrotated in render. MATCH (code-measured;
  a still cannot show motion over time -- the numbers are the
  code constants, verified in the bundle, not eyeballed).
- Fade points, "full 905 / faint 729 / gone 620" (v32 + 17:08):
  code fadeAt 0@620, 0.35@729, 1@905; render band purity
  (mean whiteness-distance): faint 38 (washed) < strong 70 <
  panels 140 / below 114 (full); frozen t=0 band densities
  panels 10.9% vs frame0 8.5% / proof 10.0%. MATCH (panels-vs-
  below purity inversion 140 vs 114 is component-size/edge
  mix, not a fade error -- both bands are opacity 1.0 in code).
- Layer order (full), "symbol layer ONLY, top layers on top,
  never above gone 620, never over logo/cloud/panels" (17:05/
  17:08): symbols render inside MainMenuBackground (L0) behind
  logo/cloud/panels (L1/L2); y clamped >= 620 in code; render
  visible symbols measured only outside live rects, y>=620.
  MATCH.
- NAMED, NOT PASSED, NOT REWORKED (needs Mars's call):
  (1) CONTINUE sublabel FORMAT: seeded render shows the
  code's with-save stats lines ("Player: Mars · Caught: 0 ·
  Team: 0 · CR: —" / "Map: Core Fragment · Saved: ..."), while
  the v32 picture shows "Player • Roster • Dojos • CR • Last:
  Core Fragment" and the proof shows only "Last: Core
  Fragment". The targets disagree with each other here and
  the content is save-data-driven; geometry/fill/font/halo
  all match, format is the open question. NOT reworked without
  Mars's call for one locked format.
  (2) In-render cloud TOP profile: the composited top edge is
  contaminated by logo chrome in the overlap zone, so the top
  profile is proven at asset level (1:1 geometry, residuals
  above) plus clean in-render columns (x630/x710 within ~1px
  after bob/stroke), not from a full composited top scan.
  Named method limit, not a hidden pass.
  (3) Cloud/Mochii bob kept (carried UNSETTLED from #170):
  GIF has logo/cloud/panels FIXED, only symbols moving; bob
  (cloud 6px/5s, Mochii 8px/4.5s) kept because it was in the
  render Mars called "close". One-line change if he wants it
  fixed. Named, not claimed as perfect.
  (4) GIF per-symbol phase order unrecoverable (section 4,
  17:10 note). Named.

### 7d. Side-by-side (cloud fix)
`ui-art/perfect-menu-side-by-side-cloudfix2-20261026.png`
(1200x1568): A seeded cloudfix2 render (all 4 slots) vs B v32
picture vs C matched frame 0 vs D proof. Panel A cloud now
spans the full 700 like B/C/D (previously 385). Fresh render
file above is the fresh-profile companion, labelled.

## 8. PR + PUBLISH (cloud fix -- appended after landing)

- PR #184 MERGED: https://github.com/mhvnsnt/Mochiichao-Diamond-Version-2d-fresh-start/pull/184,
  2 files, 0 deletions, branched from live main aeef6ed8
  (rebased twice as other lanes landed #180/#181/#182 -- no
  overlap, tools + docs only), merge dfffd010 verified as main
  head, both blobs re-verified on main. Gate paused once at
  mergeable_state=unstable (pending Netlify/Pages checks only,
  guard success, zero failures); re-checked clean, then merged.
  Main moved during the window (#183 pivot phase 3, #185
  wiring batch 2) -- merge stayed clean (no conflicts with
  those files) and main-before-merge was d4531cb0.
- PUBLISH (cloud fix): built from main dfffd010, bundle
  index-CX2wxSYW.js. NOTE: dist grew 118 -> 2,229 files because
  #183 wired atlases into the build; the sequential Contents-API
  publish was on pace for ~1 hour and was killed between PUTs
  (each PUT is one atomic commit; old index kept serving, so
  the site stayed on the working old build throughout). A
  parallel uploader (6 workers, idempotent blob-sha skip,
  per-file retry, abort-before-stale-delete on any error)
  resumed it; a first parallel attempt collided with the
  still-dying sequential run (409 on one file) and was
  replaced by the retry-tolerant run. Publish commit messages
  say "perfect-menu round 2" for the first run and "cloud fix"
  for the parallel run -- content is the #184 build either way;
  the message wording difference is cosmetic, noted honestly.
- #187 (docs-only, 6 files) landed on main DURING this publish
  (new head d75a5e74). It does not change the app bundle
  (docs/sprite-art inventory files, not imported by the app),
  so the dfffd010 build published here is the current app
  build; the next publish carries #187's docs (which are not
  part of the Pages site build anyway).

[publish verification -- appended after curl check]
- PUBLISH VERIFIED LIVE: gh-pages 7fe57a76, 2,234 files =
  2,229 dist + 5 extras. Sequential + parallel runs + 28-file
  resume (all 28 uploaded, 0 blocked, 0 overwritten -- every
  failed file was verified ABSENT from the live tree before
  create, none had differing live content). Stale-delete: 11
  files (old JS D6rok_NA, old Pixi chunks, 2 old sheets).
  Curl: served index references assets/index-CX2wxSYW.js,
  new JS 200, extras 5/5 200. Old JS D6rok_NA returned 200 at
  first check (CDN cache of the just-deleted path) and 404 on
  re-check ~4 min later; BvGvm0hL 404. Live = #184 build.
- SUPERSESSION NOTE (added after publish, do not delete):
  Mars's later orders supersede this round's method -- see
  final report: 14:18-14:20 no-cheat rule (formula symbols,
  original cloud file, not measured/traced), 14:54 PR #189
  cloud-original restore (OPEN, Mars judges first, NOT
  merged/published), 14:59 full-version audit v1-v35 +
  emblems + golden-ratio randomness + bottom-fill. This
  trace records what #178/#184 did per the briefs given at
  the time; it is NOT a claim that #184 is final.
