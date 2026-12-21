# Gabu #148 → #150 relabel — diff of staging vs RESTORED main (read-only, no PR)

Date: 2026-10-29 (this run)
Main verified this run: `25fdeec8a6cdd1bd68b98a74efd4ed55dd6a38cf`
(merge of PR #100, Dorowani runtime frames; PR #99 full-tree restore already merged as
`8995aac3`). Main tree: 26,243 entries, 233/233 `src/assets/sprites-2d/` files.
Method: GitHub API read-only (repo `mhvnsnt/Mochiichao-Diamond-Version-2d-fresh-start`,
branch main at that SHA). Full recursive tree fetched (not truncated); contents fetched
via git-blob API for every exact-path match plus the cross-path alternatives and
`src/data/core/species.json` below. No token/key in this file or any log.
No PR opened, pushed, or merged. Nothing modified in place, deleted, or cleaned.

## Source staging (unchanged by this run)

`~/workspace/mochiichao-work/sprites-bake/relabel-gabu-150-staging-20261029/`
— 59 staged copies + `CHECKPOINT-RELABEL-GABU-150-20261029.md` (60 files recursive).
Originals under `~/workspace/mochiichao-work/` untouched; every staged copy's local
original still exists and still differs from its staged copy only in Gabu labels
(verified again this run: all 59 originals present, all 59 differ from staged).

## Headline counts (percentage rule — counts behind every figure)

Staged files diffed: 59.

- Already #150 on main: **0 / 59 = 0%**
- Still needs staged replacement (path exists on main, still carries Gabu #148): **10 / 59 = 16.9%**
- Path absent on main (staged path does not exist on main at all): **49 / 59 = 83.1%**
- Uncertain — keep (could not be resolved): **0 / 59 = 0%**

Every staged file was resolved by exact-path lookup in the 26,243-entry main tree
plus a content fetch for each exact match. No staged file was left indeterminate.

**Bottom line: the relabel is NOT done on main, and a PR is still needed — but it is
a 10-file replacement PR, not a 59-file PR.** The other 49 staged files are not
replacements at all: their paths were never on main, so carrying them would ADD
local-only lane files to the repo, which is a separate scope decision (see Next step).

## Verdict table — all 59 staged files

Paths below are repo-relative (= staging-relative, rooted at
`~/workspace/mochiichao-work/`). "Main still #148" means the fetched main content
was checked and contains Gabu #148 label(s) and zero Gabu #150 labels.

### Still needs staged replacement — 10 files (16.9%)

| # | Path | Main state this run |
|---|---|---|
| 1 | `sprite-art/CANON-DRAFT-LIKENESSES.md` | Still #148: `Gabu #148` ×1. Local original == main byte-for-byte; staged differs only in the label. Clean label-only replacement. |
| 2 | `sprite-art/MARS-WORD-DOSSIER-20261027.md` | Still #148: `Gabu (#148)` ×1, `147/148` ×2. Local original == main. Clean. |
| 3 | `sprite-art/animation/expanded-scope/pivot-2d-20261026/REPLACEMENT-MAPPING-2026-10-26.md` | Still #148: `Gabu (#148)` ×1, `147/148` ×5, `#147/#148` ×1. Local original == main. Clean. |
| 4 | `sprite-art/animation/expanded-scope/pivot-2d-20261026/pivot-2d-20261026-manifest.json` | Still #148: `"roster_id": "148"` ×1. Local original == main. Clean. |
| 5 | `sprite-art/animation/idle/IDLE-TIMING-RECONCILIATION.md` | Still #148: at least `#147/#148` ×1 (pattern scan; staged copy is the label-only relabel of the local original, and local original == main). Clean. |
| 6 | `sprite-art/animation/idle/gabu/gabu.idle.timing-20261026.json` | Still #148: `"roster": "148"` ×1. Local original == main. Clean. |
| 7 | `sprite-art/animation/treatments/STEP4-VFX-SOUND-HOOKUP.md` | Still #148: `Gabu (148)` ×1. Local original == main. Clean. |
| 8 | `sprite-art/animation/treatments/creatureCries.js` | Still #148: `creatureId: '148'` ×1. Local original == main. Clean. |
| 9 | `sprite-art/game-ready/gabu/gabu.manifest.locked.json` | Still #148: `"roster_id": "148"` ×1. Local original == main. Clean. Same blob SHA as `src/assets/sprite-atlases/gabu/gabu.manifest.locked.json` on main (see out-of-staging notes). |
| 10 | `sprite-art/overworld/CHECKPOINT-STEP3-CONTINUATION.md` | Still #148: `Gabu #148` ×1 — BUT DIVERGENT, see note. Main copy is 19,253 bytes; local/staged copy is 20,183 bytes. Diffed this run: the only main-vs-local difference besides the Gabu label is that the local copy appends a "SEGMENT E — RESULT" section recording PR #93 merged (merge SHA `7c1e5409a2edf3fa9b563861ea701df86540d3fb`), which the on-main copy ends before ("in-flight note"). Direction is safe (local is newer, it adds the merge record, it does not overwrite newer main work) — but a future PR must disclose that this file is NOT label-only: it also carries the Segment E merge record. Do not describe it as a label-only change. |

Clean label-only replacements among the 10: 9. Divergent-but-newer: 1 (file 10).

### Path absent on main — 49 files (83.1%)

These staged paths do not exist anywhere on main at that exact path. A future PR
carrying one would be an ADDITION of a local-only file, not a fix to an on-main file.
Sub-counts: `sprite-art/` absent 31 / 41 staged sprite-art files (75.6%);
`sprites-bake/` absent 18 / 18 staged sprites-bake files (100% — main's
`sprites-bake/` tree holds only 61 entries, all under
`sprites-bake/sheets-2d-20261027-0731-use-these-new-edit/`, with zero overlap).

sprite-art absent (31):
- `sprite-art/ATLAS-RECONCILIATION-REPORT.md`
- `sprite-art/CHECKPOINT-ATLAS-RECONCILIATION.md`
- `sprite-art/CHECKPOINT-COORDINATOR.md`
- `sprite-art/CHECKPOINT-IDLE-RECONCILIATION.md`
- `sprite-art/CHECKPOINT-PHASE-A.md`
- `sprite-art/GAME-INTEGRATION-ART-GAP.md`
- `sprite-art/GAME-INTEGRATION-BUILD-QUEUE.md`
- `sprite-art/NEXT-STEPS-AUDIT.md`
- `sprite-art/NEXT-STEPS-QA.md`
- `sprite-art/PRODUCER-NEXT-STEPS.md`
- `sprite-art/SPRITE-LANE-100-PERCENT-CHECKLIST.md` — note: a DIFFERENT copy exists on main at `docs/sprite-art/SPRITE-LANE-100-PERCENT-CHECKLIST.md`, still #148 (`Gabu #148` ×2, `#148 Gabu` ×1). That docs copy is not this staged path and is listed under out-of-staging notes, not counted here.
- `sprite-art/TITLE-RECONCILIATION.md`
- `sprite-art/TITLE-SEQUENCE-ART-SPEC.md`
- `sprite-art/_recon-scratch/main_manifests_summary.txt`
- `sprite-art/_recon-scratch/per_set_table.json`
- `sprite-art/_recon-scratch/write_report.py`
- `sprite-art/animation/expanded-scope/mochiodex-20261026/DexView-mochiodex-staged-20261026.tsx`
- `sprite-art/animation/expanded-scope/mochiodex-20261026/build_manifest.py` — note: an unrelated same-basename file exists at `show/production/tooling/build-manifest/build_manifest.py`; not this file.
- `sprite-art/animation/expanded-scope/mochiodex-20261026/dexEntryMedia-20261026.json` — note: a DIFFERENT, live copy exists at `src/lib/generated/dexEntryMedia-20261026.json`, still `"148": { folder: "gabu" }` (see out-of-staging notes). The staged copy (27,222 bytes, `VERIFY-FROM-MAIN-AT-PR-TIME` statuses) is not the same content as the src copy (26,102 bytes, `RESOLVED-FROM-MAIN` statuses).
- `sprite-art/animation/expanded-scope/walk-gate-black2-20261026/build_walk_gate_sheet_20261026.py`
- `sprite-art/animation/idle/_audit_idle_reconciliation.py`
- `sprite-art/animation/idle/gabu/gabu.idle.reconciled-20261025.json`
- `sprite-art/atlases/_tools/batch_run.py`
- `sprite-art/atlases/gabu/gabu.manifest-clean.json`
- `sprite-art/atlases/gabu/gabu.manifest.json` — note: a different live manifest exists at `src/assets/sprites/gabu/gabu.manifest.json`, still `"roster_id": "148"` (see out-of-staging notes).
- `sprite-art/atlases/gabu/gabu.manifest.locked.json`
- `sprite-art/gabu/gabu_manifest.json`
- `sprite-art/game-ready-canonical/gabu/gabu.manifest.locked.json`
- `sprite-art/sprite-art-lane-log.md` — note: a DIFFERENT copy exists on main at `docs/sprite-art-lane-log.md`, still `Gabu #148` ×1 (see out-of-staging notes).
- `sprite-art/title/starter-descriptor-wording-s2-v1.md`
- `sprite-art/title/starter-presentation-composition-v1.md` — note: a DIFFERENT copy exists at `src/assets/title/starter-presentation-composition-v1.md`, still `Gabu #148` ×1 (see out-of-staging notes).

sprites-bake absent (18):
- `sprites-bake/rigged/RIG-FIX-RESEARCH.md` — note: a DIFFERENT file of this name exists on main at `sprite-art/3d-checkpoint-2026-10-26/rigged/RIG-FIX-RESEARCH.md`, still `Gabu #148` ×2 (see out-of-staging notes).
- `sprites-bake/rigged/gabu/gabu_rig_manifest.json`
- `sprites-bake/rigged/unirig-prep/RUNBOOK.md`
- `sprites-bake/rigged/unirig-prep/kaggle_unirig_dorowani_gabu.py`
- `sprites-bake/rigged/unirig-prep/launch-ready/README-LAUNCH.md`
- `sprites-bake/rigged/unirig-prep/launch-ready/kaggle_unirig_dorowani_gabu.py`
- `sprites-bake/rigged/unirig-prep/launch-ready/unirig_dorowani_gabu.ipynb`
- `sprites-bake/rigged/unirig-prep/launch-ready/upload-manifest.json`
- `sprites-bake/rigged/unirig-prep/revised-pins/kaggle_unirig_dorowani_gabu.py`
- `sprites-bake/rigged/unirig-prep/revised-pins/unirig_dorowani_gabu.ipynb`
- `sprites-bake/rigged/v2-work/REPAIR-DESIGN.md`
- `sprites-bake/sheets-2d-20261027/SOURCE-LABEL-2D.md`
- `sprites-bake/sheets-2d-20261027/SOURCE-MAPPING-20261027.md`
- `sprites-bake/sheets-2d-20261027/SUPERSEDED-DO-NOT-USE.md`
- `sprites-bake/sheets-2d-20261027/build_sheets_2d.py`
- `sprites-bake/sheets-rigged/STRIP-EYECHECK-2026-10-27-0146-CDT.md`
- `sprites-bake/sheets-v2/gabu/gabu.manifest-v2.json`
- `sprites-bake/sheets/gabu/gabu.manifest.json`

### Already #150 on main — 0 files (0%)

None. No staged path on main carries Gabu #150 in any form checked.

### Uncertain — keep — 0 files (0%)

None. No staged file was left unresolved. (Items outside the 59-file staged set
that need a judgment call are listed separately below and are NOT counted here.)

## Species data — special attention (NOT in the staged set)

The staging covers only `sprite-art/` + `sprites-bake/` local files; it contains
no `species.json`. Checked separately on main:

- `src/data/core/species.json` — structured Gabu entry is ALREADY #150:
  `species[48]` = `{"id": "150", "name": "Gabu", ...}`. The data relabel landed.
- The same file's provenance/history prose still mentions the old number:
  `Gabu (148)` ×1 and `147/148` ×4, in passages that describe the history
  ("assembled from dex registry (id 148)", "added as the first two of Gen 2",
  "Moved the same day to dex 150 by the owner's canonical ruling").
  These are historical narrative, including a passage that already records the
  move to 150. Recommendation: LEAVE the prose as history — do not blanket-relabel
  it, and do not count it as "still needs replacement." Any prose change is a
  separate Mars decision, not part of this relabel diff.
- No other staged file touches species data, so nothing in the 59-file staging
  changes the species-data verdict: data field done, prose history intentionally left.

## Out-of-staging stale #148 found on main (NOT counted in the 59)

Discovered while checking cross-path alternatives. These are live or docs files
on main that still carry Gabu #148 but are NOT in the staging set, so a PR from
the staging alone would NOT fix them. They are owed items for a separate,
later run — flagged here, not fixed here:

1. `src/lib/generated/dexEntryMedia-20261026.json` — `"148": { "folder": "gabu", ... }` still stale (the only `148` in that file). Game-facing generated data; arguably higher priority than lane docs.
2. `src/assets/sprites/gabu/gabu.manifest.json` — `"roster_id": "148"` still stale. Game-facing asset manifest.
3. `src/assets/sprite-atlases/gabu/gabu.manifest.locked.json` — `"roster_id": "148"` still stale (identical blob to the staged `sprite-art/game-ready/` manifest).
4. `docs/sprite-art/SPRITE-LANE-100-PERCENT-CHECKLIST.md` — `Gabu #148` ×2, `#148 Gabu` ×1.
5. `docs/sprite-art-lane-log.md` — `Gabu #148` ×1.
6. `sprite-art/3d-checkpoint-2026-10-26/rigged/RIG-FIX-RESEARCH.md` — `Gabu #148` ×2 (different file from the staged `sprites-bake/rigged/` version).
7. `src/assets/title/starter-presentation-composition-v1.md` — `Gabu #148` ×1.
8. Game-code references noted in the staging checkpoint (`src/lib/spriteSheets.ts`,
   ArenaBattleView, CreaturePortrait, validate-reference, FullWorldMaps) were
   out of this diff's scope and were NOT checked here; they remain owed to a
   wiring run, as the checkpoint already states.

## Gate status

The staging checkpoint's hard gate (PR #99 merged AND main verified restored)
is now satisfied in part: PR #99 merged (`8995aac3`), PR #100 merged
(`25fdeec8`), main verified at `25fdeec8…` with 26,243 tree entries and
233/233 `src/assets/sprites-2d/` files. That gate clearance is what made this
diff possible. It does NOT by itself authorize opening a PR — the next step
below is a recommendation for a future run / Mars decision, and this run
opened nothing.

## Exact next step (no PR from this run)

1. **Future relabel PR, when authorized, carries exactly these 10 files** at
   their exact paths (staged copies, #150 labels):
   `sprite-art/CANON-DRAFT-LIKENESSES.md`,
   `sprite-art/MARS-WORD-DOSSIER-20261027.md`,
   `sprite-art/animation/expanded-scope/pivot-2d-20261026/REPLACEMENT-MAPPING-2026-10-26.md`,
   `sprite-art/animation/expanded-scope/pivot-2d-20261026/pivot-2d-20261026-manifest.json`,
   `sprite-art/animation/idle/IDLE-TIMING-RECONCILIATION.md`,
   `sprite-art/animation/idle/gabu/gabu.idle.timing-20261026.json`,
   `sprite-art/animation/treatments/STEP4-VFX-SOUND-HOOKUP.md`,
   `sprite-art/animation/treatments/creatureCries.js`,
   `sprite-art/game-ready/gabu/gabu.manifest.locked.json`,
   `sprite-art/overworld/CHECKPOINT-STEP3-CONTINUATION.md` (with its Segment E
   merge-record addition disclosed in the PR description — not label-only).
   PR-only via Contents API, 0 deletions, main never force-pushed, merge gate
   before any merge — same standing rules.
2. **Do NOT bundle the 49 absent files into that PR by default.** They are
   local-only lane logs, checkpoints, scratch, and bake scripts that were never
   on main. Whether they belong in the repo at those paths is a lane/Mars
   scope decision first; if the answer is yes, they go as a separate,
   explicitly-labelled additions PR, not silently inside a "relabel" PR.
3. **Separate follow-up (not this staging):** the out-of-staging stale files
   above — especially the game-facing `src/` manifests and dexEntryMedia —
   need their own relabel pass, and the species.json prose needs an explicit
   leave-as-history vs rewrite decision. Neither is fixed by the 10-file PR.
4. **No PR is needed for species data itself:** the structured Gabu entry on
   main is already id `150`.

## What this run did NOT do

No PR opened, pushed, or merged. No file modified in place. No deletion.
No disc cleanup. No claim that the relabel is done or merged. The staging
directory and its checkpoint are unchanged.
