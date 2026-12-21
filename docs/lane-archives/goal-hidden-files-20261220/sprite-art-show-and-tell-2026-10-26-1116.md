# Sprite Art show-and-tell run — 2026-10-26 11:16 CDT
Previous check: sprite-art-show-and-tell-2026-10-26-1106.md (11:06 CDT run).
Checks: sprite-art-lane-log.md (mtime 11:09:29 CDT — Gabu re-rig Iter 4–5 entry formalised in the lane log after the 11:06 check; its content was already carried in the 11:06 run's addendum, so not re-reported as fresh art), CHECKPOINT-COORDINATOR.md (03:37 CDT, unchanged), CHECKPOINT-V2-VERIFICATION.md (03:32 CDT, unchanged), sheets-rigged Gabu renders (24 files, unchanged), bake resume log (last write 11:14:26 CDT), rerig-v1 dir, push_pipev3.py (PID 10809, started 11:11 CDT, still running), direct subagents (none), pokemon-layer staging dir (exists, empty).

NEW since 11:06 (Sprite Art lane only):

1. MARS STANDING ORDERS ~11:11–11:13 CDT (not in the 11:06 report):
   - NO-REDO RULE: do not redo anything Mars did not say to redo; only forward work + explicitly ordered redos. Approved sets are saved as-is, never rebuilt unasked; Batch B is NOT reworked unless Mars judges it and says so.
   - SAVE-ALL + GAP REPORTING ORDER: save and wire ALL work into the repo, pushed + merged, without clobbering anything on either side and without interrupting other agents; keep working to 100%; report the percentage gap as work continues, honestly measured against 100% of what Pokemon has (Pokemon has no per-creature poses, so the gap is measured against our expanded scope + Pokemon's shared-parts architecture, not a fake Pokemon pose count).
   - ARTICULATION GAP SNAPSHOT (counted): 51 sets total. Fully final + Mars-approved (eyes + mouths): 4/51 = 8% (Aquariios + Reaperdile V2 attacks, Kittember + Tiidebiite V3 attacks). Eyes-only approved + being saved: 51/51 sets' attacks staged (v2-rework), mouths being applied queue-wide now. Base sets + face-change detection: 51/51 = 100% (nothing unstarted). Remaining gap: 47/51 = 92% await final V3 mouths (minus no-mouth flags: krakenox/pebblefist/inklet, terrapod, wispkin, pixilite, shellguard, chromejaww stay eyes-only/base by rule).
   - TWO-LAYER ANIMATION ARCHITECTURE: Layer 1 = the Pokemon way, 100% — generic treatments + shared move scripts wired for the WHOLE roster to fill the gaps. Layer 2 = on top of that, Mochiichao's per-creature attack + hurt poses (the articulation work). Layer 1 is the floor, not the ceiling. No redos: per-creature work already done stays; Layer 1 is new forward work guaranteeing every creature has generic coverage before its per-creature poses land.

2. GABU BAKE AGENT CLOSED BY PARENT (2026-10-26 ~11:14 CDT) — RESOLVES the conflict flagged in the 11:06 addendum:
   - The held bake-resume agent kept respawning Blender on the WRONG pass1 GLB (gabu-v2-fixed-pass1.glb) despite two HOLD messages and repeated parent kills (faint f15/f30, hit f5 relaunches). Parent closed the bake agent entirely and killed the last relaunch; verified NO Blender process running afterward.
   - Bake log confirms the tail: hit f5 pass-3 attempt 2 terminated 11:13:24 CDT, attempt 3 terminated 11:14:08 CDT, faint f15 attempt 1 terminated 11:14:26 CDT, attempt 2 started 11:14:26 CDT then killed with the agent closure. Log last write 11:14:26 CDT, no Blender process at 11:16 check.
   - Render count UNCHANGED: sheets-rigged/gabu/renders/ still 24 files; Gabu bake still 24/31 = 77% (Dorowani 27/27 = 100%). No new frame landed. Owed 7/31 unchanged: hit f5, faint f15/f30/f45, attack side previews f8/f15/f22.
   - Bake work is NOT deleted — it stays stopped until a re-rig version passes all gates; the respawn loop, not the bake itself, was closed. Frames landed from pass1 (hit f1) are NOT representative and were NOT shown. Do NOT present hit f1 as a verified representative frame.
   - Gabu re-rig Iter 6 still queued (bridged-cut sweep first, seam-weight blend fallback); per the 11:14 flush the fresh re-rig agent is still iterating. Iter 5 remains NOT shippable (numeric pass, visual fail, 2/12 previews clean).

3. V3 SHIP IN FLIGHT, NOT YET A PR (started 11:11 CDT):
   - Process push_pipev3.py (PID 10809) still running at 11:16. Branch feature/pipev3-contourfit-proof-ship, Contents API only, additions only, 0 deletions: articulation-pipev3/ (66 files: mouth_fit.py, build_v3.py, manifest, VERIFICATION, 2 attack GIFs, 44 attack cells, 8 base/old/V3 triplet proofs, 8 mouth-zone zooms) + articulation/PIPELINE-V3.md.
   - NOT shipped by this job: queue-wide V3 application, Batch B, any held overlays. No PR number and no merge exists yet for V3 — do NOT report V3 as merged.
   - Show-first files (already reported 11:06, still staged + now being pushed): articulation-pipev3/kittember-attacks-artic-pipev3-20261026.gif + tiidebiite-attacks-artic-pipev3-20261026.gif.

4. POKEMON-LAYER (LAYER 1) WORKER DISPATCHED, NOTHING LANDED YET:
   - Staging dir sprite-art/animation/expanded-scope/pokemon-layer/ exists but is EMPTY at 11:16 check. Worker dispatched per the 11:14 flush (from POKEMON-FILES-RESEARCH.md + extracted move data in src/lib/generated/; override order per-creature > generic to be documented; NO game-code edits, NO PR until shown). Status: RUNNING, not done. Nothing to show yet.

5. REPO NOTE (from the 11:10 autonomous-continue check, not re-verified by this lane):
   - Main head last verified 11:10 CDT: 5ef3003c (PR #164 merged). Open PRs 9 (was 8): NEW #165 "Checkpoint system rule for everything" (feature/checkpoint-system-1), opened by another lane/agent, not this run. No PR merged by this run. This lane's GitHub helper offers only me/list-repos, no commits endpoint, so main head was NOT re-verified in this run — stated as last-verified, not as a fresh check.

UNCHANGED / IN PROGRESS since 11:06:
- V2-rework eyes-only save PR ship: still pending per the 11:14 flush (labelled interim, mouths pending V3). No PR number verified by this lane.
- V3 contour-fit mouth application queue-wide onto the 96 eyes-only V2-rework frames: still pending/queued (mouths owed C 20, D 2 humanoids, E 8, A 20; Kittember + Tiidebiite reuse proven pipev3 frames, not rebuilt). 0/96 applied as verified by this lane — no new application files landed in sprite-art since 11:06.
- Batch B GIFs still await Mars's verdict — NOT reworked, per the no-redo rule.
- v2-proof still 67 files (unchanged); rerig previews-iter5 still 12/12; CHECKPOINT-COORDINATOR.md and CHECKPOINT-V2-VERIFICATION.md unchanged.
- No direct subagent children. No worker spawned by this run: push_pipev3 (V3 ship) is running, the pokemon-layer worker is dispatched, the re-rig agent is still iterating, and the eyes-only save + V3 application are recorded as pending/dispatched elsewhere — the 2+ runs no-worker/no-progress spawn condition is NOT met for any item.

OUT OF SCOPE (not Sprite Art lane, not reported here — UI-art show-and-tell owns these):
- Menu verification proof + font readability order arrived in MEMORY.md at 11:16 CDT (menu/dialogue back to Pokemon base fonts as default, Mars's chosen fonts stay for everything else + as options; font worker dispatched 11:16 CDT; never ship Nintendo's actual font files).

FOR THE MAIN AGENT (new since 11:06, Sprite Art lane — show in lane chat with the actual files, not description only):
- Mars's NO-REDO + SAVE-ALL + gap-snapshot orders and the counted gap: final 4/51 = 8%, eyes-only staged 51/51, remaining V3-mouth gap 47/51 = 92%.
- TWO-LAYER architecture order: Layer 1 (Pokemon-way generic, 100% of roster) is new forward work, now dispatched; Layer 2 (per-creature poses) stays on top. Pokemon-layer staging is empty so far — nothing to show for Layer 1 yet.
- Gabu bake agent CLOSED and bake stopped (conflict from 11:06 resolved): no new frame, still 24/31 = 77%, owed 7/31. Do NOT show pass1 hit f1 as representative.
- V3 ship in flight (push running since 11:11, branch feature/pipev3-contourfit-proof-ship, 67 files, 0 deletions) — NOT a PR/merge yet; the two V3 proof GIFs are the show-first art.
- Owed list is NOT at 100% (Gabu bake 24/31 = 77%; V3 mouths onto 96 frames 0/96 verified; Layer 1 0 files landed), so no next-plan draft triggered.

ADDENDUM — landed during this run, after the 11:16 check (before close):
- PIPELINE-V3 SHIPPED — PR #166 MERGED (2026-10-26): 67 files, 0 deletions, merge 225b61a585d4f63edeb22bbc9742fe54100f7f20, verified as live main head in the MEMORY.md record. articulation-pipev3/ + PIPELINE-V3.md are now on main. This SUPERSEDES item 3 above: the V3 ship is no longer merely in flight — push_pipev3.py (PID 10809) is gone from ps at close, and the merge is recorded. This reporter did not re-verify main head via its own GitHub endpoint (helper has no commits endpoint); the merge claim rests on the MEMORY.md record + the push process having exited.
- Queue-wide V3 application still NOT shipped (separate worker, not yet shown). Main head is now 225b61a5, not 5ef3003c.
