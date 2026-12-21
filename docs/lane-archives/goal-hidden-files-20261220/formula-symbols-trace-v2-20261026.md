# Formula symbols trace v2 — 2026-10-26 (widened brief 14:59 CDT)

## What this is

Mars's orders, in order: 14:18 CDT "stop cheating. Follow the formula"
(reject the round-2 measured-position mapping); 14:59 CDT widen the brief
(go back through every version v1–v35, restore the missing small emblems,
use the research's golden-ratio randomness numbers, fix the field floating
too high / leaving negative space at the bottom). This trace is the v2
answer: the formula field rebuilt on the RESEARCH numbers, the logo
emblems restored, the bottom-fill fix applied.

Version-lock (Mars 2026-10-26 ~15:31 CDT, standing): this v2 set is the
CURRENT formula set. SUPERSEDED — DO NOT USE — from here on:
- round-2 measured-position symbol set (285 symbols, PR #178) — rejected
  as a cheat by Mars 14:18 CDT; never fall back to it, never mix its
  positions into this set.
- formula field v1 (centre 600,1060, no jitter, sizes 18/29/47, built
  earlier 2026-10-26) — superseded by this v2 research placement.
- traced cloud #184 (mochiichao-main-cloud-v32.svg) — superseded by the
  original puffy-cloud.svg (PR #189 owns that swap; this task's renders
  use the original locally for display only, NOT as PR content).
- formula field preview / blank render from v1 (formula-field-preview-
  20261026.png, perfect-menu-render-formula-20261026.png) — superseded
  drafts, never shown to Mars as valid renders.

## 1. Version-by-version placement table (v1–v35)

Source: conversation-log-2026-10-25.md (the whole history Mars pasted
2026-10-26 11:05) plus every version file in ui-art. Quoted lines are
verbatim; paraphrase is labelled.

| Ver | Placed / changed (placement numbers that survive) |
|-----|---------------------------------------------------|
| v1–v9 | NOT in the files. Only fragments survive: a v3 colors file, a v10-only file, a v11 FireRed-replacement log. No v1–v9 placement numbers exist to extract — stated, not filled in. |
| v10–v11 | Files survive as fragments only (v10-only file, v11 FireRed replacement log); no placement table recoverable from them. |
| v12 | Logo top + dark panels. |
| v13 | Logo middle + v3 colors + pause-menu colors. |
| v14 | White bg, blue/pink circles, blue/pink hearts, black sparkles. **This is where the logo emblems come from** (circles/hearts/sparkles as decorations, not field symbols). |
| v15 | Circles kept + 90° rainbow semi-circles, decorations lowered to logo centre. |
| v16 | Rainbow rotated clockwise (WRONG direction, opening left). |
| v17 | Rainbow rotated 90° CCW from v16 (Mars correction). |
| v18 | White puffy cloud over rainbow, under logo, behind opening + CONTINUE. |
| v19 | Real SVG puffy cloud, wider, NOT circles. |
| v20 | Cloud back to v18 centre (600,738). |
| v21 | Cloud centred 50/50 horizontally (250–950, centre 600). |
| v22 | Cloud behind logo centre (WRONG move). |
| v23 | Cloud on top of logo, behind CONTINUE (WRONG move, scale/place changed). |
| v24 | LAYER ONLY: cloud back to v21 place/scale, layer rainbow < logo < cloud < CONTINUE. |
| v25 | Everything centred 50/50 at x=600 (logo, arcs, circles, cloud, panels, hearts/stars mirrored — v24 was already mostly centred, v25 fixed 10px heart/star asymmetries). |
| v26 | "golden-ratio spread: 42 solid-color symbols (stars/hearts/diamonds/circles, black/blue/pink/yellow/purple/green/red, one solid color each), golden angle 137.508°, radius sqrt(n)*phi, sizes scaled by phi, spread around white background." Shapes (4) and palette (7) used by v2 come from here. |
| v27 | Research menu: "bottom 75–85% blank with only 15 small pastel symbols (golden angle)", "fade pastel top -> pure white 20px above CONTINUE", yellow sparkles, lavender stars, Mochii by CONTINUE. **Superseded for the field by v28** (see below) but the source of the emblem idea (small decorations, not field). |
| v28 | **Bottom-fill fix, step 1.** "Background symbols fill from HALF of CONTINUE down, full width across the white screen, to the bottom. Above CONTINUE, for about 5% of screen height (75px on 1500 canvas), the background fades upward, behind the Mochi logo, arcs, and cloud, over white." + "This is a Mars direction and supersedes the v27 research recommendation (75–85% blank, 12–18 symbols only) for this version." |
| v29 | **Bottom-fill fix, step 2 (the "floating too high" fix).** "Background start moved LOWER: full zone starts at y=1280, below all menu panels (panels end ~1168), not at half-CONTINUE (843)." + "Upward fade is now TWO 5% bands (75px each): 1280-1205 fade 90->255, 1205-1130 fade 0->60, above 1130 gone." + "Placement still golden ratio (137.508 deg, sqrt(n) radius, full width)." |
| v30 | "Background shifted UP 25% of screen height (375px) from v29: start 1280 -> 905, fade1 1205-1280 -> 830-905, fade2 1130-1205 -> 755-830, gone above 755." + "Double 5% fade structure kept, golden-ratio placement kept." |
| v31 | Phi top 573 — REJECTED by Mars: "v31 moved background too high, left too much space." |
| v32 | LOCKED default (2026-10-25 16:47 CDT). "v30 start is PERFECT, do NOT move start up/down, do NOT add negative space underneath. Question was fade LENGTH only." + "v30 bg height 755->1500 = 745px. Phi split: full 460px, fade 285px (38.2% of bg height, full/fade = 1.614 ~ phi)." + "v32 keeps v30 start 905 and bottom 1500 exactly, only fade length changes to 285px: top 620, split 729-905 stronger, 620-729 fainter, gone above 620." Fade: 0 at 620 / 0.35 at 729 / 1.0 at 905+. |
| v33–v35 | DO NOT EXIST as files in ui-art. Mars's "v1–v35" count is loose; no v33–v35 entries are invented here. |

Locked v32 layout (main-menu-default-locked-v32.md): canvas 1200×1500,
centre x=600. Logo y=180, width 900 (150–1050), centre ~(600,454).
Rainbow arcs/circles centre (600,454). Cloud centre (600,738), 700×180
(250–950). Mochii cue x170, y~790, w110. CONTINUE pink y788 h110 /
NEW GAME yellow y918 h70 / SETTINGS blue y1008 h70 / BACK TO TITLE
green y1098 h70, all x300–900; stack ends ~1168. Golden lines y=573,
y=927. DIAMOND VERSION subtitle phi placement: width 900÷φ = 556,
height 74, centre (600,735); subtitle font PINNED.

Animation (Mars "That's perfect" 2026-10-25 17:12 CDT, matched GIF):
ALL 300 symbols, full density, 80 frames × 70ms = 5.6s loop, rise
5.5px/frame half-scale (= 157.14 px/s full), sway dx = sin×3 half-scale
(= 6px full), bob dy = sin×2 half-scale (= 4px full), seamless
0.157 rad/frame (2 cycles/80 frames), fade full 905 / faint 729 /
gone 620, symbol layer ONLY, top layers on top, never above gone 620,
never over logo/cloud/panels. Phase = golden angle × index. Rotate 0
(the research report's Fibonacci rotation steps 0°/21°/34°/55° are NOT
applied — the perfect animation lock supersedes them).

## 2. Logo-emblem inventory (AROUND THE LOGO) — restored

Measured from the locked v32 picture
mochiichao-main-menu-phi-fade-v32.png (1200×1500). NO coordinate table
exists in the history, so picture measurement is the only source,
labelled as such. The game already draws arcs + logo image + cloud +
Mochii + panels + symbol field; these six were MISSING vs the picture
and are added as a static logo-zone layer (lockedV32Menu.background.
logoEmblems, rendered in MainMenuBackground AFTER the symbol field so
they stay solid over the faded field, as in the picture). The logo
image itself is NOT touched.

| # | Shape | Centre (x,y) | Size (w×h) | Colour | Source version |
|---|-------|--------------|-----------|--------|----------------|
| 1 | black 4-point star | (600,194) | 41×41 | #000000 | v14 sparkles, v25 mirrored |
| 2 | black 4-point star | (139,533) | 45×45 | #000000 | v14 sparkles, v25 mirrored |
| 3 | black 4-point star | (1059,533) | 53×53 | #000000 | v14 sparkles, v25 mirrored |
| 4 | blue heart | (169,405) | 63×51* | #95cbfe (149,203,254) | v14 blue hearts |
| 5 | pink heart | (230,637) | 53×37 | #fe95c7 (254,149,199) | v14 pink hearts |
| 6 | pink circle | (1054,412) | 46×46 | #fe95c7 (254,149,199) | v14 pink circles |

\* Blue heart height is the crop-visual value: its opened bbox
(x138–201) merged with the arc below, so the height carries that
uncertainty, stated plainly. Solid-looking circles at y~620–650 on the
picture's edges are field symbols rendered solid by the picture
generator, NOT separate emblems — the game renders those per the
locked fade (0 at 620).

## 3. Bottom-emblem inventory (AT THE BOTTOM)

The "little emblems at the bottom" are NOT a separate asset set: they
are the symbol field itself — 300 symbols by the research φ-lattice
below, filling from the fade zone to the stage bottom edge (1500).
No separate bottom-emblem file exists in the history; v27's "15 small
pastel symbols" were superseded by v28's full-fill field.

## 4. Research placement numbers used (quoted, not paraphrased)

Source: research_notes/mochiichao-color-neurochemistry-design-
20261025-2130/report.md §3.4/§4.3:

- "Fibonacci sizes: 8, 13, 21, 34 px (or scaled equivalents) — sizes
  that feel related without being identical."
- "Fibonacci / φ-lattice scatter: place symbols by stepping around a
  center by the golden angle (~137.5°) with radius growing by √n —
  the sunflower pattern. It looks 'random' but evenly distributed,
  with no clumps or empty corners, and no grid."
- "61.8 / 38.2 anchors: put the largest/densest cluster at a φ point
  (e.g. 61.8% across, 38.2% down the bottom area) and let density fall
  off from there, rather than centering everything."
- "Placement — golden-ratio scatter, not random, not grid: use a
  φ-lattice (golden-angle ~137.5° steps, radius ∝ √n) centred at
  61.8% across / 38.2% down the bottom zone, jittered ±10–15% so it
  feels hand-scattered. Enforce a minimum gap of ~1.5× the larger
  symbol's size between any two symbols, and a clear vertical
  'button corridor' (the full width of the button stack, extended
  down) with only the faintest small sparkles in it."

## 5. Formula v2 — constants chosen (all stated, all checkable)

- PHI = 1.6180339887; GOLDEN_ANGLE = 137.508° (history v26, exact —
  not the report's rounded ~137.5°).
- N = 300; n = 1..300; i = n − 1.
- Bottom zone (locked v32 symbol zone) = x 0..1200, y 620..1500.
- Research centre = (0.618×1200, 620 + 0.382×880) = (741.6, 956.2).
  (61.8% across the canvas, 38.2% down the bottom zone — the report's
  φ point, NOT the canvas centre.)
- theta = i × GOLDEN_ANGLE; rho = sqrt(n) × PHI; K = 26.0.
  Outer radius = sqrt(300)×PHI×26.0 = 729px.
  K is the ONE constant the log does not pin. Chosen as the scale
  giving the flattest full-width column coverage at this centre:
  per-100px columns 22–29, sd 2.1 (vs sd 7.0 at K = 21.41, the
  radius-600 scale). Row variation is intended, not a defect: the
  research wants density peaked at the φ point, falling off.
- Jitter (research ±10–15%, midpoint 12.5%): mean lattice spacing
  D = sqrt(1200×880/300) = 59.3px; amp = 0.125×D = 7.4px per axis.
  dx = (frac(i×PHI²) − 0.5)×2×amp; dy = (frac(i×PHI³) − 0.5)×2×amp.
  Deterministic golden-ratio fractions — no random module, no
  measured positions, no per-symbol hand tweaks.
- Fold: x mod 1200; y = 620 + ((y − 620) mod 880). This is the SAME
  modulo the rise motion uses, so every base point stays in-zone.
  A pure crop-to-zone sunflower was tested and REJECTED with a
  reason: at K = 26 the sunflower density is 1/(π(Kφ)²) = 1/5560
  px², so the zone (1,056,000 px²) holds at most ~190 spiral points
  — a crop loop can never reach 300 in-zone points (it hung on
  exactly this). The fold is forced by "300 symbols + zone +
  sunflower density", and the game's own motion code folds y the
  same way.
- Sizes: research Fibonacci 8/13/21/34 scaled ×1.38 = {11, 18, 29, 47},
  cycle by i mod 4 (75 each). Scale chosen so the largest tier lands
  at 47px, the largest size in the v32 field that is not a blob
  (round-1/round-2 blobs were 71–120). Max size 47 — no oversized
  black blobs by construction.
- Shapes cycle the v26 four (diamond/star/circle/heart) by i mod 4
  (75 each). Colours cycle the v26 solid palette by i mod 7
  (43/43/43/43/43/43/42).
- Motion, fade, speed: UNCHANGED from locked v32 (see §1 animation).

## 6. Bottom-fill fix applied (v28 + v29 + v32, exactly)

- v28: fill from HALF of CONTINUE down, full width, to the bottom —
  supersedes v27's blank rule.
- v29: start moved DOWN below panels (1280, panels end ~1168) —
  fixes "floating too high".
- v32: "bottom 1500, full to edge, NO extra negative space
  underneath", "do NOT move start up/down".
- Game application: base positions span the full zone to y=1500;
  the rise loop's modulo respawn at the bottom preserves the
  distribution over time (no upward drift emptying the bottom).
- Verification (v2 data, measured not claimed): bands faint
  (620–729) 42 / strong (729–905) 52 / below (905+) 206; bottom
  100px band (1400–1500) 42 symbols vs uniform expectation 34 —
  the bottom is DENSER than uniform, not empty. Columns 22–29
  across all 12 100px columns — full width, no empty corners.
- Phone caveat (stated, not hidden): on a phone the 1200×1500 stage
  letterboxes (scale 0.325 → 487px tall in an 844px screen), so white
  below the STAGE is host background, not field negative space.
  "Fills to the bottom" means to the stage bottom edge (1500),
  verified in the render.

## 7. Conflicts, stated plainly (not silently resolved)

- Min-gap: the research 1.5× rule was written for 12–18 symbols.
  At 300 symbols + v28 full density it cannot hold for every
  large–large neighbour pair. Measured: 190 of 44,850 pairs sit
  closer than 1.5× the larger size; worst pair 2.6px apart (indices
  147/175, both 47px black hearts) renders as one 47px heart, not a
  blob. Reported, not hand-fixed — the formula output is the output.
  A de-collision pass would be ME altering the formula, which is
  closer to the cheat Mars rejected than leaving the formula pure.
- Button corridor: the research corridor rule is satisfied
  above/between panels by the opaque panels drawn on top, and is
  SUPERSEDED below panels by v28 full-fill (the v32 picture itself
  shows dense symbols below BACK TO TITLE across the full width).
- Rotation: research Fibonacci rotation steps NOT applied — the
  perfect animation lock (rotate 0) supersedes them.
- Research density recommendation (12–18 symbols, 75–85% blank)
  is SUPERSEDED for this field by v28 full-fill + the 300-symbol
  perfect lock. The research numbers USED are the placement numbers
  (φ-lattice, centre, jitter, Fibonacci sizes), not the count.

## 8. Files (v2, dated, never overwriting a version Mars has seen)

- Generator: ~/workspace/mochiichao-work/formula-symbols-work/build_formula_symbols_v2.py
- Data: ~/workspace/mochiichao-work/formula-symbols-work/formula-symbols-v2-20261026.json (300 entries, validated)
- TS generator: ~/workspace/mochiichao-work/formula-symbols-work/gen_ts_v2.py
- Game files (render tree; PR content): src/lib/mainMenuSymbols.ts (v2),
  src/lib/lockedV32Menu.ts (logoEmblems added), src/components/game/MainMenuBackground.tsx (emblem rendering + corrected comments)
- This trace: ~/workspace/goals/mochiichao-fresh-start-repo/hidden_files/formula-symbols-trace-v2-20261026.md
- Render: ~/workspace/mochiichao-work/ui-art/perfect-menu-render-formula-v2-20261026.png (pending — see report)
- Side-by-side: (pending — see report)

## 9. What the PR will NOT touch (scope guards)

- Cloud files: PR #189 owns the original-cloud swap. This task's
  render applies it locally for display only.
- Panel text: PR #206 owns it. Untouched.
- No measured GIF positions anywhere in v2. No random module.
- No merge/publish by this worker — Mars judges renders first.

## 10. Completion (2026-10-26 evening CDT)

- PR #214 OPEN, mergeable clean, NOT merged (Mars judges renders first):
  https://github.com/mhvnsnt/Mochiichao-Diamond-Version-2d-fresh-start/pull/214
  Branch feature/formula-symbols-v2-emblems (f362bcd0) from main
  0e93aecd. Files: docs/formula-symbols-v2-trace.md added (+152),
  MainMenuBackground.tsx +43/−7, lockedV32Menu.ts +27/−6,
  mainMenuSymbols.ts +356/−317. File deletions: 0. Branch content
  verified: symbols contain v2 first entry 776.3, 300 entries;
  lockedV32Menu contains logoEmblems + x=1059.
- Renders (all dated, never overwriting a version Mars has seen):
  phone 390×844 seeded (4/4 panels, 306 SVG groups = 300 symbols +
  6 emblems, 3 images):
  ~/workspace/mochiichao-work/ui-art/perfect-menu-render-formula-v2-20261026.png
  moving loop GIF 600×750, 8 frames × 700ms = one full 5.6s loop:
  ~/workspace/mochiichao-work/ui-art/menu-loop-formula-v2-20261026.gif
  side-by-side vs v32 picture / matched GIF frame 0 / Mars proof:
  ~/workspace/mochiichao-work/ui-art/perfect-menu-side-by-side-formula-v2-20261026.png
  annotated phone render (stage bounds + letterbox label):
  ~/workspace/mochiichao-work/ui-art/perfect-menu-render-formula-v2-annotated-20261026.png
- Bottom-gap proof (Mars 16:22 CDT complaint): exact-motion sim over
  all 80 frames: gap negative every frame (min −27.3, max −0.2,
  mean −15.2); 8/8 real loop frames lowest row 749 (gap 0); v32
  picture lowest row 1499 (gap 0); phone render lowest row 665 vs
  stage bottom 666. The white below the menu on a phone render is
  the 179px letterbox host background, not field space — filling
  the phone screen itself needs a framing change (fill-height crops
  the stage sides) and is a Mars decision, NOT changed here.
- Render note: the phone/loop renders used the original
  puffy-cloud.svg applied locally for display only (version-lock);
  that swap is PR #189's scope and is NOT in PR #214.
- Driving note: INTRO was driven with button clicks, not keys —
  the INTRO keydown stale-closure bug (4th key press → blank
  screen) is a separate owed fix, NOT in this PR.
