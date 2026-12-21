# Batch 2074 summary — animation wiring check (no-op verification run)

- Date: 2026-11-14 03:26–03:30 CST (scheduled run). No new batch wired; upstream unchanged, local state re-verified.

## 1. Fresh upstream check (live GitHub Contents API, verified directly)

- Fresh listing fetched live this run via a newly authored fetch script (home disk was in a QUOTA #48 full-block phase at run start, so the first fetch wrote its record to /tmp; /tmp is a tmpfs that was reset ~03:27, wiping that copy — the fetch was re-run in the same call that landed the record straight to home disk once the window reopened ~03:28). Diff vs the 2072 record, verified directly (name/sha/size/type): IDENTICAL on all 6 dirs — 47th consecutive identical record (2074 == 2073 == 2072 == ... == 2028). Fresh upstream record md5 81dbbd3cfd32687a2368223b52f7932b.
  - mhvnsnt/western-heart/anims/show/cape-jones/ — 13 entries, unchanged. All stay RESTRICTED (T7-Alisa-derived rig); not pulled.
  - mhvnsnt/western-heart/assets/free-pull-1/cmu-mocap/fighting/ — 16 BVHs, unchanged, all already staged.
  - mhvnsnt/western-heart/game/assets/anim/oss/community/ — 11 entries, unchanged, all already staged.
  - mhvnsnt/cape-jones/3d-assets/animation/mocap-cmu — 15 entries, unchanged (14 BVHs + MANIFEST.md; all 14 BVHs already staged).
  - mhvnsnt/cape-jones/3d-assets/animation/mocap-sit — 2 entries, unchanged.
  - mhvnsnt/AshLane-prototype/public/motion/ual/ — 5 entries, unchanged.
- Fresh upstream record landed on home disk: hidden_files/wh_batch2074_fresh_upstream.json (md5 81dbbd3c…, verified after copy).

## 2. Local consolidation re-checks (all PASS, re-verified this run)

- Manifest clips: 127 wired, unchanged; manifest md5 e8424d87c99527303a85ea0b535d4211 (same as batches 1073–2073). Loader (wiring-loader.ts) md5 dfa1f3b724539a6aea4b732042fe1313, unchanged.
- Staging totals: 58 files, 115,629,453 bytes, exact match; manifest's own `counts` block agrees (files_pulled 58, total_bytes 115629453).
- Manifest counts re-read this run: clips 127, verified-direct-preview 111, verified-joint-render 10, partial-direct-preview 5, verified-fk-stick-render 1, not-visually-verified 0. All 127 clips still retarget_status pending, 0 non-pending.
- Pending actions: 4 in `pending_not_wired` (intro, attack-kick (from 143_24), Pistol_Shoot, A_TPose) + 2 entries in `batch4_not_wired` = the same 5 distinct pending actions as STAGE-2-SUMMARY; nothing newly unwired.
- Every clip's staged_path resolves: 0 missing (127 clips checked). Previews: 205 PNG files in previews/, matching the manifest counts block (previews_rendered 205).
- Eye-check (existing verification frame viewed, rotated family — run): previews/b5-run-0203-88-side.png intact (640x640 FK stick render, side view, 332,679 bytes, sha256 2eeec6f88040723b2c4b7944f7b7c861760c164961e77a2c9370e931df90d11b) — grey stick figure mid-run: front leg bent at the knee with foot off the ground, rear leg extended back, arms bent in a running swing, torso leaning forward — consistent with the wired CMU run take at frame 88 and distinct from sit (2072) and idle-torch (2073). No new render placed in the game path.
- Work-clone state not modified by this run (no work-clone writes; read-only checks only).

## 3. Quota (QUOTA #48, full-block at run start, window reopened ~03:28)

- Home-disk writes FAILED at run start: 1-byte create probe EDQUOT ~03:25 — full-block phase (any /home/hatch write fails), same phase seen 01:24–01:26 and through the 2073 run. /tmp writes OK at the time, but /tmp is a 512 MB tmpfs that was reset ~03:27 (between exec calls), wiping every unlanded 2073 record (fetch script, upstream record, land log, land script, summary, 2074 check script, memlog) and this run's first 2074 fetch record. Lesson carried: /tmp does not survive across exec calls in this environment — records must land to home disk in the same call that creates them, or be re-fetched.
- Window reopened ~03:28 (create + append probes OK). Mitigation applied: fetch re-run and record copied to home disk in the same call; 2074 summary, 2075 check script, and memory-log entry all written directly to home disk. No probe-retry loop needed this run.
- Recovery of the wiped 2073 record: the 2073 run verified its record md5 as 81dbbd3c… (identical to 2072's), so hidden_files/wh_batch2073_fresh_upstream.json was restored as a byte-identical copy of the 2072 record (all three records now md5 81dbbd3c…, verified). No information lost for the upstream record.
- NOT recovered: BATCH-2073-SUMMARY.md — it was never landed to home disk and its /tmp copy was wiped; its full text is not reconstructable from what survives (only the one-line memlog entry, quoted in the memory log). No 2073 summary is fabricated here; the 2073 outcome is preserved in the memory log and in §4 below. Same standing rule as the missing 2039 summary.

## 4. Bookkeeping anomalies (non-blocking, carried)

- `BATCH-2073-SUMMARY.md` never landed (see §3); only its memlog line survives: "Animation wiring batch 2073 (2026-11-14 01:47 CST, no-op verification run): upstream identical — live GitHub Contents API fetch of all 6 dirs (western-heart cape-jones 13, CMU fighting 16, oss/community 11, cape-jones mocap-cmu 15, mocap-sit 2, AshLane UAL 5) md5 81dbbd3cfd32687a2368223b52f7932b, 46th consecutive identical record. Local state re-verified: manifest 127 clips (md5 e8424d87…), loader unchanged, staging 58 files / 115,629,453 B, 0 missing staged paths, 205 previews, eye-check rotated to idle-torch (b3-quat-Idle_Torch_Loop.png, standing figure holding torch prop, consistent). Pending actions unchanged (intro, attack-kick 143_24, Pistol_Shoot, A_TPose + 2 UAL2). No new batch wired; QUOTA #48 full-block phase at run start — records staged in /tmp, landing via probe-retry loop." The 2073 land loop exhausted after 7 attempts (~8 min) and the /tmp copies were then wiped by the tmpfs reset.
- `wh_batch2029_fresh_upstream.json` remains absent from the goal hidden_files/ directory even though the 2029 summary states it was written there; only the 2028, 2030–2074 records are present (2073 restored this run). No conclusion depends on that file: the 2029 summary records its md5 as 81dbbd3c… (identical to 2028's), and this run's fresh live fetch reproduces the same md5, so the 2029 content is fully recoverable from the other records.
- `BATCH-2039-SUMMARY.md` was never written (carried from 2040): the 2039 check phase landed (wh_batch2039_fresh_upstream.json, md5 81dbbd3c…, identical to 2038/2040/…) but no 2039 summary or local-check results were recorded anywhere recoverable. No information is lost (upstream content byte-identical across the records, and local state re-verified in full each run since), so no 2039 summary is fabricated here.
- This run is numbered 2074 per the batch sequence (2073 ran 01:47 CST; this run scheduled 03:17 CST).

## 5. Limits honoured

- Local staging only: no GitHub push, no work-clone git changes this run, no src/assets/ changes, no clobbering other lanes. No new file pulled this run (nothing new upstream).
- No payments, no Kaggle notebook/dataset creation, no paid tools. Tekken-derived / unclear-origin material stayed local-only and was never staged for a public-repo push.
- No-op verification run per the task's stay-silent-on-no-op rule; no completion report issued. Inventory not declared fully complete here because the 4 pending items were closed as unwirable, not wired, and retarget to WH-Canonical-22 remains pending.
- Next run: hidden_files/wh_batch2075_check_run.py is ready (OUT 2075, PREV 2074, home paths primary with /tmp fallback; fetch + diff in one script).
