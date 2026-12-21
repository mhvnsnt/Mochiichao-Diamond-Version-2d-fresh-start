# Animation wiring — farm/everyday-action verification (local staging only)
Date: 2026-12-12 02:07 CST scheduled run
Plain words: checked whether any new animation files appeared upstream to wire in, and re-verified the farm and everyday-action animations already wired. Nothing new appeared, so nothing new was wired.

## Verdict
PASS, local-staging verification only. No push, no PR, no repo writes, no deletions, no manifest edits, no src/assets changes. Restricted-origin (Tekken-derived / unclear commercial) files stay local-only, never staged for a public-repo push.

## Upstream re-check (firsthand, custom.github-api route)
- Script: ~/workspace/goals/mochiichao-fresh-start-repo/hidden_files/fetch_upstream_animw0057_20261212.py (rc=0, login mhvnsnt)
- 6 candidate dirs, 62 entries (AshLane UAL 5, cape-jones mocap-cmu 15, mocap-sit 2, western-heart cape-jones show 13, CMU fighting 16, oss/community 11)
- Fresh JSON wh_animw0057_20261212_upstream.json md5 624099ffcbf609e540dd7239aad7c87d, byte-identical to the 01:57 check (cmp identical): changed 0/62 = 0%. No new batch to pull/wire.
- western-heart main cdba95f0b635e7bf4334149f9dbfd9baaffc8d17 (PR #1909, 2026-12-10); fresh-start main 3b284f150e3f90f5ebfd45873603d680006438a0 (PR #442, 2026-12-12 — candidate dirs unchanged).

## Loader + manifest (firsthand, bun rc=0)
- Script: ~/workspace/goals/mochiichao-fresh-start-repo/hidden_files/check_loader_animw0057_20261212.mts
- 128 clips wired = 128/128 = 100% of inventory; human-player 88/88 = 100% resolved, human-npc 88/88 = 100%.
- Everyday family 13/13 clips, all 13 actions first-resolving both slots: farm-harvest, farm-plant, farm-water, farm-chop, climb, interact, interact-chest, pickup, push, consume, drive, kneel, throw. Farm-harvest first: ual2-farm-harvest frames 0-60 verified-direct-preview; pickup first: quat-pickup frames 0-20 verified-direct-preview. Farm-water remains partial-direct-preview, consistent with prior notes.
- Pending not wired 3 (closed decisions: intro, 143_24 kick, A_TPose bind pose). Retargeted 0/128 = 0% (coordinator-gated, outside local-staging scope).
- Integrity unchanged: wiring-manifest.json md5 5fea771b, INVENTORY.md a34f1491, wiring-loader.ts e0f9940c; previews 209 PNGs.

## Eye-check (firsthand)
previews/b4-ual2-Farm_Harvest.png (405,208 B): figure bent low, hand reaching to ground — coherent harvest pose, not T-pose. previews/b3-quat-PickUp_Table.png (377,250 B): figure leaning forward, arms reaching ahead at table height — coherent pickup read. PASS.

## Owed / next
- Next unwired batch: none until upstream candidate dirs change (0/62 changed this run).
- Retarget 0/128 = 0%.
