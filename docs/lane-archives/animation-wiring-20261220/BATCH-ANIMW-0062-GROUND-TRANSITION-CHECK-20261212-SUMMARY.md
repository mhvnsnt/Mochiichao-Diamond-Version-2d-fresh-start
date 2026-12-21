# Animation wiring — ground-transition verification (local staging only)
Date: 2026-12-12 05:47 CST scheduled run
Plain words: checked whether any new animation files appeared upstream to wire in, and re-verified the ground/transition clips (faint, crouch, crouch-walk, roll, slide start/loop/exit, jump start/land, sit enter/exit/couch) already wired. Nothing new appeared, so nothing new was wired.

## Verdict
PASS, local-staging verification only. No push, no PR, no repo writes, no deletions, no manifest edits, no src/assets changes. Restricted-origin (Tekken-derived / unclear commercial) files stay local-only, never staged for a public-repo push.

## Upstream re-check (firsthand, custom.github-api route)
- Script: ~/workspace/goals/mochiichao-fresh-start-repo/hidden_files/fetch_upstream_animw0062_20261212.py (rc=0, login mhvnsnt)
- 6 candidate dirs, 62 entries (AshLane UAL 5, cape-jones mocap-cmu 15, mocap-sit 2, western-heart cape-jones show 13, CMU fighting 16, oss/community 11)
- Fresh JSON wh_animw0062_20261212_upstream.json md5 624099ffcbf609e540dd7239aad7c87d, byte-identical to the 03:37 check (cmp identical): changed 0/62 = 0%. No new batch to pull/wire.
- western-heart main cdba95f0b635e7bf4334149f9dbfd9baaffc8d17 (PR #1909, 2026-12-10); fresh-start main 6c5d1623928e5312b77cb8385e3cc287ff1d7d4a (PR #449, 2026-12-12 — candidate dirs unchanged).

## Loader + manifest (firsthand, bun rc=0)
- Script: ~/workspace/goals/mochiichao-fresh-start-repo/hidden_files/check_loader_animw0062_20261212.mts
- 128 clips wired = 128/128 = 100% of inventory; human-player 88/88 = 100% resolved, human-npc 88/88 = 100%.
- Ground-transition family 16/16 clips, all 12 actions first-resolving both slots: faint, crouch, crouch-walk, roll, slide, slide-start, slide-exit, jump-start, jump-land, sit-enter, sit-exit, sit-couch. Faint first: quat-faint Death01 frames 0-57 verified-direct-preview; slide first: ual2-slide Slide_Loop frames 0-48 verified-direct-preview; sit-couch first: cj-sit-couch-113-15 verified-joint-render.
- Pending not wired 3 (closed decisions: intro, 143_24 kick, A_TPose bind pose). Retargeted 0/128 = 0% (coordinator-gated, outside local-staging scope).
- Integrity unchanged: wiring-manifest.json md5 5fea771b, INVENTORY.md a34f1491, wiring-loader.ts e0f9940c; previews 209 PNGs.

## Eye-check (firsthand)
previews/faint.png (381,560 B): figure lying flat on its back, limbs splayed — coherent faint/death pose, not T-pose. previews/b4-ual2-Slide_Loop.png (382,136 B): figure low to the ground leaning back, one leg extended forward, one arm trailing — coherent slide read. PASS.

## Owed / next
- Next unwired batch: none until upstream candidate dirs change (0/62 changed this run).
- Retarget 0/128 = 0%.
