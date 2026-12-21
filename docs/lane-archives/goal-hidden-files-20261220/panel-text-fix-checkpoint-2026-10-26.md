# Panel text fix — checkpoint 2026-10-26 (UI Art lane, Mars order 14:20 CDT)

## Task
Panel text placement + font — exact, not approximate. Targets: locked v32 picture,
matched GIF frame 0, verification proof. Panel BOXES untouched (x300-900, y/h/fills
locked). Cloud files untouched (cloud-swap worker, PR #189). Symbol data untouched
(formula worker). Only panel text fields/rendering edited.

## Files changed (2, 0 deletions)
- `src/lib/lockedV32Menu.ts`: panel `labelMargin` + `labelLetterSpacing` fields;
  labelSizes CONTINUE 35, NEW GAME 26, SETTINGS 35, BACK 31 (from target cap heights);
  sublabelSize 26, sublabelMargin 30, sublabelLineHeight 1.15.
- `src/components/IntroSequence.tsx`: `v32PanelStyle` left-aligned with paddingLeft =
  labelMargin − borderWidth; `tracking-widest` removed from all panel labels;
  hardcoded ◄ removed from BACK (targets show NO cursor on BACK; BACK text keeps
  "BACK TO TITLE (B)" — the (B) IS in the v32 BACK crop); cursor span marginRight 7
  (selected only, 0 when unselected) so CONTINUE label text lands at 70.

## Final measured values (full 1200x1500 scale, Range rects on 390x844 seeded render)
| Panel | Label margin: target → final | Label width (ink): target → final | Label size | Letter-spacing |
|---|---|---|---|---|
| CONTINUE | cursor 27 → 27 (construction), label text 70 → 70.8 | 208 → 207.3 | 35 | +0.10em |
| NEW GAME | 32-33 → 31.4 (phone rounding; construction 33) | 170-172 → 171.5 | 26 | +0.14em |
| SETTINGS | 28-29 → 27.4 (construction 29) | 157-158 → 157.9 | 35 | −0.07em |
| BACK TO TITLE (B) | 32-33 → 31.4 (construction 33) | 284-286 → 287.1 | 31 | 0 |
- Sublabel: margin 30 → 28.3 measured (construction 30), size 26, no wrap on either
  stats line. Vertical: single panels glyph-centred within ~1 phone px; CONTINUE
  block (label + 2 sublabels) centred on panel centre within ~2 phone px.
- Letter-spacing formula (derived, not guessed): (targetWidth − measuredWidth) /
  (gaps × fontSize), from pass-1 Range measurements.

## Gates
- `npx tsc --noEmit`: 0 errors (on rebased tree).
- `npx vite build --base ./`: PASS (on rebased tree).
- Seeded render (all 4 slots, save seeded via mochii_saves_1): 
  `~/workspace/mochiichao-work/ui-art/perfect-menu-render-textfix-final-20261026.png`
- Side-by-side vs the three targets:
  `~/workspace/mochiichao-work/ui-art/perfect-menu-side-by-side-textfix-20261026.png`
- Rebase note: the first build tree was copied from a shared publish tree that
  carried non-main hunks (an intro-music line, a GIRL line, old blink tempo).
  Uploading it would have reverted PR #196 blink tempo. The PR branch was
  therefore rebuilt from fresh main (HEAD 926a8600 at branch time) + panel edits
  only; final PR diff is 43 +/− lines, 0 deletions, no unrelated hunks.

## NOT pinned (named, not guessed)
- Exact target font family rendering across platforms: code keeps the Trebuchet MS /
  Arial / sans-serif stack. Headless Linux lacks Trebuchet MS, so its fallback
  changes width/height ratios vs the pictures; per-panel letter-spacing absorbs
  the difference in this renderer. Family NOT changed by this job.

## Status
PR #206 opened, verified: https://github.com/mhvnsnt/Mochiichao-Diamond-Version-2d-fresh-start/pull/206
— branch `feature/panel-text-exact-1`, state open, mergeable True, 30 additions /
13 deletions (line edits only), 2 files changed, 0 files deleted, both branch blobs
byte-identical to the verified tree files. NOT merged, NOT published — Mars judges
renders first.
