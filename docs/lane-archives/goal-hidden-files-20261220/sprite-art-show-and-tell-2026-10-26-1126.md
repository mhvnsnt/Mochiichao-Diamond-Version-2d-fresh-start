# Sprite Art show-and-tell run — 2026-10-26 11:26 CDT (closed ~11:32 CDT)
Previous check: sprite-art-show-and-tell-2026-10-26-1116.md (11:16 CDT run).
Checks: sprite-art-lane-log.md (mtime 11:29 CDT, lines 1444/1446 new), CHECKPOINT-COORDINATOR.md (03:37 CDT, unchanged), CHECKPOINT-V2-VERIFICATION.md (03:32 CDT, unchanged), articulation-v2-rework-v3/ on disk (verified counts below), pokemon-layer/ on disk (8 files, was empty at 11:16), Gabu renders (24 files, unchanged), live main head via git ls-remote (225b61a5, unchanged), running processes, direct subagents (none).

NEW since 11:16 (Sprite Art lane only):

1. V3 MOUTH QUEUE-WIDE APPLICATION DONE — STAGED, NOT SHIPPED, SHOW-FIRST (tag artic-pipev3q-20261026):
   - Dir: sprite-art/animation/expanded-scope/articulation-v2-rework-v3/ (builder build_v3queue.py, manifest manifest-artic-pipev3q-20261026.json, note VERIFICATION-artic-pipev3q-20261026.md).
   - Verified on disk this run: 24 per-creature attack GIFs (22 frames each), 573 PNGs = 528 cells + 45 mouth zooms. Non-impact 432/432 byte-identical to V2 inputs; rule eyes-only impact 48/48 identical; Kittember + Tiidebiite cells byte-identical to V3 proof.
   - Applied 45/96 = 47%: A 18/20, C 15/32, D 8/36, E 4/8. Eyes-only 51/96 by rule/gate (never forced): gate-failed sproutle special 0.902 / signature 0.861, floatcalf heavy 0.925; flagged not guessed: dorowani (no mouth line on snout), pyromonk (pattern noise), krakenox/pebblefist/inklet (no front mouth), other D sets (beaks/masks/visors).
   - Re-measured mouths (blind-copy traps caught): sproutle smile (31.5,27.5) vs old (32,33) 5.5px low on neck shadow; ashemit bar (26,27.5) vs old (32,26) right-biased; razorgater jaw (32,36) teeth yes vs old (32,40) on lower teeth.
   - This SUPERSEDES the 11:16 report's "0/96 applied as verified" — the queue worker finished between runs. Still NO PR for the queue-wide set.
   - Show-first art (attach these, not description only): articulation-v2-rework-v3/batch-a/kittember-attacks-artic-pipev3q-20261026.gif, tiidebiite-attacks-artic-pipev3q-20261026.gif, razorgater-attacks-artic-pipev3q-20261026.gif, sproutle-attacks-artic-pipev3q-20261026.gif, batch-c/ashemit-attacks-artic-pipev3q-20261026.gif, plus the 45 *_mouthzoom_v2eyes_v3.png zooms.

2. POKEMON-LAYER (LAYER 1) BUILD DONE — STAGED ONLY, NO PR, NO SRC EDITS:
   - Dir: sprite-art/animation/expanded-scope/pokemon-layer/ — was EMPTY at 11:16, now 8 files verified on disk: moveScripts.js, moveScripts.json, generate_move_scripts.py, treatments.js, fallback.js, LAYER-ORDER.md, demo.js, demo-output.log.
   - Contents: moveScripts.js interpreter + 12 shared subroutines + 16-particle budget enforced; 563 union move scripts (FireRed 354 + Black 2 560; 351 both, 3 FR-only, 209 BW-only); generic treatments (hurt/flinch/faint/status/stats); override order V3 final > V2 > generic (generic never overrides a pose); demo.js 33/33 PASS (incl. full sweep 572 runs, 0 errors).
   - Coverage: generic 51/51 = 100%; V2 pose 23/51 = 45% (CORRECTED this run from 18/51 = 35% — batch-d manifest proved 5 genuine Batch D V2 sets missed: strikechamp x3, toxitacle, yogiferno; squirmite/stormtalon/terradog/zephling stay excluded as Batch B duplicates); V3 final 2/51 = 4%; generic fills 28/51 = 55% (was 33/51 = 65%). Fallback moves 109/563 = 19%, all Status-utility, listed in JSON, never guessed.
   - Demo pair: aquariios (V2 wins) vs astroleviathan (no V2/V3, generic fills). Honest limits in docs: Pokemon has no per-creature poses; 90 ms hitstop is a Mochiichao addition, not in these scripts.
   - This resolves the 11:16 report's "Layer 1 staging empty, nothing to show yet."

3. MARS VERDICT ON V3-QUEUE FINALS (~11:30 CDT, landed during this run, in MEMORY.md; NOT yet in lane log):
   - APPROVED as good enough, SHIP THOSE: 11/12 creatures with mouths — tyrage, sproutle, kittember, tiidebiite, mythar, ashemit, floatcalf, gabu, strikechamp_unsuited, strikechamp_unsuited_full, punchkid.
   - RAZORGATER REJECTED: his mouth is a really wide dinosaur/alligator mouth, but the tool sensed it as really small on his tongue area — mouth reads too small.
   - FIX ORDERED (Mars-ordered, allowed under the no-redo rule; the other 11 are NOT reworked): fix Razorgater + upgrade the tool to SENSE wide open mouths (jaw gap + tongue area) so any monster with a wide open mouth gets sized correctly.
   - Worker status at 11:31 check: NO razorgater-fix process running, no lane-log entry yet. This is run 0 for this fix item under the 2+ consecutive no-worker/no-progress spawn rule, so this run does NOT spawn a continuation — it reports the order and watches it next run. Main agent: dispatch the fix worker (or confirm one is dispatched elsewhere) so the next run does not have to wait out the 2-run rule on a Mars-ordered fix.
   - Show-first art for the verdict: articulation-v2-rework-v3/batch-a/razorgater-attacks-artic-pipev3q-20261026.gif + razorgater *_mouthzoom_v2eyes_v3.png zooms (the rejected mouth, shown so the fix target is visible).

4. GABU RE-RIG ITER 6 — GATING IN PROGRESS, NO VERDICT YET:
   - File: sprites-bake/rigged/gabu/rerig-v1/gabu-iter6-keep4.glb (267 MB, 11:21 CDT). fastgate process (PID 12357, started 11:22 CDT) still running at 11:31 check.
   - Partial gate log (gate_iter6_keep4.log): attack p999=1.0, faint p999=1.0, hit clip in progress. Stretch metric alone does NOT clear Iter 6 — Iter 5 also hit stretch 1.0 on all 6 clips and failed visual (2/12 previews clean, seam-gap voids). No no-tear visual proof exists yet; do NOT report Iter 6 as passing.
   - This is the bridged-cut sweep first step per the Iter 6 queue (seam-weight blend as fallback).

UNCHANGED / IN PROGRESS since 11:16:
- Repo main head: 225b61a5 (PR #166 merge, verified live via git ls-remote this run). NO new PR merged since 11:16. No PR number exists yet for: V3 queue-wide set, pokemon-layer, or V2-rework eyes-only save (see below).
- V2-rework eyes-only save ship: push_v2rework.py (PID 10780, started 11:11 CDT) STILL running at 11:31 (~20 min elapsed). Worker active — do NOT spawn a duplicate.
- Gabu bake: still STOPPED (closed by parent 11:14 CDT); renders still 24 files; Gabu bake still 24/31 = 77% (Dorowani 27/27 = 100%). Owed 7/31 unchanged: hit f5, faint f15/f30/f45, attack side previews f8/f15/f22. Bake stays stopped until a re-rig passes all gates. Do NOT show pass1 hit f1 as representative.
- Batch B GIFs still await Mars's verdict — NOT reworked, per the no-redo rule.
- CHECKPOINT-COORDINATOR.md and CHECKPOINT-V2-VERIFICATION.md unchanged. No direct subagent children of this run.
- No worker spawned by this run: V3 queue + pokemon-layer both landed this run (progress, not stall); V2-rework ship + Iter 6 gate both have live processes; Razorgater fix is run 0 (see item 3).

OVERALL GAP (counted, per percentage rule):
- Articulation final (eyes + mouths, Mars-approved): 4/51 = 8% fully final before this run's verdict; with the 11:30 verdict, 11 more creatures' mouths approved to ship (queue-wide V3 sets, not yet PR'd) — final-approved coverage moves toward 15/51 = 29% once those 11 ship (2/51 V3-proof final + 11/51 queue-approved + Aquariios/Reaperdile V2 = 15/51; Razorgater 1/51 rejected and being fixed).
- V3 mouths applied: 45/96 = 47%; eyes-only by rule/gate: 51/96 = 53%.
- Layer 1 generic: 51/51 = 100%; V2 pose: 23/51 = 45%; V3 final: 2/51 = 4%; generic fills: 28/51 = 55%.
- Gabu bake: 24/31 = 77%. Owed list is NOT at 100%, so no next-plan draft triggered.

FOR THE MAIN AGENT (new since 11:16, Sprite Art lane — show in lane chat with the actual files, not description only):
- V3 queue-wide set DONE and staged (45/96 = 47% mouths, 24 GIFs + 45 zooms) — show the GIFs/zooms, still NO PR.
- Pokemon-layer Layer 1 DONE and staged (generic 51/51 = 100%, demo 33/33 PASS, corrected V2 pose 23/51 = 45%) — show LAYER-ORDER.md + demo results, still NO PR and NO src edits.
- Mars's 11:30 verdict: 11/12 V3-queue mouths APPROVED to ship; Razorgater REJECTED (mouth sensed too small on tongue area, not the wide dino/alligator mouth); Mars-ordered fix = fix Razorgater + upgrade the tool to sense wide open mouths (jaw gap + tongue area). Show the rejected Razorgater GIF/zooms. No fix worker running yet at 11:31 — dispatch or confirm dispatch; this reporter watches it next run.
- Iter 6 gating in progress (attack/faint stretch 1.0 so far, visual verdict pending) — not a pass.
- Main head unchanged: 225b61a5 (PR #166). No new merge this run.
