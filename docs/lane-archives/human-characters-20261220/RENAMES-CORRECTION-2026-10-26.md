# Rename correction — first names only — 2026-10-26

Status: STAGED ONLY, NEW dated correction file. No staged file was rewritten
in place by this audit. A wiring worker applies the corrected forms below
to new dated files / the PR branch; it does not silently edit Mars-seen
files, and it does not edit any file on a main repo branch.
Lock: Mars 2026-10-26 ~16:56 CDT — first names only, no last names.
Surnames Vale / Bolt / Potts are dropped as AI slop.

## Correct forms (use these everywhere, verbatim)

- Broker = Wisteria (not Wisteria Vale)
- Mechanic = Tessa (not Tessa Bolt)
- Cook = Saffron (not Saffron Potts)
- Stall = "Tessa & Saffron's Supply" (this form was already first-name-only
  in the worked examples; it does not change, it is confirmed here)

## Method

Grep over ~/workspace/mochiichao-work/human-characters/ (*.md, *.json, *.ts),
excluding media-generation metadata files, for the full forms
"Wisteria Vale", "Tessa Bolt", "Saffron Potts" and for standalone
Vale / Bolt / Potts. Every occurrence found is listed below by file and
line, with the corrected form for that line.

## Occurrences found: 18 name-occurrences on 11 lines, in 3 files

Count rule: each full name on a line counts once, even when a line mentions
two of the three names (for example a worked example naming both Tessa and
Saffron). 18 = Wisteria Vale 4 + Tessa Bolt 7 + Saffron Potts 7.
Distinct lines: 11. Files: 3.

### File 1: REPRESENTATION-RENAMES-IWAO-OPEN-DOJO-ADMIN-CODE-2026-10-26.md — 4 lines

- Line 19: "Wisteria Vale" (recommended broker option) -> Wisteria.
- Line 26: "Tessa Bolt" (recommended mechanic option) -> Tessa.
- Line 33: "Saffron Potts" (recommended cook option) -> Saffron.
  Note: line 33 also mentions "Tessa Bolt" in the pairing sentence
  ("pairs naturally with Tessa Bolt") -> that mention also becomes Tessa.
  So line 33 carries 2 name-occurrences (Saffron Potts + Tessa Bolt).
- Line 35: "Cleo Bunsen" option line mentions "Saffron Potts" in comparison
  ("Slightly more cartoon than Saffron Potts") -> Saffron.
  (Cleo Bunsen itself is an unpicked option, not a locked name; only the
  Saffron Potts mention on this line is corrected. Bunsen is not a locked
  surname to strip here because Cleo was never picked.)

File 1 subtotal: Wisteria Vale 1, Tessa Bolt 2 (lines 26, 33), Saffron Potts 2
(lines 33, 35) = 5 occurrences on 4 lines.

### File 2: dialogue-2026-10-26/show-sheets-2026-10-26/show-sheet-rename-picks-2026-10-26.md — 5 lines

- Line 11: worked example "Tessa Bolt + Saffron Potts = Tessa & Saffron's
  Supply" -> "Tessa + Saffron = Tessa & Saffron's Supply". 2 occurrences.
- Line 16: "Wisteria Vale" (recommended broker) -> Wisteria. 1 occurrence.
- Line 22: "Tessa Bolt" (recommended mechanic) -> Tessa. 1 occurrence.
- Line 28: "Saffron Potts" (recommended cook) -> Saffron. 1 occurrence.
- Line 33: "If Tessa Bolt + Saffron Potts: Tessa & Saffron's Supply"
  -> "If Tessa + Saffron: Tessa & Saffron's Supply". 2 occurrences.

File 2 subtotal: Wisteria Vale 1, Tessa Bolt 3 (lines 11, 22, 33),
Saffron Potts 3 (lines 11, 28, 33) = 7 occurrences on 5 lines.

### File 3: dialogue-2026-10-26/show-sheets-2026-10-26/index-update-2026-10-26.md — 2 lines

- Line 31: "recommended: Wisteria Vale / Tessa Bolt / Saffron Potts"
  -> "recommended: Wisteria / Tessa / Saffron". 3 occurrences.
- Line 68: same recommended trio, same correction. 3 occurrences.

File 3 subtotal: Wisteria Vale 2, Tessa Bolt 2, Saffron Potts 2 = 6 occurrences
on 2 lines.

### Totals check

- Wisteria Vale: 1 (file 1) + 1 (file 2) + 2 (file 3) = 4.
- Tessa Bolt: 2 + 3 + 2 = 7.
- Saffron Potts: 2 + 3 + 2 = 7.
- Total: 4 + 7 + 7 = 18 name-occurrences on 11 distinct lines in 3 files.
- No other staged Human-lane file contained any of the three full forms.
  (Dialogue drafts, Ink files, and capsule files contain none of them.)

## Explicitly NOT corrected (do not touch)

- OTHER-REPOS-CANON-SEARCH-2026-10-26.md line 103: "Ryn Vale". Ryn Vale is
  a different, unrelated proposed name (a younger, sharper hacker-leader
  candidate in that search file), NOT the broker, mechanic, or cook. It is
  not a broker/mechanic/cook surname occurrence, so it is left exactly as
  written and flagged here so no worker "corrects" it by mistake.
- Unpicked option surnames (Seren Marlowe, Noa Quill, Molly Gear,
  Dottie Sparks, Mina Simmer, Cleo Bunsen): these were never picked and
  are not locked names. They are not stripped by this correction; they
  simply stay as unpicked options in their historical option files.
- The stall name "Tessa & Saffron's Supply" already uses first names only
  and is confirmed unchanged.

## What the wiring worker must do (not done here)

- In any new dated file or PR-branch file that carries these characters,
  use Wisteria, Tessa, Saffron only; never reintroduce Vale, Bolt, or Potts
  for them.
- Do not edit the three source files above in place; they are the audit
  trail. If a PR branch needs corrected copies, make new dated copies.
