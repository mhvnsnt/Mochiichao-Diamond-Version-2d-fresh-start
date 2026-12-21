# Animation wiring — talk/wave/reaction verification (local staging only)
Date: 2026-12-12 01:57 CST scheduled run
Plain words: checked whether any new animation files appeared upstream to wire in, and re-verified the talk, wave, and reaction animations already wired. Nothing new appeared, so nothing new was wired.

## Verdict
PASS, local-staging verification only. No push, no PR, no repo writes, no deletions, no manifest edits, no src/assets changes. Restricted-origin (Tekken-derived / unclear commercial) files stay local-only, never staged for a public-repo push.

## Upstream re-check (firsthand, custom.github-api route)
- Script: ~/workspace/goals/mochiichao-fresh-start-repo/hidden_files/fetch_upstream_animw0056_20261212.py (rc=0, login mhvnsnt)
- 6 candidate dirs, 62 entries (AshLane UAL 5, cape-jones mocap-cmu 15, mocap-sit 2, western-heart cape-jones show 13, CMU fighting 16, oss/community 11)
- Fresh JSON wh_animw0056_20261212_upstream.json md5 624099ffcbf609e540dd7239aad7c87d, byte-identical to the 01:47 check (cmp identical): changed 0/62 = 0%. No new batch to pull/wire.
- western-heart main cdba95f0b635e7bf4334149f9dbfd9baaffc8d17 (PR #1909, 2026-12-10); fresh-start main 89ff836fe929f9a2e68c7c473f5e4a6da876dff1 (PR #441, 2026-12-12 — candidate dirs unchanged).

## Loader + manifest (firsthand, bun rc=0)
- Script: ~/workspace/goals/mochiichao-fresh-start-repo/hidden_files/check_loader_animw0056_20261212.mts
- 128 clips wired = 128/128 = 100% of inventory; human-player 88/88 = 100% resolved, human-npc 88/88 = 100%.
- Social family 11/11 clips (talk 3, wave 1, reaction-anger 1, reaction-laugh 1, reaction-yes 1, reaction-no 1, call 1, drink 1, talk-phone 1), all 9 actions first-resolving both slots. Talk first: quat-talk (Idle_Talking_Loop, Quaternius CC0 glTF) frames 0-70 verified-direct-preview; wave cj-wave-13-26 frames 1-3029 verified-direct-preview. Reaction-yes/no remain partial-direct-preview, consistent with prior notes.
- Pending not wired 3 (closed decisions: intro, 143_24 kick, A_TPose bind pose). Retargeted 0/128 = 0% (coordinator-gated, outside local-staging scope).
- Integrity unchanged: wiring-manifest.json md5 5fea771b, INVENTORY.md a34f1491, wiring-loader.ts e0f9940c; previews 209 PNGs.

## Eye-check (firsthand)
previews/talk.png (379,436 B): standing figure, hands gesturing at chest height — coherent talking pose, not T-pose. previews/b2-wave-1326-1350.png (336,440 B): stick figure with one arm raised high, other extended — coherent wave/greeting read. PASS.

## Owed / next
- Next unwired batch: none until upstream candidate dirs change (0/62 changed this run).
- Retarget 0/128 = 0%.
