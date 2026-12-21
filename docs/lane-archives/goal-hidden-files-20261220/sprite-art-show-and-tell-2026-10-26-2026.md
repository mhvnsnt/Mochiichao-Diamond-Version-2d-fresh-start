# Sprite Art show-and-tell run — 2026-10-26 ~20:19–20:28 CDT
Previous check: sprite-art-show-and-tell-2026-10-26-2014.md (main head 419bd7f).

Checks this run: git ls-remote live main (419bd7fac96fd5ee6e8072ce2ea4db3d501b532f, unchanged), lane log mtime (19:48, unchanged), CHECKPOINT-COORDINATOR.md mtime (03:37, unchanged), CHECKPOINT-V2-VERIFICATION.md mtime (03:32, unchanged), direct subagents (none), opponent/player file counts by mtime, Dorowani non-T-pose dir, daily-log addenda arriving during the run.

## NEW since 20:14 — Sprite Art lane

### 1. DOROWANI NON-T-POSE MOVEMENT VARIETY — FIRST FILES LANDED 20:18–20:23 CDT
- Dir: sprite-art/animation/expanded-scope/dorowani-non-tpose-20261026/ (3 files, staged, NOT a closed movement set yet)
  - dorowani-front-pose-audit-20261026.png (20:18)
  - dorowani-front-pose-zoom-20261026.png (20:20)
  - dorowani-pivot-attack-frames-20261026.png (20:23, eye-checked this run: CARRY frames 0/2/4/8/12/16/20, Dorowani front, blue attack streak in frames 2 and 12, T-pose base still visible in the carry poses — audit/zoom + pivot frames, not yet a full T-pose-to-non-T-pose-and-back sequence)
- Worker already running elsewhere for this order (per MEMORY 20:13); do NOT spawn a duplicate.

### 2. OPPONENT-DIRECTION CORRECTION ORDERED (Mars ~20:26 CDT) — explains the opponent rework live this run
- Mars: opponent attacks currently go the WRONG direction — fix with actual Pokemon code from ALL games we have; every opponent-side attack must come toward the player side at the code's angle AND from its correct origin (mouth/hand/cannon/whatever the move's origin is). Sent to the VFX worker as a refinement of the running opponent sweep + Black-2-code-true fixed set: code-true origin + angle for all 204 opponent sets; plain flips not enough where origin/angle is wrong.
- Evidence this run: ALL 523 opponent aim-fix files re-touched 20:24 (90), 20:25 (358), 20:26 (75) — count UNCHANGED at 523, so this is a rework in place, NOT a new-file batch and NOT a closed batch. Sweep tooling also updated: _sweep-tools/aim_fix.py (20:15), aim_results.json (20:26).
- Closing manifest/report NOT updated: opponent/VFX-ORIGIN-FIX-MANIFEST-20261026.json still 19:45, REPORT still 19:46. Do not claim the direction fix as done.
- Other opponent counts unchanged: sweep-origin-fix 231, direction-sweep 469, origin-fix 319, show-sheets 373 (total opponent dir 1,917 files incl. manifest/report).
- Player aimfix unchanged: 1,229 files in player-aimfix-20261026/; 51 sheets still awaiting Mars's verdict.

### 3. DOROWANI OPTION 3 — STILL NOT VIEWABLE, STILL OWED (blocker, not closed)
- Daily-log addendum 20:07–20:21 CDT: after the corrected-path re-send (20:11), Mars reported AGAIN "I still can't see this one it says image not found." Formal approval remains blocked on him actually seeing the sheet.
- Correct file verified again this run, exists on disk: sprite-art/animation/expanded-scope/dorowani-mouth-options-20261026/option3_before_after.png (98,162 bytes, since 15:18 CDT).
- Next step owed is a delivery method that renders for him (verify the sandbox link resolves, or re-host/re-name) — NOT another same-path re-send, and NOT recording option 3 as shown-and-pending-judgement. Mars's 20:26 reply was to the option 3 presentation but did NOT verdict it.

### 4. WIRE-ALL-100% ORDER — context arriving during this run (not new sprite art)
- Mars 20:22 CDT (Sprites lane): wire ALL 100% into the game just how Pokemon does it, Black 2 + other generations + mod-community files. Audit same turn (main 419bd7fa): sprite-art sets on main but code-wiring 1/10 categories = 10% (treatments timeline only); src/lib/spriteSheets.ts imports only Dorowani + Gabu locked atlases (2/51 = 4%). Plan checkpoint: sprite-art/WIRING-100-PERCENT-PLAN-2026-10-26.md (segment 1). Scope note: repo holds 3 decomp generations (FireRed, HeartGold, Black 2); further generations only from open-source/mod files actually present, never invented.
- Wiring expansion repeated 20:26:37 + 20:26:55 CDT is a DUPLICATE of the 20:17 order — already running via the coordinator expansion, NOT re-spawned.

## UNCHANGED / STILL OWED
- Live main head: 419bd7fac96fd5ee6e8072ce2ea4db3d501b532f — no new PR merged in this window.
- Lane log, coordinator checkpoint, V2-verification checkpoint: all unchanged (mtimes above).
- Bake renders (sheets-rigged, for reference, not new this run): Dorowani 27 files (idle 4, walk front 4, walk side 4, ready 3, attack 4, hit 4, faint 4 — all dated 2026-10-25/26, latest 04:05 CDT), Gabu 24 files (latest 10:59 CDT). These counts were NOT tracked in the 20:14 run, so no delta is claimed for them.
- No worker spawned by this run. No direct subagent children. Nothing met the 2+-run-no-progress spawn rule in a spawnable form: every open item is in flight elsewhere (opponent direction fix, Black-2-code-true set, Dorowani movement variety, combat wiring, both-sources PR, Razorgater registry), confirmed-and-PR-pending (Wispkin masks, Mochiodex), or awaiting a Mars verdict/approval (player aimfix 51 sheets, Dorowani option 3).
- Owed list is NOT at 100%, so no next-plan draft triggered by this run.

## FOR THE MAIN AGENT (new since 20:14, Sprite Art lane — present with actual files, not description alone)
- Dorowani non-T-pose first files: sprite-art/animation/expanded-scope/dorowani-non-tpose-20261026/dorowani-pivot-attack-frames-20261026.png (+ audit + zoom in same dir).
- Opponent direction correction ordered + rework live: 523/523 opponent aim-fix files re-touched 20:24–20:26, count unchanged, not closed; dir sprite-art/animation/expanded-scope/articulation-vfx-origin-fix-20261026/opponent/aim-fix/.
- Dorowani option 3 blocker: correct file exists (sprite-art/animation/expanded-scope/dorowani-mouth-options-20261026/option3_before_after.png) but Mars still cannot see it after two sends — delivery method must change before approval can be sought.
- Still owed: player VFX aimfix 51 sheets verdict; Dorowani option 3 formal approval; deploy + live playtest.
