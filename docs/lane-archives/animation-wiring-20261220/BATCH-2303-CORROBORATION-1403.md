# Batch 2303 — CORROBORATION (third 2303; scheduled 13:57, ran ~14:03-14:07 CST) — EVENT 15 STILL IN FORCE AT RUN TIME, CLEARED ~14:09 (see §8)

- The parallel batch-2303 run (~12:18 CST) already did the full check and detected collapse event 15; a second 2303 corroboration (~13:52-13:58 CST) confirmed it still in force. This run is a third firsthand corroboration, not a new batch. It does NOT overwrite the parallel runs' files. Anchor: md5 81dbbd3c + run time.
- NOTE ON LANDING: this file was first written to /tmp at ~14:08 CST and destroyed by the reboot-#6 /tmp clear minutes later; re-written here on home after the ~14:09 clearance (see §8).

## 1. Quota gate (this run, firsthand) — EVENT 15 STILL IN FORCE AT ~14:03-14:04

- Parent probes 1403a/b FULL-FAIL ~14:03-14:04 (create rc=1, `Disk quota exceeded`, BOTH paths: hidden_files + home root; neither file exists). Append tests to existing `parent-probe-1148a.txt` / `~/parent-probe-1148b.txt` also rc=1 EDQUOT both paths. /tmp write OK (tmpfs, separate quota).
- Block then held ~2h03m+ (true onset (11:58, 11:59:40] per the parent firsthand probe series 2534-2570 + workers' tight onset (11:58:39, 11:59:48]; first 2303's firsthand 1159/1220 FULL-FAILs at ~12:18 are a late upper bound, not the onset).
- CORRECTION to a first-pass framing made in this run before the parallel runs' files were found: the ~11:39 reboot-#5 clearance held ~20 min to last FULL-OK (~11:59), NOT ~2h24m. The block began by ~12:18 at the latest; this run's 14:03 probes are a late confirmation, not the onset.
- No new reboot at run time: uptime 2:27 (reboot #5 ~11:39 still last); /tmp NOT cleared (parallel runs' 18:01-18:19 files still present); wipe count stayed 31. df home 76% used / 37G free — quota, not disk-full; same EDQUOT signature as events 9-14.
- TRAP CHECK, passed: the failed appends updated `parent-probe-1148a/b.txt` mtimes to 20:04 UTC, but size is unchanged (69 B) and content verified unchanged (original 2 lines intact). Mtime is not clearance evidence — same trap as the 00:42/01:25 flap appends and the 1825 mtime trap.
- Collapse count stays SEVEN Nov-17 episodes; events FIFTEEN (9-14 ended; 15 in force at run time). Attempt-33 gate CLOSED while the block holds; dispatch stays with the parallel parents.
- Evidence rule honored: fresh probe pair, both paths, explicit EDQUOT errors, files verified absent, plus two failed append tests — not a single-file mtime read, not a stale-file claim.

## 2. Fresh upstream check (live GitHub Contents API, re-verified directly)

- Re-ran the pre-authored `hidden_files/wh_batch2303_check_run.py` (authored by the 2302 run; PREV head 2302). Diff vs the 2302 record on home disk, verified directly (name/sha/size/type): IDENTICAL on all 6 dirs — the SAME 272nd consecutive record as the parallel runs (md5 81dbbd3cfd32687a2368223b52f7932b). This is a corroboration re-check of that record, not a new consecutive count.
  - mhvnsnt/western-heart/anims/show/cape-jones/ — 13 entries, unchanged. All stay RESTRICTED (T7-Alisa-derived rig); not pulled.
  - mhvnsnt/western-heart/assets/free-pull-1/cmu-mocap/fighting/ — 16 BVHs, unchanged, all already staged.
  - mhvnsnt/western-heart/game/assets/anim/oss/community/ — 11 entries, unchanged, all already staged.
  - mhvnsnt/cape-jones/3d-assets/animation/mocap-cmu — 15 entries, unchanged (14 BVHs + MANIFEST.md; all 14 BVHs already staged).
  - mhvnsnt/cape-jones/3d-assets/animation/mocap-sit — 2 entries, unchanged.
  - mhvnsnt/AshLane-prototype/public/motion/ual/ — 5 entries, unchanged.
- Note: this run re-executed the check script, which re-wrote `/tmp/wh_batch2303_fresh_upstream.json` (same script, same upstream, same PREV → same md5 81dbbd3c). That /tmp copy was destroyed by the reboot-#6 clear; the record was regenerated on home after clearance (see §8).

## 3. No new batch — why (unchanged, closed items stay closed)

- Upstream identical (see §2), so there is no new unwired batch to pull. The 4 pending actions (intro, attack-kick (from 143_24), Pistol_Shoot, A_TPose) are all closed at full-frame level by batch 8 / batch 7 — no intro segment in 13_17, no kick apex in 143_24, no recoil in Pistol_Shoot, A_TPose is a bind pose — and no segment is invented. Nothing new was staged, pulled, or wired this run.

## 4. Local consolidation re-checks (all PASS, re-verified this run — reads only, same script run as §2)

- Manifest clips: 127 wired, unchanged; manifest md5 a0ae2efdfd3e18ffa7ce28066f7a1baf (the 2258 post-correction baseline — matches, no drift).
- Staging totals, recomputed from disk this run (os.walk, nested dirs included): staging/ + staging-ual2/ + staging-cape-jones/ = 58 files / 115,629,453 B, exact match with the manifest's own counts block.
- Manifest counts re-read this run: clips_wired 127, verified-direct-preview 111, verified-joint-render 10, partial-direct-preview 5, verified-fk-stick-render 1, clips_not_visually_verified 0, pending_actions 4, previews_rendered 205.
- Clips checked 127: 0 missing staged_path, 0 missing preview. Previews files 205. pending_not_wired 4, batch4_not_wired 1 (A_TPose bind pose).

## 5. Eye-check + loader re-verification (this run)

- Eye-check rotated to the SIT family: previews/b6-sitcouch-11315-106-side.png (640x640 RGBA, 335,395 B, sha256 f2bbfb7257abd467fc4a47ca5c9e7af495bfc8a1640e156bc43087a951524acb) — grey jointed mannequin in a seated hold: hips low, thighs horizontal forward, shins vertical, feet on the ground plane, torso upright, arms forward with hands together in front of the chest. Matches the manifest's cj-sit-couch-113-15 entry (frame 106 seated hold, hip Z ~44.9 vs ~81 standing). Distinct from IDLE (second 2303), sword (2302), DANCE (2301), kick in 2300, jump in 2299, wave in 2298, guard in 2297. No new render placed in the game path.
- Loader re-verified (Node, `hidden_files/wh_batch2302_loader_check.mts` re-run read-only — no new script authored, home write blocked): attack-punch -> quat-attack-punch (Punch_Jab), idle -> quat-idle, sit-couch -> cj-sit-couch-113-15, attack-sword -> quat-attack-sword (Sword_Attack); intro/attack-kick null; pendingReason strings for Pistol_Shoot/A_TPose, null for attack-punch; vocab 83.
- Loader check PASS.

## 6. Numbering note — anchor to md5 + run time, not the number alone

- Third run labelled 2303 (first ~12:18, second ~13:52-13:58, this one ~14:03-14:07 CST). Same standing note as 2302 (2291/2292 records /tmp-only, destroyed by the ~07:37 reboot clear; three runs labelled 2290). The parallel 2304/2305/2306 summaries existed in /tmp (12:28/12:37/12:47-12:52 CST, all event-15 FULL-FAIL, 273rd-275th consecutive) — destroyed by the reboot-#6 clear, re-land MOOT (see §8). No 2304 script was authored by this run before the reboot; one was authored on home after clearance (see §8).

## 7. Artifacts (this run)

- `mochiichao-work/western-heart-anims/BATCH-2303-CORROBORATION-1403.md` (this file — re-written on home after clearance; /tmp original destroyed by reboot #6)
- `hidden_files/wh_batch2303_fresh_upstream.json` (regenerated on home after clearance — see §8)
- `hidden_files/wh_batch2304_check_run.py` (pre-authored for the next run, PREV head 2303 — see §8)
- `hidden_files/parent-probe-1409a.txt`, `~/parent-probe-1409b.txt`, `hidden_files/parent-probe-1410a.txt`, `~/parent-probe-1410b.txt` (clearance gate probes, FULL-OK ~14:10)
- No GitHub push, no work-clone git changes, no src/assets/ changes. No goal entry: check-only corroboration no-op; event 15 already surfaced by the first 2303 run.

## 8. CLEARANCE — EVENT 15 ENDED ~14:09-14:10 CST VIA VM REBOOT #6 (verified firsthand this run)

- Mid-run the VM rebooted: uptime 1 min at 20:09:45 UTC (boot ~14:08:45 CST); /tmp wiped to 1 entry (only this run's daily-log fragment, written after the reboot, survived). All parallel runs' /tmp files destroyed: BATCH-2303-SUMMARY.md, BATCH-2303-CORROBORATION-1352.md, BATCH-2304/2305/2306-SUMMARY.md, /tmp/wh_batch2303_fresh_upstream.json, and all /tmp daily-log fragments and show-and-tell files from the event-15 block. Wipe count 31 → 32. Re-land of those destroyed files is MOOT — their substance survives in the parallel runs' final messages / goal entries / MEMORY.md arc entries.
- Clearance gate MET: parent probe pairs 1409a/b + 1410a/b FULL-OK ~14:10 (create + append, tail-verified, home root + hidden_files, 102 B each). Second pair confirms the first — not a single-file flap.
- LABEL COLLISION, stated plainly: a parallel parent later overwrote `parent-probe-1409a/b.txt` (~20:12, now 79 B, content "parent probe quota check 1409a run1" + "run1-append") — same clock-time labels reused concurrently. My 1409 pair was verified firsthand in-tool-output at 20:10:28 (rc=0, 102 B each, my "batch2303 post-reboot6" content on both tails) BEFORE the overwrite; my 1410a/b files remain intact with my content. The gate claim rests on that firsthand verification + the intact 1410 pair, not on the 1409 files' current content. Same collision class as the 1352 label collision in event 15.
- Block lasted ~2h10m (true onset ~11:59:40 → clearance ~14:09). The ~11:39 reboot-#5 clearance held ~19-20 min to last FULL-OK (~11:59). Episode count stays SEVEN Nov-17 episodes; events FIFTEEN, all ended. Attempt-33 gate OPEN again; dispatch stays with the parallel parents.
- Re-landing done this run (home writable again): this file re-written on home; daily-log fragment appended to ~/memory/2026-11-17.md; `hidden_files/wh_batch2303_fresh_upstream.json` regenerated by re-running the 2303 check script (same md5 81dbbd3c); `hidden_files/wh_batch2304_check_run.py` pre-authored for the next run (PREV head 2303, syntax-checked).
