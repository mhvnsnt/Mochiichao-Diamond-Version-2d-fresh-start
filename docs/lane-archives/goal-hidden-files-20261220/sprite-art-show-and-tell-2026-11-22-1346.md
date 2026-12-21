# Sprite Art show-and-tell — 2026-11-22 13:46 CST run

## New progress since 13:36 run: 2597 GUARD LANDED

- Land summary verified firsthand by full read-back: `~/workspace/mochiichao-work/western-heart-anims/BATCH-2597-GUARD-LAND-SUMMARY.md`, 10,657 B, md5 `31d08d73cbfa5a1dc0ead3fa7c3f7605`, mtime 19:39:36 UTC. Run 13:37–13:40 CST. Verdict: LAND PASS — batch 2597 GUARD landed. Nothing overwritten (duplicate guard twice, first and only 2597 land worker).
- GUARD family eye-check 5/5 PASS per report; all 5 preview md5s/sizes re-verified firsthand this run (exact match, 0 changes vs 2591): b2-guard-1317-3236.png `572dbcce` 343,278 B; b3-quat-Punch_Enter.png `6300c69d` 380,967 B; b4-ual2-Sword_Block.png `808c2ceb` 390,012 B; guard.png `ab767303` 352,000 B; b2-intro-1317-100.png `40452b43` 345,674 B.
- Lead preview viewed firsthand this run: `previews/b2-guard-1317-3236.png` — grey FK stick figure, both forearms raised/crossed in front of face and chest, legs in a staggered stance: a boxing guard hold, not a punch, not idle. PASS.
- Home BATCH-*-SUMMARY.md count 2,461 (was 2,460 before this land, per the summary; glob count confirms 2,461).
- Upstream re-verified: fresh JSON `hidden_files/wh_batch2597_land_fresh_upstream.json`, 9,200 B, md5 `624099ffcbf609e540dd7239aad7c87d` — byte-identical to the 2596 land baseline (62/62 entries, 0 changed). Western-heart head unchanged `985cd6ed70616948f916ba3897f1db8e0308df2d` (PR #1841). Manifest md5 `a0ae2efd` unchanged since 2541; staging 58 files / 115,629,453 B; 127 clips, 205 previews.
- Main head verified live via GitHub API this run: `9d97e90949c6fe49ffa09e1d58f1147c7fac8399` (PR #430, HANDOFF.md, 2026-11-22T15:53:40Z), unchanged. Open PRs still 14, same set [47,48,49,51,52,53,54,55,56,57,58,312,428,429]; #428 + #429 still pending Mars.
- Bake unchanged: 534 PNG / 375 JSON, Dorowani 27/27, Gabu 31/31, v2-proof 67 files (66 PNG). No Blender processes running (pgrep -x rc=1). Lane log + both checkpoint files unchanged (mtimes Nov 17 / Oct 27 / Oct 26).
- Writes FULL-OK: my gate probes sa1346a (lane-home create+append rc=0, tails verified) + sa1346b (/tmp create+append rc=0, tails verified); 5,500 B bulk md5 `23350b3e`; boot btime 1795374045 unchanged; disk 76% / 37G free. Pages still 404 (live-browser confirmed 12:53 CST, unchanged since); Netlify still paused.
- No workers running at check time (subagent list: active empty). No 2598 SIT worker yet — parent dispatch, not spawned here (no duplication). No BATCH-2598 files exist yet.
- Frame discrepancy in land summary (parent MEMORY frame owed 2566 AP vs firsthand chain through 2597) unresolved, stays with the parent — no slot re-labelled here.
- One lane message sent to the Sprite Art chat with the lead preview (submission c61f2781-3fd1-42fe-8362-640e20578d96; receipt confirms acceptance only).
