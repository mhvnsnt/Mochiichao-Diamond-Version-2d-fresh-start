# Sprite Art show-and-tell run — 2026-10-26 ~18:00–18:10 CDT
Previous check: sprite-art-show-and-tell-2026-10-26-1756.md (main head f79d9867 at close, unidentified then).

Checks this run: git ls-remote live main (twice — head moved during the run), GitHub API commits + PRs 223–227 + open-PR list, lane log tail/mtime, CHECKPOINT-COORDINATOR.md mtime, CHECKPOINT-V2-VERIFICATION.md mtime, bake render counts, v2-proof count, title-creatures-9/work dir, trueback-pixel cells + shadow-pass report, walk-gap-fill dir, back-face-overlays dir, direct subagents (none), MEMORY diffs arriving during the run.

## NEW since 17:56 — Sprite Art lane

### 1. PRIOR RUN'S UNIDENTIFIED HEAD RESOLVED — PR #223 (BG zoom)
- Live head at previous close f79d9867fca6b2b16492dedf56c9b2ee74ffdf7b = Merge PR #223, "TitleScene: FireRed intro Scene 1 background zoom (pull-in 1c)" (bgBaseScale + 0.97, TitleScene.tsx only, 2 files +24/0). NOT a sprite-art merge, but it closes the 17:56 run's open identification item.

### 2. PR #224 MERGED — Yogiferno feathered cutout shipped
- PR #224 MERGED, merge SHA ab78356e54d34d7961959c624addb3109f7c1d88 (verified as main head at merge time), branch feature/yogiferno-feather-20261026, gates lint/build/validate PASS, exactly 1 file modified (src/assets/title/yogiferno-walk-cutout.png, feather preview on clean v3, 145x190, 40,525 bytes vs v3 40,129), 0 other files, 0 deletions. Post-merge blob md5 982d09e8c0900d269b8e90a82173cf9e = staged preview exactly. Merged, NOT live until Pages rebuild. Feathered Yogiferno now succeeds clean v3 as newest lock.

### 3. MAIN HEAD MOVED TWICE PAST #224 (other lanes, NOT sprite-art merges)
- 1a5c2aa7 = Merge PR #210 (human-system batch 2, other lane).
- 28aa2a12 = Merge PR #225 (Chao Garden wiring pass 2, other lane, merged ~18:05 CDT; 4 files, 310 additions, 0 deletions). Current live main head at close: 28aa2a120db502e1c751159d8a50f8b0754f634f.
- Open PRs at check: 16, none is a cry-gate PR and none is a new sprite-art-lane PR. PR #226 (Creature Mode Pass 7) is open, not merged at check time.

### 4. MYTHAR V4 REJECTED, LEG-ONLY V5 STAGED (show-first, NO PR, NO ship)
- Mars 17:55 CDT REJECTED v4 outright: it filled the WRONG gaps — the white spots around his wings and in the light-ring circle that he took so long to get removed. Those gaps STAY removed. V4 DISCARDED (never shipped, main untouched) — do NOT use v4 as a base.
- V5 built from v3 (434x350 RGBA): ~/workspace/mochiichao-work/title-creatures-9/work/mythar-leg-fill-v5-20261026.png (237,416 bytes, 18:03 CDT) + .json + build script + show script.
- Show sheet: ~/workspace/mochiichao-work/title-creatures-9/work/show-100/mythar-leg-fill-v5-show-20261026.png (1600x1084 RGB, 329,152 bytes, regenerated 18:07 CDT — an earlier 1600x1502 intermediate seen at 18:06 was superseded; use the 18:07 file). V5 PNG md5 8bdc23fcfdbf530740579d10e38a8686 (matches worker record).
- Leg-location method (worker record): legs located FIRST from shipped opaque-mask row runs, not guessed — LEFT separates from body mass y~280, RIGHT y~290. Excluded explicitly: central tail (x~185-245), gold ring/gold V, wing fragments, two small pale bottom-centre fragments (x183-192, x234-243, y338-349); 0 gold-ish pixels inside either leg shape. Why legs read barely visible (measured): shipped legs themselves are mostly SEMI-TRANSPARENT — LEFT 1,220/1,491 px partial alpha = 82%, RIGHT 1,066/1,334 = 80% — so they render faint. Honest correction: v3 removed NOTHING inside the separated leg shapes (0 px); all 1,871 v3 removals sit y207-253, and 149 removed px overlapping leg columns at y230-255 belong to flank-pocket components, NOT legs, and were deliberately NOT restored (restoring them would refill wing/flank gaps Mars ordered to stay removed). V5's 2,313 changes are: solidify partial-alpha leg px to alpha 255 keeping each pixel's OWN RGB (LEFT 1,220, RIGHT 1,066 — the visibility fix) + fill enclosed transparent holes inside leg bboxes by neighbour-mean diffusion (LEFT 12 px near left paw, RIGHT 15 px near right paw). After v5, leg boxes have 0 partial-alpha px (LEFT opaque 1,503, RIGHT 1,349).
- V5 JSON guardrails: changed 2,313 px total; 0 changed outside leg shapes; 0 removed-set changed (wing/ring gaps untouched); 0 gold pixels changed; v5 opaque 83,628 vs v3 83,601 (+27 hole fills; the rest are partial-alpha completions). Leg boxes: LEFT (149,178)-(280,349), 1,232 changed px; RIGHT (247,278)-(290,349), 1,081 changed px. Restore_px 0 per JSON (no exact shipped-RGBA restores; changes are partial-alpha completion + 27 hole fills with leg-sampled colour).
- Ship + old delete ONLY after Mars confirms v5 in words. This replaces the 17:56 run's "Mythar v4 confirmation" owed item with "Mythar v5 confirmation".

### 5. BACK-FACE OVERLAYS LANE-LOG ENTRY (new since 17:56) + MARS CORRECTIONS 18:04–18:05
- Dir: ~/workspace/mochiichao-work/sprite-art/animation/expanded-scope/articulation-back-view/back-face-overlays-20261026/ — manifest 17:58 CDT, show sheets for reaperdile/sproutle/strikechamp/unsuited/unsuited_full.
- Counts per lane log: overlay cells built 8/40 impact frames in scope = 20%; Reaperdile 8/8 = 100% eyes-only (mouth HELD, not guessed); Sproutle 0/8 flagged (face edge only, no eye pair); Strikechamp suited 0/8 flagged (face sliver only); unsuited + unsuited_full 0/8 correctly (true backs, no face visible).
- Mars corrections arriving during this run: (a) the suited overlay sheet showed a FRONT, because it was built on staged cell_05 — the very cell Mars relabeled as a NEW FRONT in the 17:37 swap. The suited 0-overlay verdict does NOT transfer to the true back. (b) Reaperdile's 4 hurt overlays stay because they belong to cell_02, a FRONT-facing cell (relabel set) where the face is partially visible — they travel with the cell to its front role. They are NOT back-of-head overlays.
- CORRECTION SUPERSEDING (a), Mars 18:07 CDT, arriving after this log was drafted: TRUE BACKS GET NO FACE OVERLAYS, EVER. This CANCELS the "suited back overlays must be redone on the pixel true back" follow-up — on a true back, expression overlays are not needed, period. The front-vs-back distinction is the right one: front cells change face on their own; back cells show no face.
- Mars 18:08 CDT: Strikechamp unsuited backs CONFIRMED PERFECT — unsuited + unsuited_full backs locked as shown (true backs, back of head only, 0 overlays correct). A trailing fragment ("but the one where he has...") was cut off and not guessed at.

### 6. TRUEBACK PIXEL SHADOWFREE PASS — 3/10 cells (staged, show-first)
- Dir: ~/workspace/mochiichao-work/sprite-art/animation/expanded-scope/trueback-pixel-20261026/cells/ — now 13 files (10 pixel backs + 3 shadowfree).
- New 18:04–18:05 CDT: reaperdile-back-pixel-shadowfree-20261026.png (3,142 px shadow removed fullres), razorgater-back-pixel-shadowfree-20261026.png (2,782 px), chromejaww-back-pixel-shadowfree-20261026.png (0 px removed — crop only, no shadow found). Report: shadow-pass-report-20261026.json (17:59 CDT). Also new: pixel-final-sheet-20261026.png + pixel-shadow-zoom-20261026.png.
- Context: Mars 18:04 CDT strengthened "NO BAKED SHADOWS, EVER" — remove the little gray shadow + white space around/underneath, including between the legs; shadows go in afterwards (engine/after-effects), like Pokemon does it. Applies to ALL sheet art, not just Sproutle. Sproutle back shadow+space removal worker running (no Sproutle shadowfree file yet at check time).
- Remaining: 7/10 pixel backs have no shadowfree variant yet; full attack + hurt back-view sets from pixel backs still owed (coordinator job).

### 7. WALK-GAP-FILL WORKER LANDED — 7 creatures, 38 files (staged, show-first)
- Dir: ~/workspace/mochiichao-work/sprite-art/animation/expanded-scope/walk-gap-fill-20261026/locked-side/ — 38 files: 7 creature dirs x 5 files (2 walk_side cells + walk-cycle GIF + before/after sheet + manifest) + builder + WALK-GAP-FILL-20261026.md + walk-gap-fill-manifest-20261026.json.
- Creatures: cocoonode, inklet, oblivirex, pixilite, pyropaw, shellguard, wispkin (5 files each).
- Context: Mars 17:56 CDT fill-don't-flag correction — missing walk directions are unfinished work to be BUILT, not decisions needing his call. This worker is that build, in progress; other gaps (10 locked-side gaps, 8 partial dirs, Punchkid 2nd frame, 51st look walk-frames dir) not yet covered by these 7 dirs at check time.

### 8. CRY-GATE: GATES PASSED, PR NOT YET OPENED
- Gates log ~/workspace/mochiichao-work/title-creatures-9/work/cry-gate-gates-log-20261026.txt (18:02 CDT): "GATES COMPLETE", validate exit 0; 24 warnings only (True Elements open decisions + Dorowani/Gabu species.ts gaps, intentional, not failures). PR body written (cry-gate-pr-body-20261026.md): title-10 cry gate, 2 files, 0 deletions, dormant until a caller passes startPrompt=true.
- No cry-gate PR appears in the open-PR list at check time, and no cry-gate merge is in the main commit list — so the cry-gate merge is still PENDING, not verified. Do not claim it merged.

## UNCHANGED / STILL OWED
- Lane log mtime UPDATED: 2026-10-26 18:00 CDT (was 17:41; other workers still appending). Coordinator checkpoint UNCHANGED: 03:37 CDT. V2-verification checkpoint UNCHANGED: 03:32 CDT.
- Bake renders unchanged: sheets-rigged/dorowani/renders = 27, gabu/renders = 24; v2-proof = 67. Bake remains STOPPED under the 17:16 game-path 3D/T-pose ban + PR #222 deletion.
- No direct subagent children of this run. No worker spawned by this run — workers for Mythar v5 (done, staged), trueback shadow pass, walk-gap-fill, cry-gate, and Sproutle shadow removal are running elsewhere; spawning duplicates would risk clobbering them. No owed item showed 2+ consecutive runs with no worker and no progress, so no checkpointed continuation was spawned.
- Still owed / show-first (not spawned here): Mythar v5 Mars confirmation 0/1 (then ship + old delete); cry-gate PR open + merge verification; trueback pixel-back Mars eyes 10/10 + shadowfree 7/10 remaining + full attack+hurt back sets from pixel backs; VFX origin fix for 20 flagged + 34 undetermined sets; back-hand Mars eyes on 34 drawn sheets + canon calls on 17 excluded; Dorowani walkfix + Razorgater walk-cell Mars eyes; Reaperdile shadowfix Mars confirmation; True Elements 7 decisions; editor blink match-or-leave; walk-gap-fill remaining gaps; live Pages rebuild + phone check (Mars's step, last).
- Owed list is NOT at 100% (Mythar lock still unconfirmed, cry-gate unmerged), so no next-plan draft triggered by this run.

## FOR THE MAIN AGENT (new since 17:56, Sprite Art lane — present with actual files, not description alone)
- PR #224 MERGED: Yogiferno feathered cutout (src/assets/title/yogiferno-walk-cutout.png) — merged, NOT live until Pages rebuild.
- PR #223 identified: BG zoom merge f79d9867 (closes prior run's unidentified head).
- Mythar v5: ~/workspace/mochiichao-work/title-creatures-9/work/mythar-leg-fill-v5-20261026.png + show sheet ~/workspace/mochiichao-work/title-creatures-9/work/show-100/mythar-leg-fill-v5-show-20261026.png — staged, show-first, v4 discarded; ship only on Mars's word.
- Back-face overlays: ~/workspace/mochiichao-work/sprite-art/animation/expanded-scope/articulation-back-view/back-face-overlays-20261026/ — Reaperdile 8/8 eyes-only; suited sheet was a front (cell_05), NOT a back; Mars 18:07 ruling: true backs get NO face overlays, ever (cancels any redo-on-true-back follow-up); Reaperdile's 4 hurt overlays stay because cell_02 is a FRONT cell. Strikechamp unsuited backs confirmed PERFECT and locked 18:08.
- Trueback shadowfree 3/10: ~/workspace/mochiichao-work/sprite-art/animation/expanded-scope/trueback-pixel-20261026/cells/*-shadowfree-20261026.png + pixel-final-sheet-20261026.png — staged, show-first.
- Walk-gap-fill 7 creatures: ~/workspace/mochiichao-work/sprite-art/animation/expanded-scope/walk-gap-fill-20261026/locked-side/ — staged, show-first.
- Main head at close: 28aa2a120db502e1c751159d8a50f8b0754f634f (PR #225, other lane; cry-gate NOT merged).
