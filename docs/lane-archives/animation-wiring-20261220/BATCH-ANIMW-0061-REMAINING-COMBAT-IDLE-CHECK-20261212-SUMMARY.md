# Animation wiring — remaining combat + idle-variant verification (local staging only)
Date: 2026-12-12 03:37 CST scheduled run
Plain words: checked whether any new animation files appeared upstream to wire in, and re-verified the remaining combat clips (mixed attacks, spin, zombie scratch, block, rise) and idle variants (folded arms, torch/lantern hold, lean, ninja, zombie) already wired. Nothing new appeared, so nothing new was wired.

## Verdict
PASS, local-staging verification only. No push, no PR, no repo writes, no deletions, no manifest edits, no src/assets changes. Restricted-origin (Tekken-derived / unclear commercial) files stay local-only, never staged for a public-repo push.

## Upstream re-check (firsthand, custom.github-api route)
- Script: ~/workspace/goals/mochiichao-fresh-start-repo/hidden_files/fetch_upstream_animw0061_20261212.py (rc=0, login mhvnsnt)
- 6 candidate dirs, 62 entries (AshLane UAL 5, cape-jones mocap-cmu 15, mocap-sit 2, western-heart cape-jones show 13, CMU fighting 16, oss/community 11)
- Fresh JSON wh_animw0061_20261212_upstream.json md5 624099ffcbf609e540dd7239aad7c87d, byte-identical to the 02:47 check (cmp identical): changed 0/62 = 0%. No new batch to pull/wire.
- western-heart main cdba95f0b635e7bf4334149f9dbfd9baaffc8d17 (PR #1909, 2026-12-10); fresh-start main 3f1b8f2014aae0a64d34ab691557bf6e2f468a7a (PR #448, 2026-12-12 — candidate dirs unchanged).

## Loader + manifest (firsthand, bun rc=0)
- Script: ~/workspace/goals/mochiichao-fresh-start-repo/hidden_files/check_loader_animw0061_20261212.mts
- 128 clips wired = 128/128 = 100% of inventory; human-player 88/88 = 100% resolved, human-npc 88/88 = 100%.
- Remaining combat + idle-variant family 14/14 clips, all 11 actions first-resolving both slots: attack-mixed, attack-spin, attack-zombie-scratch, attack-block, rise, idle-foldarms, idle-hold, idle-lantern, idle-lean, idle-ninja, idle-zombie. Block first: cmu-attack-block-144-26 frames 1-3348 verified-direct-preview; zombie-scratch first: ual2-attack-zombie-scratch frames 0-43 verified-direct-preview.
- Pending not wired 3 (closed decisions: intro, 143_24 kick, A_TPose bind pose). Retargeted 0/128 = 0% (coordinator-gated, outside local-staging scope).
- Integrity unchanged: wiring-manifest.json md5 5fea771b, INVENTORY.md a34f1491, wiring-loader.ts e0f9940c; previews 209 PNGs.

## Eye-check (firsthand)
previews/attack-block-14426.png (347,844 B): stick figure in staggered stance, both arms raised/bent in a guarding block — coherent block pose, not T-pose. previews/b4-ual2-Zombie_Scratch.png (386,706 B): hunched figure lunging low, one clawed hand sweeping down-forward, other arm flung back — coherent zombie-scratch read. PASS.

## Owed / next
- Next unwired batch: none until upstream candidate dirs change (0/62 changed this run).
- Retarget 0/128 = 0%.
