# BATCH ANIMW-0020 DANCE — CHECK SUMMARY

- Run label: animw-0020 DANCE (scheduled mochiichao-animation-wiring-continue run,
  NOT a parent-dispatched slot run — no parent slot number is claimed here)
- Date: Sat 2026-12-05 11:47 CST scheduled run (2026-12-05 ~17:47 UTC)
- Lane home: ~/workspace/mochiichao-work/western-heart-anims/
- Verdict: CHECK PASS — no new batch to wire; state verified, DANCE family
  eye-checked firsthand.
- Next unwired batch: NONE. All 128 clips wired; the 3 pending actions are
  closed decisions (no segment exists; no segment invented). Upstream has
  no new candidate file since the 2978 baseline (identical bytes).
- Parallel-lane note: BATCH-2979-DANCE-LAND-SUMMARY.md appeared during this
  run (autonomous-continue lane). This run used the distinct animw-0020
  label and claimed no land slot.
- Boot: btime 1796485433 (same boot as 2978; no reboot). Disk: 76% used /
  37G free (/home/hatch 150G, 112G used).

## 1. Gate probes (own series animw-0020a)

- Create + append rc=0 in all 4 paths, contents verified ("animw-0020 gate
  create 1" / "animw-0020 gate append 2", 50 B each, md5
  17f1d5d31c63ef56c6230242e9487742): /tmp/animw-0020a.txt,
  ~/animw-0020a.txt, lane-home animw-0020a.txt,
  goal hidden_files/animw-0020a.txt
- Bulk write: hidden_files/worker-bulk-animw0020.txt, 5,500 B, md5
  23350b3ee6f02028c2d68babc7aa78b9 — verified on disk.
- No EDQUOT anywhere. Gate FULL-OK.
- Duplicate guard before any animw-0020 write: BATCH-ANIMW-0020* none,
  hidden_files/*animw0020* none — PASS.

## 2. Fresh upstream re-verification (custom.github-api connector route)

- Script: hidden_files/fetch_upstream_animw0020.py (adapted from
  fetch_upstream_2978_run1140w.py via sed; dest verified by grep before
  the fetch ran: dest = ".../wh_animw0020_fresh_upstream.json",
  User-Agent Muse-GitHub-Api-animw0020; same 6 candidate dirs,
  api.github.com only, no redirects).
- Fetch rc=0. Fresh record: hidden_files/wh_animw0020_fresh_upstream.json
  (9,200 B, md5 624099ffcbf609e540dd7239aad7c87d — byte-identical to the
  2978 record, cmp IDENTICAL).
- Per-dir counts (6 dirs, 62 entries total):
  AshLane-prototype/public/motion/ual 5;
  cape-jones/3d-assets/animation/mocap-cmu 15;
  cape-jones/3d-assets/animation/mocap-sit 2;
  western-heart/anims/show/cape-jones 13;
  western-heart/assets/free-pull-1/cmu-mocap/fighting 16;
  western-heart/game/assets/anim/oss/community 11.
- Changed: 0/62 = 0%. No new candidate file; nothing to wire or pull.
- Western-heart main head UNCHANGED: 0495720f68be0bd37c497e93eb649e40d970df5d
  (2026-12-05T16:57:56Z, Merge PR #1886). Fresh-start main head UNCHANGED:
  4d43886e6b0122c8160409a41c6a2b096ec63fed (2026-12-05T02:59:21Z, Merge
  PR #432).
- Open PRs fresh-start: 14 — [47, 48, 49, 51, 52, 53, 54, 55, 56, 57, 58,
  312, 428, 429]. PR #428 (sourcing rule) + PR #429 (pre-made parts first)
  still pending Mars; merged 0/2 = 0%.
- gh-pages branch: HTTP 404. Pages API: HTTP 404. Pages still 404 — not a
  pass; recorded plainly. Playable/deployable NOT claimed.
- Consequence: no file pulled, no manifest edit, no loader change this
  run. The next batch appears only when a candidate dir gains a file.

## 3. Manifest + staging (no edit)

- wiring-manifest.json md5 5fea771be977af36996052af5091355d (158,555 B)
  — UNCHANGED, as required. No manifest edit made.
- INVENTORY.md md5 a34f1491b0711723af27593d4d720659 (64,015 B) —
  untouched.
- wiring-loader.ts md5 e0f9940cc2ec8c0958dcc8f4378d37a9 (10,850 B) —
  untouched.
- retarget-manifest.json md5 1ed2f6bc64156d5afc676e660f85bd35
  (318,263 B) — untouched. Manifest integrity 4/4 = 100% match.
- Clips: 128. Verification mix: verified-direct-preview 111,
  verified-joint-render 10, partial-direct-preview 5,
  verified-fk-stick-render 2 (111+10+5+2 = 128).
- Manifest counts: files_pulled 58, total_bytes 115629453,
  clips_wired 128, previews_rendered 209, pending_actions 3.
- Staging totals recomputed from disk this run (os.walk, nested dirs):
  staging 41 files / 69,784,272 B; staging-ual2 2 / 7,914,424 B;
  staging-cape-jones 15 / 37,930,757 B; TOTAL 58 / 115,629,453 B — exact
  match with manifest counts. Previews on disk: 209 PNGs — match.
- Distinct clip actions: 88. Pending actions still 3, all closed: intro,
  attack-kick (from 143_24), A_TPose — reasons present 3/3 = 100%. No
  segment invented.
- Retarget: 0/128 = 0% done (all 128 clips retarget_status pending,
  unchanged, by design).
- Wiring completeness: upstream candidates wired 62/62 = 100%; clips 128;
  actions resolving per slot 88/88 = 100% (both slots, see loader sweep);
  pending 3 held with reasons; retarget 0/128 = 0% (owed, not claimed).

## 4. Loader check (bun, exit 0)

- Script: hidden_files/check_loader_animw0020.mts (DANCE family + walk /
  run / idle / guard corroboration, pending/retarget reporting, full
  both-slot sweep). Log: /tmp/loader_animw0020.txt, bun rc=0.
- clips: 128; human-player actions 88 resolve 88/88 = 100%; human-npc
  actions 88 resolve 88/88 = 100%.
- DANCE resolutions (identical for both slots):
  dance => cmu-dance-lambada | cmu_55_02_lambada_loop | frames 1-72
  (preview 36) | verified-direct-preview |
  previews/b2-dance-lambada-36.png
  Corroboration: walk => quat-walk | Walk_Loop | 0-32 |
  verified-direct-preview; run => quat-run | Sprint_Loop | 0-16 |
  verified-direct-preview; idle => quat-idle | Idle_Loop | 0-60 |
  verified-direct-preview; guard => cmu-guard-13-17 | 3176-3296 TRIM |
  verified-direct-preview.
- Strict dance (action == dance): 3 clips — index 28 cmu-dance-lambada
  (1-72, verified-direct-preview), index 39 quat-dance (Dance_Loop,
  0-24, verified-direct-preview), index 126 cj-dance-15-04 (15_04 dance
  loop, source frames 12625-13100, eye-check preview 12800,
  verified-fk-stick-render). Family dance (action/id/clip_name contains
  dance): 3 clips, same set.
- First-resolved dance = cmu-dance-lambada (manifest index 28) for both
  slots (verified-direct-preview rank beats quat-dance's equal rank by
  manifest order; cj-dance-15-04 stays alternate at fk-stick-render
  rank, ranked lowest by design).
- pending intro / attack-kick (from 143_24) / A_TPose => null with
  reasons present (reason_lens 1687 / 1227 / 143). retarget pending=128.

## 5. Eye-check (firsthand, each image viewed directly)

- DANCE family: strict action dance = 3 clips, 5 preview PNGs (quat-dance
  verified on 3 frames per its manifest note). All present on disk, all
  md5/size verified. Result: 5/5 = 100% PASS (as recorded; no upgrade).
- previews/b2-dance-lambada-36.png — 337,824 B, md5
  8605a798974b15b0f1d8233aeb517660 — PASS. I see a grey stick figure
  mid-dance: one arm extended out to the side, the other raised and bent
  overhead, torso twisted, legs stepped with one knee bent. Consistent
  with cmu-dance-lambada (cmu_55_02_lambada_loop, frames 1-72, preview
  36, verified-direct-preview, "arms wide, stepping legs").
- previews/b3-quat-Dance_Loop.png — 382,405 B, md5
  f1500b40824357b35d2ae56fbfc26bb8 — PASS (as recorded). I see the gold
  mannequin in a standing step, arms slightly out/down with fists. Per
  the manifest note the mid-frame alone reads as a standing step; the
  dance read rests on the 3-frame set below. Consistent with quat-dance
  (Dance_Loop, frames 0-24, verified-direct-preview).
- previews/b3-quat2-Dance_Loop-0_25.png — 389,154 B, md5
  ea1992b79493d035eb6b57dfaad09aed — PASS. I see the gold mannequin
  stepping with arms swinging out, head down. Consistent with quat-dance
  0.25 frame (stepping, arms swinging out).
- previews/b3-quat2-Dance_Loop-0_75.png — 389,479 B, md5
  1019c8997737a573ecf24fa0a8632601 — PASS. I see the gold mannequin in
  the opposite step, arms out at different heights. Consistent with
  quat-dance 0.75 frame (opposite step).
- previews/b1073-dance-1504-12800.png — 58,265 B, md5
  07a02d3dcc2744c334f1f20431e937db — PASS (as verified-fk-stick-render,
  lowest class, as recorded). I see a two-panel FK stick render (front
  x-y / side z-y) of a figure with arms raised high and legs stepped,
  titled "15_04 dance window, source frame 12800 (FK stick render, no
  Blender)". Consistent with cj-dance-15-04 (source frames 12625-13100,
  eye-check preview 12800). Not upgraded: an FK stick plot is weaker
  evidence than a Blender render, which is exactly why it ranks lowest.

## 6. Guardrails held

Local staging only. No GitHub push, no PR, no repo writes, no git
commits, no deletions, no overwrites. Manifest/INVENTORY/loader
read-only. No Tekken-derived or unclear-origin file pulled or staged.
No payments, no Kaggle. Pages/playable NOT claimed.

## 7. Next

Next unwired batch: NONE — inventory fully wired (128/128 = 100% of
wireable clips; 3 closed pending decisions remain). Owed with counts:
this check DANCE 5/5 = 100% PASS (3/3 clips); upstream changed 0/62 =
0%; loader resolve 88/88 = 100% both slots; pending 3/3 reasons present;
retarget pending 128/128 (unchanged, by design). Next run: re-verify
upstream vs this run's animw-0020 baseline; eye-check the next family in
rotation (SIT family is the natural next after the GUARD/WALK/RUN/DANCE
cycle; the parallel land chain is at 2979 DANCE per the autonomous-continue
lane, with 2980 next in that chain's rotation).
