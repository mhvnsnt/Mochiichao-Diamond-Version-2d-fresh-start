# Panel text measurement table — 2026-10-26 (text worker)
## Targets agree (v32 picture + proof + matched GIF frame 0, within 2px, full 1200x1500 scale, panel x300-900 w600)
| Panel | Label margin (px from panel left) | Label cap height | Label width | Label top offset from panel top | Cursor | Sublabel margin / cap height |
|---|---|---|---|---|---|---|
| CONTINUE | cursor 27, label text ~70 | 26-28 | row span 27-278 (207) | 23 | ▶ at 27, gap to label ~43 | 30 / 22-23 |
| NEW GAME | 32-33 | 20 | 170-172 | 26 | none | — |
| SETTINGS | 28-29 | 26-28 | 157-158 | 23 | none | — |
| BACK TO TITLE | 32-33 | 24-25 | 284-286 | 25 | none | — |
- Alignment in ALL targets: LEFT-aligned with a left margin, NOT centred.
- Font in targets: upright bold sans (code stack Trebuchet MS / Arial / sans-serif, weight 800), normal-ish spacing with visibly spaced letters; white 2px 8-way halo on CONTINUE + SETTINGS labels, plain black on NEW GAME + BACK; sublabel 1px halo.
- Panel boxes stay locked (CONTINUE y788 h110, NEW GAME y918 h70, SETTINGS y1008 h70, BACK y1098 h70, x300-900). Do not move panels.

## Current render (cloudfix2 seeded, 390x844) — the differences Mars caught
| Panel | Current margin (full-scale equiv) | Current centre offset | Current width | Fault |
|---|---|---|---|---|
| CONTINUE | ~222 (centred block) | +22 | 203 | Centred, not left-margined |
| NEW GAME | ~200 (centred) | ~0 | 200 | Centred + tracking-widest |
| SETTINGS | ~209 (centred) | ~0 | 178 | Centred + tracking-widest |
| BACK TO TITLE | centred block | ~0 | 387 (includes hardcoded ◄) | Centred + hardcoded ◄ cursor targets do not have + tracking-widest |
- Code root causes (IntroSequence.tsx v32PanelStyle): `alignItems: 'center'` (centres everything), `tracking-widest` on every label, BACK button hardcodes `◄` before its label, no paddingLeft, sublabel fontSize 19/17 (small vs target sublabel cap 22-23).

## Corrected values (pass 1, to be verified by re-render measurement)
- Panel container: `alignItems: 'flex-start'`, `textAlign: 'left'`, `paddingLeft = labelMargin - 3` (border).
- labelMargin: CONTINUE 27, NEW GAME 33, SETTINGS 29, BACK 33. CONTINUE sublabel marginLeft 3 (→ 30 from panel edge).
- Remove `tracking-widest` from all panel labels. Remove hardcoded ◄ from BACK label.
- Cursor: only on the selected panel, at the left margin, then the label (CONTINUE selected: cursor 27, label ~70).
- Label fontSize from measured cap heights (render font cap ratio ~0.78, to be verified): CONTINUE 35, NEW GAME 26, SETTINGS 35, BACK 31. Letter-spacing per panel set AFTER re-render measurement to hit target widths exactly (do not guess it in pass 1).
- Sublabel fontSize 27, lineHeight 1.1 (target sublabel cap 22-23; game sublabel content differs from targets' one line, so sublabel width is not directly comparable — margin + size are the fixed values).
- NOT pinned (named, not guessed): the exact target font family rendering across platforms — code keeps the Trebuchet MS / Arial / sans-serif stack; headless Linux lacks Trebuchet MS so renders fall back, which changes width/height ratios vs the pictures. Family is NOT changed by this job.

## Final corrected values (verified by Range rects on the seeded final render, 2026-10-26)
| Panel | Margin target -> final (full scale) | Label width ink target -> final | Size | Letter-spacing |
|---|---|---|---|---|
| CONTINUE | cursor 27 -> 27, label text 70 -> 70.8 | 208 -> 207.3 | 35 | +0.10em |
| NEW GAME | 32-33 -> 31.4 (construction 33) | 170-172 -> 171.5 | 26 | +0.14em |
| SETTINGS | 28-29 -> 27.4 (construction 29) | 157-158 -> 157.9 | 35 | -0.07em |
| BACK TO TITLE (B) | 32-33 -> 31.4 (construction 33) | 284-286 -> 287.1 | 31 | 0 |
- Cursor gap: marginRight 7 (selected only) — glyph advance 35.4 + gap 7 + spacing 3.5
  puts CONTINUE label text at 70.5 (construction) / 70.8 (measured).
- Sublabel: margin 30 -> 28.3 measured (construction 30), size 26, no wrap.
- Vertical: single panels glyph-centred within ~1 phone px; CONTINUE block centred
  within ~2 phone px.
- Render: ui-art/perfect-menu-render-textfix-final-20261026.png
- Side-by-side: ui-art/perfect-menu-side-by-side-textfix-20261026.png
