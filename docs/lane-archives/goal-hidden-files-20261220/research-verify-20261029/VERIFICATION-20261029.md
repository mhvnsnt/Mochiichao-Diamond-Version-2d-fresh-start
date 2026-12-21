# UI Art lane — research-finish verification (verification-first worker)

Date: Thu 2026-10-29 ~12:01–12:15 CDT
Repo: mhvnsnt/Mochiichao-Diamond-Version-2d-fresh-start
Main head checked (GitHub API, branch `main`): `846741249a16d0866d30ca8ba651153183abb1d3`
Head commit message: "Merge pull request #117 from mhvnsnt/land/ed-gag-v4-1-20261029"
Main tree at that head: 26,541 entries, not truncated.
Authority rule applied: main tree is the authority; local files were NOT used as evidence.

## (a) Yellow intro research — DONE ON MAIN

- `docs/research/yellow-intro-structure-mochiichao-translation.md`
  - Size: 10,775 bytes
  - Blob SHA: `76663f2f00efe977b25715d4c025f31713ca581f`
  - Content: Yellow intro structure from pokeyellow `engine/movie/intro_yellow.asm`
    (PlayIntroScene + 18-scene jumptable), `title_yellow.asm`, and the Yellow path
    of `title.asm`. States: "intro/title research 12/12 games = 100% for
    game-structure coverage."
- Supporting, also on main:
  - `docs/research/intro-title-12-games-platinum-options-finish.md`
    - Size: 9,769 bytes
    - Blob SHA: `00384c59e83b82a9299bd88650ff9208e28b777b`
    - Closes the Platinum options sub-item PR #154 left owed (7/7 entries,
      6/6 defaults, 9/9 menu states) and re-counts Yellow at 18/18 scenes.
  - `docs/ui-art/intro-title-scene-art-research-100pct.md`
    - Size: 11,290 bytes
    - Blob SHA: `260f5ccf4e9b8f5932bef5d5abec82a0d66ccc22`
- Verdict (a): SHIPPED. Nothing missing, nothing to land.
- Note, NOT a research gap: the Yellow doc lists NEED TO MAKE implementation
  items (IntroSequence settle verification, scene-index palette hook, intro
  track). Those are game implementation, not research finish, and are out of
  scope for this worker (and would touch game code, not docs).

## (b) Diamond deep-logic research — DONE ON MAIN

- `docs/research/diamond-deep-title-logic.md`
  - Size: 8,573 bytes
  - Blob SHA: `71660bef33e93e6b3a0c470ca48c71dd3e954a2c`
  - Content header: "Diamond deep title logic — full extraction (5/5)".
    Pieces: (1) title monster-animation setup, (2) per-creature 6-state
    animation state machine with hop tables and staggered thresholds,
    (3) titledemo NARC inventory (19 members), (4) op_demo NARC inventory
    (74 members), (5) closing piece per the 2026-10-25 1/5 → 5/5 finish.
    Sources: pokediamond `arm9/src/filesystem.c`, overlay 63 title files,
    `files/demo/title/` and `files/graphic/opening/` trees.
- Verdict (b): SHIPPED. Nothing missing, nothing to land.
- Note, NOT a research gap: the doc lists NEED TO MAKE implementation items
  (6-state machine, hop tables, titledemo-style asset list). Implementation,
  not research finish — out of scope here.

## (c) Five color-artifact lab studies — DONE ON MAIN

- `docs/research/color-neurochemistry-design.md`
  - Size: 48,172 bytes (47,591 chars decoded)
  - Blob SHA: `b0259362d287fe0ce28dbb53835578f03b99ca05`
  - Appended section: "Lab studies added 2026-10-26 (UI lane research finish)",
    with the standing caveat kept verbatim at its top (no lab study measures
    neurotransmitter release from a specific menu colour, density, or fade;
    the studies measure signals during gameplay / rewarded play / animal
    interaction / group singing, not menu use).
  - Study 1/5 — Dopamine during gameplay (Koepp et al., 1998, Nature 393:266–268)
  - Study 2/5 — Dopamine during rewarded Tetris, return to baseline (Kim et al.)
  - Study 3/5 — Oxytocin and serotonin during dog interaction (Santaniello et al., 2025)
  - Study 4/5 — Cat–owner oxytocin correlation and proximity (Takagi et al., 2026)
  - Study 5/5 — Group singing, pain threshold as endorphin proxy (Weinstein et al., 2016)
  - Closing count line in the file: "lab studies added 5/5 = 100%".
- Searched for any separate lab-study file elsewhere on main: none exists under
  `docs/research/`, `docs/ui-art/`, or `docs/landing/` beyond this section, and
  no separate file is owed — the five studies live in the color doc's appended
  section, which is where PR #154's follow-up doc says they landed.
- Verdict (c): SHIPPED. Nothing missing, nothing to land.

## PR opened?

NO PR OPENED — deliberately, same as the fonts worker pattern. All three
shippable research items are already on main at the checked head, with file
paths, sizes, and SHAs above. There is no concrete, landable docs/spec addition
left in this item: fabricating a sixth study, re-stating the five studies in a
second file, or converting the NEED TO MAKE implementation items into a docs
PR would add duplication, not finish anything.

## Guards honoured

- 0 file deletions; no force-push; PR-only (no PR was needed, so nothing pushed).
- No merge, no publish, no playtest claimed.
- Locked default title/menu (`src/lib/lockedV32Menu.ts`) untouched; logo PNG
  untouched; open PRs #10/#11/#12/#102/#108 untouched; no other lane's work
  touched; fonts, painted backgrounds, day/night wiring, skins, presets,
  creator work, and the Gabu relabel NOT bundled.
- No outward messages, no payments, no Mars decision requested by this worker.

## What still needs Mars (research-finish item: NOTHING)

- Research finish (a)+(b)+(c): 3/3 = 100% on main. No Mars decision, contact,
  payment, or missing file blocks this item.
- Adjacent items that remain open but are NOT this item, named only so they
  are not mistaken for research-finish gaps:
  - Whether Mochiichao keeps a Platinum-style confirm-on-change options prompt
    (flagged as a Mars decision in the Platinum options doc, §1d).
  - Implementation of the Yellow intro scenes, Diamond 6-state title machine,
    and title/opening asset lists in game code (NEED TO MAKE rows in the docs).
  - A/B-testing of the color doc's design recommendations, which the doc
    itself says no lab study validates.
