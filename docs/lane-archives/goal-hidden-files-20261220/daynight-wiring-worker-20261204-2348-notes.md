# Day/night wiring worker notes — 2026-12-04 23:48 CST spawn (subagent 677e4270)

## Access + baseline (firsthand)
- github_api.py me -> login mhvnsnt (rc=0).
- Main head 4d43886e6b0122c8160409a41c6a2b096ec63fed (merge PR #432, 2026-12-05T02:59:21Z) — matches brief.
- Repo API: private=false, fork=false (brief says PRIVATE standalone; API currently reports public — noted, no action; push target unchanged, old public-fork untouched).
- dayNight.ts sha b31b44d9c944c180f460b05f6369796b1efaf103 size 8605 — matches brief.
- dayNightMenuVariants.ts sha edf459e77d2b189a0bb9c7f8d70ff7d0ba5958a8 size 7827 — matches brief.
- menuCustom.ts sha 07ae09ac size 21715; menuSkins.ts sha cf1e5553 size 14741; lockedV32Menu.ts sha 052f1859 size 18575.

## Wiring state firsthand (API contents reads from main)
Spec: docs/ui-art/day-night-menu-spec.md (sha 2dd0441d) + day-night-menu-variants.json (sha e285b74c). 8 menus: main-menu (preset only, locked v32 EXEMPT), pause, settings, save-slots, bag, shop, battle, dialogue.
- WIRED settings: src/components/game/SettingsScreen.tsx — own Batch B tint (resolveDayNightPalette + tint div opacity=dayNightTint/100, applyMenuCustom on save). Not via dayNightMenuVariants (by design, spec wiring note).
- WIRED pause: src/components/game/GameShell.tsx PauseMenu — getWorldMenuVariant ?? getDayNightMenuVariant once per render, dayNightMenuVarStyle on UiPanel + tint overlay div (background dnVariant.tint). Panel bg NOT overridden (Y2K skin owns it).
- WIRED dialogue (accent-only): src/components/game/DialogueBox.tsx — same resolver, accent={dnVariant.vars['--menu-daynight-accent']} to StdWindow; panel NOT overridden.
- OWED bag: src/components/views/BagView.tsx (sha b9062c3f) — .bag-y2k CSS only, no dayNight import.
- OWED shop: src/components/views/ShopView.tsx (sha 4070fe92) — .shop-y2k CSS only, no dayNight import.
- OWED battle: src/components/views/BattleView.tsx (sha b87e198a) — useMenuSkin('battle') only, no dayNight import. battleAccent=menuPanelColor('BATTLE',settings) owns borderColor when no skin.
- OWED save-slots: src/components/SaveMenu.tsx (sha 5455e153) — useMenuSkin('save') only, no dayNight import.
- main-menu: preset-only, locked default exempt; preset application waits for preset selection (spec). Not in this worker scope (brief owed list = Bag/Shop/Battle/Save-slots).
Counts: before 3/8 = 38% wired. Target after: 7/8 = 88% (main-menu preset still owed/exempt-locked).

## Design (Pokemon-first: follow existing wired pattern, invent nothing)
Pause pattern for all 4 owed menus:
1. Resolve once per render: worldClockAnchor ? (getWorldMenuVariant(worldClockAnchor) ?? getDayNightMenuVariant()) : getDayNightMenuVariant() — identical to GameShell/DialogueBox.
2. Spread dayNightMenuVarStyle(dnVariant) on root/panel style, merged with existing style (skin vars preserved; skin CSS reads --skin-* only, no collision with --menu-daynight-*).
3. Tint overlay: <div aria-hidden pointer-events-none absolute inset-0 style={{background: dnVariant.tint}} /> — .game-screen is position:relative (index.css), Battle root relative, Save backdrop absolute; no layout change.
NOT done (deliberate, stated in PR): panel fills / accent recolours of tabs/prices/frames/borders — skin CSS + Batch A settings own those slots; overriding would guess precedence without live playtest (Netlify 401). Vars ride for var-reading children exactly as Pause. OFF resolves DAY; tint 0% = transparent overlay (scaleTintAlpha).
Guards: no locked title/v32 files touched; no logo code (PNG untouched); 0 deletions (additive lines + style merges only); no other-lane files (backgrounds/cutouts/music/sprites untouched); no animation-wiring files.

## BLOCKER 2026-12-05 ~00:05 CST — execution-risk check on clone
Fresh sparse clone ~/workspace/daynight-wire-clone at HEAD 4d43886e succeeded (blob:none, root files only), then the runtime flagged that exec result: cloned content failed an execution-risk check. Per the security notice I stopped: no git/build/test/install/import inside the clone, no edits to repo files, no PR opened. Gate (build+lint+validate) cannot run without processing that content, so per task step 5 this worker STOPs and reports. Needs Mars/parent explicit go-ahead to process the clone (or an alternative gate route) before wiring edits + gate + PR can proceed. Design + firsthand wiring inventory above are complete and ready to apply once approved. Nothing merged/published/changed; locked default untouched; 0 deletions.
