# Sprite Art show-and-tell run — 2026-10-26 13:06 CDT
Previous check: sprite-art-show-and-tell-2026-10-26-1256.md (12:56 CDT run).
Checks: sprite-art-lane-log.md (mochiichao-work root, mtime 12:51 CDT, unchanged since 12:56),
sprite-art/sprite-art-lane-log.md (updated 13:02 CDT — pivot entry), CHECKPOINT-COORDINATOR.md
(unchanged, 03:37 CDT), CHECKPOINT-V2-VERIFICATION.md (unchanged), live main head via
git ls-remote, pivot-2d dir, 3D-checkpoint upload log + process, direct subagents (none).

NEW since 12:56 (Sprite Art lane only):

1. PIVOT PHASE 2 DONE — DOROWANI + GABU GO 2D (staged, NO PR, show-first):
   - Files written 13:00–13:02 CDT under
     ~/workspace/mochiichao-work/sprite-art/animation/expanded-scope/pivot-2d-20261026/
     (dorowani/ + gabu/ + pivot-2d-20261026-manifest.json +
     REPLACEMENT-MAPPING-2026-10-26.md + DOROWANI-MOUTH-REMEASURE-2026-10-26.md).
   - Sets verified complete: Dorowani #147 = 13 cells (12 manifest frames + split 1a/1b),
     atlas 384x192; Gabu #148 = 20 cells, atlas 384x256. Locked battle_front / battle_back /
     icon cells eye-confirmed for both.
   - Animation: idle 1/1 = 100% both (new pivot GIFs, 2400 ms); hurt 1/1 = 100% both
     (new show-reel GIFs); articulated attacks 4/4 sets = 100% both (22 cells each) +
     articulated hurts 4/4 sets = 100% both (14 cells each, Batch C carries).
   - Gabu V3 attacks STAND, not rebuilt: 4/4 mouths = 100% (source (32,29), fill
     0.772–0.838, 0 off-silhouette), GIF carried byte-identical.
   - Dorowani V3 mouths 0/4 = 0%: re-measured at 64px AND full-res 1920x1280 source —
     smooth muzzle + pale jaw, NO drawn mouth line; old anchor (31,24) sits on plain
     snout; side jaw seam does not transfer to front frames. Ships as V2-rework
     eyes-only attacks; Batch C flat-patch mouths explicitly NOT carried (square-block
     fault). Mars decisions owed (nothing decided here): (a) accept eyes-only,
     (b) order a Layer-3 open-jaw keyframe, or (c) order a labelled jaw-edge experiment.
   - Replacement mapping 8/8 art files = 100%: game path loads NO .glb and NO rigged
     sheet (verified by full src grep), but its 147/148 PNGs ARE Tripo EEVEE bakes —
     6 bake PNGs + 2 Tripo manifests + spriteSheets.ts imports/frames + PixiBattleCanvas
     aspect comment mapped OUT for Phase 3. Battle three-quarter cuts verified ALREADY
     2D (md5-identical to ui-art cutouts) — keep-or-swap is Mars's Phase 3 call.
   - Pipeline-only 3D listed, never wired, 0 deleted: rigged/ dorowani+gabu, sheets-rigged/
     renders (28+24), bake angle sources, blender-bakes, 3D checkpoint files.
     Tripo GLBs stay LOCAL-ONLY.
   - Show-first eye material in the dir: per-creature contact sheets (Dorowani impact
     labelled EYES-ONLY, Gabu V3 MOUTH) + bake-vs-2D comparison strips + idle/hurt GIFs
     (new) + attacks/hurts GIFs (carries). NO fresh-start repo edits by this phase;
     NO PR — Phase 3 wires after Phase 1 merges.

2. 3D CHECKPOINT UPLOAD — UPLOADS COMPLETE, VERIFY IN PROGRESS, NO PR YET:
   - Upload job still running (PID 15368, started 12:57 CDT, another worker's job).
     Do NOT spawn a duplicate.
   - Upload log: 182/182 UPLOADED lines (filelist count 182), last lines are the
     run_* scripts + 3D-CHECKPOINT-2026-10-26.md. No "BRANCH SHA VERIFY" line and no
     "PR:" line yet — the script is now in its per-file branch-verify loop before
     PR creation. Do NOT report a PR number until that line appears.
   - Scope unchanged: 0 deletions, all new paths under
     sprite-art/3d-checkpoint-2026-10-26/, GLBs/signed URLs local-only.

3. LIVE MAIN HEAD — UNCHANGED:
   - git ls-remote THIS RUN: 103e191235956167f91fc803b6cab189d29c2776 (PR #176 merge).
     No new merge since 12:56.

UNCHANGED / STILL OWED:
- Shiny-v2 rebuild 51/51 still staged only, NO PR. Footprints-real 37/51 still staged
  only, NO PR. Razorgater wide-jaw take-4 staged only, show-first. Move->set
  assignment 51/51 staged only. Pivot Phase 3 wiring NOT started (waits for Phase 1 merge).
- No direct subagent children of this run. No worker spawned by this run.
- Spawn-rule check: fresh progress landed this run (Pivot Phase 2 + checkpoint uploads
  completing) — not 2+ silent runs; and workers already own the next steps
  (checkpoint upload running, Phase 3 gated on Phase 1 merge) — do not duplicate.
- Owed list is NOT at 100%, so no next-plan draft triggered.

FOR THE MAIN AGENT (new since 12:56, Sprite Art lane — show in lane chat, with images):
- PIVOT PHASE 2 DONE (staged, NO PR): Dorowani + Gabu 2D sets complete (13 + 20 locked
  cells), idle/hurt/attacks 100% both except Dorowani V3 mouths 0/4 — eyes-only ships,
  Mars decision owed on mouth (accept / Layer-3 keyframe / jaw-edge experiment).
  Show the pivot contact sheets + bake-vs-2D strips from
  sprite-art/animation/expanded-scope/pivot-2d-20261026/ (dorowani/ + gabu/).
- 3D CHECKPOINT UPLOAD: 182/182 files uploaded, branch verification in progress,
  NO PR number yet — do not report as merged.
- Live main head unchanged: 103e1912 (PR #176).
