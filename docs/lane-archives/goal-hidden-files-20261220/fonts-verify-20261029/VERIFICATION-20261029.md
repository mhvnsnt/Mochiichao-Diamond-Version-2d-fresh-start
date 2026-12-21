# Fonts verification — 2026-10-29 (UI Art lane, FONTS ONLY, verification-first)

Run: Thu 2026-10-29 ~11:50–12:00 CDT, subagent continuation worker for
mochiichao-ui-art-show-and-tell. READ-ONLY against GitHub API. No PR opened,
no PR merged, no file changed, no outward contact, no payment, no publish,
open PR #116 untouched, default title/menu untouched, logo PNG untouched.

## Head checked (live, not stale)

- Repo: mhvnsnt/Mochiichao-Diamond-Version-2d-fresh-start, branch main
- Head: 61936b977cc7108808848de01aec7d6517554c5a
- Head commit: "Merge pull request #112 from mhvnsnt/land/jojo-cuts-colorways-1-20261029"
- Head time: 2026-10-29T16:51:35Z (11:51 CDT) — newer than the #105/#109/#110
  heads named in the task, as expected; Land merges were still landing.
- Full recursive tree at this head: 26,491 entries, truncated = False.
- NOTE (flagged, not acted on): the repo endpoint returned
  private=False, fork=False, visibility=public for this repo at check time,
  which differs from the task's "private standalone" description. This check
  did not change visibility and makes no claim about why the flag reads that
  way; parent lane may want to confirm it separately. Fonts evidence below is
  unaffected either way.

## Prior baseline re-checked

- Local lane report: ~/workspace/mochiichao-work/ui-art/fonts-status-20261027-report.md
  (2026-10-27, head 383d8fb5 at that time).
- Its headline numbers are UNCHANGED on current main: see below.

## Files on main: src/assets/fonts/ — 17 files, identical to 2026-10-27

Mars picks (3 files):
- 01-digitall.ttf — 48,832 bytes, blob sha prefix 21f991f4590e
- yagiza.ttf — 19,544 bytes, blob sha prefix b672de25c043
- yagiza.woff — 5,100 bytes, blob sha prefix 70266a055818

Open Y2K OFL batch (14 files):
- audiowide-regular.ttf 69,916; bungee-regular.ttf 118,996;
  coiny-regular.ttf 156,520; dangrek-regular.ttf 62,464;
  exo2-variable.ttf 303,940; fredoka-variable.ttf 159,184;
  michroma-regular.ttf 64,344; orbitron-variable.ttf 38,576;
  press-start-2p-regular.ttf 118,204; rajdhani-regular.ttf 377,860;
  rubik-bubbles-regular.ttf 219,564; sniglet-regular.ttf 75,212;
  titan-one-regular.ttf 55,712; turret-road-regular.ttf 51,680

No other game font file exists in src/assets/fonts/. Two further font files
elsewhere in the tree are show/production duplicates (Bungee-Regular.ttf,
Fredoka variable), not game font wiring — not counted, not bundled.

## Font spec / wiring on main — unchanged

- src/lib/fonts.ts: 11,164 bytes, blob sha
  3ced72fe2aa0d6b8c88ba6ecfb0471e0f3021cc1 — BYTE-IDENTICAL to the
  2026-10-27 report (same size, same sha).
  - 25 font options total: 16 shipped = 64%, 8 slot = 32%, 1 pending = 4%.
  - Shipped: yagiza, 01-digitall + the 14 OFL above.
  - Slot (structure/mapping only, never a Pokemon font file): pokemon-base,
    slot-small, slot-normal, slot-bold, slot-male, slot-female, slot-braille,
    locked-default (v32 look).
  - Pending: behance-y2k only.
  - pokemon-base note (line 71): "DEFAULT for MENU + DIALOGUE", DS message
    metrics 11x16, web-safe system-sans match, "never a Nintendo font file".
  - PINNED_SUBTITLE_FONT = '"Trebuchet MS", "Segoe UI", system-ui, sans-serif'
    (DIAMOND VERSION subtitle pinned; no font row changes it).
  - applyFontRoles() present; MAIN/MENU/DIALOGUE/SMALL/BOLD/BATTLE roles wired.
- src/index.css: 14,112 bytes, blob sha d78caf2cb009d1511ebfd535b875b73990126bbe.
  17 @font-face blocks covering 16 families (Yagiza twice: ttf + woff):
  Yagiza, 01 Digitall, Audiowide, Bungee, Coiny, Dangrek, Exo 2, Fredoka,
  Michroma, Orbitron, Press Start 2P, Rajdhani, Rubik Bubbles, Sniglet,
  Titan One, Turret Road. No @font-face for the Behance typeface
  ("has no @font-face here yet").
- src/lib/generated/fonts-y2k-ofl-PROVENANCE.md: 3,835 bytes, blob sha
  decfcbc41d278b2b7c78ea4716af1eb2a566e941. Confirms both gaps below.

## The two gaps — both still Mars decisions, NOT landable by this worker

1. Behance "Y2K Typeface" (Mars pick 3 of 3) — STILL MISSING, 0 files.
   - Full-tree search at head 61936b97: zero hits for "kilo", "roadam", or
     "behance" anywhere in the 26,491-entry tree (paths).
   - fonts.ts behance-y2k: status 'pending', note "FILE PENDING: Behance
     gallery 173066117 file has not arrived yet. Row stays in the list and
     falls back to the default stack until it lands."
   - Provenance doc: same FILE PENDING wording.
   - Why no PR: landing it needs the file itself, which per the 2026-10-27
     report was reachable only via a Telegram sign-in route — outward
     contact / a licence-or-payment call. Per task guard §4: STOP, do not
     send any outward message, do not pay, do not guess/substitute a font.
   - Mars picks shipped: 2/3 = 67%; pending: 1/3 = 33% (unchanged).

2. Custom logo font — STILL NOT BUILT, 0/73 glyphs = 0%.
   - fonts.ts + provenance doc both state: "Custom logo-lettering font:
     GAP 0/1 — NOT built."
   - No logo font/glyph file in the tree; logo files present are PNGs only
     (e.g. docs/ui-art-options/mochiichao-logo-y2k-v2.png,
     mochiichao-logo-y2k-mixed-v3.png, src/assets/ui/mochiichao-main-logo.png
     and the v32 matched variants). Logo PNG was NOT replaced by font text.
   - Why no PR: needs Mars's call on lettering source/design direction
     (prior build attempt was rejected as unrecognizable shards; the
     2026-10-27 report's 6/73 source-letter evidence — A, C, H, I, M, O
     from the wordmark — is carried, not re-derived here, and the "73"
     denominator itself was unsourced in the on-main files).
   - Per task guard §4: STOP, do not guess a font or a design direction.

## Open PRs at check time — no font PR, #116 untouched

- 10 open PRs; 0 with "font" in the title.
- PR #116 ("Land: Persona UI dialect: Syndicate register package…") still
  open, head 7eeb05869da1c46c16711448c3d1a5e622dbe9d6 — NOT touched.
- Other open PRs are other lanes' Land work (#117, #115, #114, #113, #108,
  #102, #12, #11, #10) — named only, not touched.

## Decision: NO PR OPENED — and why that is the correct outcome

- Everything landable without outward contact, payment, or a Mars decision
  is ALREADY on main and verified above (17 files, 16/25 options shipped,
  6/6 roles wired, subtitle pinned, fonts.ts byte-identical to 2026-10-27).
- The only two missing pieces are both explicitly Mars-gated (Behance
  file/licence route; custom logo font design direction). Opening a PR for
  either would require guessing, substituting, contacting someone, or
  paying — all forbidden by the task guards.
- This is the same redundant-PR avoidance pattern as skins, presets,
  day/night, and creator Phase 2 in this lane: prove what is landed, open
  nothing for what is already there, and surface the gated decision.

## Percentages (fonts item only)

- Mars picks trio: 2/3 shipped = 67%, 1/3 pending = 33%.
- Game font files in src/assets/fonts/: 17/17 present = 100% of the shipped set.
- Font options in fonts.ts: 16/25 shipped = 64%, 8/25 slot = 32%,
  1/25 pending = 4%.
- Font roles wired: 6/6 = 100%.
- Custom logo font: 0/73 glyphs built = 0% (Mars decision owed).
- Fonts item overall: the shippable portion is 100% landed; the item as a
  whole cannot reach 100% until the two Mars decisions above are made.
  No percentage is claimed for the gated portion beyond the splits above.

## Exact Mars decisions owed (no worker action taken on either)

1. Behance Y2K Typeface (gallery 173066117, Kilo/Roadam): approve a route
   to obtain the file (including any sign-in / licence / payment), or
   approve dropping/substituting it. Until then it stays 'pending' and
   falls back to the default stack.
2. Custom logo font: decide lettering source/design direction for a new
   build (prior attempt rejected as unrecognizable shards). Until then it
   stays GAP 0/1 and the logo remains PNG, never font text.

## Guards compliance

- 0 deletions, 0 force-pushes, 0 merges, 0 publishes/deploys, 0 outward
  messages, 0 payments, 0 changes to default title/menu, 0 changes to logo
  PNG, PR #116 and all other open Land PRs untouched, no painted/title
  backgrounds, research, day/night, Gabu relabel, skins, presets, or
  creator work bundled or touched.
- Raw check output: /tmp/fonts_verify.out, /tmp/fonts_verify.json (ephemeral;
  the evidence above is the durable record in this file).
