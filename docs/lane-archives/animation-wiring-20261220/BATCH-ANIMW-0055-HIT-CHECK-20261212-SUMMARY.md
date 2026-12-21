# Animation wiring — hit verification (local staging only)
Date: 2026-12-12 01:47 CST scheduled run
Plain words: checked whether any new animation files appeared upstream to wire in, and re-verified the hit / knockback / faint animations already wired. Nothing new appeared, so nothing new was wired.

## Verdict
PASS, local-staging verification only. No push, no PR, no repo writes, no deletions, no manifest edits, no src/assets changes. Restricted-origin (Tekken-derived / unclear commercial) files stay local-only, never staged for a public-repo push.

## Upstream re-check (firsthand, custom.github-api route)
- Script: ~/workspace/goals/mochiichao-fresh-start-repo/hidden_files/fetch_upstream_animw0055_20261212.py (rc=0, login mhvnsnt)
- 6 candidate dirs, 62 entries (AshLane UAL 5, cape-jones mocap-cmu 15, mocap-sit 2, western-heart cape-jones show 13, CMU fighting 16, oss/community 11)
- Fresh JSON wh_animw0055_20261212_upstream.json md5 624099ffcbf609e540dd7239aad7c87d, byte-identical to the 01:37 check (cmp identical): changed 0/62 = 0%. No new batch to pull/wire.
- western-heart main cdba95f0b635e7bf4334149f9dbfd9baaffc8d17 (PR #1909, 2026-12-10); fresh-start main 89ff836fe929f9a2e68c7c473f5e4a6da876dff1 (PR #441, 2026-12-12 — candidate dirs unchanged).

## Loader + manifest (firsthand, bun rc=0)
- Script: ~/workspace/goals/mochiichao-fresh-start-repo/hidden_files/check_loader_animw0055_20261212.mts
- 128 clips wired = 128/128 = 100% of inventory; human-player 88/88 = 100% resolved, human-npc 88/88 = 100%.
- Hit (hit) first-resolved both slots: quat-hit (Hit_Chest, Quaternius CC0 glTF) frames 0-8, partial-direct-preview. Hit family 4/4 (hit 2, hit-knockback 1, faint 1), all first-resolving both slots; knockback ual2-hit-knockback frames 0-20 verified-direct-preview, faint quat-faint (Death01) frames 0-57 verified-direct-preview.
- Pending not wired 3 (closed decisions: intro, 143_24 kick, A_TPose bind pose). Retargeted 0/128 = 0% (coordinator-gated, outside local-staging scope).
- Integrity unchanged: wiring-manifest.json md5 5fea771b, INVENTORY.md a34f1491, wiring-loader.ts e0f9940c; previews 209 PNGs.

## Eye-check (firsthand)
previews/hit.png (382,468 B): figure standing hunched with fists low — a subdued chest-hit read, consistent with its partial-direct-preview status, not T-pose. previews/b4-ual2-Hit_Knockback.png (382,350 B): figure knocked onto its back/side on the floor, legs extended. PASS for knockback.

## Owed / next
- Next unwired batch: none until upstream candidate dirs change (0/62 changed this run).
- Retarget 0/128 = 0%.
