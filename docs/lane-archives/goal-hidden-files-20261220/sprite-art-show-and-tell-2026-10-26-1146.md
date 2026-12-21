# Sprite Art show-and-tell run — 2026-10-26 11:46 CDT
Previous check: sprite-art-show-and-tell-2026-10-26-1136.md (11:36 CDT run).
Checks: sprite-art-lane-log.md (mtime 11:33 CDT, unchanged since 11:36), CHECKPOINT-COORDINATOR.md (03:37 CDT, unchanged), CHECKPOINT-V2-VERIFICATION.md (03:32 CDT, unchanged), live main head via git ls-remote, articulation-pipev3-wide/ on disk, Gabu Iter 6 gate + gap logs, Gabu/Dorowani bake render counts, running processes, direct subagents (none).

NEW since 11:36 (Sprite Art lane only):

1. GABU RE-RIG ITER 6 — STRETCH GATE NOW COMPLETE, GAP + VISUAL VERDICT STILL PENDING (NOT a pass):
   - Gate log gate_iter6_keep4.log (11:39 CDT) + gate_iter6_keep4_all.json: all 6 clips p999 = 1.0 — attack (spikes 60, max_disp 0.2404), faint (spikes 50, max_disp 0.1159), hit (spikes 30, max_disp 0.2923), idle (spikes 0, max_disp 0.0465), ready (spikes 0, max_disp 0.012), walk (spikes 10, max_disp 0.121). At 11:36 walk was still in progress; walk is now done, so the stretch gate is complete.
   - Stretch alone does NOT clear Iter 6: Iter 5 also hit stretch 1.0 on all 6 clips and failed visual (2/12 previews clean, seam-gap voids). Gap metric now running: iter6_gap.py (PID 16470, started 11:39 CDT, ~8 min elapsed at check), gap log through "loading iter5..." only — no gap numbers, no visual verdict yet. Do NOT report Iter 6 as passing.
   - File: sprites-bake/rigged/gabu/rerig-v1/gabu-iter6-keep4.glb (267 MB, 11:21 CDT, unchanged).

2. RAZORGATER WIDE-MOUTH FIX — TOOL UPGRADE LANDED, NO FIXED FRAMES YET (Mars-ordered fix):
   - mouth_fit_wide.py grew 9,928 bytes (11:36) → 12,853 bytes (11:47 CDT), with __pycache__ rebuilt 11:45 CDT (module imported/run since 11:36).
   - New in the module, verified by grep: detect_wide_mouth() V3.1 wide-open-mouth sensing — wide <=> jaw gap >= 10 AND interior fraction >= 0.30 AND widest bounded interior run >= 12; mask sizing formulas (half_width = gap * 1.2, bottom = teeth_line + gap * 0.7) reproduce Razorgater's eye-measured jaw bbox x17-46 / y32-52 within 1px; draw_wide_jaw() (dark cavity, pale-grey tongue low in cavity, small white teeth top + bottom edges). This is the Mars-ordered tool upgrade (sense jaw gap + tongue area, not just the tongue area).
   - razorgater/ output dir still EMPTY (0 files) — no fixed Razorgater cell, GIF, or zoom exists yet. Show nothing as fixed yet; the rejected Razorgater GIF/zooms from the 11:26 report remain the fix target.
   - Spawn-rule check: this run HAS tool progress (module grew + was run), so the 2+ consecutive no-worker/no-progress condition is NOT met. Do NOT spawn a duplicate continuation. The wide-mouth worker (recorded in MEMORY.md as dispatched ~11:30 CDT) has no live mouth_fit_wide process at check time, but its module advanced this run — watch next run for output files.

UNCHANGED / IN PROGRESS since 11:36:
- Live main head unchanged: cc73214b38e94ba7753c878a7884db0eaa560f55 (PR #168, pokemon-layer Layer 1). NO new PR merged since 11:36.
- V2-rework eyes-only save ship: push_v2rework.py (PID 10780, started 11:11 CDT) STILL running at 11:46 check (~35 min elapsed). Worker active — do NOT spawn a duplicate.
- V3-queue-11 mouth ship: push_v3queue11.py (PID 14789, started 11:32 CDT) STILL running at 11:46 check (~14 min elapsed). No PR number yet for the 11 approved queue finals. Worker active — do NOT spawn a duplicate.
- Gabu bake: still STOPPED; renders still 24 files, 24/31 = 77% (Dorowani 27/27 = 100%). Owed 7/31 unchanged. Bake stays stopped until a re-rig passes all gates.
- CHECKPOINT-COORDINATOR.md and CHECKPOINT-V2-VERIFICATION.md unchanged. No direct subagent children of this run. No worker spawned by this run.
- Owed list is NOT at 100%, so no next-plan draft triggered.
- MEMORY.md change flagged during this run (Ferry/Fairy Captain "Merv" name proposal, ~11:47 CDT) is a Human Characters lane item, NOT Sprite Art — not reported here as Sprite Art progress.

FOR THE MAIN AGENT (new since 11:36, Sprite Art lane — show in lane chat with the actual files, not description only):
- Gabu Iter 6 stretch gate COMPLETE (6/6 clips p999 = 1.0) — not a pass; gap metric running, visual verdict pending. Show gate_iter6_keep4.log only as a gate log, not as proof of no-tear.
- Razorgater wide-mouth tool upgrade DONE in code (detect_wide_mouth V3.1, jaw-bbox formulas) — no fixed frames yet, show nothing as fixed; rejected Razorgater GIF/zooms remain the target.
- No new merge this run (main still cc73214b, PR #168). V2-rework ship + V3-queue-11 ship both still running — do not duplicate.
