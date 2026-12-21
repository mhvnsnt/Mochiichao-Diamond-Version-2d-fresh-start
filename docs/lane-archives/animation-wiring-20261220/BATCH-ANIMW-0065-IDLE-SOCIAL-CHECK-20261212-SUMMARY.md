# Animation wiring — idle + social verification (local staging only)
Date: 2026-12-12 08:37 CST scheduled run (job mochiichao-animation-wiring-continue)
Plain words: checked whether any new animation files appeared upstream to wire in, and re-verified the idle, talk, wave, call and reaction clips already wired. Nothing new appeared, so nothing new was wired.

## Verdict
PASS, local-staging verification only. No push, no PR, no repo writes, no deletions, no manifest edits, no src/assets changes. Restricted-origin (Tekken-derived / unclear commercial) files stay local-only, never staged for a public-repo push.

## Upstream re-check (firsthand, custom.github-api route)
- Script: fetch_upstream_animw0065_20261212.py in lane home (rc=0, login mhvnsnt).
- 6 candidate dirs, 62 entries (AshLane UAL 5, cape-jones mocap-cmu 15, mocap-sit 2, western-heart cape-jones show 13, CMU fighting 16, oss/community 11)
- Fresh JSON wh_animw0065_20261212_upstream.json md5 624099ffcbf609e540dd7239aad7c87d, byte-identical to the 08:27 check (cmp identical): changed 0/62 = 0%. No new batch to pull/wire.
- western-heart main cdba95f0b635e7bf4334149f9dbfd9baaffc8d17 (PR #1909, 2026-12-10); fresh-start main 7c422540a83fd6438797d2a142fd8b6fd731cd32 (PR #454, 2026-12-12 — candidate dirs unchanged).

## Loader + manifest (firsthand, bun rc=0)
- Script: check_loader_animw0065_20261212.mts in lane home
- 128 clips wired = 128/128 = 100% of inventory; human-player 88/88 = 100% resolved, human-npc 88/88 = 100%.
- Idle/social family 12/12 clips, all 8 actions first-resolving both slots: idle (quat-idle Idle_Loop 0-60), talk (quat-talk Idle_Talking_Loop 0-70), wave (cj-wave-13-26), call (ual2-call Idle_Rail_Call 0-60), reaction-yes/reaction-no (partial-direct-preview, unchanged), reaction-laugh, reaction-anger. Idle/talk/wave/call/laugh/anger verified-direct-preview.
- Pending not wired 3 (closed decisions: intro, 143_24 kick, A_TPose bind pose). Retargeted 0/128 = 0% (coordinator-gated, outside local-staging scope).
- Integrity unchanged: wiring-manifest.json md5 5fea771b, INVENTORY.md a34f1491, wiring-loader.ts e0f9940c; previews 209 PNGs.

## Eye-check (firsthand)
previews/idle.png (379,394 B): gold mannequin standing relaxed, arms at sides, slight weight shift — coherent idle read, not T-pose. previews/talk.png (379,436 B): same figure with both hands raised and gesturing in front of the chest — coherent talking read, distinct from idle. PASS.

## Owed / next
- Next unwired batch: none until upstream candidate dirs change (0/62 changed this run).
- Retarget 0/128 = 0%.
