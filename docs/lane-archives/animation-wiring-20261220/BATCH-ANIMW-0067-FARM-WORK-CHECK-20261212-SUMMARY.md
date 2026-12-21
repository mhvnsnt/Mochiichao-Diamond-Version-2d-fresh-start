# Animation wiring — farm/work verification (local staging only)
Date: 2026-12-12 08:57 CST scheduled run (job mochiichao-animation-wiring-continue)
Plain words: checked whether any new animation files appeared upstream to wire in, and re-verified the farm/work clips already wired. Nothing new appeared, so nothing new was wired.

## Verdict
PASS, local-staging verification only. No push, no PR, no repo writes, no deletions, no manifest edits, no src/assets changes. Restricted-origin (Tekken-derived / unclear commercial) files stay local-only, never staged for a public-repo push.

## Upstream re-check (firsthand, custom.github-api route)
- Script: fetch_upstream_animw0067_20261212.py in lane home (rc=0, login mhvnsnt).
- 6 candidate dirs, 62 entries (AshLane UAL 5, cape-jones mocap-cmu 15, mocap-sit 2, western-heart cape-jones show 13, CMU fighting 16, oss/community 11)
- Fresh JSON wh_animw0067_20261212_upstream.json md5 624099ffcbf609e540dd7239aad7c87d, byte-identical to the 08:47 check (cmp identical): changed 0/62 = 0%. No new batch to pull/wire.
- western-heart main cdba95f0b635e7bf4334149f9dbfd9baaffc8d17 (PR #1909, 2026-12-10); fresh-start main f2bb4903e7e3dfb00d860a4b4baf82015c28f30d (PR #455, 2026-12-12 — candidate dirs unchanged).

## Loader + manifest (firsthand, bun rc=0)
- Script: check_loader_animw0067_20261212.mts in lane home
- 128 clips wired = 128/128 = 100% of inventory; human-player 88/88 = 100% resolved, human-npc 88/88 = 100%.
- Farm/work family 12/12 clips, all 12 actions first-resolving both slots: drive (Driving_Loop 0-40), interact (0-48), pickup (PickUp_Table 0-20), push (Push_Loop 0-64), interact-chest (Chest_Open 0-32), climb (ClimbUp_1m 0-16), consume (0-32), farm-harvest (Farm_Harvest 0-60), farm-plant (Farm_PlantSeed 0-66), farm-water (Farm_Watering 0-91, partial-direct-preview), farm-chop (TreeChopping_Loop 0-23), walk-carry (Walk_Carry_Loop 0-48). 11/12 verified-direct-preview, 1/12 partial.
- Pending not wired 3 (closed decisions: intro, 143_24 kick, A_TPose bind pose). Retargeted 0/128 = 0% (coordinator-gated, outside local-staging scope).
- Integrity unchanged: wiring-manifest.json md5 5fea771b, INVENTORY.md a34f1491, wiring-loader.ts e0f9940c; previews 209 PNGs.

## Eye-check (firsthand)
previews/b4-ual2-Farm_Harvest.png (405,208 B): gold mannequin bent double at the waist, one arm reaching to the ground — coherent harvest/pick read, not T-pose. previews/b4-ual2-TreeChopping_Loop-0_75.png (373,159 B): same figure upright mid-swing, one arm raised high, other low across body, staggered stance — coherent chop wind-up. PASS.

## Owed / next
- Next unwired batch: none until upstream candidate dirs change (0/62 changed this run).
- Retarget 0/128 = 0%.
