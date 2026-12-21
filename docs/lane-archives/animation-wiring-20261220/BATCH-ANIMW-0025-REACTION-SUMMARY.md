# BATCH ANIMW-0025 REACTION — CHECK SUMMARY

- Run label: animw-0025 REACTION (scheduled mochiichao-animation-wiring-continue run,
  NOT a parent-dispatched slot run — no parent slot number is claimed here)
- Date: Sat 2026-12-05 12:47 CST scheduled run (2026-12-05 ~18:47 UTC)
- Lane home: ~/workspace/mochiichao-work/western-heart-anims/
- Verdict: CHECK PASS — no new batch to wire; state verified, REACTION family
  eye-checked firsthand.
- Next unwired batch: NONE. All 128 clips wired; the 3 pending actions are
  closed decisions (no segment exists; no segment invented). Upstream has
  no new candidate file since the animw-0024 baseline (identical bytes).
- Parallel-lane note: the autonomous-continue lane landed 2990 RUN before
  this run (BATCH-2990-RUN-LAND-SUMMARY.md, read in full this session) and
  landed 2991 DANCE during this run (BATCH-2991-DANCE-LAND-SUMMARY.md,
  13,581 B, md5 b039cb3dfc689d4eaca3f75cd3785a58, verified firsthand by
  wc+md5 and header read; run tag run1245w, next in its chain 2992 GUARD).
  This run used the distinct animw-0025 label, claimed no land slot, wrote
  no BATCH-2990/2991 file, and left 2992 GUARD for that lane. Previous animw
  batch verified firsthand: BATCH-ANIMW-0024-WAVE-SUMMARY.md, 10,533 B, md5
  599e0ea4494d8ccba6b8d75cf624fa8d (wc+md5 this session, read in full).
- Boot: btime 1796494084 (same boot as the 2990/2991 runs; no reboot during
  this run). Disk: 76% used / 37G free (/home/hatch 150G, 112G used).

## 1. Gate probes (own series animw-0025a)

- Create + append rc=0 in all 4 paths, contents verified ("animw-0025 gate
  create 1" / "animw-0025 gate append 2", 50 B each, md5
  c3fcb228554684f5795ff8c8e6dfe77c): /tmp/animw-0025a.txt,
  ~/animw-0025a.txt, lane-home animw-0025a.txt,
  goal hidden_files/animw-0025a.txt
- Bulk write: hidden_files/worker-bulk-animw0025.txt, 5,500 B, md5
  23350b3ee6f02028c2d68babc7aa78b9 — verified on disk.
- No EDQUOT anywhere. Gate FULL-OK.
- Duplicate guard before any animw-0025 write: BATCH-ANIMW-0025* none,
  hidden_files/*animw0025* none — PASS. Re-checked before this write
  (2026-12-05T18:50:17Z): BATCH-ANIMW-0025* still absent; BATCH-2991* now
  present (landed by the parallel lane during this run, see note above).

## 2. Fresh upstream re-verification (custom.github-api connector route)

- Connector check firsthand: github_api.py me rc=0, login mhvnsnt, id
  197314870.
- Script: hidden_files/fetch_upstream_animw0025.py (3,353 B, md5
  8d1dad471d98fe09be479ec47bb20388; adapted from
  fetch_upstream_animw0024.py via sed, 3 lines changed: header comment,
  User-Agent Muse-GitHub-Api-animw0025, dest; dest verified by grep
  before the fetch ran: dest = ".../wh_animw0025_fresh_upstream.json";
  0 remaining 0024 references; same 6 candidate dirs, api.github.com
  only, no redirects).
- Fetch rc=0. Fresh record: hidden_files/wh_animw0025_fresh_upstream.json
  (9,200 B, md5 624099ffcbf609e540dd7239aad7c87d — byte-identical to the
  animw-0024 record, cmp IDENTICAL).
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
  2,882; BATCH-*-LAND-SUMMARY.md 445; total entries 4,682.

## 4. Loader check (bun, exit 0)

- Script: hidden_files/check_loader_animw0025.mts (2,377 B, md5
  6381aa010ea6d6a78f2390b20fcedb2a; REACTION family reaction-* plus
  hit/hit-knockback damage-reaction companions, dance corroboration,
  pending/retarget reporting, full both-slot sweep). Log:
  /tmp/loader_animw0025.txt (6,324 B, md5
  64c3cc9cff337ba8bbf002d8ad3dd486), bun rc=0.
- clips: 128; human-player actions 88 resolve 88/88 = 100%; human-npc
  actions 88 resolve 88/88 = 100%.
- REACTION-family resolutions (identical for both slots):
  reaction-anger => cj-reaction-anger-18-10 | 18_10 (cape-jones motion) |
  frames 1-1806 (preview 1522) | verified-direct-preview |
  previews/b2-anger-1810-1522.png
  reaction-laugh => cj-reaction-laugh-13-14 | 13_14 (cape-jones motion) |
  frames 1-2425 (preview 1168; also 901) | verified-direct-preview |
  previews/b2-laugh-1314-1168.png
  reaction-yes => ual2-reaction-yes | Yes | 0-60 |
  partial-direct-preview | previews/b4-ual2-Yes-0_25.png
  reaction-no => ual2-reaction-no | Idle_No_Loop | 0-60 (shake beat
  ~10-30; static hold ~39-60) | partial-direct-preview |
  previews/b7-ual2-Idle_No_Loop-14-front.png
  hit => quat-hit | Hit_Chest | 0-8 | partial-direct-preview |
  previews/hit.png
  hit-knockback => ual2-hit-knockback | Hit_Knockback | 0-20 |
  verified-direct-preview | previews/b4-ual2-Hit_Knockback.png
  Corroboration: dance => cmu-dance-lambada | cmu_55_02_lambada_loop |
  frames 1-72 (preview 36) | verified-direct-preview.
- Strict reaction (action starts with "reaction-"): 4 clips — indices 30
  cj-reaction-anger-18-10 (verified-direct-preview), 31
  cj-reaction-laugh-13-14 (verified-direct-preview), 110
  ual2-reaction-yes (partial-direct-preview), 125 ual2-reaction-no
  (partial-direct-preview). Each is the sole clip for its action and
  first-resolved for both slots.
- Family reaction (action starts with "reaction-" or "hit", or
  id/clip_name containing "reaction"): 7 clips, indices 5, 30, 31, 42,
  79, 110, 125 — the 4 strict reaction clips plus the 3 hit companions
  (quat-hit Hit_Chest, quat-hit-head Hit_Head, ual2-hit-knockback
  Hit_Knockback). The hit clips are damage reactions; they are not
  reaction-* clips and are not claimed as such.
- pending intro / attack-kick (from 143_24) / A_TPose => null with
  reasons present (reason_lens 1687 / 1227 / 143). retarget pending=128.

## 5. Eye-check (firsthand, each image viewed directly)

- REACTION family: 7 clips, 7 preview PNGs. All present on disk, all
  md5/size verified. Result: 7/7 = 100% PASS (as recorded; no upgrade —
  3 verified-direct-preview + 4 partial-direct-preview stay as recorded).
  Strict reaction subset: 4/4 = 100% PASS as recorded. Including dance
  corroboration: 8/8 = 100% PASS.
- previews/b2-anger-1810-1522.png — 341,767 B, md5
  cfa7afe373e50896ba68af3dd0ca60bb — PASS. I see a grey stick figure
  standing with one arm raised bent, fist up near head height, and the
  other arm extended out to the side. Consistent with
  cj-reaction-anger-18-10 (18_10 cape-jones motion, frames 1-1806,
  preview 1522, verified-direct-preview). Emphatic anger gesture, not
  T-pose.
- previews/b2-laugh-1314-1168.png — 336,588 B, md5
  c7badb485fe03775ad3789fbb162da62 — PASS. I see a grey stick figure
  leaning back with both arms raised up and out in an open gesture, head
  tilted back. Consistent with cj-reaction-laugh-13-14 (13_14 cape-jones
  motion, frames 1-2425, preview 1168, verified-direct-preview).
  Laughing reaction pose, not T-pose.
- previews/b4-ual2-Yes-0_25.png — 374,202 B, md5
  4508ffa5320ab21a6ddf28d2cbd39ffe — PASS as recorded
  (partial-direct-preview; no upgrade). I see the gold mannequin
  standing with one fist raised at chest height in a fist-pump gesture,
  other hand low. Consistent with ual2-reaction-yes (Yes, frames 0-60).
  The nod itself is motion and is not visible in a single still, which
  is why this stays partial. Not T-pose.
- previews/b7-ual2-Idle_No_Loop-14-front.png — 384,635 B, md5
  42295d7163e1f53f09567bdaf3ce0755 — PASS as recorded
  (partial-direct-preview; no upgrade). I see the gold mannequin
  standing facing camera, arms down at its sides, neutral stance.
  Frame 14 sits inside the manifest's shake beat (~10-30), but a single
  still cannot show the head-shake; the "no" read depends on that
  motion, which is why this stays partial. Not T-pose.
- previews/hit.png — 382,468 B, md5 ce24ff2e2f3fbd5795799a60f8ef05f3 —
  PASS as recorded (partial-direct-preview; no upgrade). I see the gold
  mannequin standing with head dipped slightly down, arms at its sides.
  Consistent with quat-hit (Hit_Chest, frames 0-8) at a flinch frame.
  Not T-pose.
- previews/b3-quat2-Hit_Head-0_75.png — 379,490 B, md5
  4355e1af67534d76094e5ebafcbaf2d6 — PASS as recorded
  (partial-direct-preview; no upgrade). I see the gold mannequin
  standing with head bowed/tilted, arms at its sides. Head-dip
  consistent with quat-hit-head (Hit_Head, frames 0-10). Not T-pose.
- previews/b4-ual2-Hit_Knockback.png — 382,350 B, md5
  5120d85e0c976d4344aa6f8d87e4067f — PASS. I see the gold mannequin
  knocked down on the ground, leaning back on one arm with legs out.
  Consistent with ual2-hit-knockback (Hit_Knockback, frames 0-20,
  verified-direct-preview). Clear knockback/down pose, not T-pose.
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
this check REACTION 7/7 = 100% PASS as recorded (strict 4/4 = 100%;
8/8 including dance corroboration); upstream changed 0/62 = 0%; loader
resolve 88/88 = 100% both slots; pending 3/3 reasons present; retarget
pending 128/128 (unchanged, by design). Next run: re-verify upstream vs
this run's animw-0025 baseline; eye-check the next family in rotation
(JUMP family — jump / jump-start / jump-land — is the natural next after
REACTION; the parallel land chain was at 2991 DANCE landed with 2992
GUARD next per the autonomous-continue lane).

## New files created by this run (new filenames only)

- /tmp/animw-0025a.txt, ~/animw-0025a.txt, lane-home animw-0025a.txt,
  hidden_files/animw-0025a.txt (50 B each)
- hidden_files/worker-bulk-animw0025.txt (5,500 B)
- hidden_files/fetch_upstream_animw0025.py (3,353 B)
- hidden_files/wh_animw0025_fresh_upstream.json (9,200 B)
- hidden_files/check_loader_animw0025.mts (2,377 B)
- lane home BATCH-ANIMW-0025-REACTION-SUMMARY.md (this file)
- /tmp/loader_animw0025.txt, /tmp/fetch_animw0025.txt,
  /tmp/pages_animw0025.html (ephemeral captures)
