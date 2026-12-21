# Sprite Art show-and-tell — 2026-11-22 13:26 CST run

## New progress since 13:16 run: 2596 DANCE landed

- Land file verified firsthand by full read-back: `~/workspace/mochiichao-work/western-heart-anims/BATCH-2596-DANCE-LAND-SUMMARY.md`, 9,392 B, md5 `af9767e2928918ce18eb5bc89c23dfae`, landed ~13:24 CST (run 13:22–13:24 CST). Check-only basis: BATCH-2596-DANCE-CHECKONLY-20261122-1317.md, 9,154 B, md5 `9ede115a6c354f8d467071e4453d951d`.
- Home BATCH-*-SUMMARY.md count 2,459 → 2,460. Rotation: 2593 WALK → 2594 RUN → 2595 ATTACK-PUNCH → 2596 DANCE → 2597 GUARD next.
- Loader: dance => cmu-dance-lambada frames 1-72, quat-dance frames 0-24, cj-dance-15-04. Manifest md5 `a0ae2efd` unchanged since 2541; staging 58 files / 115,629,453 B; 127 clips, 205 previews.
- Lead preview viewed firsthand this run: `previews/b2-dance-lambada-36.png` (337,824 B, md5 `8605a798974b15b0f1d8233aeb517660`, same md5 as 2590/2595 references) — grey FK stick figure, one arm raised high, other arm out to the side, legs in a stepping pose: dance step reads. PASS. DANCE family eye-check 3/3 PASS per land file (quat-dance md5 f1500b40, cj-dance md5 07a02d3d).
- Upstream md5 `624099ff` byte-identical to 2595 baseline (62/62 entries, 0 changed). Western-heart head CHANGED to `985cd6ed70616948f916ba3897f1db8e0308df2d` (PR #1841, fix/pr-status-board-sha-retry, 19:22 UTC) — outside the candidate dirs, no new pullable content.
- Main head verified live via GitHub API this run: `9d97e90949c6fe49ffa09e1d58f1147c7fac8399` (PR #430, HANDOFF.md, 2026-11-22T15:53:40Z), unchanged. Open PRs still 14, same set [47,48,49,51,52,53,54,55,56,57,58,312,428,429]; #428 + #429 still pending Mars.
- Bake unchanged: 534 PNG / 375 JSON, Dorowani 27/27, Gabu 31/31, v2-proof 67 files (66 PNG). No Blender running. Lane log + both checkpoint files unchanged (mtimes Oct 27 / Oct 26 / Nov 17).
- Writes FULL-OK: my gate probes sa1326a create+append rc=0, tails verified; 5,500 B bulk md5 `23350b3e`; boot btime 1795374045 unchanged; disk 76% / 37G free. Pages still 404 (live-browser confirmed 12:53 CST, unchanged since); Netlify still paused.
- No workers running at check time (subagent list: active empty; 2596 land worker b7d28872 done, LAND PASS). No 2597 GUARD worker yet — parent dispatch, not spawned here (no duplication).
- Frame discrepancy in land file (parent MEMORY frame owed 2566 AP vs firsthand chain through 2596) unresolved, stays with the parent — no slot re-labelled here.
- One lane message sent to the Sprite Art chat with the lead preview (this run).
