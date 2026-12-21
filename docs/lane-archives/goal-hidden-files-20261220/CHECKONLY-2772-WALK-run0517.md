# CHECK-ONLY 2772 WALK — run0517 (animation-wiring-continue, scheduled 2026-11-28 05:17:10 CST)

Verdict: CHECK-ONLY, no land file from this run — batch 2772 WALK was owned and landed by the parallel run0515 worker (mochiichao-autonomous-continue). Duplicate guard held; no second BATCH-2772 file created. No manifest change, no new file pulled, no repo touched.

## Why check-only

- At this run's start, subagent.list showed one active worker: batch 2772 WALK, series run0515 (agent bcb40dda, running, last activity 1s). Its upstream + loader files were already on disk at 11:17 UTC; no BATCH-2772 land file existed yet.
- HARD LIMITS forbid clobbering other lanes. This run therefore did firsthand re-verification with run0517-distinct names only (same pattern as the 05:07 run0507 check-only for 2770 DANCE).
- During this run, the run0515 worker landed BATCH-2772-WALK-LAND-SUMMARY.md (firsthand verified read-only below). This run created no competing land file.

## Gate probes (run0517 series)

- hidden_files/probe-run0517-2772chk-hidden.txt: create/append/second-append rc=0; 136 B, 3 lines, md5 655ba419712537260f85db274876ba59; content verified.
- /tmp/probe-run0517-2772chk-tmp.txt: create/append/second-append rc=0; 127 B, 3 lines, md5 7408166cfa43cc59a86a42258176b7c2; content verified.
- hidden_files/bulk-run0517-2772chk-5500.txt: 5,500 B, md5 aea4136523edd9484b1cd6bf5f95a022.
- Gate: FULL-OK. Boot btime 1795858388. Disk /home/hatch 36G free (76 pct used), /tmp 477M free (7 pct used).

## Upstream re-verification (fresh fetch this run)

- Proved GitHub access first: github_api.py me rc=0, login mhvnsnt.
- New script fetch_upstream_2772_run0517_check.py (2,740 B, md5 d9815bad41c4c54403fb46d95abbbea5, lane home), same 6 candidate dirs via custom.github-api route, dest wh_batch2772_run0517_fresh_upstream.json.
- Fetch rc=0. Output: 9,200 B, md5 624099ffcbf609e540dd7239aad7c87d; 6 dirs, 62 entries (AshLane ual 5; cape-jones mocap-cmu 15; cape-jones mocap-sit 2; western-heart anims/show/cape-jones 13; western-heart fighting 16; western-heart community 11).
- cmp vs 2771 baseline (wh_batch2771_run0510_fresh_upstream.json): identical, rc=0. cmp vs run0515 fresh file: identical, rc=0. Changed: 0/62 = 0 pct. No new candidate file; nothing to pull or wire.
- Main heads observed: western-heart 54cf05f4e1ecdbaf76aad15b01f2139627a2ee8a (2026-11-27T22:08:24Z, Merge PR #1868); fresh-start 2f544714362d992a42947d9c76692859148ce281 (2026-11-27T16:06:59Z, Merge PR #431).
- Pages https://mhvnsnt.github.io/Mochiichao-Diamond-Version-2d-fresh-start/ : HTTP 404, 9,115 B, md5 1eb970ce5a18bec7165f016df8238566, title "Site not found". Saved /tmp/run0517-2772chk-pages.html. Pages still 404 — not a pass; deploy/playtest NOT claimed.

## Manifest + loader (read-only except new check files)

- wiring-manifest.json: 158,555 B, 3,310 lines, md5 5fea771be977af36996052af5091355d, mtime 2026-11-24 06:12:26 UTC. NOT edited.
- INVENTORY.md: 64,015 B, 414 lines, md5 a34f1491b0711723af27593d4d720659, mtime 2026-11-21 19:09:55 UTC. NOT edited. INVENTORY section 5 pull order items 1-3 are fully staged/wired (indexes, 16 CMU BVH + 9 community FBX, Quaternius UAL1/UAL2 + cape-jones motion-only BVHs); item 4 long tail stays local-only/license-gated per inventory; item 5 do-not-pull list untouched.
- wiring-loader.ts: 10,850 B, 258 lines, md5 e0f9940cc2ec8c0958dcc8f4378d37a9, mtime 2026-11-24 06:13:07 UTC. NOT edited.
- Clips wired: 128. Distinct clip actions: 88. Action vocabulary field: 84 entries.
- Verification mix: verified-direct-preview 111, verified-joint-render 10, partial-direct-preview 5, verified-fk-stick-render 2 (total 128).
- Staged missing: 0/128. Previews missing: 0/128 (firsthand existence check). Staged tree files: staging 41 + staging-cape-jones 15 + staging-ual2 2 = 58 (= counts.files_pulled 58). Previews dir files: 209 (= counts.previews_rendered 209).
- pending_not_wired: 3 — intro; attack-kick (from 143_24); A_TPose. All resolve to null with documented full-frame reasons (no intro-distinct segment in 13_17; 143_24 has no clean kick apex, wired as attack-knee; A_TPose is a bind pose, never an action). No segment invented.
- Retarget: 0/128 = 0 pct done (all 128 retarget_status pending; dorowani NOT wired, gabu NOT wired pending skeleton-match + creature-rig render proof).
- Wiring completeness: upstream candidates wired 62/62 = 100 pct; loader actions 88/88 = 100 pct both slots; pending 3 held with reasons; retarget 0/128 owed, not claimed.
- Loader check: wh_batch2772_run0517_loader_check.mts (2,320 B, md5 4ba2f7a2adbc46c6db618a14278a44a8) run with Bun rc=0; log wh_batch2772_run0517_loader_check.log (10,184 B, 29 lines, md5 b27973015ce881b23ef0e8158e282335). Sweep: 128 clips; human-player 88/88; human-npc 88/88. (Log differs from run0515 log at line 4 due to different check list — expected; both resolve 88/88.)
- WALK resolutions: walk => quat-walk Walk_Loop 0-32 previews/walk.png (loader first-resolved); cj-walk-02-01 and cj-walk-07-01 are second/third walk clips. Walk-family actions: crouch-walk, walk, walk-carry, walk-formal, walk-zombie (5 actions, 7 clips).

## Eye-check WALK family (firsthand, no new previews rendered; 7/7 PASS)

- previews/walk.png (378,836 B, md5 2cadfb9a, 640x640): orange/brown mannequin mid-stride, one leg forward planted, other trailing heel-raised, arms at sides. CONSISTENT with quat-walk Walk_Loop 0-32. PASS.
- previews/b5-walk-0201-173-side.png (319,455 B, md5 c4671378): grey stick skeleton side view in stride, torso upright. CONSISTENT with cj-walk-02-01 1-344. PASS.
- previews/b5-walk-0701-159-side.png (325,027 B, md5 1f582443): grey stick skeleton side view in stride. CONSISTENT with cj-walk-07-01 1-317. PASS.
- previews/b3-quat-Crouch_Fwd_Loop.png (384,484 B, md5 0c72d1fc): deep crouch moving forward, knees bent, hands low. CONSISTENT with quat-crouch-walk Crouch_Fwd_Loop 0-48. PASS.
- previews/b3-quat-Walk_Formal_Loop.png (381,257 B, md5 6ef02cea): upright formal stride, arms at sides. CONSISTENT with quat-walk-formal Walk_Formal_Loop 0-32. PASS.
- previews/b4-ual2-Walk_Carry_Loop.png (386,824 B, md5 f0ca0b02): stride with both hands raised in front as if carrying; no prop visible (hand pose only). CONSISTENT with ual2-walk-carry Walk_Carry_Loop 0-48. PASS (no-prop caveat).
- previews/b4-ual2-Zombie_Walk_Fwd_Loop.png (388,059 B, md5 97727848): hunched, head down, arms hanging, shuffling stride. CONSISTENT with ual2-walk-zombie Zombie_Walk_Fwd_Loop 0-32. PASS.

## Parallel land verified read-only (NOT this run's land)

- BATCH-2772-WALK-LAND-SUMMARY.md: exactly 1 BATCH-2772* file in lane home; 14,716 B, 102 lines, md5 09bfd9bbc627552175b31d12cac36f19, mtime 2026-11-28 11:18:17 UTC. Head/tail read firsthand: run0515 worker, verdict LANDED (verification batch, upstream 0 changed, no manifest change), next 2773 RUN. Lane counts after: BATCH-*.md 2646, *-SUMMARY.md 2642, *-LAND-SUMMARY.md 226 (matches its after-counts). Manifest md5 unchanged after its land.

## Guardrails kept

- Local-staging-only: no GitHub push, no PR, no repo writes, no git commits, no deletions, no overwrites. wiring-manifest.json, INVENTORY.md, wiring-loader.ts untouched. No work-clone git changes, no src/assets changes, sprites-bake/rigged untouched. No repo was touched.
- No Tekken-derived or unclear-origin material pulled/wired/staged for public push; CMU/open or Quaternius CC0 motion only, local staging only. No new file pulled this run (0 new files).
- New files this run: hidden_files/probe-run0517-2772chk-hidden.txt, /tmp/probe-run0517-2772chk-tmp.txt, hidden_files/bulk-run0517-2772chk-5500.txt, /tmp/run0517-2772chk-pages.html, fetch_upstream_2772_run0517_check.py, hidden_files/wh_batch2772_run0517_fresh_upstream.json, hidden_files/wh_batch2772_run0517_loader_check.mts, hidden_files/wh_batch2772_run0517_loader_check.log, and this check file. No lane-home BATCH land file from this run.

## Next / owed

- Next batch in rotation: 2773 RUN (owned by the autonomous-continue cadence; this job's next occurrence should duplicate-guard against it the same way).
- Owed (with counts): retarget 0/128 = 0 pct; pending_not_wired 3 held with reasons; walk frames 15/50 = 30 pct (sprite lane, carried, not re-measured here); title second shots 0/10 = 0 pct (title lane, carried); Pages still 404 (firsthand this run); PR #428 and PR #429 still pending Mars (carried from run brief, not re-verified via API in this local-only check).
- Inventory wiring status: fully wired for all pullable candidates (62/62 upstream entries, 128 clips). Remaining pending items are documented holds, not unwired candidates. No Mars-only decision was needed for this check; no batch failed.
