# ITEM 5 — COMBINED CURRENT RENDER (proof only, NOT a merge) — 2026-10-27

Render: `combined-current-render-20261027.png` (1200×1500 stage) +
`combined-current-render-20261027-phone390.png` (390×488 phone framing, stage scaled).
No PR opened, nothing merged, nothing published to Pages. No repo branch touched.

## Result: 5/5 pieces present = 100%

| # | Piece | Source | Present in render |
|---|-------|--------|-------------------|
| (a) | Cloud, original puffy only | PR #189 on main: `src/assets/ui/puffy-cloud.svg` | YES — rendered via #261's `<svg><image>` frame, imgBox (224,599,825×264) |
| (b) | Panel text | Open PR #206 → MERGED during this task (see below) | YES — margins/sizes/spacing, measured below |
| (c) | Formula symbols | Open PR #214 → MERGED during this task (see below) | YES — 300 formula symbols |
| (d) | Section O | Open PR #215 (`feature/section-o-small-fixes-1`, c493e22a) | YES — orbitfix logo + both side stars |
| (e) | Cloud-emblem | Open PR #261 (`feature/cloud-emblem-slow-hearts-20261026`, 510bb3bc) | YES — slow-rise default + #261 hearts |

## Main moved during this task (read this before reusing the base)

- Fetch base: main @ 60b5e62d (PR #289, environment tiles step 3).
- While this item ran, PR #206 merged 2026-10-27 14:51:08 UTC and PR #214 merged
  2026-10-27 14:51:18 UTC. Current main at check time: 53b98cd (PR #297).
- Current main already contains (b) + (c) exactly (symbols file byte-identical to
  the merged file here) and also contains #261's BASE branch cloud frame
  (imgBox 225,599,823×258, fixed3) — but NOT #261's retune, slow-rise default,
  or hearts, and NOT #215's logo/stars. So versus current main, this render's
  menu-visible deltas are exactly: #215 + #261-remainder (retune + slow-rise +
  hearts). The merged menu files here were built from the 60b5e62d base; the
  menu files themselves did not change between 60b5e62d and 53b98cd except by
  the #206/#214 merges, whose values are identical to the ones merged here.
- Build tree (reproducible): `~/workspace/mochiichao-work/combined-render-tree/`
  (`build/` = full app tree, `merged/` = the 4 merged menu files,
  `scripts/` = fetch + merge + render scripts, `api/` = Contents-API fetches).

## Measured checks (live DOM from the render, not looks-right)

- Stage PNG: 1200×1500 exactly. Phone framing: 390×488 (1500×390/1200).
- Panels (button boxes, exact locked values): CONTINUE [300,788,600,110],
  NEW GAME [300,918,600,70], SETTINGS [300,1008,600,70],
  BACK TO TITLE (B) [300,1098,600,70].
- Panel text (#206, first-glyph x + size + letter-spacing, all exact):
  CONTINUE x327 (=300+27), 35px, 3.5px (=0.10×35);
  NEW GAME x333 (=300+33), 26px, 3.64px (=0.14×26);
  SETTINGS x329 (=300+29), 35px, −2.45px (=−0.07×35);
  BACK x333 (=300+33), 31px, normal (=0).
- Background SVG groups: 306 = 300 symbols + 4 emblems + 2 hearts.
- Symbols: 300 entries in `mainMenuSymbols.ts` (formula set, PR #214).
- Emblems (#214, non-heart only): (600,194) black star, (139,533) black star,
  (1059,533) black star, (1054,412) pink circle — all present.
- Hearts (#261): blue (169,421.5) fill #8cd2ff, pink (230,640.5) fill #ff96c8 —
  both present. Old #214 heart positions (169,405) / (230,637): ABSENT.
- Logo: orbitfix PNG (`mochiichao-main-logo-v32-orbitfix-20261026.png`), box
  [150,180,900,548] — exact slot.
- Side stars (#215): left [118,512,45,45], right [1034,508,53,53] — both present.
- Cloud SVG element box: [224,599,825,264] = #261 imgBox exactly.
- Mochii cue: [170,790,110,110].
- Banned file: zero references to `mochiichao-main-cloud-v32` as an asset in
  the rendered document (only BANNED comments in source); no `mainCloudV32`
  import in any merged file. The traced file was never copied, never rendered.
- Layer order in the render: background SVG (arcs → symbols → emblems →
  hearts) → logo → cloud → panels. (Task shorthand said "symbols → arcs";
  the code paints arcs first, under the symbols; hearts are last in the
  background SVG, below logo/cloud/panels, as #261 specifies.)

## Conflicts found and how they were resolved (nothing silently dropped)

1. Symbol set (#214 vs #261): #214 replaces the 285 measured symbols with 300
   formula symbols; #261's text still describes 285 measured. Resolved per the
   brief: symbols = #214 formula 300; speed + hearts = #261.
2. Hearts double-draw (#214 emblems vs #261 hearts): #214's emblem list
   contains hearts at (169,405)/(230,637) that #261 itself documents as wrong
   (blue 16.5px too high, pink 3.5px high / 3px short, wrong fills). Resolved:
   #214's heart emblems dropped, #261's corrected hearts kept. Keeping both
   would have drawn two hearts at each spot.
3. Cloud file (#206/#214/#215 vs (a)): all three older branches still import
   the BANNED traced cloud (`mochiichao-main-cloud-v32.svg`) because they
   branched before PR #189 restored puffy-cloud. Resolved per the brief:
   traced import NOT carried over anywhere; cloud = main's puffy-cloud +
   #261's svg>image frame.
4. Speed default (#214 perfect vs #261 slow-rise): resolved to slow-rise
   default per the brief item (e); perfect kept as the selectable option.
   The render uses a reduced-motion (static) frame, so speed is verified by
   code value (`animationSpeed: "slow-rise"`), NOT by watching motion.
5. BACK panel glyph (#206 vs main): #206's panel text drops main's "◄ " prefix
   ("BACK TO TITLE (B)" instead of "◄ BACK TO TITLE (B)"). Kept #206's text
   as the piece's own value; flagged, not re-added.
6. Two merge-script defects found by measurement and FIXED before delivery:
   (a) merge2 double-applied the emblems+hearts SVG block (312 groups) — the
   trailing pattern also matches the hearts block's own close; deduped to
   one copy (306 groups) and merge2.py now asserts emblems absent first.
   (b) merge2's Section-O extraction took only the FIRST `</svg>`, dropping
   the right star — fixed to take both star SVGs, with an assertion.
7. NOT applied (out of this item's brief): a newer 2026-10-27 verdict mirrors
   the pink heart to (970,640.5). This render keeps #261's (230,640.5) exactly
   as the brief ordered; the mirror is a separate decision for the parent.

## What was NOT measured — stated plainly

- Cloud interior pixels (target 257–942 × 655–815) were NOT cleanly
  pixel-measured in this full-menu render: the logo artwork and the rainbow
  arcs overlap the cloud band, so no gray-pixel scan isolates the cloud
  stroke. What IS verified: the cloud element box is exactly #261's imgBox,
  the cloud visibly spans the locked box in the render, and the interior
  target comes from #261's isolated-element measurement (same file, same
  frame), not from this screenshot. Do not claim a pixel pass here.
- Animation motion (slow-rise over time) was NOT watched: the render is a
  single reduced-motion frame by design, for measurability.

## Observed quirk (faithful to the pieces, not a merge error)

- With a seeded save, the CONTINUE sublabel wraps to 3 lines ("Map: Core
  Fragment · Saved: 10/26/2025, 5:33:20 PM") and its third line sits below the
  pink panel's bottom border: #206's 26px sublabels + 35px label exceed the
  110px CONTINUE height for a long date string. With no save (fallback
  one-line sublabel) this does not occur. Left as the pieces specify.

## Render method (full-app build, not a mockup)

- Base: current-main src + assets fetched read-only via the Contents API
  (355 src files, 0 failures) + referenced assets (incl. title videos);
  the 4 merged menu files overlaid. No branch was edited, rebased, or merged.
- Build: Vite build passed (2m35s–3m09s runs) with node_modules reconstructed
  from a sibling clone's tree (fresh-start's tree was deleted by the disk
  cleanup mid-task) plus registry tarballs for the missing runtime deps
  (easystarjs 0.4.4, idb 8.0.4, inkjs 2.4.0, tone 15.1.22, heap 0.2.6 — the
  last was the one that initially left a bare `import from "heap"` in the
  bundle and a blank page until placed).
- Capture: headless Chrome at /opt/meta-chromium/chrome via CDP, window
  1700×1643 (the noted 500px width clamp / 143px vertical deduction) +
  `Emulation.setDeviceMetricsOverride` 1200×1500 + screenshot clip 1200×1500,
  prefers-reduced-motion, seeded save (Mars / Core Fragment).
- Dist was served as a render-only file:// copy with relative asset paths
  (the repo build's absolute `/assets/` paths do not load under file://, and
  Chrome's Local Network Access check blocked the localhost server in this
  VM). The repo build itself was NOT modified for this; the path rewrite
  exists only in `combined-render-tree/dist-file/`.
- Environment notes: home disk hit 100% twice and /tmp was wiped twice by
  service restarts during this task; the build tree was therefore moved to
  workspace scratch (now 22G free) and all scripts + merged files live there.
- Phone framing: the 1200×1500 stage scaled to 390 wide with PIL Lanczos
  (not a separate 390-viewport capture; the stage is fixed 1200 wide).
