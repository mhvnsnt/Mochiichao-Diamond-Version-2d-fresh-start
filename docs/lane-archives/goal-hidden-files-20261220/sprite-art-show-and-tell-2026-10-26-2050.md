# Sprite Art show-and-tell run — 2026-10-26 ~20:32–20:50 CDT
Previous check: sprite-art-show-and-tell-2026-10-26-2026.md (stated main 419bd7f — see correction below).

Checks this run: authenticated GitHub API (gh-check.py + pulls/239/242/243 reads; unauthenticated API was rate-limited, so no unauth claim is made), lane log mtime, CHECKPOINT-COORDINATOR.md mtime, CHECKPOINT-V2-VERIFICATION.md mtime, direct subagents (none), opponent aim-fix counts/mtimes, non-T-pose dir, VFX origin doc + player-fixed-bw2 scripts, bake counts, blender processes (none), MEMORY/daily-log addenda arriving during the run.

## CORRECTION to the 20:26 run's "no PR merged" line
- The 20:26 run stated live main unchanged at 419bd7f. PR #242 merged 20:27 CDT (merge 3899da797c205a1eb7d260d52f1eaa41129feb24), during/just after that run — the daily log already corrects this. This run's chain, verified via authenticated API:
  - 419bd7f -> PR #242 (20:27) -> 3899da79 -> PR #243 (20:31) -> 6cc46f0c -> PR #239 -> a0562d58 (current main head).

## NEW since 20:26 — Sprite Art lane

### 1. PR #242 MERGED (2026-10-26 20:27 CDT, merge 3899da79)
- "Walk both-sources activation: 42 frames-dir + 9 sheet-only (Black 2 cycle)" — 164 files (163 added + 1 modified shim, 0 removed), per daily log. 42 creatures frames-dir walk cycles, 9 sheet-only until the walk-fill sheet is confirmed, Dorowani + Gabu resolve only to confirmed rebuilt sets. Caveats carried: Strikechamp variants share speciesId 030 so the call site resolves the default suited set (variant-aware call site still owed); wait tiers exported verbatim but need a frame clock the game does not have yet. Not live until a Pages rebuild.

### 2. PR #243 MERGED (2026-10-26 20:31 CDT, merge 6cc46f0c)
- "Mochiodex: footprint (caught-only) + Play-cry in DexView" — 2 files, 0 deletions. CRY_URLS 49/49 from main's public/audio/cries/, footprint paths corrected to the flat PR #237 layout. Caveats: no full vite build run at PR time (dirty-clone constraint, stated in PR body); footprint images resolve on Pages only if the publish carries footprints-real/ (cry button unaffected).

### 3. PR #239 MERGED -> NEW MAIN HEAD a0562d58
- "Razorgater registry -> locked take-6 (triangle mouth)" — verified closed/merged via authenticated API, merge_commit_sha a0562d58a298252c14a605bb6e5a6eed090ef3e9 = current main head.
- Mars confirmation 20:36 CDT: "exactly how I asked you to make it, I confirm on that a hundred percent." Razorgater registry take-6 confirmed 100%.

### 4. DOROWANI NON-T-POSE MOVEMENT VARIETY — COMPLETE STAGED SET (20:28–20:29 CDT, show-first, NO PR, NO lock)
- Dir: sprite-art/animation/expanded-scope/dorowani-non-tpose-20261026/ — now 35 files (was 3 at the 20:26 run: audit + zoom + pivot-attack frames).
- New this run: dorowani-non-tpose-show-sheet-20261026.png (eye-checked this run: row 1 = set A, row 2 = set B, row 3 = set C, row 4 = set D; T tags red, NON-T tags green; matches the manifest frame-for-frame), 4 GIFs (A_out_of_tpose_idle, B_front_walk_cycle, C_tpose_reaction_recover, D_weight_shift_no_tpose), per-set frame PNGs (22 frames total), DOROWANI-NON-TPOSE-AUDIT-20261026.md, dorowani-non-tpose-manifest-20261026.json, dorowani_cell_06_shadowfree-20261026.png (50 grey shadow px stripped rows 58–59, atlas untouched).
- Sets (existing art only, sequenced, nothing drawn): A out-of-T-pose idle 8 frames (2 T / 6 non-T) 300ms; B front walk cycle 5 frames (0 T / 5 non-T) 200ms; C T->reaction->recover 4 frames (2 T / 2 non-T); D weight-shift idle 5 frames (0 T) 300ms. Total 22 frames.
- Gaps flagged, NOT drawn: no front in-between between arms-out and arms-down (transition snaps, bracket cell_00 -> cell_10); no front attack lunge / arms-forward pose (front attack frames are T-pose eyes-only; strike/impact/recover exist only as side profiles); no front run/dash pose.
- Mars verdict on sets A–D still owed — NOT confirmed yet.

### 5. DOROWANI HURT-FRAME FIX ORDERED (Mars 20:36 CDT, worker running, NOT landed yet)
- The hurt frame in the non-T-pose set stands out as not looking like him. Build TWO variants: (1) tan part turned to light blue, (2) a newly built hurt frame closer to his likeness — then DELETE the old hurt frame from the staged set after the fix. Locked atlas hurt_00 untouched. Non-T-pose sets NOT confirmed yet — this frame is the blocker. No hurt-variant file found on disk at 20:38–20:44 checks; worker in flight elsewhere, do NOT duplicate.

### 6. NON-T-POSE CLEANUP EXPANSION ORDERED (Mars 20:37 CDT, same hurt-frame worker, NOT landed yet)
- Delete ALL white between Dorowani's legs on ALL four non-T-pose sets (set D specifically: white between legs AND between tail and body) + remove baked gray shadows from ALL of them (includes cell_10 bottom greys previously carried as-is — strip shadow-class pixels, keep feet, flag inseparable frames). Shadows rule reaffirmed: Pokemon adds shadows afterwards in the engine, never baked in.

### 7. VFX ORIGIN WORK CONTINUING (not closed)
- VFX-ORIGIN-MODEL-POKEMON-20261026.md landed 20:32 (FireRed -> HeartGold -> Black 2; attacker-anchor origin, side-sign flip rule, attacker-anchor -> target-anchor travel; honest note: Pokemon has NO per-species mouth coordinate — any Mochiichao mouth point is a measured adaptation, never a Pokemon value).
- player-fixed-bw2-20261026/: bw2_angle_recompute_20261026.py (20:37) + build_player_fixed_bw2_20261026.py (20:38) — Black 2 code-derived player->enemy angle recompute from pokebw2 ov168 sources. Scripts only at check time; no new fixed-set files counted.
- Opponent aim-fix: count UNCHANGED 523 files, mtimes unchanged since the 20:26 run (90 @ 20:24, 358 @ 20:25, 75 @ 20:26). Closing manifest/report still 19:45/19:46. Opponent-direction correction (Mars 20:26, reaffirmed 20:36 + 20:39) still in flight with the VFX worker — do NOT claim done.

### 8. MARS CONFIRMATION ARRIVING DURING THIS RUN (20:47 CDT) — HUMAN LANE, not Sprite Art lane
- LANE FILTER correction (Mars 20:48 CDT, Human lane chat): battle backs belong to the Human lane (human 432 wiring + battle-back PR), NOT this Sprite Art lane. Reported here only as cross-lane context recorded during this run, not as Sprite Art lane progress. Do NOT duplicate: opponent direction fix = VFX lane, start screens = title/backgrounds lane, private-repo pipeline = main lane.
- BATTLE BACKS 24/24 CONFIRMED: dojo/elite 9/9 + core baseline 15/15 — battle-back art now 54/54 = 100% confirmed on files for the 432 set. Confirmation does NOT mean in game: backs were staged show-first, not PR'd, not wired; PR + character-select-queued wiring still owed. Batch flags (Phantom invented back bow, Gin chain unresolved, Hono skirt coverage, Lin stripe, Junkyard patches, etc.) were confirmed as shown, not re-rendered.

### 9. OTHER MARS ORDERS ARRIVING DURING THIS RUN (context, already routed elsewhere — NOT re-spawned)
- 20:36: lane finish + wire reaffirmed (everything else 100% done, then wire 100% into the game); opponent-direction reaffirmed (five generations counted; inventory-first: 3 decomp gens verified on disk + mod/open files actually present).
- 20:39: proprietary definition (swap out ONLY Pokemon / Pokemon names / Pokemon images / logos / literal dialogue; everything else 100% usable incl. code, move names/moves, systems, structure, values) + private-repo conversion pipeline (full game into pokebw2-private-reference, swap, then bring converted work to public repo); opponent attack direction fix restated (combat-first, no duplicate VFX build); interchangeable start screens QUEUED after wiring (background videos only, logo/studio card untouched).
- 20:41: autonomous until 100% — Black 2 / all-sources lane (extraction -> opponent direction fix -> wiring combat-first -> private-repo pipeline -> PR #240 fix-then-merge -> start screens queued). No duplicate cron created.
- Wiring plan file updated 20:29 (WIRING-100-PERCENT-PLAN-2026-10-26.md); wiring score unchanged: code-wired 1/10 categories = 10% (treatments timeline only; spriteSheets 2/51 = 4%).

## CORRECTION: Dorowani option 3 blocker state
- The 20:26 run's "Mars still can't see it / delivery method must change" blocker is SUPERSEDED: per the daily log, the corrected-path re-send DID reach Mars — he replied to the option 3 presentation at 20:26:30 CDT, but his message was about opponent attacks, not a verdict. Option 3 approval is still owed, but "not viewable" is no longer the blocker state.

## UNCHANGED / STILL OWED
- Lane log mtime 19:48, CHECKPOINT-COORDINATOR.md 03:37, CHECKPOINT-V2-VERIFICATION.md 03:32 — all unchanged.
- Bake renders: Dorowani 27, Gabu 24, v2-proof 67 — unchanged. No blender process running.
- Open PRs now 21 (per authenticated check): #244, #241, #240, #238, #234, #233, #215, #214, #212, #206, #199, #186, #167, #157, #155, #154, #153, #98, #96, #92, #61. Sprite-lane-relevant open: #240 (Black 2 stage2, fix-then-merge per the 20:41 order), #244 (world wiring 2, not merged).
- Still owed: player VFX aimfix 51 sheets verdict; Dorowani option 3 approval; Dorowani non-T-pose sets A–D verdict (blocked on hurt frame + cleanup); opponent direction/origin fix close-out (manifest/report update + per-set counts); deploy + live playtest (LAST, not started).
- No worker spawned by this run. No direct subagent children. Nothing met the 2+-run-no-progress spawn rule in a spawnable form: every open item is in flight elsewhere (hurt-frame/cleanup worker, VFX worker, wiring coordinator), confirmed-and-PR-pending (Razorgater registry now merged; battle backs, Wispkin masks, Mochiodex already merged), or awaiting a Mars verdict.
- Owed list is NOT at 100%, so no next-plan draft triggered by this run.

## FOR THE MAIN AGENT (new since 20:26, Sprite Art lane — present with actual files, not description alone)
- Merged: PR #242 (walk both-sources, merge 3899da79), PR #243 (Mochiodex, merge 6cc46f0c), PR #239 (Razorgater registry take-6, merge a0562d58 = new main head, confirmed 100% by Mars).
- Dorowani non-T-pose complete staged set: sprite-art/animation/expanded-scope/dorowani-non-tpose-20261026/dorowani-non-tpose-show-sheet-20261026.png (+ 4 GIFs, audit md, manifest json in same dir) — show-first, verdict owed, hurt frame + white/shadow cleanup still being fixed by the running worker.
- VFX origin doc: sprite-art/animation/expanded-scope/VFX-ORIGIN-MODEL-POKEMON-20261026.md; Black 2 angle scripts in .../articulation-vfx-origin-fix-20261026/player-fixed-bw2-20261026/.
- Battle backs 24/24 confirmed by Mars (54/54 = 100% on files) — staged only, PR + wiring still owed.
- Corrected: Dorowani option 3 was seen by Mars (20:26:30 reply); approval still owed, viewability no longer the blocker.
