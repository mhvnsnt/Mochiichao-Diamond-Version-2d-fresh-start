# BATCH ANIMW-0014 GUARD — CHECK SUMMARY

- Run label: animw-0014 GUARD (scheduled mochiichao-animation-wiring-continue run, NOT a parent-dispatched slot run — no parent slot number is claimed here)
- Date: Sat 2026-12-05 01:17 CST scheduled run (2026-12-05 07:17 UTC)
- Lane home: ~/workspace/mochiichao-work/western-heart-anims/
- Verdict: CHECK PASS — no new batch to wire; state verified, GUARD family eye-checked firsthand.
- Next unwired batch: NONE. All 128 clips wired; the 3 pending actions are closed decisions (no segment exists; no segment invented). Upstream has no new candidate file since the 2826 baseline (identical bytes).
- Parallel-lane note: batch 2826 DANCE landed just before this run by a parallel worker (BATCH-2826-DANCE-LAND-SUMMARY.md, observed firsthand). This run claimed no slot and wrote only animw0014-distinct files plus this summary. Rotation position after 2826 DANCE is 2827 GUARD.

## 1. Upstream re-verification (fresh, custom.github-api connector route)
- Fresh fetch script: hidden_files/fetch_upstream_animw0014.py (adapted from fetch_upstream_2826_run0110_land.py; dest verified by grep before running). Same 6 candidate dirs, api.github.com only, no redirects.
- Fresh upstream JSON: hidden_files/wh_animw0014_fresh_upstream.json — md5 624099ffcbf609e540dd7239aad7c87d — byte-identical (cmp rc=0) to the 0115 parent baseline. Changed 0/62 = 0%.
- Per-dir counts: AshLane-prototype/public/motion/ual 5; cape-jones/3d-assets/animation/mocap-cmu 15; cape-jones/3d-assets/animation/mocap-sit 2; western-heart/anims/show/cape-jones 13; western-heart/assets/free-pull-1/cmu-mocap/fighting 16; western-heart/game/assets/anim/oss/community 11. Total 62 entries.
- Main heads: western-heart 39c142e5add6e38fc4afa3833681181f5ea13155 (2026-12-05T03:07:36Z); fresh-start 4d43886e6b0122c8160409a41c6a2b096ec63fed (2026-12-05T02:59:21Z). Open PRs (fresh-start): 14, numbers [47, 48, 49, 51, 52, 53, 54, 55, 56, 57, 58, 312, 428, 429].
- No new candidate file; manifest editing stays stopped (no edit made).

## 2. Manifest + staging (firsthand)
- wiring-manifest.json: 128 clips wired; verification mix verified-direct-preview 111, verified-joint-render 10, partial-direct-preview 5, verified-fk-stick-render 2; previews_rendered 209; pending_actions 3.
- Staging totals (staging + staging-cape-jones + staging-ual2): 58 files / 115,629,453 B — matches manifest counts exactly.
- All 128 clips: 0 missing staged_path, 0 missing preview on disk.
- pending_not_wired 3, reasons present: (1) intro — no intro-distinct segment in 13_17 or any pulled set (full-frame proof in batch 8; no segment invented). (2) attack-kick (from 143_24) — knee raise, not a kick; full-frame proof; do not re-sample. (3) A_TPose — bind pose, never wired as an action.

## 3. Loader check (firsthand, bun, exit 0)
- Script: hidden_files/wh_animw0014_loader_check.mts; log hidden_files/wh_animw0014_loader_check.log. Exit code 0.
- clips: 128; human-player actions 88 resolve 88/88; human-npc actions 88 resolve 88/88.
- guard => cmu-guard-13-17 | 13_17 (Boxing) TRIMMED guard hold | frames 3176-3296 TRIM (preview 3236) | verified-direct-preview | previews/b2-guard-1317-3236.png
- guard-sword => ual2-guard-sword | Sword_Block | frames 0-29 | verified-direct-preview | previews/b4-ual2-Sword_Block.png
- pending intro / attack-kick (from 143_24) / A_TPose => null with reasons present. retarget pending=128.

## 4. Eye-check (firsthand, each image viewed directly)
- GUARD family: 3 clips, 3 distinct previews, all present on disk, all md5/size verified. Result: 3/3 = 100% PASS.
- previews/b2-guard-1317-3236.png — 343,278 B, md5 572dbcce1e9e95ced921fd38a9800822 — PASS. Grey FK stick figure in a boxing guard: both forearms raised in front of face/chest, staggered stance, one foot forward. Unmistakably a guard hold.
- previews/b3-quat-Punch_Enter.png — 380,967 B, md5 6300c69db666290eca34df1d2aceaf60 — PASS. Orange mannequin, both fists raised tight to the face in a guard, elbows in, one foot stepping forward — a guard entry. Thin grey bar near feet is a rig/render artifact.
- previews/b4-ual2-Sword_Block.png — 390,012 B, md5 808c2ceb8b5c385dcfcf5b7d5c44119b — PASS. Orange mannequin in a wide defensive crouch, arms extended out to the sides and slightly forward, knees bent — a block-ready stance matching Sword_Block. Reads as block-ready rather than fists-up guard; defensive pose, distinct from attack/idle/walk.

## 5. Guardrails held
Local staging only. No GitHub push, no PR, no repo writes, no git commits, no deletions, no overwrites. Manifest/INVENTORY/loader read-only. No Tekken-derived or unclear-origin file pulled or staged. No payments, no Kaggle. Pages/playable NOT claimed.

## 6. Next
2827 GUARD land remains the parallel rotation's next slot. Owed with counts: this check GUARD 3/3 = 100% PASS; upstream changed 0/62 = 0%; loader resolve 88/88 = 100% both slots; pending 3/3 reasons present; retarget pending 128/128 (unchanged, by design). Next unwired batch: NONE — inventory fully wired (128/128 = 100% of wireable clips; 3 closed pending decisions remain).
