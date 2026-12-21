# Animation wiring — locomotion verification (local staging only)
Date: 2026-12-12 02:47 CST scheduled run
Plain words: checked whether any new animation files appeared upstream to wire in, and re-verified the walking, running, jumping, crouching, rolling, sliding and climbing animations already wired. Nothing new appeared, so nothing new was wired.

## Verdict
PASS, local-staging verification only. No push, no PR, no repo writes, no deletions, no manifest edits, no src/assets changes. Restricted-origin (Tekken-derived / unclear commercial) files stay local-only, never staged for a public-repo push.

## Upstream re-check (firsthand, custom.github-api route)
- Script: ~/workspace/goals/mochiichao-fresh-start-repo/hidden_files/fetch_upstream_animw0060_20261212.py (rc=0, login mhvnsnt)
- 6 candidate dirs, 62 entries (AshLane UAL 5, cape-jones mocap-cmu 15, mocap-sit 2, western-heart cape-jones show 13, CMU fighting 16, oss/community 11)
- Fresh JSON wh_animw0060_20261212_upstream.json md5 624099ffcbf609e540dd7239aad7c87d, byte-identical to the 02:37 check (cmp identical): changed 0/62 = 0%. No new batch to pull/wire.
- western-heart main cdba95f0b635e7bf4334149f9dbfd9baaffc8d17 (PR #1909, 2026-12-10); fresh-start main 2c2b2c371ca999fdb362535882ea3a745b0f55fc (PR #445, 2026-12-12 — candidate dirs unchanged).

## Loader + manifest (firsthand, bun rc=0)
- Script: ~/workspace/goals/mochiichao-fresh-start-repo/hidden_files/check_loader_animw0060_20261212.mts
- 128 clips wired = 128/128 = 100% of inventory; human-player 88/88 = 100% resolved, human-npc 88/88 = 100%.
- Locomotion family 25/25 clips, all 17 actions first-resolving both slots: idle, walk, walk-carry, walk-formal, walk-zombie, jog, run, jump, jump-start, jump-land, crouch, crouch-walk, roll, slide, slide-start, slide-exit, climb. Walk first: quat-walk frames 0-32 verified-direct-preview; roll first: quat-roll frames 0-35 verified-direct-preview.
- Pending not wired 3 (closed decisions: intro, 143_24 kick, A_TPose bind pose). Retargeted 0/128 = 0% (coordinator-gated, outside local-staging scope).
- Integrity unchanged: wiring-manifest.json md5 5fea771b, INVENTORY.md a34f1491, wiring-loader.ts e0f9940c; previews 209 PNGs.

## Eye-check (firsthand)
previews/walk.png (378,836 B): figure mid-stride, one leg forward planted, other trailing, arms swinging low — coherent walk pose, not T-pose. previews/b3-quat-Roll.png (384,590 B): figure tucked low on the ground mid-roll, legs folded up, arms braced — coherent roll read. PASS.

## Owed / next
- Next unwired batch: none until upstream candidate dirs change (0/62 changed this run).
- Retarget 0/128 = 0%.
