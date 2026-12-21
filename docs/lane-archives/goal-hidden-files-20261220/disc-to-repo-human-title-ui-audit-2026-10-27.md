# DISC-TO-REPO — Human / Title-BG / UI-Art lane audit + ship report, 2026-10-27

Worker: human/title-bg/UI-art lane. Main head at ship time: `359dbe1d`
(earlier in the day: `ae1d97e3` at 09:14 CDT check, `60b5e62d` at 08:25 CDT per the order —
main moved during the day; branches below were cut from `359dbe1d`).

## Non-duplication check (done first)
- PR #288 "Human 432 wiring" — was IN FLIGHT when the order was written; by the time this
  worker checked via API it was CLOSED + MERGED (2026-10-27T14:00:58Z, head
  `feature/human432-wiring-20261027`, sole file `src/lib/humanSheets.ts`).
  humanSheets.ts was NOT touched, #288 was NOT duplicated, no competing human-wiring PR opened.
- PR #286 Human 432 art-ship — already merged (115 files + manifest). Not re-shipped.
- PR #282 lockfile — NOT touched (Mars decision).

## Audit totals (disc vs main tree, git blob SHA match, main tree 12,539 blobs)
Raw disc-vs-main percentages are NOT shippable progress: most not-in-repo files are
raw media-generation takes, superseded iterations, or clone duplicates, not final sets.

| Root | Files | Bytes | SHA-match on main | Name-only (differs) | Not in repo |
|---|---|---|---|---|---|
| human-characters/ | 1,315 | 134,938,825 | 501 = 38.1% | 36 | 778 |
| ui-art/ | 1,236 | 316,020,666 | 213 = 17.2% | 8 | 1,012 |
| title-bg-work/ | full repo clone at old head f6205c18 (PR #149/#150 era), not a staging dir | — | — | — | — |
| TOTAL (human + ui) | 2,551 | 450,959,491 | 714 = 28.0% | 44 | 1,790 |

- Files >100 MB in the three roots: NONE.
- Title-bg-work uncommitted work (the only non-clone work in that root):
  `docs/title-backgrounds-layer-map.md` (+1 line) and `src/components/game/TitleScene.tsx`
  (+81/−7, v2 wind streaks + entrance). BOTH ALREADY ON MAIN — verified by API:
  main TitleScene contains v2Streak x13 and TITLE_CARD_ANIMATION_STYLES x2,
  main layer-map contains the "TitleScene v2 wiring" line, and the clone's
  `src/lib/titleActionShots.ts` blob SHA (`3b47d1aa…`) matches main exactly.
  The clone diff is STALE/SUPERSEDED. Shippable-new title-bg files: 0. The clone itself
  was NOT deleted (whole-clone, other lanes' scope; coordinator call).

## Shipped (PR-only, additions only, 0 deletions) — OPENED BUT UNGATED, NOT MERGED
Full npm gate (npm install, NOT npm ci) could NOT run: disc ~98% full (2.8G free);
no clone + npm install was attempted, to avoid data loss. Local validation done:
all JSON files in the batches parse OK; neither batch touches any .ts/.tsx code, so
no import/compile surface changed. Per the lane order, ungated batches are NOT merged.
Verification below is ON BRANCH (SHA match), NOT on main. Nothing in these batches
may be cleaned from disc until after merge + main SHA verification.

### PR #299 — Human staged ship (25 files, all "added", +1807/−0, mergeable clean)
https://github.com/mhvnsnt/Mochiichao-Diamond-Version-2d-fresh-start/pull/299
Branch `feature/human-staged-20261027`, head `4b11c5f6`, base `359dbe1d`.
Branch SHA verification: 25/25 files match disc git blob SHA.
- Three-quarter art: 3/3 on branch (logo, junkyard, Castagnoli-rose). On main: 0/3 until merge.
  Three-quarter total after merge: 25/26 = 96%; racing set still owed (1/26).
- Player A portrait 2026-10-27 (clean-named webp + show-sheet PNG + JSON): 3/3 on branch,
  SHOW-FIRST ONLY, NOT wired, atlas untouched. Raw-generation webp is byte-identical
  (md5 identical) and was deliberately NOT shipped twice.
- Falk brief + Luigi identity-check docs: 2/2 on branch. Falk art = 0/8 (gap, Mars input owed);
  Luigi = no new art by design (same person as shipped castagnoli slot).
- Dialogue show sheets: 16/16 new files on branch. The 2 show-sheet files already on main
  with different content (index-update, rename-picks) were NOT overwritten (additions-only rule).
- Manifest: docs/human-characters/HUMAN-LANE-SHIP-MANIFEST-2026-10-27.md.
- Per-batch main status: 0% on main (unmerged) / 100% branch-verified.

### PR #300 — UI-art docs ship (7 files, all "added", +782/−0, mergeable, state unstable*)
https://github.com/mhvnsnt/Mochiichao-Diamond-Version-2d-fresh-start/pull/300
Branch `feature/ui-art-docs-20261027`, head `50c88f68`, base `359dbe1d`.
Branch SHA verification: 7/7 files match disc git blob SHA.
- Docs: fonts-status, intro-stale-closure-fix, skins-wiring, ui-lane-recount,
  main-menu-need-list, intro-title-scene-art-research + manifest. Docs only.
- *`unstable` = CI check state, not a merge conflict (mergeable=true); still ungated, NOT merged.
- Per-batch main status: 0% on main (unmerged) / 100% branch-verified.
- Two press-start docs already on main (boot-title-pressstart-pull-local,
  hookup-title-pressstart-settings-v1) were NOT duplicated.

## Already in repo (examples, SHA-verified, not re-shipped)
- Title-bg v2 paintings (10/10) + phone crops in src/assets/title/; v1 paintings superseded.
- Locked UI assets: main logo, Heavensent logos, diamond subtitle, Y2K panel frames,
  locked v32 annotated menu (in docs/ui-art-options/ and/or src/assets/ui/).
- Human art shipped by #286; human wiring by #288; skins wiring by #156.

## HELD — names only, not in any public PR this run
- HELD-OFFICIAL / private-mirror conflict (coordinator note applies): true official
  assets must stay local-only in NO repo per the standing 2026-10-25 boundary.
  - ui-art/menu-editor-pokemon-settings-trace-20261026.md — proprietary trace;
    private-mirror candidate ONLY if Mars overrides the boundary, else HELD local-only.
  - ui-art/pokemon-ui-wiring-v1.md, pokemon-ui-wiring-v2.md, most-recent-pokemon-ui-v6.md,
    pokemon-vs-mochiichao-layout-v6.png, pokemon-version-wireframe-v7.png,
    pokemon-first-rule.md, settings-menu-creator-pokemon-style.png,
    ui-creator-pokemon-style.png, layout-editor-pokemon-style.png,
    font-fix-proof-20261026/*pokemon-base* screenshots — Pokemon-reference staging notes/
    comparison shots; NOT public-shipped. Route: coordinator/Mars call (private-mirror
    candidate vs HELD-OFFICIAL); none uploaded anywhere this run.
  - human-characters/POKEMON-PARITY-GAPS-2026-10-26.md,
    POKEMON-HUMAN-WIRING-RESEARCH-2026-10-26.md — parity research docs; held, same routing call.
  - ui-art/local-only/ (README-local-only.md, yogiferno-start-screen-local-only-20261025.png)
    — local-only by name; kept on disc.
  - human-characters/antagonists/castagnoli-v4-uploaded-source.jpg,
    castagnoli-v5-rose-uploaded-source.jpg — Mars-uploaded reference sources; only their
    webp derivatives were shipped (#286). Sources kept on disc, not public-shipped.
- HELD — modified, not additions (would overwrite main; additions-only rule):
  CANON-HUMAN-CHARACTERS.md, CHECKPOINT-2026-10-26.md, CONVERSATION-LOG-2026-10-25.md,
  REPRESENTATION-RENAMES-…-2026-10-26.md, dialogue show-sheet index-update +
  rename-picks, title-backgrounds-layer-map.md (ui-art copy), human-characters
  HUMAN-LANE-100-PR-MANIFEST-2026-10-26.md (case-variant of a main doc), player-a
  atlas PNGs (mom-*/player-a atlas variants differing from main).
- HELD — superseded / intermediates (not final, not shipped; kept on disc pending
  coordinator cleanup call, NOT deleted by this worker): raw media-generation takes
  (hundreds of webp + generation JSONs), menu v10–v31 PNGs, cloudpos/cloudemblem
  iteration PNGs/GIFs, title-bg v1 PNGs, title action videos v1/v2 (MP4s),
  title-bg paint/build scripts (title-creature-lane overlap), ui-art Chrome
  text-measure profile + .db/.db-wal/.db-journal files (regenerable/local tool state).
- HELD — no-art gaps (nothing to ship): Falk 8/8 steps (0/8, blocked on Mars look +
  team confirmation); racing three-quarter set (0/1 owed).
- HELD — other-lane staging elsewhere in mochiichao-work (NOT touched, overlap risk):
  title-biref-20261026, title-gate-clean, batch1-title-anim, title-zoom-work,
  title-press-settings-wiring, yogiferno-title-scene, title-creatures-9, etc.
  Title-bg-work clone .git is a 4K blob-less pointer (no .git objects on disc).

## Cleanup by this worker: 0 files deleted
No disc copy was deleted: the shipped batches are verified on BRANCH only, not on
main (PRs #299/#300 unmerged, ungated). Deleting now would delete sole verified
copies. Cleanup of the 32 shipped files becomes eligible ONLY after merge + API
size+SHA verification on main, and must then be logged in
disc-to-repo-cleanup-2026-10-27.md with path, SHA and main head per file.
Checkpoint files were not touched. Uncertain = kept.

## Claim status — NOT 100%
Human/title-bg/UI-art lane is NOT 100% in repo on main: shipped batches are 0% on main
until #299/#300 are gated and merged. Raw-disc percentages (human 38.1%, UI 17.2%
SHA-match) must not be quoted as lane progress — they count intermediates and
clone duplicates. After #299/#300 merge + main verification, the shippable staged
sets in scope (three-quarter 25/26, Player A portrait staged, Falk/Luigi docs,
dialogue show sheets, UI reports) will be in repo; Falk art, racing three-quarter,
and the HELD lists above will remain outstanding by design.
