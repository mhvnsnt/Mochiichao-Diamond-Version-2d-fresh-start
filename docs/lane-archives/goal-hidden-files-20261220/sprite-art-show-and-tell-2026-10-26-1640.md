# Sprite Art show-and-tell run — 2026-10-26 ~16:36–16:40 CDT
Previous check: sprite-art-show-and-tell-2026-10-26-1626.md (main head 0e93aecdf at close).

Checks this run: git ls-remote live main, lane log mtime, CHECKPOINT-COORDINATOR.md mtime, CHECKPOINT-V2-VERIFICATION.md mtime, bake render counts, v2-proof count, broad Blender pgrep (only the checking shell itself matched), direct subagents (none), MEMORY diffs arriving during the run (16:34, 16:35, and a Creature Mode lane entry).

NEW since 16:26 (Sprite Art lane):

1. YOGIFERNO V5 FLIP FIX SHOWN, INTERIM NOT FINAL (MEMORY 16:34 CDT):
   - Recorded path: action-videos-v5/yogiferno-title-anim-v5.mp4, 715K, 6s.
   - Mirrored look-back poses removed; no FLIP_LEFT_RIGHT in the v5 builder; torch / slow-appear / tundra / trail kept. Parent verification recorded in MEMORY: file + 6s, v4 md5 unchanged 823e584ccd43fa1aa3d7e03d07a6f8cb, extracted frame at 2.6s (former flip point) facing right, torch in front fist, flame forward.
   - Minor artifact flagged, not fixed here: vertical background seam at right edge from the v4 scroll-strip wrap, present in v4 too.
   - V5 does NOT claim the opposite stride. Yogiferno is NOT final until the sprite lane delivers the hand-drawn opposite-stride frame.
   - Local full-path check: a broad workspace find for this file was still running when this log was written, so the full workspace path is NOT independently re-verified here — the file details above are as recorded in MEMORY, not re-measured by this run.

2. YOGIFERNO CLEAN V3 CONFIRMED AS NEW LOCK + SHIP WORKER SPAWNED ELSEWHERE (Mars, 16:35 CDT):
   - Mars in words: the new Yogiferno is clean enough / really clean / perfect actually (not perfect-perfect, but clean enough) and THAT is the new one — everyone using any of that image uses the new one now, old ugly one superseded.
   - This CLOSES the 0/1 clean-v3 confirmation owed at the 16:26 run, and answers the 16:33 clarification (Ship clean v3 as new lock vs Leave shipped as-is) in favour of shipping clean v3.
   - Ship worker spawned in another lane (not by this run, not duplicated here): gate-checked PR, v3 -> src/assets/title/yogiferno-walk-cutout.png. Merge verification is still owed; it is NOT live until a Pages rebuild. Do not report it as merged yet.

3. TITLE GATE DECIDED: V1 CRIES (Mars, 16:35 CDT):
   - Use V1 cries for the title (title cards / title press). The gate table pointing at v1 filenames is CORRECT; no re-point to r1.
   - Later per-creature favourite picks do not change the title gate unless Mars says so. This is consistent with the 16:27 keep-v1+r1-alongside decision: both versions stay, title uses v1.

4. MYTHAR V3 SAME RULE, CONDITIONAL (Mars, 16:35 CDT):
   - The new Mythar v3 (leg-restored, worker already running elsewhere) becomes the new one WHEN legs are fixed — conditional on legs fixed + shown first, NOT shipped sight-unseen, old deleted in the same PR after that.
   - Mythar v2 remains NOT approved and NOT shipped. Do not count Mythar v3 as confirmed or shipped yet.

5. FEATHER PREVIEWS: WORKER SPAWNED ELSEWHERE, SHOW-FIRST ONLY (Mars asked, 16:35 CDT):
   - "Aren't ordered yet" = audit measured only (Mochii + Yogiferno hard cuts, 0 intermediate alpha); no feathered files built or approved before this.
   - Preview worker spawned elsewhere building staged dated feathered previews (Mochii shipped base, Yogiferno v3 base, 1px feather) to SHOW Mars. Shipping them is still his call. Not duplicated by this run.

6. OTHER ITEMS FROM THE SAME 16:35 TURN (recorded, not sprite-art landings):
   - True Elements side-by-side doc re-shown (work/true-elements-side-by-side-20261026.md) + 7 decisions still Mars's.
   - Editor preview blink = StartScreenCreator.tsx preview canvas (1200x1500 slot boxes) PRESS ANY KEY still blinking 500ms on / 250ms off, while title paths use Pokemon 60 first / 30 on / 30 off — editor-only, does not change the game title; Mars's call to match or leave.
   - Live phone check = Mars's step AFTER everything else done.

UNCHANGED / STILL IN FLIGHT (not duplicated):
- Live main head UNCHANGED: 0e93aecdf38e8957b1bb2585ac3b2f42d226e243 (PR #208 merge) — no new PR merged since 16:26.
- Lane log mtime UNCHANGED: 2026-10-26 16:24:47 CDT. Coordinator checkpoint UNCHANGED: 03:37 CDT. V2-verification checkpoint UNCHANGED: 03:32 CDT.
- Bake renders unchanged: sheets-rigged/dorowani/renders = 27, gabu/renders = 24; v2-proof = 67; no Blender process running. Bake remains STOPPED per PR #177 checkpoint.
- No direct subagent children of this run. No worker spawned by this run.
- Hand-drawn opposite-stride frame: STILL NOT FOUND by this run's checks. This is the SECOND consecutive show-and-tell run with no progress on that item (first flagged at 16:26). The spawn rule was NOT triggered this run because a global "no worker" state is not established: other lanes already have active workers on related Yogiferno items (v3 ship, v5, feather previews), and spawning another parallel worker risks duplication. Flagged here for the main agent to sequence, not silently spawned.
- Owed list is NOT at 100%, so no next-plan draft triggered. Decisions still owed: hand-drawn opposite-stride frame 0/1 (gating Yogiferno final), Mythar v3 legs-fixed + shown-first confirmation 0/1, VFX-mirror pass for 204 back-view sets, mirror-batch Mars eyes (low-IoU sets), feather-preview shipping decision, editor blink match-or-leave decision, True Elements 7 decisions.

CROSS-LANE NOTE (Creature Mode lane, MEMORY 16:25 CDT, not a Sprite Art landing):
- SA tools/docs pull recorded there (sa_tools + ChaoModding_Docs, local only, no game dump). Its counted gap lists sprite-lane production items: walk-frame sheets for wild species 001/004/007/010 0/4 and Garden Form palette sheets for those 4 0/4 (swatches + aura ring only so far). Recorded here only as cross-lane owed scope, not as new Sprite Art progress.

ADDENDUM — background find completed after the 16:40 close:
- V5 full path VERIFIED on disk: ~/workspace/mochiichao-work/ui-art/title-backgrounds/action-videos-v5/yogiferno-title-anim-v5.mp4, 715K, mtime 16:30 CDT, with 7 pose frames in frames/ alongside build_video_v5.py. This replaces the earlier caveat in item 1 — the V5 file is now independently verified, not only MEMORY-recorded.

ADDENDUM — MEMORY diffs arriving after the 16:40 close (recorded here so the next run starts from them; file-level verification of these items is for the next run, not claimed here):
- FEATHER PREVIEWS STAGED (16:43 CDT, show-first, NOT shipped, Mars has NOT approved shipping a feathered version): Mochii + Yogiferno only. Method: boundary opaque px with >=1 transparent 8-neighbour -> alpha 128 (50%); interior byte-identical, RGB untouched. Bases: Mochii shipped 380x380; Yogiferno NEW locked clean v3 145x190 (not old shipped, not v1/v2), v3 untouched. Measurements: Mochii intermediate-alpha 0->2,047px, Yogiferno 0->1,055px; ramp exactly 1px; non-zero-alpha counts unchanged (Mochii 78,949; Yogiferno 13,459); bounding boxes identical. Recorded files: work/mochii-feather-preview-20261026.png + yogiferno-feather-preview-20261026.png + work/show-100/feather-preview-show-20261026.png + notes + JSON + build script — full workspace path NOT re-verified by this run (two guessed paths checked, neither matched; the work/ prefix is as recorded in MEMORY).
- BACK-CELL VERDICTS + RELABEL ORDER (Mars, 16:43-16:46 CDT): Batch 1 sheet verdict — everyone else looks good EXCEPT Reaperdile's little white spot between his legs, which must be removed (spot-fix worker running on those staged files). Relabel rule: current "back" cells that are actually FRONT-facing get labeled as NEW FRONT cells, and TRUE back cells get generated for each. Creatures (10 names): Reaperdile, Chromejaww, Strikechamp (all 3 variants verified per variant), Razorgater, Stormtalon, Duskfiend, Finblade, Mechapion, Wispkin, Shellguard. Batch 1 refined: 11 good, 2 needing correction (Reaperdile spot + relabel, Chromejaww relabel + new back). Gearkid + Toxitacle NOT named — untouched. Relabel + true-back worker spawned elsewhere, staged only, likeness rule for generation, Wispkin mask untouched, Mechapion fallback relabeled as front (never presented as back).
- VFX FLIP METHOD (Mars, 16:47 CDT, supersedes separate re-anchor for the VFX pass): flip EVERY layer at once on the HORIZONTAL axis — whole cell together, body + VFX as one — from facing/shooting RIGHT to facing/shooting LEFT for opponent sets. Do NOT flip VFX separately from body. Verify after flip: blast must read as mouth-origin travelling left; any set that still reads waist-detached gets flagged, not claimed fixed.
- BACK-VIEW HAND PASS FIRM ORDER (same turn): 0/51 -> 100% done, SHOW ALL 51 per-creature sheets, not a sample.

7. VFX ORIGIN RULE + SHOW-ALL ORDER (Mars, 16:38 CDT, replying to option-3 sheet + back-view report):
   - VFX ORIGIN RULE: a blast/effect must shoot FROM THE ATTACK ORIGIN — for mouth attacks, FROM THE MOUTH, not from a disconnected spot (Dorowani's old jet sat at waist height, going right). Mirroring a cell alone does NOT fix origin.
   - Applies to ALL opponent effects: travel LEFT; player effects travel RIGHT. This clarifies the 15:27 direction rule — direction was never just body mirroring.
   - SHOW-ALL: Mars must SEE the back cells, back-face overlays, VFX mirror pass, and back-view hand pass before judging any of them. Back-cell batch sheets were sent 16:38; overlays (Reaperdile, Sproutle, Strikechamp anchor), VFX origin+direction pass, and back-view hand pass (0/51) did not exist yet to show — a build+show worker was spawned elsewhere, staged only, no PR until he sees them.
   - CONSEQUENCE for the 16:26 report: the front-view mirror batch (638 cells) is NOT final direction work until the origin pass lands on it. Do not present the mirror batch as finished direction work.
   - This item arrived in MEMORY during this run, after the first draft of this log, and is appended here so the run record stays current.

FOR THE MAIN AGENT (new since 16:26, Sprite Art lane — present with actual files, not description alone):
- Yogiferno V5 interim video: action-videos-v5/yogiferno-title-anim-v5.mp4 (715K, 6s, flip removed) — interim, NOT final.
- Yogiferno clean v3: CONFIRMED as new lock; ship PR in progress elsewhere to src/assets/title/yogiferno-walk-cutout.png, merge verification owed, not live yet.
- Title gate: V1 cries confirmed correct, no re-point to r1.
- Mythar v3: conditional only — legs fixed + shown first, then it becomes the new one; do not ship sight-unseen.
