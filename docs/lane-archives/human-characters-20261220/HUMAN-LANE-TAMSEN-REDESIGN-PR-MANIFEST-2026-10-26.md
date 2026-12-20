# Human lane — Tamsen redesign follow-up PR manifest (2026-10-26)

## Result: DRAFT PR #238, NOT merged
- PR: https://github.com/mhvnsnt/Mochiichao-Diamond-Version-2d-fresh-start/pull/238
- Title: "[DRAFT] Human lane Tamsen redesign 8/8 — additions only, DO NOT MERGE"
- Branch: `feature/human-lane-tamsen-redesign-20261026`, cut from main `419bd7fac96fd5ee6e8072ce2ea4db3d501b532f`
- Head at verification: `96d301dccd19f9a5f91bb860ef5c48e7ada2f055`
- State: draft=true, open, merged=false
- Mergeability at verification: mergeable=true, mergeable_state=clean

## Route chosen: standalone follow-up, NOT added to PR #234
- #234 was created, verified, and reported as a Tamsen-held-out payload (263 files, +6254/−0).
  Mutating it after that verification would invalidate its manifest and mix a newly
  confirmed item into a draft Mars was told excludes Tamsen.
- The standalone branch's paths are disjoint from #234's (all `*tamsen-redesign*`
  filenames, verified absent on both main and the #234 branch before upload), so
  #234 and #238 merge independently with no conflict between them.

## Payload: 10 files, all added, 0 deletions, 0 code files
All under `src/assets/human-characters/in-game-sheets/`, representing Tamsen's 8/8 steps
(atlas + manifest count as one step):
1. `media-generation-admin-tamsen-redesign-model-v1-2026-10-26.webp` (154,150 B)
2. `media-generation-admin-tamsen-redesign-world-v1-2026-10-26.webp` (154,192 B)
3. `media-generation-admin-tamsen-redesign-walk-v1-2026-10-26.webp` (166,470 B)
4. `media-generation-admin-tamsen-redesign-battle-front-v1-2026-10-26.webp` (177,604 B)
5. `media-generation-admin-tamsen-redesign-battle-back-v1-2026-10-26.webp` (142,492 B)
6. `media-generation-admin-tamsen-redesign-portrait-v1-2026-10-26.webp` (223,700 B)
7. `admin-tamsen-redesign-atlas-64x64-2026-10-26.png` (45,482 B, 256x256 RGBA)
8. `admin-tamsen-redesign-atlas-manifest-2026-10-26.json` (2,075 B)
9. `admin-tamsen-redesign-step8-2026-10-26.json` (4,569 B)
10. `admin-tamsen-redesign-show-2026-10-26.png` (2,369,956 B)
- Total: 3,440,690 bytes (~3.28 MiB). GitHub reports additions=2 lines because the
  8 binary files add 0 lines and only the 2 JSON files add lines — that is a line
  count, not a file count. Changed files = 10, deletions = 0.
- NO old Tamsin file is in this PR (asserted in the upload script and re-verified
  from the PR file list). Note: the step-8 JSON itself contains a
  `superseded_do_not_use` list naming old Tamsin filenames as provenance — that is
  a name list inside the redesign JSON, not old files shipped.

## Gates run (evidence)
- Authenticated as GitHub user `mhvnsnt` via the custom.github-api helper before any write.
- All 10 target paths returned 404 on main AND on the #234 branch before upload.
- All 10 uploads returned 201 with blob SHAs.
- PR file list re-fetched: 10/10 status=added, 0 modifications, 0 deletions,
  0 `tamsin` filenames, 0 code files (.ts/.tsx/.js/.css).
- Local validation before upload: both JSONs parse; all 6 webp files start RIFF/WEBP;
  atlas PNG is 256x256; show PNG is 900x7080.
- No source file references these files: grep for `tamsen` across the work clone's
  `src/` returns nothing, so the payload is unimported by the build graph.

## Gate OWED before any merge (not claimed)
- A full fresh-clone `npm install` + lint + Vite build at the PR head was ATTEMPTED
  and could not be completed in this run: a /tmp clone failed on /tmp's 512 MB tmpfs
  limit, and a home-disk clone was still downloading at ~142 MB after ~13 minutes
  (a sibling #234 gate worker is cloning the same repo concurrently). The clone was
  cleaned up; nothing was committed from the dirty work clone.
- By construction the payload cannot change build output (0 build-graph files,
  unimported), but that is NOT a substitute for the fresh-clone build pass — run it
  before merging, same as #234's owed gate. Do NOT merge #238 on this manifest alone.

## Counting (percentages with counts, per Mars's rule)
- Human art confirmed: 432/432 = 100% (core 280 + dojo/elite 72 + admin 80, Tamsen 8 included).
- #234 alone, if merged: on-main art 424/432 = 98.1%.
- #238 alone, if merged: on-main art 8/432 from this PR only (its paths are not on main today).
- #234 AND #238 both merged: on-main art 432/432 = 100%.
- Neither PR is merged yet, so on-main art from this batch is still 0/432 from
  these two drafts, and the batch is 0/432 = 0% wired into the game (not imported
  by humanSheets.ts) and 0% live.

## Standing flags carried (confirmed as shown, not re-rendered)
Blazer hip-length vs briefed knee-length; headset cup side varies model/portrait vs
world; antenna pin mirrors onto backs; walk is stride phases only, not four
directions; battle front has a generator-added extra lapel clip, doubled belt row,
oversized extended hand in perspective.
