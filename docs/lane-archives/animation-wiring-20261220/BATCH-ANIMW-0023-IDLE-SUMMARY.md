# BATCH ANIMW-0023 IDLE — CHECK SUMMARY

- Run label: animw-0023 IDLE (scheduled mochiichao-animation-wiring-continue run,
  NOT a parent-dispatched slot run — no parent slot number is claimed here)
- Date: Sat 2026-12-05 12:27 CST scheduled run (2026-12-05 ~18:27 UTC)
- Lane home: ~/workspace/mochiichao-work/western-heart-anims/
- Verdict: CHECK PASS — no new batch to wire; state verified, IDLE family
  eye-checked firsthand.
- Next unwired batch: NONE. All 128 clips wired; the 3 pending actions are
  closed decisions (no segment exists; no segment invented). Upstream has
  no new candidate file since the animw-0022 baseline (identical bytes).
- Parallel-lane note: the autonomous-continue lane landed 2986 RUN before
  this run (BATCH-2986-RUN-LAND-SUMMARY.md, 13,437 B, md5
  58383cdb0bfa747e15e1785d17fc8508, verified firsthand by wc+md5) and
  landed 2987 DANCE during this run (BATCH-2987-DANCE-LAND-SUMMARY.md,
  13,048 B, md5 270fdd563ce4ecc359a84bcdfe28acaa, mtime 2026-12-05 18:28
  UTC, verified firsthand by wc+md5 and header read). This run used the
  distinct animw-0023 label, claimed no land slot, wrote no BATCH-2986/2987
  file, and left 2988 GUARD for that lane (absent at start and end of this
  run). Previous animw batch verified firsthand: BATCH-ANIMW-0022-TALK-
  SUMMARY.md, 10,726 B, md5 d1e5f3262030560f515d094fdfeb10f8.
- Boot: btime 1796494084 (same boot as the 2986/2987 runs; no reboot during
  this run). Disk: 76% used / 37G free (/home/hatch 150G, 112G used).

## 1. Gate probes (own series animw-0023a)

- Create + append rc=0 in all 4 paths, contents verified ("animw-0023 gate
  create 1" / "animw-0023 gate append 2", 50 B each, md5
  93c048668fb276fc4cc67f08b10248a0): /tmp/animw-0023a.txt,
  ~/animw-0023a.txt, lane-home animw-0023a.txt,
  goal hidden_files/animw-0023a.txt
- Bulk write: hidden_files/worker-bulk-animw0023.txt, 5,500 B, md5
  23350b3ee6f02028c2d68babc7aa78b9 — verified on disk (same bytes as the
  animw-0022 bulk).
- No EDQUOT anywhere. Gate FULL-OK.
- Duplicate guard before any animw-0023 write: BATCH-ANIMW-0023* none,
  hidden_files/*animw0023* none — PASS. Re-checked before this write
  (2026-12-05T18:29:22Z): BATCH-ANIMW-0023* still absent; BATCH-2988*
  absent (left for the autonomous-continue lane).

## 2. Fresh upstream re-verification (custom.github-api connector route)

- Connector check firsthand: github_api.py me rc=0, login mhvnsnt, id
  197314870.
- Script: hidden_files/fetch_upstream_animw0023.py (3,349 B, md5
  f482dc4478c870fa60b4d5e634c1f389; adapted from
  fetch_upstream_animw0022.py via sed, 3 lines changed: header comment,
  User-Agent Muse-GitHub-Api-animw0023, dest; dest verified by grep
  before the fetch ran: dest = ".../wh_animw0023_fresh_upstream.json";
  0 remaining animw0022 references; same 6 candidate dirs, api.github.com
  only, no redirects).
- Fetch rc=0. Fresh record: hidden_files/wh_animw0023_fresh_upstream.json
  (9,200 B, md5 624099ffcbf609e540dd7239aad7c87d — byte-identical to the
  animw-0022 record, cmp IDENTICAL; also byte-identical to the 2986
  record wh_batch2986_run_run1220w_upstream.json, cmp IDENTICAL).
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
  2,876; BATCH-*-LAND-SUMMARY.md 441; total entries 4,670.

## 4. Loader check (bun, exit 0)

- Script: hidden_files/check_loader_animw0023.mts (2,482 B, md5
  d2dd33a28b25bbf3536ba8bf9bcdb808; IDLE family idle/idle-hold/
  idle-foldarms/idle-lantern/idle-lean/idle-shield/idle-ninja/idle-zombie/
  swim-idle/attack-pistol-idle/attack-spell-idle/attack-sword-idle plus
  dance corroboration, pending/retarget reporting, full both-slot sweep).
  Log: /tmp/loader_animw0023.txt (10,501 B, md5
  a806e7feeb2848d4346ca01a9d31af26), bun rc=0.
- clips: 128; human-player actions 88 resolve 88/88 = 100%; human-npc
  actions 88 resolve 88/88 = 100%.
- IDLE-family resolutions (identical for both slots):
  idle => quat-idle | Idle_Loop | frames 0-60 |
  verified-direct-preview | previews/idle.png
  idle-hold => quat-idle-hold | Idle_Torch_Loop | 0-30 |
  verified-direct-preview
  idle-foldarms => ual2-idle-foldarms | Idle_FoldArms_Loop | 0-60 |
  verified-direct-preview
  idle-lantern => ual2-idle-lantern | Idle_Lantern_Loop | 0-60 |
  verified-direct-preview
  idle-lean => ual2-idle-lean | Idle_Rail_Loop | 0-60 |
  verified-direct-preview
  idle-shield => ual2-idle-shield | Idle_Shield_Loop | 0-60 |
  verified-direct-preview
  idle-ninja => ual2-idle-ninja | NinjaJump_Idle_Loop | 0-48 |
  verified-direct-preview
  idle-zombie => ual2-idle-zombie | Zombie_Idle_Loop | 0-32 |
  verified-direct-preview
  swim-idle => quat-swim-idle | Swim_Idle_Loop | 0-80 |
  verified-direct-preview
  attack-pistol-idle => quat-attack-pistol-idle | Pistol_Idle_Loop |
  0-40 | verified-direct-preview
  attack-spell-idle => quat-attack-spell-idle |
  Spell_Simple_Idle_Loop | 0-50 | verified-direct-preview
  attack-sword-idle => quat-attack-sword-idle | Sword_Idle | 0-40 |
  verified-direct-preview
  Corroboration: dance => cmu-dance-lambada | cmu_55_02_lambada_loop |
  frames 1-72 (preview 36) | verified-direct-preview.
- Strict idle (action == idle): 3 clips — index 0 quat-idle
  (Idle_Loop, 0-60, verified-direct-preview), index 117 cj-idle-140-06
  (140_06 cape-jones motion, 1-3563, verified-direct-preview), index 118
  cj-idle-140-07 (140_07 cape-jones motion, 1-1236,
  verified-direct-preview).
- Family idle (the 12 IDLE actions above): 14 clips, indices 0, 43, 53,
  65, 68, 71, 80, 81, 83, 85, 90, 111, 117, 118 — the 3 strict-idle clips
  plus the 11 idle-variant clips.
- First-resolved idle = quat-idle (manifest index 0) for both slots;
  cj-idle-140-06 (index 117) and cj-idle-140-07 (index 118) remain wired
  as alternates at equal verified-direct-preview rank (stable sort, first
  in manifest order wins). All other idle variants are sole clips for
  their actions.
- pending intro / attack-kick (from 143_24) / A_TPose => null with
  reasons present (reason_lens 1687 / 1227 / 143). retarget pending=128.

## 5. Eye-check (firsthand, each image viewed directly)

- IDLE family: 14 clips, 14 preview PNGs. All present on disk, all
  md5/size verified. Result: 14/14 = 100% PASS (as recorded; no upgrade).
  Including dance corroboration: 15/15 = 100% PASS.
- previews/idle.png — 379,394 B, md5 7805f8f2dfd9ce1098ca8c436e633457 —
  PASS. I see the gold mannequin standing upright, arms relaxed at sides,
  head slightly down, feet planted. Consistent with quat-idle (Idle_Loop,
  frames 0-60, verified-direct-preview). Idle pose, not T-pose.
- previews/b5-idle-14006-1782.png — 343,531 B, md5
  9fd49e42b13fec488e5972404fbf8b12 — PASS. I see a grey stick skeleton in
  a standing pose with arms hanging down. Consistent with cj-idle-140-06
  (140_06 cape-jones motion, frames 1-3563, verified-direct-preview).
  Idle pose, not T-pose.
- previews/b5-idle-14007-619.png — 346,865 B, md5
  c47c9f5c33c5d64b7933f84848fc8762 — PASS. I see a grey stick skeleton in
  a near-identical standing pose, arms down. Consistent with
  cj-idle-140-07 (140_07 cape-jones motion, frames 1-1236,
  verified-direct-preview). Idle pose, not T-pose.
- previews/b3-quat-Idle_Torch_Loop.png — 374,530 B, md5
  88424b7999f5a6c4974cfd1e61a73c06 — PASS. I see the gold mannequin
  standing with one hand raised cupped at chest height, other hand at
  side, no prop in render. Consistent with quat-idle-hold
  (Idle_Torch_Loop, frames 0-30, verified-direct-preview). Idle-hold
  pose, not T-pose.
- previews/b4-ual2-Idle_FoldArms_Loop.png — 375,261 B, md5
  756d86b4ebca081e7f3bf219e361c202 — PASS. I see the gold mannequin
  standing with arms folded across the chest. Consistent with
  ual2-idle-foldarms (Idle_FoldArms_Loop, frames 0-60,
  verified-direct-preview). Idle pose, not T-pose.
- previews/b4-ual2-Idle_Lantern_Loop.png — 383,162 B, md5
  70fae520702f8a7189945ade96d96ed2 — PASS. I see the gold mannequin
  standing with one arm extended forward cupped, other arm at side, no
  lantern prop. Consistent with ual2-idle-lantern (Idle_Lantern_Loop,
  frames 0-60, verified-direct-preview). Idle pose, not T-pose.
- previews/b4-ual2-Idle_Rail_Loop.png — 385,373 B, md5
  1497af42557eb7cf55fd384c07744fc7 — PASS. I see the gold mannequin
  leaning forward, both hands down together in front, no rail prop.
  Consistent with ual2-idle-lean (Idle_Rail_Loop, frames 0-60,
  verified-direct-preview). Idle-lean pose, not T-pose.
- previews/b4-ual2-Idle_Shield_Loop.png — 376,071 B, md5
  a1f8fb2447573d1ce6d4a14983e38a0a — PASS. I see the gold mannequin
  standing sideways with both hands forward at waist/chest height in a
  shield-hold pose, no shield prop. Consistent with ual2-idle-shield
  (Idle_Shield_Loop, frames 0-60, verified-direct-preview). Idle pose,
  not T-pose.
- previews/b4-ual2-NinjaJump_Idle_Loop.png — 376,085 B, md5
  d1b4363e552b972f48ace47f2757c60b — PASS. I see the gold mannequin in a
  deep crouch, one arm extended sideways, one leg raised bent.
  Consistent with ual2-idle-ninja (NinjaJump_Idle_Loop, frames 0-48,
  verified-direct-preview). Idle-ninja pose, not T-pose.
- previews/b4-ual2-Zombie_Idle_Loop.png — 393,721 B, md5
  e7b9f4c5584822627e392f94bc2bc3b4 — PASS. I see the gold mannequin
  hunched, head down, arms dangling low. Consistent with
  ual2-idle-zombie (Zombie_Idle_Loop, frames 0-32,
  verified-direct-preview). Idle-zombie pose, not T-pose.
- previews/b3-quat-Swim_Idle_Loop.png — 377,604 B, md5
  2ae3b8687c55bf3a731ec172bdaa6577 — PASS. I see the gold mannequin
  upright with arms out to the sides, legs below, no water. Consistent
  with quat-swim-idle (Swim_Idle_Loop, frames 0-80,
  verified-direct-preview). Swim-idle pose, not T-pose.
- previews/b3-quat-Pistol_Idle_Loop.png — 381,248 B, md5
  b9932ee40742a5b50854e8673afff3e5 — PASS. I see the gold mannequin
  standing with both hands together forward low, head down, no prop.
  Consistent with quat-attack-pistol-idle (Pistol_Idle_Loop, frames 0-40,
  verified-direct-preview). Idle pose, not T-pose.
- previews/b3-quat-Spell_Simple_Idle_Loop.png — 368,039 B, md5
  16ba3d0e162477582ab2a9f25bba6bf4 — PASS. I see the gold mannequin
  standing with both hands held forward cupped, no effect. Consistent
  with quat-attack-spell-idle (Spell_Simple_Idle_Loop, frames 0-50,
  verified-direct-preview). Idle pose, not T-pose.
- previews/b3-quat-Sword_Idle.png — 383,288 B, md5
  368c1a56540dd8ac5581623d1851daa9 — PASS. I see the gold mannequin
  standing with one hand down at the side in a grip pose, head down, no
  blade prop. Consistent with quat-attack-sword-idle (Sword_Idle, frames
  0-40, verified-direct-preview). Idle pose, not T-pose.
- previews/b2-dance-lambada-36.png (corroboration) — 337,824 B, md5
  8605a798974b15b0f1d8233aeb517660 — PASS. Gray stick figure mid-dance,
  one arm raised bent overhead, other extended out, torso twisted.
  Dance pose, not T-pose.

## 6. Guardrails held

Local staging only. No GitHub push, no PR, no repo writes, no git
commits, no deletions, no overwrites. Manifest/INVENTORY/loader
read-only. No Tekken-derived or unclear-origin file pulled or staged;
no baked cape-jones GLBs pulled (cape-jones entries here are CMU motion
BVH/FBX only, already staged in earlier batches). No payments, no
Kaggle. Pages/playable NOT claimed.

## 7. Next

Next unwired batch: NONE — inventory fully wired (128/128 = 100% of
wireable clips; 3 closed pending decisions remain). Owed with counts:
this check IDLE 14/14 = 100% PASS (strict 3/3 = 100%; 15/15 including
dance corroboration); upstream changed 0/62 = 0%; loader resolve 88/88
= 100% both slots; pending 3/3 reasons present; retarget pending
128/128 (unchanged, by design). Next run: re-verify upstream vs this
run's animw-0023 baseline; eye-check the next family in rotation (WAVE
family is the natural next after IDLE; the parallel land chain was at
2987 DANCE landed with 2988 GUARD next per the autonomous-continue lane).

## New files created by this run (new filenames only)

- /tmp/animw-0023a.txt, ~/animw-0023a.txt, lane-home animw-0023a.txt,
  hidden_files/animw-0023a.txt (50 B each)
- hidden_files/worker-bulk-animw0023.txt (5,500 B)
- hidden_files/fetch_upstream_animw0023.py (3,349 B)
- hidden_files/wh_animw0023_fresh_upstream.json (9,200 B)
- hidden_files/check_loader_animw0023.mts (2,482 B)
- lane home BATCH-ANIMW-0023-IDLE-SUMMARY.md (this file)
- /tmp/loader_animw0023.txt, /tmp/fetch_animw0023.txt,
  /tmp/pages_animw0023.html (ephemeral captures)
