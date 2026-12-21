# Sprite Art show-and-tell — 2026-12-12 18:26 CST

New repo progress since last sprite run (14:56 CST, main dea5cb8f / PR #481); no new sprite art/bake.

- Live GitHub API (authenticated): main 4b60a8b2e47bd3fc96f76226c48bd008d9ea22cd (PR #491 merge, 2026-12-13T00:17:11Z). Open PRs 14 [429,428,312,58,57,56,55,54,53,52,51,49,48,47]; PR #492-#495 all 404.
- Merged since 14:56 CST (10/10, all keyboard/movement, no sprite files):
  - #482 cd60d2fc Movement: held direction clears on dialogue/battle/transition — src/world/WorldEngine.tsx +8/-1
  - #483 0e871c33 Pause keyboard arrows/WASD+Enter — src/App.tsx, src/components/game/GameShell.tsx +46/-1
  - #484 d72c90c9 Pause menu hover no longer steals keyboard cursor — GameShell.tsx, MenuList.tsx +6/-1
  - #485 917bc69d Pause B returns to pause menu — src/App.tsx, WorldEngine.tsx +20/-9
  - #486 b21e561e Dex list cursor — DexView.tsx +34/-1
  - #487 59d77a17 Team party cursor — RosterView.tsx +21/-1
  - #488 c1147eeb Bag item cursor — BagView.tsx +37/-0
  - #489 6136304e Shop buy/sell cursor — ShopView.tsx +32/-0
  - #490 8ef88549 PC box slot cursor — PcView.tsx +39/-0
  - #491 4b60a8b2 Battle move cursor — BattleView.tsx +21/-0
- Desktop playtests (autonomous-continue lane, from worker list): #485-#490 PASS; #491 battle playtest running at check time. Phone-size still 0/1 = 0% (browser has no viewport resize; desktop 1920x959 only).
- Sprite lane/bake unchanged: 0 files newer than 14:56 CST in sprite-art/ + sprites-bake/; PNG counts renders-v2 44, sheets-v2 54, sheets-rigged 127, rigged 206 (identical). Lane log 2026-11-17, checkpoints 2026-10-27 / 2026-10-26 unchanged.
- Running workers: 1 active browser playtest (PR #491) — no duplicate spawned.
- Still owed / Mars decisions unchanged: Aeon/human NPC cell-content 0/1 = 0% decided, Phase A gate-definition 32/46 = 70%, phone-size playtest 0/1 = 0%, PR #428/#429 pending Mars.
- No playable claim (phone-size + deeper gameplay not passed).
