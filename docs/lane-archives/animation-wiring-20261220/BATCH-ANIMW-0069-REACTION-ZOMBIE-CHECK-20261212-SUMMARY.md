# Animation wiring — reaction/zombie verification (local staging only)
Date: 2026-12-12 09:27 CST scheduled run (job mochiichao-animation-wiring-continue)
Plain words: checked whether any new animation files appeared upstream to wire in, and re-verified the reaction/zombie clips already wired. Nothing new appeared, so nothing new was wired. (The prior run's CMU-fighting check files, numbered 0068, were already in the lane with no summary yet; this run used 0069 and did not touch them.)

## Verdict
PASS, local-staging verification only. No push, no PR, no repo writes, no deletions, no manifest edits, no src/assets changes. Restricted-origin (Tekken-derived / unclear commercial) files stay local-only, never staged for a public-repo push.

## Upstream re-check (firsthand, custom.github-api route)
- Script: fetch_upstream_animw0069_20261212.py in lane home (rc=0, login mhvnsnt).
- 6 candidate dirs, 62 entries (AshLane UAL 5, cape-jones mocap-cmu 15, mocap-sit 2, western-heart cape-jones show 13, CMU fighting 16, oss/community 11)
- Fresh JSON wh_animw0069_20261212_upstream.json md5 624099ffcbf609e540dd7239aad7c87d, byte-identical to the 0068 check (cmp identical): changed 0/62 = 0%. No new batch to pull/wire.
- western-heart main cdba95f0b635e7bf4334149f9dbfd9baaffc8d17 (PR #1909, 2026-12-10); fresh-start main e4cdc6732d9e81be5030f078d739c79ac3c22485 (PR #458, 2026-12-12 — candidate dirs unchanged).

## Loader + manifest (firsthand, bun rc=0)
- Script: check_loader_animw0069_20261212.mts in lane home
- 128 clips wired = 128/128 = 100% of inventory; human-player 88/88 = 100% resolved, human-npc 88/88 = 100%.
- Reaction/zombie family 10/10 clips, all 10 actions first-resolving both slots: reaction-anger (1-1806), reaction-laugh (1-2425), call (Idle_Rail_Call 0-60), talk-phone (0-70), reaction-yes (Yes 0-60, partial-direct-preview), reaction-no (Idle_No_Loop 0-60, partial-direct-preview), idle-zombie (0-32), attack-zombie-scratch (Zombie_Scratch 0-43), walk-zombie (0-32), drink (1-1103). 8/10 verified-direct-preview, 2/10 partial.
- Pending not wired 3 (closed decisions: intro, 143_24 kick, A_TPose bind pose). Retargeted 0/128 = 0% (coordinator-gated, outside local-staging scope).
- Integrity unchanged: wiring-manifest.json md5 5fea771b, INVENTORY.md a34f1491, wiring-loader.ts e0f9940c; previews 209 PNGs.

## Eye-check (firsthand)
previews/b4-ual2-Zombie_Scratch.png (386,706 B): gold mannequin hunched deep at the waist, head down, both clawed hands reaching forward/down in a staggered lunge — coherent zombie scratch read, not T-pose. previews/b2-laugh-1314-1168.png (336,588 B): grey stick figure with both arms thrown up and out, head tilted — coherent laugh/celebration read. PASS.

## Owed / next
- Next unwired batch: none until upstream candidate dirs change (0/62 changed this run).
- Retarget 0/128 = 0%.
