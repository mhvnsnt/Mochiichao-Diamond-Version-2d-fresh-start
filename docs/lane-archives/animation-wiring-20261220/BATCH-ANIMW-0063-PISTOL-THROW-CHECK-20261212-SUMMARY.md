# Animation wiring — pistol + throw verification (local staging only)
Date: 2026-12-12 05:57 CST scheduled run
Plain words: checked whether any new animation files appeared upstream to wire in, and re-verified the pistol clips (aim down/neutral/up, idle, reload, shoot) and the overhand throw already wired. Nothing new appeared, so nothing new was wired.

## Verdict
PASS, local-staging verification only. No push, no PR, no repo writes, no deletions, no manifest edits, no src/assets changes. Restricted-origin (Tekken-derived / unclear commercial) files stay local-only, never staged for a public-repo push.

## Upstream re-check (firsthand, custom.github-api route)
- Script: ~/workspace/goals/mochiichao-fresh-start-repo/hidden_files/fetch_upstream_animw0063_20261212.py (rc=0, login mhvnsnt)
- 6 candidate dirs, 62 entries (AshLane UAL 5, cape-jones mocap-cmu 15, mocap-sit 2, western-heart cape-jones show 13, CMU fighting 16, oss/community 11)
- Fresh JSON wh_animw0063_20261212_upstream.json md5 624099ffcbf609e540dd7239aad7c87d, byte-identical to the 05:47 check (cmp identical): changed 0/62 = 0%. No new batch to pull/wire.
- western-heart main cdba95f0b635e7bf4334149f9dbfd9baaffc8d17 (PR #1909, 2026-12-10); fresh-start main 2531264fc4ddcc4d54f6695ee2d7d75a74a217ab (PR #450, 2026-12-12 — candidate dirs unchanged).

## Loader + manifest (firsthand, bun rc=0)
- Script: ~/workspace/goals/mochiichao-fresh-start-repo/hidden_files/check_loader_animw0063_20261212.mts
- 128 clips wired = 128/128 = 100% of inventory; human-player 88/88 = 100% resolved, human-npc 88/88 = 100%.
- Pistol + throw family 7/7 clips, all 5 actions first-resolving both slots: attack-pistol-aim (down first, frames 0-4), attack-pistol-idle (0-40), attack-pistol-reload (0-40), attack-pistol-shoot (0-15, verified-fk-stick-render), throw (ual2-throw OverhandThrow 0-32). Aim/idle/reload/throw verified-direct-preview.
- Pending not wired 3 (closed decisions: intro, 143_24 kick, A_TPose bind pose). Retargeted 0/128 = 0% (coordinator-gated, outside local-staging scope).
- Integrity unchanged: wiring-manifest.json md5 5fea771b, INVENTORY.md a34f1491, wiring-loader.ts e0f9940c; previews 209 PNGs.

## Eye-check (firsthand)
previews/b4-ual2-OverhandThrow.png (373,514 B): figure twisted through an overhand throw follow-through, throwing arm swept up/back, opposite arm low — coherent throw read, not T-pose. previews/b3-quat-Pistol_Aim_Neutral.png (381,087 B): upright stance, both arms extended forward in a two-handed aim — coherent pistol-aim read. PASS.

## Owed / next
- Next unwired batch: none until upstream candidate dirs change (0/62 changed this run).
- Retarget 0/128 = 0%.
