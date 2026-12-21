# Animation wiring — idle variants + crouch verification (local staging only)
Date: 2026-12-12 08:47 CST scheduled run (job mochiichao-animation-wiring-continue)
Plain words: checked whether any new animation files appeared upstream to wire in, and re-verified the idle-variant and crouch clips already wired. Nothing new appeared, so nothing new was wired.

## Verdict
PASS, local-staging verification only. No push, no PR, no repo writes, no deletions, no manifest edits, no src/assets changes. Restricted-origin (Tekken-derived / unclear commercial) files stay local-only, never staged for a public-repo push.

## Upstream re-check (firsthand, custom.github-api route)
- Script: fetch_upstream_animw0066_20261212.py in lane home (rc=0, login mhvnsnt).
- 6 candidate dirs, 62 entries (AshLane UAL 5, cape-jones mocap-cmu 15, mocap-sit 2, western-heart cape-jones show 13, CMU fighting 16, oss/community 11)
- Fresh JSON wh_animw0066_20261212_upstream.json md5 624099ffcbf609e540dd7239aad7c87d, byte-identical to the 08:37 check (cmp identical): changed 0/62 = 0%. No new batch to pull/wire.
- western-heart main cdba95f0b635e7bf4334149f9dbfd9baaffc8d17 (PR #1909, 2026-12-10); fresh-start main f2bb4903e7e3dfb00d860a4b4baf82015c28f30d (PR #455, 2026-12-12 — candidate dirs unchanged).

## Loader + manifest (firsthand, bun rc=0)
- Script: check_loader_animw0066_20261212.mts in lane home
- 128 clips wired = 128/128 = 100% of inventory; human-player 88/88 = 100% resolved, human-npc 88/88 = 100%.
- Idle-variants + crouch family 9/9 clips, all 9 actions first-resolving both slots, all verified-direct-preview: idle-foldarms (Idle_FoldArms_Loop 0-60), idle-hold (Idle_Torch_Loop 0-30), idle-lantern (0-60), idle-lean (Idle_Rail_Loop 0-60), idle-ninja (0-48), idle-shield (0-60), idle-zombie (0-32), crouch (Crouch_Idle_Loop 0-70), crouch-walk (Crouch_Fwd_Loop 0-48).
- Pending not wired 3 (closed decisions: intro, 143_24 kick, A_TPose bind pose). Retargeted 0/128 = 0% (coordinator-gated, outside local-staging scope).
- Integrity unchanged: wiring-manifest.json md5 5fea771b, INVENTORY.md a34f1491, wiring-loader.ts e0f9940c; previews 209 PNGs.

## Eye-check (firsthand)
previews/b4-ual2-Idle_FoldArms_Loop.png (375,261 B): gold mannequin standing with arms folded across chest, weight shifted — coherent folded-arms idle, not T-pose. previews/b3-quat-Crouch_Idle_Loop.png (385,127 B): same figure crouched low, knees bent, torso hunched forward, arms hanging — coherent crouch read, distinct from idle. PASS.

## Owed / next
- Next unwired batch: none until upstream candidate dirs change (0/62 changed this run).
- Retarget 0/128 = 0%.
