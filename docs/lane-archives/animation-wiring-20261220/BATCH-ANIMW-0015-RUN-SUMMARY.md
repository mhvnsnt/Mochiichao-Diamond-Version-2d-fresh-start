# BATCH ANIMW-0015 RUN — CHECK SUMMARY

- Run label: animw-0015 RUN (scheduled mochiichao-animation-wiring-continue run, NOT a parent-dispatched slot run — no parent slot number is claimed here)
- Date: Sat 2026-12-05 01:27 CST scheduled run (2026-12-05 07:27 UTC)
- Lane home: ~/workspace/mochiichao-work/western-heart-anims/
- Verdict: CHECK PASS — no new batch to wire; state verified, RUN family eye-checked firsthand.
- Next unwired batch: NONE. All 128 clips wired; the 3 pending actions are closed decisions (no segment exists; no segment invented). Upstream has no new candidate file since the 2828 baseline (identical bytes).
- Parallel-lane note: batch 2829 RUN landed during this run by a parallel worker (BATCH-2829-RUN-LAND-SUMMARY.md, 10,125 B, 83 lines, md5 1f28f52b4e592f0d3f9625afbc0f56ab, observed firsthand). This run claimed no slot and wrote only animw0015-distinct files plus this summary. Rotation position after 2829 RUN is 2830 DANCE.

## 1. Gate probes (own series animw-0015a)

- Create + append rc=0 in all 4 paths, tails verified ("animw-0015 gate create 1" / "animw-0015 gate append 2", 50 B each, md5 a62ef6d8ef75c978c074e13b50ff7985): /tmp/animw-0015a.txt, ~/animw-0015a.txt, lane-home animw-0015a.txt, goal hidden_files/animw-0015a.txt
- Bulk write: hidden_files/worker-bulk-animw0015.txt, 5,500 B, md5 23350b3ee6f02028c2d68babc7aa78b9 — verified on disk.
- No EDQUOT anywhere. Gate FULL-OK.
- Boot: btime 1796448500 — same boot as the 2828/2829 runs; no new reboot during this run. Disk: 76 percent used / 37G free (/home/hatch 150G, 112G used); /tmp 16 percent used (431M avail). Uptime 2:00 at probe time (07:28 UTC), load 2.58/2.32/2.40.

## 2. Fresh upstream re-verification (custom.github-api connector route)

- Access proved first: github_api.py me rc=0, login mhvnsnt.
- Script: hidden_files/fetch_upstream_animw0015.py (2,598 B, md5 8ab01cf8e13de5fa06542f5837feb925; dest verified by grep before the fetch ran: line 43 dest = ".../wh_animw0015_fresh_upstream.json"; same 6 candidate dirs, api.github.com only, no redirects).
- Fresh record: hidden_files/wh_animw0015_fresh_upstream.json (9,200 B, 385 lines, md5 624099ffcbf609e540dd7239aad7c87d — byte-identical to the 2828 run0120 baseline, to the parent 0125 fetch, and to the parallel 2829 run0125 fetch, same md5, cmp identical rc=0 against the 2828 baseline).
- Per-dir counts (6 dirs, 62 entries total):
  - mhvnsnt/AshLane-prototype/public/motion/ual: 5 entries
  - mhvnsnt/cape-jones/3d-assets/animation/mocap-cmu: 15 entries
  - mhvnsnt/cape-jones/3d-assets/animation/mocap-sit: 2 entries
  - mhvnsnt/western-heart/anims/show/cape-jones: 13 entries
  - mhvnsnt/western-heart/assets/free-pull-1/cmu-mocap/fighting: 16 entries
  - mhvnsnt/western-heart/game/assets/anim/oss/community: 11 entries
- Changed: 0/62 = 0 percent. No new candidate file; nothing to wire or pull.
- Western-heart main head UNCHANGED since 2828: 39c142e5add6e38fc4afa3833681181f5ea13155 (2026-12-05T03:07:36Z, Merge PR #1889). Fresh-start main head UNCHANGED: 4d43886e6b0122c8160409a41c6a2b096ec63fed (2026-12-05T02:59:21Z, Merge PR #432). Neither head touches any of the 6 candidate dirs.
- Open PRs re-verified firsthand this run via the same API route: 14 open PRs [47, 48, 49, 51, 52, 53, 54, 55, 56, 57, 58, 312, 428, 429], including #428 and #429, both open.
- Pages https://mhvnsnt.github.io/Mochiichao-Diamond-Version-2d-fresh-start/ : HTTP 404, 9,115 B (GitHub Pages Site not found), curl rc=0, md5 1eb970ce5a18bec7165f016df8238566 (hidden_files/animw0015-pages.txt). Pages still 404 — not a pass; recorded plainly. Playable/deployable NOT claimed.
- Consequence: no file pulled, no manifest edit, no loader change this run. The next batch appears only when a candidate dir gains a file.

## 3. Manifest + staging (no edit)

- wiring-manifest.json md5 5fea771be977af36996052af5091355d (158,555 B, 3,310 lines) — UNCHANGED, as required. No manifest edit made.
- INVENTORY.md md5 a34f1491b0711723af27593d4d720659 (64,015 B, 414 lines) — untouched.
- wiring-loader.ts md5 e0f9940cc2ec8c0958dcc8f4378d37a9 (10,850 B, 258 lines) — untouched.
- Previous batches verified firsthand: BATCH-2828-WALK-LAND-SUMMARY.md 15,232 B, md5 82e855d47b93992de1086ff0bfd6ed90; BATCH-ANIMW-0014-GUARD-SUMMARY.md md5 922a2f0729e7d889849f9b64772061f8; parallel BATCH-2829-RUN-LAND-SUMMARY.md 10,125 B, 83 lines, md5 1f28f52b4e592f0d3f9625afbc0f56ab (observed firsthand, not claimed). Mismatches: none.
- Lane-home counts before this file (measured 07:29 UTC, includes 2829 + this run's lane probe): BATCH-*.md 2,711; *-SUMMARY.md 2,707; *-LAND-SUMMARY.md 283; total files 4,246.
- Staging totals: 58 files (staging 41 / 69,784,272 B + staging-cape-jones 15 / 37,930,757 B + staging-ual2 2 / 7,914,424 B = 115,629,453 B) — match manifest counts exactly. Previews on disk: 209.
- Clips: 128, staged missing 0/128 = 0 percent, previews missing 0/128 = 0 percent (firsthand existence check this run over all 128 clips staged_path and preview fields).
- Verification mix: verified-direct-preview 111, verified-joint-render 10, partial-direct-preview 5, verified-fk-stick-render 2 (111+10+5+2 = 128).
- Manifest counts confirm: files_pulled 58, total_bytes 115629453, clips_wired 128, previews_rendered 209, pending_actions 3.
- Distinct clip actions: 88. Action vocabulary: 84 entries.
- Pending actions still 3, all closed: intro, attack-kick (from 143_24), A_TPose — see manifest pending_not_wired reasons. No segment invented.
- Retarget: 0/128 = 0 percent done (all 128 clips retarget_status pending).
- Wiring completeness: upstream candidates wired 62/62 = 100 percent; clips 128; actions resolving per slot 88/88 = 100 percent (both slots, see loader sweep); pending 3 held with reasons; retarget 0/128 = 0 percent (owed, not claimed).

## 4. Loader check (bun, exit 0)

- Script: hidden_files/wh_animw0015_loader_check.mts (1,591 B, md5 34fc7898478fcc1387d1b46673ab4be3; RUN family run + jog, 3 clips derived from the manifest this run, plus pending/retarget reporting and full both-slot sweep).
- Log: hidden_files/wh_animw0015_loader_check.log (8,868 B, 29 lines, md5 f18001861810e3b1503e332d4aeb2de5), bun rc=0.
- clips: 128; human-player actions 88 resolve 88/88 = 100 percent; human-npc actions 88 resolve 88/88 = 100 percent.
- RUN-family resolutions (loader lines exactly as printed):
  human-player run => quat-run | Sprint_Loop | frames 0-16 | verified-direct-preview | previews/run.png
  human-player jog => quat-jog | Jog_Fwd_Loop | frames 0-22 | verified-direct-preview | previews/b3-quat-Jog_Fwd_Loop.png
  human-npc run => quat-run (same as human-player)
  human-npc jog => quat-jog (same as human-player)
  Exhaustive clip lines: clip run => quat-run; clip jog => quat-jog; clip run => cj-run-02-03 | 02_03 (cape-jones motion) | frames 1-174 | verified-direct-preview | previews/b5-run-0203-88-side.png.
- First-resolved run = quat-run (Sprint_Loop) for both slots; cj-run-02-03 remains wired as the alternate cape-jones-motion run source. Jog is a separate action (quat-jog sole clip), included here as the RUN-adjacent spot-check per the animw-0013 convention.
- pending intro / attack-kick (from 143_24) / A_TPose => null with reasons present. retarget pending=128.

## 5. Eye-check (firsthand, each image viewed directly)

- RUN family: strict action run = 2 clips (quat-run, cj-run-02-03) plus jog spot-check (quat-jog, separate action) = 3 distinct previews, all present on disk, all md5/size verified. Supporting previews named in those clips' manifest notes: none in any of the 3 (0 supporting owed). Result: 3/3 = 100 percent PASS (supporting 0/0, none owed).
- previews/run.png — 375,270 B, md5 448f38ba530accb837cbf80d920beece, 640x640 PNG — PASS. I see an orange mannequin in a forward-leaning sprint stride on a grey floor, one leg forward planted, the other trailing bent behind, arms pumping with fists up near the chest. Consistent with quat-run (Sprint_Loop, frames 0-16, verified-direct-preview, notes "Forward-leaning sprint stride").
- previews/b5-run-0203-88-side.png — 332,679 B, md5 f181f997392b69949674b4c00ca00eec, 640x640 PNG — PASS. I see a grey stick figure in side view in a wide run stride, one leg forward, one leg extended back, arms bent and pumping. Consistent with cj-run-02-03 (02_03 (cape-jones motion), frames 1-174, preview frame 88 side, verified-direct-preview, notes "Run stride at Blender frame 88 (side): longer stride + faster cadence than the walk takes").
- previews/b3-quat-Jog_Fwd_Loop.png — 375,217 B, md5 21f7f64b657adb00ff037103f3517723, 640x640 PNG — PASS. I see an orange mannequin jogging with a forward lean, one leg back, arms pumping. Consistent with quat-jog (Jog_Fwd_Loop, frames 0-22, verified-direct-preview, notes "Jogging stride: forward lean, one leg back, arms pumping. Distinct from walk (Walk_Loop) and sprint (Sprint_Loop)").

## 6. Guardrails held

Local staging only. No GitHub push, no PR, no repo writes, no git commits, no deletions, no overwrites. Manifest/INVENTORY/loader read-only. No Tekken-derived or unclear-origin file pulled or staged. No payments, no Kaggle. Pages/playable NOT claimed.

## 7. Next

2830 DANCE remains the parallel rotation's next slot. Owed with counts: this check RUN 3/3 = 100 percent PASS (strict run 2/2 + jog 1/1; supporting 0/0, none owed); upstream changed 0/62 = 0 percent; loader resolve 88/88 = 100 percent both slots; pending 3/3 reasons present; retarget pending 128/128 (unchanged, by design). Next unwired batch: NONE — inventory fully wired (128/128 = 100 percent of wireable clips; 3 closed pending decisions remain).
