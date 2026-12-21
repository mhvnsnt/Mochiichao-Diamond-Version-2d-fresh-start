# Animation wiring — two new idle/look clips wired (local staging only)
Date: 2026-12-18 23:47 CST scheduled run (job mochiichao-animation-wiring-continue)
Plain words: two new motion files appeared upstream since Dec 13 — a calm standing idle and a head look-around. Both were pulled locally, eye-checked, and wired in. Nothing was pushed anywhere.

## Verdict
PASS, local-staging only. No push, no PR, no repo writes, no deletions, no src/assets changes. CMU commercial-safe origin only; no Tekken-derived material.

## Upstream re-check (firsthand, custom.github-api route)
- Script fetch_upstream_animw0124_20261218.py rc=0, login mhvnsnt. 6 candidate dirs, 64 entries (was 62 on Dec 13): cape-jones mocap-cmu 15 -> 17.
- NEW: 137_41.bvh (3,904,209 B, "Strong Man Wait") + 40_10.bvh (4,668,859 B, "wait for bus"); MANIFEST.md changed 3,551 -> 4,779 B documenting both (added 2026-12-18 for M Spawn world idle). Other 5 dirs unchanged.
- western-heart main 601d00f6 (PR #1919); fresh-start main bdf89fb9.

## Wired (130 clips total, was 128)
- cj-idle-137-41 (action idle, calm span f2320-f2880 per upstream MANIFEST): analyze_bvh speed 0.00-0.01, hipH 16.5-16.8, hands ~10 below head, feet planted. Eye-check previews/b0124-idle-13741-2600.png: standing idle, arms down, feet planted, not T-pose. PASS.
- cj-look-40-10 (action idle-look, neck/head ONLY f4660-f5228, additive look layer per upstream; whole-body use explicitly not wired): speed 0.02, hipH 18.1-18.2. Eye-check previews/b0124-look-4010-4900.png: standing, arms down/bent, feet planted. PASS.
- Loader (bun rc=0): total_clips=130; human-player 89/89 = 100% resolved, human-npc 89/89 = 100%, missing 0. Pending not wired 3 (closed: intro, 143_24 kick, A_TPose). Retargeted 0/130 = 0% (pending, coordinator-gated).
- Manifest backup wiring-manifest-pre0124-20261218.json kept; new md5 bbabf9b7; previews 211 PNGs.

## Owed / next
- Next unwired batch: none until upstream candidate dirs change again.
- Retarget 0/130 = 0%.
