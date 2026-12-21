# FORMULA SYMBOLS TRACE — 2026-10-26 (Mars 14:18 CDT: "stop cheating. Follow the formula.")

## What was rejected and why
- Round-2 set (on main at d75a5e74, `src/lib/mainMenuSymbols.ts`, 285 entries):
  positions mapped from the matched GIF by back-projection + watershed
  clustering. Mars rejects this as a cheat: positions must come from the
  FORMULA, not from copying measured positions.
- Round-1 set (PR #170, 94 picture-extracted + 206 golden-ratio-generated):
  also rejected by Mars 2026-10-26 12:38 CDT (sparse field, oversized
  corner blobs, sizes up to 120).

## Generator-script search (FIRST step, per brief)
- Full workspace grep for the original matched-GIF generator script:
  NO generator script found. Only the conversation log mentions the
  matched GIF and the round-2 extraction scripts (extract_gif.py,
  extract_cluster.py, extract_full.py, build_symbols_ts.py, etc.) —
  those are the rejected measured-mapping tools, NOT the original
  generator. The #170 file header confirms the same: "the GIF generation
  script was not saved in the repo, so the original 206 hidden/behind-
  layer positions cannot be recovered exactly."
- Consequence: the formula is implemented from the log below, with
  every constant stated. Nothing is copied from measured positions.

## History lines used (quoted verbatim from conversation-log-2026-10-25.md)
- v26: "v26 golden-ratio spread: 42 solid-color symbols
  (stars/hearts/diamonds/circles, black/blue/pink/yellow/purple/green/red,
  one solid color each), golden angle 137.508°, radius sqrt(n)*phi, sizes
  scaled by phi, spread around white background."
- v29: "Placement still golden ratio (137.508 deg, sqrt(n) radius, full width)."
- v30: "Double 5% fade structure kept, golden-ratio placement kept."
- Locked v32 (main-menu-default-locked-v32.md): "Placement: golden angle
  137.508 deg, full width, solid colors", zone 620-1500, "Fade top / gone
  point: 620", "Fade split by phi: 620-729 fainter (109px, 38.2% of fade),
  729-905 stronger (176px, 61.8% of fade)".
- Matched motion (17:10 CDT): "80 frames x 70ms = 5.6s loop, rise drift
  5.5px/frame half scale (440/80), side sway 3px, bob 2px."
  "FR 80, duration 70, drift 5.5, dx sin*3, dy sin*2, frequencies made
  seamless (2 cycles / 80 frames = 0.157 rad/frame...)"
- Approval (17:12 CDT): "Matched animation is PERFECT (speed 5.5, sway 3,
  bob 2, all 300)."

## Formula implemented (constants stated, checkable)
- PHI = 1.6180339887; GOLDEN_ANGLE = 137.508 deg = 2.399963 rad
- N = 300 symbols; n = 1..300, i = n-1
- theta = i * GOLDEN_ANGLE; rho = sqrt(n) * PHI
- K = 26.0 — THE ONE CONSTANT THE LOG DOES NOT PIN. Chosen by a stated,
  measurable criterion: smallest scale giving near-uniform full-width
  column coverage (per-100px-column counts 19-31, sd 2.8, vs sd 6.9 and
  edge columns 12-14 at K = 600/(sqrt(300)*PHI) = 21.41). Outer radius =
  26.0 * sqrt(300) * PHI = 729px. The golden-angle / sqrt(n)*phi
  structure is unchanged; only K is chosen, and it is stated here.
- centre = (600, 1060) = zone centre ((620+1500)/2)
- x = 600 + rho*K*cos(theta), folded: x mod 1200
- y = 1060 + rho*K*sin(theta), folded: 620 + ((y-620) mod 880)
  (same modulo the rise motion already uses; keeps every base point
  inside the locked zone and the field full-width)
- sizes scaled by phi: s = 18 * PHI^(n mod 3) -> {18, 29, 47}. Max 47:
  the oversized blobs Mars named (sizes up to 120) cannot occur.
  Black is a legitimate v26 palette colour; only its SIZE was the
  fault, and sizes are capped.
- shapes cycle [diamond, star, circle, heart] by i mod 4 (v26's four)
- colours cycle the v26 solid palette by i mod 7:
  black #000000, blue #00b4ff, pink #ff0096, yellow #ffd200,
  purple #aa6eff, green #3cdc78, red #ff503c
- No random, no measured GIF positions, no per-symbol hand tweaks.

## Motion (UNCHANGED — already exact on main, verified in code)
- src/components/game/MainMenuBackground.tsx, perfect speed in
  src/lib/lockedV32Menu.ts: risePxPerSec 157.14 (= 5.5px/frame
  half-scale at 70ms: 5.5/0.07*2 = 157.14 full px/s), swayPx 6
  (= 3 half-scale), bobPx 4 (= 2 half-scale), loopSec 5.6,
  cyclesPerLoop 2, rotateDeg 0, phase = i * GOLDEN_ANGLE,
  modulo zone 620-1500, fade at y (0 at 620, 0.35 at 729, 1.0 at 905+).
  This file is NOT changed by the formula PR.

## Validation of the formula set (before PR)
- Count 300/300; all x in [0,1200), all y in [620,1500]; sizes {18,29,47}
  x100 each; shapes 75 each; colours 42-43 each.
- Bands: faint 620-729: 44 (uniform expectation ~37); strong 729-905: 65
  (expect ~60); below 905: 191 (expect ~203). Near-uniform.
- Per-100px columns: [31,19,26,24,25,25,27,26,23,25,22,27] — flat,
  no empty edge columns, no corner blow-up.

## Scope guards honoured
- Cloud files NOT touched (separate cloud-swap worker: original
  puffy-cloud.svg only). The render in this PR will therefore still
  show the traced cloud from #184 — that is the cloud worker's scope,
  not a defect of this PR.
- Panel text NOT touched (separate text worker owns it).
- No merge, no publish on this worker's own authority — Mars judges
  renders first.

## Files
- Generator: ~/workspace/mochiichao-work/formula-symbols-work/build_formula_symbols.py
- Data: ~/workspace/mochiichao-work/formula-symbols-work/formula-symbols-20261026.json
- New game file: ~/workspace/mochiichao-work/formula-symbols-work/mainMenuSymbols-formula.ts
  (shipped as src/lib/mainMenuSymbols.ts in the PR)
