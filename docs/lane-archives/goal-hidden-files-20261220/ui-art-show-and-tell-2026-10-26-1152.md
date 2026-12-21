# UI Art show-and-tell run — Mon 2026-10-26 ~11:43–11:52 CDT (job mochiichao-ui-art-show-and-tell)

## Verdict: SOMETHING LANDED — a new comparison proof, not a PR. No UI Art PR opened or merged this run. Main head unchanged.

## Landed this run (proof-level, staged, NOT a repo change)
- Built with the perfect-menu worker's own builder (perfect-menu-work/make-side-by-side.py, dated 11:44, never overwriting the PR #163 proof):
  - ~/workspace/mochiichao-work/ui-art/perfect-menu-side-by-side-20261026.png (810x1060, 735,508 bytes, built 11:50)
  - ~/workspace/mochiichao-work/ui-art/perfect-menu-render-20261026.png (render copy, 130,736 bytes)
- Inputs: new renders /tmp/perfect-menu2/shot1.png (390x844, 11:47), shot2.png (11:47), shot-settings.png (11:48); locked v32 picture; matched-GIF frame 0; Mars verification proof GIF.
- Honest read of the side-by-side (visually verified this run, NOT a pass): the NEW RENDER panel does NOT yet match locked v32 — it shows 3 menu rows (NEW GAME / SETTINGS / BACK TO TITLE) where v32 and the GIF show 4 (CONTINUE pink row on top), and its logo renders paler/flatter without v32's black orbit outline. The worker's own verdict is still pending; this proof is the comparison, not a verification pass. No default title/menu changed.

## Main head + Pages — UNCHANGED (verified by public git ls-remote + GitHub API)
- Main: cc73214b38e94ba7753c878a7884db0eaa560f55 — Merge PR #168. Same as 11:39/11:40 runs.
- gh-pages: 7f81fed26dbb7ee14bb188bac839736d89335f14 (Publish21). Live is still 2 merges behind main (#166, #168 not live). Pages rebuild stays owed to the autonomous-continue lane — NOT duplicated here.
- Netlify site endearing-scone-b3d816: NOT touched.

## Open PRs — same 10, all re-gated clean this run
- UI Art 5, all open + mergeable true + mergeable_state clean: #153 (day/night spec, +169/-0, 2 files), #154 (research finish, +462/-0, 3 files), #155 (Creator Phase 2, +1164/-106, 8 files — 106 deletions flagged for the merge call), #157 (presets, +639/-0, 3 files), #167 (Persona Tier 1, +188/-4, 4 files — 4 deletions flagged).
- Gate change (other lane, named only): #169 human-atlas whitebox fix flipped from mergeable_state None (11:40) to clean this run (+36/-0, 13 files). NOT a UI Art item, NOT merged by this run.
- Non-UI Art 4, unchanged: #98, #96, #92, #61.
- Skins PR #151: still merged (2026-10-26 08:18 CDT, +158/-0, 11 files); selector wiring 0/1 = 0% remains owed.

## Workers in flight — NO worker spawned this run
- Perfect-menu rebuild worker: ACTIVE — new renders 11:47–11:48 plus builder 11:44 prove it, so it does NOT meet the stall test (this is the run where its new output first appeared in this lane's checks).
- Font readability fix: NO new output this run — font-fix-work files still dated 11:23, font-fix-tree dist still 11:34, tsc result still NOT captured (do NOT claim a tsc pass), font PR still 0/1. NOT spawned over: the actively-rendering perfect-menu worker may fold the font verification in, and spawning a second menu worker now risks duplicating it. If font shows no new output next run either, it meets the 2+ runs stalled test and a single scoped worker goes then.
- Other in-flight ships (other lanes, named only): push_v2rework.py (since 11:11), push_v3queue11.py (since 11:32).

## Still owed (percentages with counts)
- On-main baseline: 27/40 UI systems = 68% carried — fresh 40-system recount still owed, not invented here.
- Locked default title + v32 menu: #137 merged 1/1 = 100%; phone-menu fix #149 merged 1/1 = 100%; menu layer fix #163 merged 1/1 = 100% and live (Publish21) 1/1 = 100%; live phone re-test 0/1 = 0%.
- Per-menu Y2K skins: presets 24/24 = 100% merged (#151); selector wiring 0/1 = 0%.
- Interchangeable presets: definitions 10/10 = 100% (#157 open); selectable wiring 0/1 = 0%; default untouched 1/1 = 100%.
- Day/night: spec 1/1 = 100% (#153 open); variants wiring 0/1 = 0%.
- Creator Phase 2: PR open 1/1 = 100% (#155 open), merged 0/1 = 0%; browser playtest of a real recorded export 0/1 = 0%.
- Painted menu backgrounds (show-first only): files on main 10/10 = 100%; wired 0/10 = 0% by design.
- Fonts: logo PNG on main 1/1 = 100% (#137); readability fix in flight, PR 0/1 = 0%; custom logo font shippable 0/73 = 0%; Behance Kilo/Roadam 0/2 = 0%.
- Intro/title research: game-structure coverage 12/12 = 100% with #154 (open, unmerged); Platinum options details 1 partial sub-item, separate.
- Persona-mode dialogue Tier 1: PR open 1/1 = 100% (#167 open), merged 0/1 = 0%; character coverage 1/2 = 50% (Luigi wired, Mysterious Figure blocked on a missing scene hook — human lane's piece); Tier 2 0/1 = 0%, queued.
- Perfect-menu rebuild: new renders 3/3 shot (shot1, shot2, settings) = 100% rendered; side-by-side proof 1/1 = 100% built this run; worker verdict 0/1 = 0%; PR 0/1 = 0%.

## Decisions needing Mars (held, unchanged)
- Merge calls for the five open UI PRs (#153, #154, #155, #157, #167), with the #155 (106) and #167 (4) deletions named in the call.
- Painted backgrounds: Mars needs to see the 10 v2 paintings and approve in words before any is wired as a menu background.
- Custom logo font: Mars needs to approve a flat redraw direction or supply per-letter flat/vector artwork.
- Next in this lane: perfect-menu worker verdict on the new render vs v32; then font readability PR; then live phone re-test of the single-panel menu; then the Pages rebuild covering #166 + #168.

## Other lanes named only, not absorbed
- Sprite lane: V2-rework + V3-queue-11 ships still running (PIDs since 11:11/11:32); PR #169 gate now clean.
- Title Creatures / human lanes: cry spec staged (other lane); a new memory note proposes a Fairy Captain reveal name (tentative, other lane's piece) — not verified or acted on here.

## Addendum — other-lane notes arriving after this run's checks (named only, NOT UI Art work)
- Sprite lane: Razorgater wide-jaw fix staged (V3.1 detector, 4/4 attack sets rebuilt), NOT shipped — other lane, not acted on here.
- Human lane: "Fairy Captain" corrected to Ferry Captain (same approved boat captain); real name Merv still tentative — other lane, not acted on here.
- Player presets expanded to 8 total (Mars, 11:52 CDT) — may affect creator preset scope; flagged for the creator lane, no worker spawned here.
