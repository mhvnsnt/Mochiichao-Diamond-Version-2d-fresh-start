# UI Art show-and-tell run — Wed 2026-10-28 ~22:58 CDT (job mochiichao-ui-art-show-and-tell)

## Verdict: CHANGE — new PR #99 (main-restore) opened since the 22:48 run; report it
- Window 22:48–22:58 CDT. Same API check script as 22:48, timestamps updated, JSON-diffed against the 22:48 check: ONE change — open PRs 3 → 4.
- New PR #99, created 2026-10-29T03:50:07Z (22:50:07 CDT), i.e. inside this window:
  - https://github.com/mhvnsnt/Mochiichao-Diamond-Version-2d-fresh-start/pull/99
  - "Restore full repo tree on top of current main + staged Vocaloid / music-wave stack"
  - Head 220850ee, branch feature/restore-full-tree-from-orphan-20261028, base main, state open, merged false, mergeable true, mergeable_state unstable (gate not clean).
  - +4,591,272 / −0, 23,287 changed files, all additions. Body: "restores the full repo tree that was lost when main was force-pushed to orphan 93114e0d (single notes file only). Parent is current main, tree is the full pre-orphan tree plus staged files. No force-push, no direct main push, PR only. Merge is an owner decision."
  - This is another lane's restore PR, not a UI Art PR — named and reported here only, not merged, not duplicated by this lane.

## What #99's tree holds for UI Art (verified via git-trees API on head 220850ee, truncated=false, 26,222 entries / 23,285 blobs)
- Locked default title + v32 menu: docs/locked-default-title-menu.md, src/lib/lockedV32Menu.ts — present in the restore tree, NOT on current main.
- Day/night menu spec/variants: src/lib/dayNightMenuVariants.ts — present in restore tree, NOT on main.
- Per-menu Y2K skins: docs/ui-art/menu-skins/ holds 10 skin JSONs incl. all five owed menus — pc.y2k-skins.json, party.y2k-skins.json, save-slots.y2k-skins.json, battle.y2k-skins.json, dialogue.y2k-skins.json — plus bag, main-menu, pause, settings, shop, skins.json, menu-skins.css, README.md. Also src/lib/menuSkins.ts + menuSkins.css. Present in restore tree, NOT on main. Old skins PR #151 remains closed in the mass closure (new numbering); nothing re-opened.
- Creator Phase 2 / editor: src/components/game/StartScreenCreator.tsx present in restore tree (plus blink variants under docs/title-lane-archive/scripts/title-creatures-9-work/), src/lib/creator/index.ts. Present in restore tree, NOT on main.
- Interchangeable title-screen preset assembly: src/lib/titleScreenPresets.ts + titleScreenPresets.json + titleScreenPresetSelection.ts + startScreenPreset.ts, src/components/game/PresetTitleErrorBoundary.tsx + TitleScene.tsx, docs/ui-art/title-screen-presets-seam.md — present in restore tree, NOT on main, default untouched (restore is additions-only).
- Fonts: docs/ui-art/fonts-status-20261027-report.md + docs/ui-art-options/fonts-status-20261027-report.md in restore tree; no new font file landed on main.
- Intro/title research: docs/research/diamond-deep-title-logic.md, docs/research/intro-title-12-games-platinum-options-finish.md in restore tree; no new research landed on main.
- UI Art docs in restore tree: 30 files under docs/ui-art/.

## Unchanged since 22:48
- Main head unchanged: 93114e0d, "Restore full FREE-STACK-PRODUCTION-NOTES.md including Vocaloid/Yamaha/Avanna and DSP method references", 2026-10-29T03:35:37Z, orphan/root commit, 1 file only. On main itself, UI Art content is still 0/40 systems effectively (main holds one notes file, no UI Art files).
- Open PRs #10 (40122af0), #11 (6e365451), #12 (b8794163) — Outro Credit Gag chain, unchanged, none UI Art.
- UI Art proposals #5 (head 956ff93c, feature/menu-stack-followup-20261027) and #6 (head 8c89efcd, feature/menu-editor-expansion-followup-20261027) still closed-unmerged, branches intact — verified this run, not re-opened.
- gh-pages unchanged: index still ./assets/index-hSqu3Sll.js (the #285 build); publish f6205c18 live + phone re-test still owed, not duplicated here.
- No UI Art PR opened/merged by this lane, no new proof/screenshot, no change to painted-background show-first status (still show-first only, nothing shown this run).

## Decision needing Mars (unchanged blocker, now with a staged answer)
- The 22:35 CDT main-reset blocker now has a staged fix: merge PR #99, yes or no? Merging restores the full pre-reset tree (incl. all UI Art items above) onto main in one additions-only PR; not merging leaves main as the 1-file orphan and every UI Art item still owed from scratch. Per #99's own body and this lane's guards, the merge is an owner decision — this lane does NOT merge it on its own.
- Follow-on if #99 merges: re-open/rebase UI Art proposals #5/#6 and the skins work onto restored main — also Mars's call, not done here.

## Stall-spawn decision
- NO worker spawned. The stall is the Mars merge decision on #99, not spawnable prep work; spawning UI Art prep onto the gutted main (or a competing restore) would duplicate #99 and risk clobbering it. If Mars says no to #99, the next run re-assesses a UI Art-only restore worker then.

## Guards honoured
- Merged, published, opened, reopened, or closed nothing; default title/menu untouched; 0 deletions; no force-push; other lanes' pieces named only (PR #99 restore, Outro chain #10/#11/#12 — none changed by this lane).

## Links / sources
- Repo (private, canonical): https://github.com/mhvnsnt/Mochiichao-Diamond-Version-2d-fresh-start
- New PR: https://github.com/mhvnsnt/Mochiichao-Diamond-Version-2d-fresh-start/pull/99
- Prior run log: ~/workspace/goals/mochiichao-fresh-start-repo/hidden_files/ui-art-show-and-tell-2026-10-28-2248.md
- Check data: ~/workspace/goals/mochiichao-fresh-start-repo/hidden_files/ui-art-show-and-tell-2026-10-28-2258.json (+ .check.py / .check.out / .check.err)
