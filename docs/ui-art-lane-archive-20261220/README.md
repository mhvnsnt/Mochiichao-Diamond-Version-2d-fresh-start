# UI Art lane disc archive — 2026-12-20

Mars order 2026-12-20: push all held local UI Art lane work to the repo,
nothing held hostage on disc. Mochiichao is paused; this is existing work
only, no new building. Additions only, 0 deletions. Locked default title/menu
untouched (these are archive copies under docs/, not wired into the game).

Contents (verified against main bdf89fb9 by git blob SHA before pushing;
only files whose exact content was NOT already on main are here):
- ui-art/ — missing files from ~/workspace/mochiichao-work/ui-art/
  (including animation frame folders, cutouts, proofs, specs, logs of record)
- menu-editor-tree/ — missing source/docs/public files from the local
  menu-editor tree snapshot (dist/ build output and node_modules excluded
  as rebuildable)
- menu-editor-shots/ — missing editor screenshots/logs/source copies
- fresh-start-clone-ui/ — UI component/view files from the dirty local
  fresh-start clone whose content was not on main
- ui-art-bookkeeping-20261220.tar.gz — 3,923 show-and-tell run logs and
  check snapshots (see ui-art-bookkeeping-manifest.json for per-file
  size + git blob SHA)
- ui-art-frames-manifest.json — per-file size + git blob SHA for the
  animation frame files under ui-art/

Held back, named in the lane report to Mars (not in this archive):
- ui-art/round2-extraction/ (49 files, pending Mars review; contains the
  banned traced-cloud regenerator build_cloud_asset.py)
- Chrome browser profiles found inside ui-art/text-measure-20261026/ and
  menu-editor-shots/ (cookies/history risk, never repo-bound)
- probe/bulk test junk files, dist/ build output, node_modules, .git packs,
  __pycache__ (rebuildable or not work)
