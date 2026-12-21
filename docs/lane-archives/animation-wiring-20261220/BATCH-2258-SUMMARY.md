# Batch 2258 summary — animation wiring check + stale-entry correction (landed on home)

- Date: 2026-11-16 ~21:37–21:45 CST (scheduled run). No new batch wired (upstream unchanged); the long-owed stale `Idle_No_Loop` correction was completed and verified this run. All artifacts landed directly on home disk — no /tmp staging needed.

## 1. Fresh upstream check (live GitHub Contents API, verified directly)

- Fresh listing fetched live this run via pre-authored `hidden_files/wh_batch2258_check_run.py` (authored by the 2256 run). Diff vs the 2257 record on home disk, verified directly (name/sha/size/type): IDENTICAL on all 6 dirs — 229th consecutive identical record. Fresh upstream record md5 81dbbd3cfd32687a2368223b52f7932b (same as 2238–2257). Record landed on home: `hidden_files/wh_batch2258_fresh_upstream.json`.
  - mhvnsnt/western-heart/anims/show/cape-jones/ — 13 entries, unchanged. All stay RESTRICTED (T7-Alisa-derived rig); not pulled.
  - mhvnsnt/western-heart/assets/free-pull-1/cmu-mocap/fighting/ — 16 BVHs, unchanged, all already staged.
  - mhvnsnt/western-heart/game/assets/anim/oss/community/ — 11 entries, unchanged, all already staged.
  - mhvnsnt/cape-jones/3d-assets/animation/mocap-cmu — 15 entries, unchanged (14 BVHs + MANIFEST.md; all 14 BVHs already staged).
  - mhvnsnt/cape-jones/3d-assets/animation/mocap-sit — 2 entries, unchanged.
  - mhvnsnt/AshLane-prototype/public/motion/ual/ — 5 entries, unchanged.

## 2. Quota clearance — VERIFIED, gate met

- QUOTA #48 CLEARED ~21:29–21:30 (parent-verified, entry goal_update_99b2b9c77cc3, delivered to main) after a ~7h42m block (~13:47 → ~21:29). This run's probes: run-start home append FULL-OK, then two consecutive FULL-OK pairs (2137a create+append in hidden_files, 2137b create+append in western-heart-anims) — clearance gate met firsthand. The 2258 check script wrote its upstream record straight to home. Clearance holding at ~21:45. Collapse events on Nov 16 = 7 within 6 episodes; episode count stays SIX.
- WIPE #29 struck /tmp DURING this run (~21:38–21:40): /tmp fell 814 files / 47% → 4 files / 1% between this run's own listings. /tmp at 6 files at run end, regrowing. Collapse events on Nov 16 = 7 within 6 quota episodes (per the parent's ~21:40 MEMORY.md correction of the ~15:31 flap); episode count stays SIX.

## 3. Loss from wipe #29 (recorded plainly, nothing fabricated)

- /tmp-only BATCH-2241 through BATCH-2257 summaries (17 files) are GONE — wipe #29 destroyed them before re-landing. Their upstream records (wh_batch2241–2257_fresh_upstream.json) and check scripts survive on home disk, and all 17 runs reported the identical upstream md5 81dbbd3c with 127 clips wired, so no upstream conclusion is lost. But the full text of those 17 summaries is unrecoverable from disk.
- /tmp memlog entries for 2240–2257 are also gone. The daily memory log holds entries for 2240 and 2257 only — batches 2241–2256 have no memory-log backup either (their appends failed EDQUOT during the block). Their final messages were delivered to the main agent at run time; nothing is reconstructed here.
- This run's artifacts went straight to home disk, not /tmp, so batch 2258 loses nothing to a future wipe. Next runs: write summaries + records to home first while the clearance holds.

## 4. Stale-entry correction — DONE this run (verified-ready since 2249, owed since then)

- `wiring-manifest.json`: removed the stale `Idle_No_Loop (UAL2)` entry from `batch4_not_wired` (atomic temp+replace write). It is now `[A_TPose (UAL2)]` only. Basis re-verified before the edit: clip `ual2-reaction-no` (Idle_No_Loop, partial-direct-preview, preview `previews/b7-ual2-Idle_No_Loop-14-front.png`) exists and its preview file resolves.
- `wiring-loader.ts` comments fixed: pending list "5 entries" → "4 entries" (intro, attack-kick from 143_24, Pistol_Shoot, A_TPose); batch-5 "still pending" paragraph drops Idle_No_Loop; batch-4 paragraph annotated that Idle_No_Loop was later wired in batch 7. Historical batch-4 prose elsewhere in the manifest (library entry, item2 enumeration) describes batch 4's state at the time and was left as history; the live pending list is what changed.
- Manifest md5 CHANGED: e8424d87c99527303a85ea0b535d4211 → **a0ae2efdfd3e18ffa7ce28066f7a1baf**. Next runs must expect a0ae2efd, not e8424d87. Counts block UNCHANGED (clips_wired 127, pending_actions 4 — already 4), staging totals unchanged (58 files / 115,629,453 B), 127 clips, 0 missing staged paths, 0 missing preview refs, 205 previews, all 127 retarget_status pending.
- Loader re-verified with Node 24 type-stripping after the edit: `playClip(human-player, reaction-no)` → ual2-reaction-no / Idle_No_Loop / staging-ual2/.../UAL2_Standard.glb; `playClip` returns null for all 4 pending actions; `pendingReason` returns reasons for intro, Pistol_Shoot, A_TPose (attack-kick answers under its full vocabulary key "attack-kick (from 143_24)", pre-existing); `pendingReason(reaction-no)` → null; 87 actions for human-player. No other file edited.

## 5. Local consolidation re-checks (all PASS, re-verified this run after the correction)

- Manifest clips: 127 wired, unchanged; manifest md5 a0ae2efdfd3e18ffa7ce28066f7a1baf (new, see §4).
- Staging totals, recomputed from disk this run (os.walk, nested dirs included): staging/ + staging-ual2/ + staging-cape-jones/ = 58 files / 115,629,453 B, exact match with the manifest's own counts block.
- Manifest counts re-read this run: clips_wired 127, verified-direct-preview 111, verified-joint-render 10, partial-direct-preview 5, verified-fk-stick-render 1, clips_not_visually_verified 0.
- Pending actions: 4 genuinely unwired distinct actions (intro, attack-kick from 143_24, Pistol_Shoot, A_TPose) — the "5 distinct" record is now CORRECTED to 4 everywhere it matters (manifest batch4_not_wired + loader comments). No new unwiring.
- Every clip's staged_path resolves: 0 missing (127 clips checked). Previews: 205 PNG files in previews/, matching the manifest counts block (previews_rendered 205).
- Eye-check (this run's rotated family — punch): previews/b2-punch-14323-227.png intact (640x640 RGBA, 340,208 bytes, sha256 be9d4a63bf1ba456daa008586e43ba6036d45bce487ec35d2ee0e94d527d615e) — grey FK stick mannequin, one arm extended forward in a punch, other arm bent back near the face in guard, legs in a fighting stance, consistent with CMU 143_23 punch frame 227, and distinct from the dance family checked in run 2257, jump in 2256, sit in 2255, walk in 2254, run in 2253, guard in 2252, talk in 2251, kick in 2250, reaction-no in 2249, idle in 2239. No new render placed in the game path.
- Work-clone state not modified by this run (no work-clone writes; read-only checks only). No GitHub push, no src/assets/ changes, no other-lane files touched.
- Next run's check script pre-authored on home: hidden_files/wh_batch2259_check_run.py (diffs vs the 2258 record first; syntax-checked). NOTE for the next run: the 2259 script's local-verification print of the manifest md5 will show a0ae2efd — that is the new expected value after this run's correction, not a mismatch.

## 6. Bookkeeping anomalies (non-blocking, carried)

- Duplicate 2251 numbering: two batch-2251 summaries existed in /tmp (18:54 and 20:17 runs); both are now lost to wipe #29 along with the other /tmp-only summaries (see §3). No upstream conclusion depends on the count; md5 81dbbd3c is identical across all surviving records.
- BATCH-2127-SUMMARY.md never landed on home disk (EDQUOT ~03:27-03:28, /tmp copy lost to wipe #10); only its memlog line survives. No 2127 summary fabricated here.
- wh_batch2080/2081_fresh_upstream.json + BATCH-2080/2081-SUMMARY.md remain absent from home disk; only the 2081 run's memory-log entry survives. No conclusion depends on those files.
- BATCH-2073-SUMMARY.md never landed; only its memlog line survives. No 2073 summary is fabricated here.
- wh_batch2029_fresh_upstream.json remains absent from hidden_files/ even though the 2029 summary states it was written there.
- The stale Idle_No_Loop correction (§4) is now DONE — remove it from future runs' carried-owed lists.
