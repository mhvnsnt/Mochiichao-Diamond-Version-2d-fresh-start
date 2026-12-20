# Creature Mode lane archive — 2026-12-20

Mars order 2026-12-20: push existing lane work to the repo; Mochiichao is
PAUSED. This archive preserves previously local-only Creature Mode lane
material. Nothing here wires new features or art into the game, and no
game code (`src/`) is changed by this archive.

## Contents

- `shadowfix/` — Razorgater down walk-frame ground-shadow checkpoint,
  2026-10-26 (10 files, including the show sheet, the ellipse-strip test
  output `test/razorgater_walk_down_0_shadowfree.png`, the original test
  frames, `ellipse_dry.json`, and the failed rembg/u2netp intermediates).
  **UNCONFIRMED — awaiting Mars's eye.** The shadowfree frame is NOT
  wired into the game and does NOT overwrite any walk frame. Shipping it
  requires Mars confirming the show sheet first; down_1 needed no cut.
- `push-scripts/` — the lane's historical GitHub API push scripts for
  Creature Mode Pass 2–8 and the shop buy-selection fix (9 files).
  Checked 2026-12-20: no credential values, tokens, or secrets in any
  script (they authenticate via the registered connector surrogate at
  run time). Historical record only; several carry stale PR titles from
  copy-paste and must not be re-run as-is.
  `publish_pass8_pages.py` and `publish_retest266_pages.py` were not
  present on disc at inventory time (2026-12-20); the undated
  `push_pull_swap_rule.py` was present and is included.

## Lane rules already in this repo (verified 2026-12-20)

- `docs/creature-mode-spec.md` — lane spec (also in Crystal main,
  byte-identical blob).
- `docs/creature-mode-pass2.md` … `docs/creature-mode-pass8.md` — pass
  records, including the cooldown table derivation (Pass 3), daycare
  structure from the FireRed daycare files (Pass 7), and egg /
  compatibility rule (Pass 8).
- `docs/shop-buy-selection-fix.md` — shop hover-selection fix record.
- `docs/pull-and-swap-rule.md` — pull-everything-then-swap rule.

Cooldown table note: the table in `src/lib/creatureCooldowns.ts` was
shown to Mars in full on 2026-10-26 and recorded as approved-as-shown;
any number Mars names later overrides it in that file only.

## Inventory at archive time (2026-12-20)

- Game code/docs/assets from Pass 2–8 and the shop fix: already merged
  on main (historical PRs #72, #87, #211, #217, #226, #230, #266 in
  pre-swap numbering; pull-swap doc via PR #294).
- This archive: the only previously local-only pushable lane material
  found (shadowfix checkpoint + push scripts + this manifest).
- Still owed (paused, not started): live playtest completion
  (Pass 3/4 steps, Pass 5 full verification), shadowfix confirmation
  (Mars's eye). No new building while paused.
