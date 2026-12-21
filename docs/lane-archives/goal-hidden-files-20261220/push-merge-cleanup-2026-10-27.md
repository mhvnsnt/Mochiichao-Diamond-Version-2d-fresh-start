# Push-and-merge cleanup — 2026-10-27 (Mars order ~08:09 CDT: push/merge so disk can be cleaned)

## Status at this update (~08:38 CDT)
- Home disk: 100% FULL, 100G used, 27M free (parent scan). No large local build attempted in this run — it cannot fit.
- Main head verified via GitHub API: `60b5e62d` ("Environment tiles step 3 (#289)").
  - Since task start (~26b07913): #286 (Human 432 art-ship) merged 13:03Z and #289 merged 13:07Z by OTHER workers, not by this run. Do not re-claim them.
  - #288 (Human 432 wiring, 1 file humanSheets.ts +133/−3, head 8b368b98, mergeable True, state clean) NOT merged by this run: full tsc + vite gate cannot run at 27M free, and the wiring follow-up worker owns it. Merging on mergeable_state alone would violate the merge gate.
- Live Pages: gh-pages `1d4e5b78`, bundle `index-hSqu3Sll.js` from main `383d8fb5` (#285). Live is behind main (#279, #287, #286, #289 not live). Merged ≠ live.
- Open PRs: 21, newest first [288, 282, 261, 260, 256, 249, 233, 215, 214, 212, 206, 199, 186, 167, 157, 155, 154, 153, 98, 96, 92].
  - Skipped per brief: #282 (lockfile call, Mars-pending), #206/#214/#215/#233/#261 (Mars-judgment-gated), #260 (judgment state unchanged), #212 (DO NOT merge to main), #186 (HELD), #256 (draft), plus all in-flight-worker items (blink, BW2 30°, opponent code-true, rename-all, Dorowani hurt, 2D sheets cleanup, Gabu rig, human432 wiring #288).
- NO deletions made in this run. Everything below is a LIST for user-confirmed deletion, not an action taken. Two stale background `du` scans started by this run were killed (read-only, to reduce I/O); parent scan totals are used instead.

## pages-build breakdown (31G total, parent scan)
- 33 `main-clone*` dirs. HEADs verified via git rev-parse (no du per dir; sizes are estimates from the parent scan's ~700–900M per gate clone, labelled as estimates):
  - KEEP — `main-clone-preset`: HEAD `383d8fb5`, branch main, node_modules=0, dist=1. This is the clone that produced the CURRENT live publish (gh-pages 1d4e5b78 from 383d8fb5). Do NOT delete blindly. Note: the standing publish pattern names `main-clone`, but HEAD evidence says preset did the latest publish.
  - STALE, safe-free candidates (32 dirs, all at Oct 26 heads, each with node_modules and (mostly) dist — all regenerable, all PRs long merged):
    main-clone (1184da22), main-clone-atlas-wiring (0383f586), main-clone-audit (fa778069), main-clone-battle-portrait (5aec2bd3), main-clone-boot-restore (0966536b, branch feature/boot-menu-restore-1), main-clone-logo-audit (81db4dbe, branch feature/restore-locked-default-1), main-clone-npc-facing (dc47d132), main-clone-npc-move (6868b913), main-clone-npc-producer (c2e7dc56), main-clone-phonefix1 (b903d683), main-clone-publish-023e0387 (103e1912), publish10 (cabad94e), publish11 (d24bf49f), publish12 (5aec2bd3), publish13 (c2e7dc56), publish14 (5abfe2ec), publish15 (99f0ff40), publish16 (63c95671), publish17 (f6205c18), publish19 (9a1430b1), publish22 (14f17ba3), publish23 (ffa0a474), publish3 (aea72204), publish4 (e9504e54), publish5 (407e0b05), publish6 (74dcbe0c), publish7 (d40d1040), publish8 (5b6dc6b9), publish9 (5e8984c3), main-clone-restore (c2e7dc56, branch feature/restore-locked-default-1), main-clone-walk-anim (d24bf49f), main-clone-walk-anim-pr127 (e77d8a57, branch feature/human-walk-animation-1).
  - Other pages-build clone dirs (also stale, verify HEADs above before deleting): menu-ghpages21 (9a4bc0ae), menu-publish21 (fc58c91d), wiring-batch1-clone (0b637a4e), wiring-batch2-clone (aeef6ed8), wiring-gate-clone (4ee50fc1). Non-clone dirs cloudfix-publish, round2-publish, preserved-staging: small staging/scripts, check contents before touching; preserved-staging name suggests KEEP until its owner confirms.
  - Small files to keep: publish*/merge_pr*.py scripts + wiring-batch*.py/pr.json (KB, audit trail, not disk pressure).

## wiring-work breakdown (13G total, parent scan)
- Lane dirs under `wiring-work/2026-10-27/`, each with a `clean-clone` (except audio/creature-readiness/human-verify which hold main-08648398 snapshots + logs):
  - SAFE-FREE candidates (PR already merged on main; clone regenerable from main/branch, logs are separate small files — keep the .md logs, delete only the clean-clone subdir): battle-math (#273), garden (#276), ink-dialogue (#280), opponent-vfx (#281 table — note: opponent code-true SHIP worker is separate and in flight; do not delete opponent-vfx lane docs/stage, only its clean-clone), saves-pixi (#277), sprite-gaps (#278), tiled-maps (#274), trainer-species (#275).
  - HOLD: ci-budgets clean-clone — #282 still open. Regenerable from the branch in principle, but keep until #282 resolves.
  - HOLD/VERIFY-FIRST: world/stage and trainer-species/stage (stage files may duplicate merged content; blob-check against main before deleting stage dirs, not just clones).
  - SAFE-FREE: merge-gate/gate2 — HEAD 78a3172f (#281 old head), only local modification is package-lock.json, #281 merged. No unique content.
  - KEEP (small text): COORDINATOR-PROGRESS.md, INVENTORY-2026-10-27.md, merge-2026-10-27.md, merge-2026-10-27-281-followup.md, per-lane .md logs.

## First safe-free list (NO deletions made; needs user confirmation)
1. pages-build: 32 stale main-clone* dirs (list above) — estimate ~25–28G (31G total minus ~1G preset clone and small files; per-clone sizes NOT individually measured this run because du is too slow at 100% full — treat as estimate, verify with one du per dir at delete time).
2. pages-build: 5 stale clone dirs (menu-ghpages21, menu-publish21, wiring-batch1/2-clone, wiring-gate-clone) — estimate ~4G.
3. wiring-work: 8 merged-lane clean-clones + merge-gate/gate2 — estimate ~7G.
4. Regenerable build output inside KEPT clones (do not delete clones themselves): dist/ + node_modules/ in main-clone-preset and any kept clone — node_modules is rebuildable via npm install (with the known npm-ci-broken / symlink-node_modules lessons), dist is rebuildable via vite build. List separately; deleting these alone frees GBs without losing any source, but breaks the next gate/publish until reinstall/rebuild.
5. DO NOT DELETE (until PR merged + blob-verified): sprite staging (sprites-bake 7.5G, sheets-rigged, 2D sheets, VFX sets, GIFs), human art staging, fresh-start dirty work clone (2.1G, never commit from it), ci-budgets clone, world/trainer stage dirs, preserved-staging, any local-only work owned by in-flight workers.

## Next step (blocked on confirmation, in order)
1. Mars/parent confirms safe-free list (1)–(3) for deletion.
2. After space is freed, run full tsc --noEmit + vite build gate for #288 in a fresh small clean clone, then merge #288 via Pull API if gate passes, verify on main.
3. Then gate-check remaining open PRs per brief, Pages rebuild from latest main + playtest (merged ≠ live until then).
4. Only after a PR is merged AND blob-verified on main, delete its local-only staging/clone — that is what actually unblocks the sprite/human local-only frees.
