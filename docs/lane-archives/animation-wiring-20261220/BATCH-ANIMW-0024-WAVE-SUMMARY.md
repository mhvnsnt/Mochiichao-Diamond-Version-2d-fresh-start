# BATCH ANIMW-0024 WAVE — CHECK SUMMARY

- Run label: animw-0024 WAVE (scheduled mochiichao-animation-wiring-continue run,
  NOT a parent-dispatched slot run — no parent slot number is claimed here)
- Date: Sat 2026-12-05 12:37 CST scheduled run (2026-12-05 ~18:37 UTC)
- Lane home: ~/workspace/mochiichao-work/western-heart-anims/
- Verdict: CHECK PASS — no new batch to wire; state verified, WAVE family
  eye-checked firsthand.
- Next unwired batch: NONE. All 128 clips wired; the 3 pending actions are
  closed decisions (no segment exists; no segment invented). Upstream has
  no new candidate file since the animw-0023 baseline (identical bytes).
- Parallel-lane note: the autonomous-continue lane landed 2988 GUARD before
  this run (BATCH-2988-GUARD-LAND-SUMMARY.md, read in full this session) and
  landed 2989 WALK during this run (BATCH-2989-WALK-LAND-SUMMARY.md,
  14,445 B, md5 d4d2b93d12ddff73be3c4ea03f70aa53, verified firsthand by
  wc+md5 and header read; run tag run1235w, next in its chain 2990 RUN).
  This run used the distinct animw-0024 label, claimed no land slot, wrote
  no BATCH-2988/2989 file, and left 2990 RUN for that lane (absent at start
  and end of this run). Previous animw batch verified firsthand:
  BATCH-ANIMW-0023-IDLE-SUMMARY.md, 15,561 B, md5
  f5089bf5d4f369d1dab9600d12beba3d (wc+md5 this session, read in full).
- Boot: btime 1796494084 (same boot as the 2988/2989 runs; no reboot during
  this run). Disk: 76% used / 37G free (/home/hatch 150G, 112G used).

## 1. Gate probes (own series animw-0024a)

- Create + append rc=0 in all 4 paths, contents verified ("animw-0024 gate
  create 1" / "animw-0024 gate append 2", 50 B each, md5
  41f69c20e3f7d46250bcc578b5b9388a): /tmp/animw-0024a.txt,
  ~/animw-0024a.txt, lane-home animw-0024a.txt,
  goal hidden_files/animw-0024a.txt
- Bulk write: hidden_files/worker-bulk-animw0024.txt, 5,500 B, md5
  23350b3ee6f02028c2d68babc7aa78b9 — verified on disk.
- No EDQUOT anywhere. Gate FULL-OK.
- Duplicate guard before any animw-0024 write: BATCH-ANIMW-0024* none,
  hidden_files/*animw0024* none — PASS. Re-checked before this write
  (2026-12-05T18:38:47Z): BATCH-ANIMW-0024* still absent; BATCH-2990*
  absent (left for the autonomous-continue lane).

## 2. Fresh upstream re-verification (custom.github-api connector route)

- Connector check firsthand: github_api.py me rc=0, login mhvnsnt, id
  197314870.
- Script: hidden_files/fetch_upstream_animw0024.py (3,349 B; adapted from
  fetch_upstream_animw0023.py via sed, 3 lines changed: header comment,
  User-Agent Muse-GitHub-Api-animw0024, dest; dest verified by grep
  before the fetch ran: dest = ".../wh_animw0024_fresh_upstream.json";
  0 remaining animw0023 references; same 6 candidate dirs, api.github.com
  only, no redirects). Header date/label corrected to WAVE 12:37 before
  the fetch ran.
- Fetch rc=0. Fresh record: hidden_files/wh_animw0024_fresh_upstream.json
  (9,200 B, md5 624099ffcbf609e540dd7239aad7c87d — byte-identical to the
  animw-0023 record, cmp IDENTICAL).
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
- gh-pages branch: HTTP 404. Pages API: HTTP 404. Pages curl HTTP 404
  (9,115 B, md5 1eb970ce5a18bec7165f016df8238566, "Site not found") —
  not a pass; recorded plainly. Playable/deployable NOT claimed.
- Title files on main unchanged: src/lib/titleCardEffects.ts size 13,998
  sha e7ff877d4321daf2152a374a29913bd537868f34;
  docs/title-backgrounds-layer-map.md size 13,164 sha
  436868255a28e4fc26e5801f82d2cc774d4969a6.
- Consequence: no file pulled, no manifest edit, no loader change this
  run. The next batch appears only when a candidate dir gains a file.

## 3. Manifest + staging (no edit)

- wiring-manifest.json md5 5fea771be977af36996052af5091355d (158,555 B)
  — UNCHANGED before/after, as required. No manifest edit made.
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
- All 128 clips' staged files + verification previews exist on disk
  (0 missing, checked firsthand this run).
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
- Lane-home counts before this file (measured this run): BATCH-*.md
  2,879; BATCH-*-LAND-SUMMARY.md 443; total entries 4,676.

## 4. Loader check (bun, exit 0)

- Script: hidden_files/check_loader_animw0024.mts (2,232 B, md5
  d8aaf7eb9445f29809c7ce7ea8c90d78; WAVE family wave + call (greeting /
  beckoning) plus dance corroboration, pending/retarget reporting, full
  both-slot sweep). Log: /tmp/loader_animw0024.txt (2,472 B, md5
  fff06c6565b629d05d2cfc76806878bd), bun rc=0.
- clips: 128; human-player actions 88 resolve 88/88 = 100%; human-npc
  actions 88 resolve 88/88 = 100%.
- WAVE-family resolutions (identical for both slots):
  wave => cj-wave-13-26 | 13_26 (cape-jones motion) | frames
  1-3029 (preview 1350) | verified-direct-preview |
  previews/b2-wave-1326-1350.png
  call => ual2-call | Idle_Rail_Call | 0-60 |
  verified-direct-preview | previews/b4-ual2-Idle_Rail_Call.png
  Corroboration: dance => cmu-dance-lambada | cmu_55_02_lambada_loop |
  frames 1-72 (preview 36) | verified-direct-preview.
- Strict wave (action == wave): 1 clip — index 29 cj-wave-13-26
  (13_26 cape-jones motion, 1-3029 (preview 1350),
  verified-direct-preview). No second wave clip exists in the manifest;
  cj-wave-13-26 is the sole wave clip and first-resolved for both slots.
- Family wave/greeting (action wave or call, or id/clip_name containing
  wave): 2 clips, indices 29, 82 — cj-wave-13-26 (wave) + ual2-call
  (call, Idle_Rail_Call). The call clip is the beckoning greeting
  companion; it is not a wave and is not claimed as one.
- pending intro / attack-kick (from 143_24) / A_TPose => null with
  reasons present (reason_lens 1687 / 1227 / 143). retarget pending=128.

## 5. Eye-check (firsthand, each image viewed directly)

- WAVE family: 2 clips, 2 preview PNGs. All present on disk, all
  md5/size verified. Result: 2/2 = 100% PASS (as recorded; no upgrade).
  Including dance corroboration: 3/3 = 100% PASS.
- previews/b2-wave-1326-1350.png — 336,440 B, md5
  b4520822a1caf10d0107964c7f782bb4 — PASS. I see a grey stick figure
  standing with one arm raised high overhead and the other arm extended
  out to the side. Consistent with cj-wave-13-26 (13_26 cape-jones
  motion, frames 1-3029, preview 1350, verified-direct-preview).
  Raised-arm greeting pose, not T-pose.
- previews/b4-ual2-Idle_Rail_Call.png — 380,067 B, md5
  298b75a86fcdb5d9b762425b81306e65 — PASS. I see the gold mannequin
  leaning slightly forward with one hand raised and curled in a
  beckoning gesture, other hand low at the waist. Consistent with
  ual2-call (Idle_Rail_Call, frames 0-60, verified-direct-preview).
  Beckoning call pose, not T-pose.
- previews/b2-dance-lambada-36.png (corroboration) — 337,824 B, md5
  8605a798974b15b0f1d8233aeb517660 — PASS. Gray stick figure mid-dance,
  one arm raised bent overhead, other extended out, torso twisted.
  Dance pose, not T-pose.

## 6. Guardrails held

Local staging only. No GitHub push, no PR, no repo writes, no git
commits, no deletions, no overwrites. Manifest/INVENTORY/loader
read-only. No Tekken-derived or unclear-origin file pulled or staged;
no baked cape-jones GLBs pulled (cape-jones entries here are CMU motion
BVH only, already staged in earlier batches). No payments, no
Kaggle. Pages/playable NOT claimed.

## 7. Next

Next unwired batch: NONE — inventory fully wired (128/128 = 100% of
wireable clips; 3 closed pending decisions remain). Owed with counts:
this check WAVE 2/2 = 100% PASS (strict 1/1 = 100%; 3/3 including
dance corroboration); upstream changed 0/62 = 0%; loader resolve 88/88
= 100% both slots; pending 3/3 reasons present; retarget pending
128/128 (unchanged, by design). Next run: re-verify upstream vs this
run's animw-0024 baseline; eye-check the next family in rotation
(REACTION family is the natural next after WAVE; the parallel land
chain was at 2989 WALK landed with 2990 RUN next per the
autonomous-continue lane).

## New files created by this run (new filenames only)

- /tmp/animw-0024a.txt, ~/animw-0024a.txt, lane-home animw-0024a.txt,
  hidden_files/animw-0024a.txt (50 B each)
- hidden_files/worker-bulk-animw0024.txt (5,500 B)
- hidden_files/fetch_upstream_animw0024.py (3,349 B)
- hidden_files/wh_animw0024_fresh_upstream.json (9,200 B)
- hidden_files/check_loader_animw0024.mts (2,232 B)
- lane home BATCH-ANIMW-0024-WAVE-SUMMARY.md (this file)
- /tmp/loader_animw0024.txt, /tmp/fetch_animw0024.txt,
  /tmp/pages_animw0024.html (ephemeral captures)
