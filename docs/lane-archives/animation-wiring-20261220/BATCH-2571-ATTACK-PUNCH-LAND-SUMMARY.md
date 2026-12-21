# BATCH 2571 ATTACK-PUNCH — LAND SUMMARY

- Run label: 2571 ATTACK-PUNCH (land run, fresh re-run from sources)
- Date: Sat 2026-11-21 ~19:24–19:27 CST (2026-11-22 ~01:24–01:27 UTC)
- Lane home: ~/workspace/mochiichao-work/western-heart-anims/
- Verdict: LAND PASS
- Slot note: parent adjudicates slot mapping by action afterward; this run
  records the 2571 ATTACK-PUNCH label and firsthand evidence only.
- Prior AP land run: BATCH-2564-LAND-SUMMARY.md (2564 ATTACK-PUNCH, 17:01 CST).

## 1. Gate probes (own series animw-1917a, NOT the parent's animw1917 series)
- Create + append rc=0 in all 4 paths, tails verified ("animw-1917a gate append 1"):
  /tmp/animw-1917a.txt, ~/animw-1917a.txt,
  lane-home animw-1917a.txt, goal hidden_files/animw-1917a.txt
- Bulk write: hidden_files/worker-bulk-2571.txt, 5,500 B,
  md5 aea4136523edd9484b1cd6bf5f95a022 — verified on disk.
- No EDQUOT (Errno 122) anywhere. Gate FULL-OK.

## 2. Fresh upstream re-verification (custom.github-api connector route)
- Script: wh_batch2571_check_run.py (adapted from wh_batch2564_check_run.py;
  2564->2571, baseline 2563->2567, reboot #54->#55; docstring reads
  "2571 ATTACK-PUNCH"). Kept in lane home.
- Fresh record: hidden_files/wh_batch2571_land_fresh_upstream.json (9,200 B,
  md5 624099ff — identical bytes to the 2567 baseline file).
- Head/PRs: hidden_files/wh_batch2571_head_prs.json (739 B, md5 ef2e5c92 —
  identical bytes to the 2567 baseline file).
- Entry-level comparison (name/sha/size/type, normalized) vs 2567 baseline:
  ALL 6 DIRS IDENTICAL, 0 diffs, 0 errors.
  - mhvnsnt/western-heart/anims/show/cape-jones: 13 entries
  - mhvnsnt/western-heart/assets/free-pull-1/cmu-mocap/fighting: 16 entries
  - mhvnsnt/western-heart/game/assets/anim/oss/community: 11 entries
  - mhvnsnt/cape-jones/3d-assets/animation/mocap-cmu: 15 entries
  - mhvnsnt/cape-jones/3d-assets/animation/mocap-sit: 2 entries
  - mhvnsnt/AshLane-prototype/public/motion/ual: 5 entries
- Western-heart main head: 9c3461db41ff00decc216391ef35fcd8c7e57280
  (2026-11-21T22:47:15Z, Merge PR #1819, docs-only) — unchanged vs baseline.
- Open PRs: 46 (same set as baseline, 182..1818).

## 3. Manifest + staging (no edit)
- wiring-manifest.json md5 a0ae2efdfd3e18ffa7ce28066f7a1baf — UNCHANGED
  since 2541, as required. No manifest edit made.
- Staging totals: 58 files / 115,629,453 B (staging 41 / 69,784,272 B;
  staging-cape-jones 15 / 37,930,757 B; staging-ual2 2 / 7,914,424 B) — match.
- Clips: 127, 0 missing staged_path, 0 missing preview. Previews: 205 present.
- Manifest counts confirm: files_pulled 58, total_bytes 115629453,
  clips_wired 127, previews_rendered 205. attack-punch clips: 10.
- Note: the "actions human-player 87" figure is the loader's listActions
  count (see §4), not a raw manifest field (action_vocabulary is 83 entries;
  characters.human-player is a descriptive string). Loader reports 87.

## 4. Loader check (bun, exit 0)
- Script: wh_batch2571_land_loader_check.mts (adapted from the 2564 script;
  header fixed to ATTACK-PUNCH). Check list verified after adapting:
  attack-punch appears exactly once, guard still checked.
- Log: wh_batch2571_land_loader_check.log, exit 0.
- clips: 127, actions human-player: 87
- attack-punch => quat-attack-punch | Punch_Jab | frames 0-20 |
  verified-direct-preview | previews/attack-punch-quaternius.png |
  pendingReason: null — REQUIRED resolution confirmed.
- Spot-checks (all as required):
  run => quat-run | Sprint_Loop | 0-16 | verified-direct-preview
  walk => quat-walk | Walk_Loop | 0-32 | verified-direct-preview
  idle => quat-idle | Idle_Loop | 0-60 | verified-direct-preview
  dance => cmu-dance-lambada | cmu_55_02_lambada_loop | 1-72 |
    verified-direct-preview
  guard => cmu-guard-13-17 | 13_17 (Boxing) TRIMMED guard hold |
    3176-3296 TRIM | verified-direct-preview
  sit => quat-sit | Sitting_Idle_Loop | 0-40 | verified-direct-preview
  sit-enter => quat-sit-enter | Sitting_Enter | 0-31 | verified-direct-preview
  sit-exit => quat-sit-exit | Sitting_Exit | 0-24 | verified-direct-preview
  talk => quat-talk | Idle_Talking_Loop | 0-70 | verified-direct-preview
  intro => null (long pendingReason: no bow/walk-in/taunt segment exists)
  attack-kick => null | pendingReason: null

## 5. Eye-check — ATTACK-PUNCH family, 10 clips / 10 distinct previews
Each image looked at firsthand this run (no PASS from md5 alone). All 10
md5s/sizes match the 2564 cross-check values exactly (0 changes):
1. previews/attack-punch-quaternius.png — 9060908c, 378,725 B — PASS.
   Orange mannequin, fists up in a guard/punch-ready stance.
2. previews/attack-punch.png — 538fcd1e, 350,582 B — PASS.
   Grey stick figure, one arm extended forward: clear punch extension.
3. previews/b3-quat-Punch_Cross.png — d622a3cc, 381,002 B — PASS.
   Orange mannequin, right arm extended in a cross, left fist at chin.
4. previews/b2-punch-1710-2160.png — 49b79060, 343,133 B — HONEST NOTE
   (re-checked, confirms the 2564 note): boxing footwork/transition frame
   in CMU 17_10 — both arms out to the sides, one leg raised, NOT a punch
   extension. Family member (transition within the punch take), does not
   block the batch.
5. previews/b2-punch-14323-227.png — 06d565c0, 340,208 B — PASS.
   Punch extension with the other arm bent at the face (guard).
6. previews/b2-punch-13509-984.png — 879f07c3, 343,370 B — PASS with note:
   chamber/transition frame — arms folded across the torso, mid-combination,
   not a full extension.
7. previews/b4-cmu-14420-971-side.png — 5940f911, 332,976 B — PASS.
   Side view, one arm extended forward, other arm up near the face: jab/cross.
8. previews/b4-cmu-14413-855-side.png — fe42a030, 331,187 B — PASS.
   Side view, clear punch extension, other arm bent up.
9. previews/b3-fbxjoint-14420-308-side.png — 58ee1685, 339,980 B — PASS.
   Side view, crouched stance, one arm extended, other hand near the face.
10. previews/b3-fbxjoint-144_13-311.png — 3a58db66, 346,847 B — PASS.
    Crouched punch frame, arm extended forward, other arm up at the face.
- Eye-check: 10/10 viewed firsthand.
- Contrast check vs walk/idle/run (md5s match known values: walk 2cadfb9a,
  idle 7805f8f2, run 448f38ba): walk reads as mid-stride with arms at sides,
  idle as standing still with arms at sides, run as a forward-leaning sprint
  stride — all three distinct from the punch frames (extended arm / guard +
  punch). Contrast confirmed.

## 6. Sprite-run record
- grep "2571" ~/workspace/mochiichao-work/sprite-art-lane-log.md: 0 matches
  (grep exit 1, absence inspected explicitly, not assumed).

## 7. Live Pages (curl firsthand)
- https://mhvnsnt.github.io/western-heart/ — HTTP 200, 303 B.
  CHANGE vs standing expectation: this is NOT the expected 404. The page is
  a live WESTERN HEART redirect page (meta refresh + script to game/).
- https://mhvnsnt.github.io/western-heart/game/ — HTTP 200, 39,921 B:
  real game HTML ("WESTERN HEART — a lost multiverse bastard child").
- https://mhvnsnt.github.io/western-heart (no slash) — HTTP 301.
- Pages is LIVE as of this run; the standing "Pages still 404" blocker no
  longer holds at the root/game paths checked. No republish attempted
  (not this run's job). Cause of the change not investigated here.

## 8. Pre-land duplicate check + land
- Pre-land: no BATCH-2571* file on lane home or /tmp; home BATCH-*-SUMMARY.md
  count before land: 2,431.
- Landed file: BATCH-2571-ATTACK-PUNCH-LAND-SUMMARY.md (this file) in the
  lane home. Home count after land: 2,432.
- No other batch worked on; no 2568 WALK run started (worker-frame label,
  not this dispatch).

## 9. End probes + environment
- End probes (own animw-1917a series): appends rc=0 in all 4 paths
  (/tmp, home-root, lane-home, goal hidden_files), tails verified
  ("animw-1917a end append 2").
- Boot: still Nov 22 00:45 UTC (reboot #55, unchanged). Disk: 75% used /
  38G free. No new collapse during this run.
- No concurrent 2571 worker at run start (ps check clean).

## Files produced / touched this run (lane home, unless noted)
- wh_batch2571_check_run.py (new, adapted from 2564 script)
- wh_batch2571_land_loader_check.mts (new, adapted from 2564 script)
- wh_batch2571_land_loader_check.log (new, bun exit 0)
- BATCH-2571-ATTACK-PUNCH-LAND-SUMMARY.md (this file — landed)
- Goal hidden_files/wh_batch2571_land_fresh_upstream.json (new, 9,200 B)
- Goal hidden_files/wh_batch2571_head_prs.json (new, 739 B)
- Goal hidden_files/worker-bulk-2571.txt (new, 5,500 B)
- Gate probe files: /tmp/animw-1917a.txt, ~/animw-1917a.txt,
  lane-home animw-1917a.txt, hidden_files/animw-1917a.txt

## Hard limits honored
Local staging only. No GitHub push, no work-clone git changes, no
src/assets/ changes, no clobbering other lanes. Nothing Tekken-derived or of
unclear commercial origin staged for a public-repo push. No payments, no
Kaggle notebook/dataset creation, no paid tools.
