# Sprite Art show-and-tell run — 2026-10-26 13:36 CDT
Previous check: sprite-art-show-and-tell-2026-10-26-1326.md (13:26 CDT run).
Checks: root sprite-art-lane-log.md (mtime 13:13 CDT, unchanged), sprite-art/CHECKPOINT-COORDINATOR.md (unchanged, 03:37 CDT), sprites-bake/rigged/CHECKPOINT-V2-VERIFICATION.md (unchanged, 03:32 CDT), git ls-remote live main + remote branches, leg-gap-audit dir, pivot-2d dir, phase3-stage dir, bake render counts, processes, direct subagents (none).

NEW since 13:26 (Sprite Art lane only):

1. PIVOT PHASE 3 WIRING STAGED — DOC LANDED 13:36 CDT, NO PR NUMBER, NO MERGE VERIFIED:
   - File: ~/workspace/mochiichao-work/phase3-stage/sprite-art/animation/expanded-scope/phase3-wiring-2026-10-26.md (13:36 CDT).
   - Companion staging touched 13:34-13:36 CDT in ~/workspace/mochiichao-work/phase3-stage/: apply_edits.py, apply_pixi_edits.py, gen_registry.py, phase3-counts.json, tsconfig.json. Another worker is actively staging this at check time — do NOT duplicate, do NOT spawn a second Phase 3 worker.
   - What the doc stages (not yet verified on main): Dorowani (147) + Gabu (148) spriteSheets.ts repointed from Tripo bake sheets to locked 2D atlases; new src/lib/creatureAnimation.ts registry; CreaturePortrait idle loops; PixiBattleCanvas hurt-art hook + attacker frame cycling; moveScripts.json 563/563 as data.
   - Counts in the doc (staged, not re-counted by this run): sheet defs wired 49/49 = 100%, game-ready folders 51/51 = 100%, idle loops 51/51 = 100% (204 frames), hurt cells 51/51 = 100%, attack-transform registry 51/51 = 100% but Pixi-rendered 0/51 = 0%, articulation 96/96 = 100% registry-wired (528 cells; v3q finals 44/96 = 46%, V2 eyes-only fallback 52/96 = 54%), pilots 2/2 = 100%, discovery silhouettes 51/51 = 100%, game moves matching a script 10/36 = 28%.
   - Gating still open, do NOT report as decided: battle three-quarter cuts KEPT by default in this staging, with swap to locked battle cells still Mars's call; Dorowani V3 mouths 0/4 = 0% (eyes-only ships); shinies 0% by order (shiny-v2 not approved); bake PNG deletion 0/8 (Mars's call); GitHub Pages deploy separate, not in this PR.
   - Data bugs the doc records for follow-up (not fixed by this run): spriteSheets.ts '039' def name says Dreadtoise while its atlas is Shellguard; 4/51 hurt JSONs name a locked source cell instead of the hurt PNG; 1/51 attack JSON duration null (strikechamp_unsuited_full); v3q top manifest claims 24 entries but only 11 entries' v3q cells exist on main (242 cells).
   - Branch check: no remote branch matching phase3 was found in git ls-remote at check time, and the doc names no PR number/URL — so NO Phase 3 PR is claimed as opened, and NO Phase 3 merge is claimed. The doc's "branch base bc7e6515 (PR #179)" is a staging base, not a merge.
   - Leg-gap note in the doc: leg-gap-showfirst-20261026.png is deliberately EXCLUDED from this PR's pivot upload (15 files, not 16) — consistent with leg-gap show-first, no deletion.

2. LIVE MAIN HEAD MOVED — BUT NOT A SPRITE ART LANE MERGE:
   - Main now bc7e6515c590171f2673daf329cb29c27a301686 (was 0b637a4e at 13:26).
   - Per the 13:35 autonomous-continue run (already recorded, not this run's work): bc7e6515 = merge of PR #179 Wiring Batch 1 (FullWorldMaps.ts +17/-12), on top of 7a5f345e = merge of PR #178 Perfect-menu round 2. Neither is a Sprite Art lane PR. Do NOT report either as Sprite Art progress, and do NOT re-merge #179 (the 13:35 run notes its PR object still reads open/stale).
   - Live Pages rebuild is now owed after #178/#179 (game-code changes), but that is the autonomous lane's next step, not this Sprite Art check's dispatch — no publish dispatched here.

UNCHANGED / STILL OWED:
- Leg-gap audit: unchanged since 13:26 (audit doc 13:24, show-sheets-final 20 sheets 13:23, replacements 137/160 = 86%). No deletion ran. Mars's ruling on the shown sheets still pending — show-first gate still holds.
- Lane log, coordinator checkpoint, V2 verification checkpoint: all unchanged (mtimes above).
- Bake render counts: unchanged — sheets-rigged Dorowani renders 27, Gabu renders 24 (same counts as 13:16/13:26; newest Dorowani render still 04:05 CDT faint_front_f30). No Blender/bake process running at check time.
- No direct subagent children of this run. No worker spawned by this run.
- Spawn-rule check: fresh staging landed this run (Phase 3 doc) and another worker is actively staging Phase 3 at this minute — not 2+ silent runs, and spawning a second Phase 3 continuation would duplicate that worker. Do NOT spawn.
- Owed list is NOT at 100%, so no next-plan draft triggered.

FOR THE MAIN AGENT (new since 13:26, Sprite Art lane — show in lane chat):
- PHASE 3 WIRING STAGED, NOT YET A PR: the Phase 3 wiring doc landed at 13:36 CDT at ~/workspace/mochiichao-work/phase3-stage/sprite-art/animation/expanded-scope/phase3-wiring-2026-10-26.md — Dorowani/Gabu repointed to locked 2D atlases, new creatureAnimation.ts registry, portrait idle loops, Pixi hurt hook + attack cycling, all staged with the counts above. Do NOT present it as merged or live; no PR number/URL was verified, no phase3 branch was found, and the battle-cut keep-vs-swap choice + Dorowani V3 mouths 0/4 + shiny approval are still Mars's calls.
- MAIN HEAD NOTE (not Sprite Art): main is now bc7e6515 (#179 wiring + #178 menu, per the 13:35 autonomous run). Pages rebuild after those two is owed by the autonomous lane, not by this check.
- LEG-GAP SHOW-FIRST STILL PENDING: no deletion, Mars's ruling on the 20 show sheets still owed.
