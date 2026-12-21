# Animation wiring — hook + spin + mixed verification (local staging only)
Date: 2026-12-12 08:27 CST scheduled run (job mochiichao-animation-wiring-continue)
Plain words: checked whether any new animation files appeared upstream to wire in, and re-verified the hook, spin, spin-kick and mixed-attack clips already wired. Nothing new appeared, so nothing new was wired.

## Verdict
PASS, local-staging verification only. No push, no PR, no repo writes, no deletions, no manifest edits, no src/assets changes. Restricted-origin (Tekken-derived / unclear commercial) files stay local-only, never staged for a public-repo push.

## Upstream re-check (firsthand, custom.github-api route)
- Script: fetch_upstream_animw0064_20261212.py in lane home (rc=0, login mhvnsnt). Note: first write attempt into goal hidden_files hit "Disk quota exceeded"; lane-home writes worked (probe-animw0064.txt), so this run's artifacts are in the lane home / /tmp, not hidden_files.
- 6 candidate dirs, 62 entries (AshLane UAL 5, cape-jones mocap-cmu 15, mocap-sit 2, western-heart cape-jones show 13, CMU fighting 16, oss/community 11)
- Fresh JSON wh_animw0064_20261212_upstream.json md5 624099ffcbf609e540dd7239aad7c87d, byte-identical to the 05:57 check (cmp identical): changed 0/62 = 0%. No new batch to pull/wire.
- western-heart main cdba95f0b635e7bf4334149f9dbfd9baaffc8d17 (PR #1909, 2026-12-10); fresh-start main 7c422540a83fd6438797d2a142fd8b6fd731cd32 (PR #454, 2026-12-12 — candidate dirs unchanged).

## Loader + manifest (firsthand, bun rc=0)
- Script: check_loader_animw0064_20261212.mts in lane home
- 128 clips wired = 128/128 = 100% of inventory; human-player 88/88 = 100% resolved, human-npc 88/88 = 100%.
- Hook/spin/mixed family 7/7 clips, all 5 actions first-resolving both slots: attack-hook (ual2-attack-hook Melee_Hook 0-11), attack-hook-recover (0-14), attack-spin (fbx 144_28, verified-joint-render), attack-spin-kick (fbx 88_06, verified-joint-render), attack-mixed (cmu 86_06 first, 1-9940). Hook/hook-recover/mixed verified-direct-preview.
- Pending not wired 3 (closed decisions: intro, 143_24 kick, A_TPose bind pose). Retargeted 0/128 = 0% (coordinator-gated, outside local-staging scope).
- Integrity unchanged: wiring-manifest.json md5 5fea771b, INVENTORY.md a34f1491, wiring-loader.ts e0f9940c; previews 209 PNGs.

## Eye-check (firsthand)
previews/b4-ual2-Melee_Hook-0_75.png (366,289 B): gold mannequin lunging low with torso twisted and one fist swung forward in a hook punch, other arm cocked back — coherent hook read, not T-pose. PASS.

## Owed / next
- Next unwired batch: none until upstream candidate dirs change (0/62 changed this run).
- Retarget 0/128 = 0%.
