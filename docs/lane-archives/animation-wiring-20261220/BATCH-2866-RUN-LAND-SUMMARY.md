# BATCH-2866-RUN-LAND-SUMMARY

Verdict: LANDED (local staging only)
Chain: 2865 WALK -> 2866 RUN -> next 2867 DANCE (settled rotation WALK/RUN/DANCE/GUARD)
Run: 2026-12-05 04:10 CST autonomous-continue, worker series run0372 (job mochiichao-autonomous-continue)
Date landed: 2026-12-05

## Gate probes (run0372, FULL-OK)
- a) hidden_files/worker-probe-run0372-a.txt — 51 B, md5 7e8665a3da4942470e8edd56ca749189, create rc=0, append rc=0, tails "probe run0372 a line1" / "probe run0372 a line2 append"
- b) lane worker-probe-run0372-b.txt — 51 B, md5 259f2ee1f4c86be091a0121308f45753, create rc=0, append rc=0, tails "probe run0372 b line1" / "probe run0372 b line2 append"
- c) /tmp/worker-probe-run0372-c.txt — 51 B, md5 ccaec9d7f68dc5bdc21b8de4617bfd64, create rc=0, append rc=0, tails "probe run0372 c line1" / "probe run0372 c line2 append"
- d) ~/worker-probe-run0372-d.txt — 51 B, md5 bdf2f27dffd0df9af9f350d59ed26080, create rc=0, append rc=0, tails "probe run0372 d line1" / "probe run0372 d line2 append"
- bulk hidden_files/worker-bulk-run0372.txt — 5500 B exact, md5 aea4136523edd9484b1cd6bf5f95a022, rc=0
Gate: PASS (4/4 probes + bulk, no EDQUOT/ENOSPC).

## Fresh upstream (own script)
- Script: hidden_files/fetch_upstream_2866_run0372_worker.py — 2711 B, md5 e16024e18d2df0ddca1be19ca946a796, rc=0 (dynamic_credentials add_surrogate_to_request, custom.github-api, api.github.com only, redirects disabled; connector proven firsthand: github_api.py me -> login mhvnsnt)
- Output: hidden_files/wh_batch2866_run0372_worker_upstream.json — 9200 B, md5 624099ffcbf609e540dd7239aad7c87d
- 6 dirs, 62 entries: AshLane-prototype/public/motion/ual 5; cape-jones mocap-cmu 15; cape-jones mocap-sit 2; western-heart anims/show/cape-jones 13; western-heart fighting 16; western-heart oss/community 11
- cmp vs wh_batch2866_run0410_parent_fresh_upstream.json: IDENTICAL (cmp rc=0)
- Changed: 0/62 = 0.00%. No drift; nothing new pulled or wired. No unwired CANDIDATE batch exists upstream this run.

## Repo state (from same script + curl)
- western-heart main: 39c142e5add6e38fc4afa3833681181f5ea13155, 2026-12-05T03:07:36Z, Merge PR #1889 workshop/studio system
- fresh-start main: 4d43886e6b0122c8160409a41c6a2b096ec63fed, 2026-12-05T02:59:21Z, Merge PR #432 docs workshop/studio system
- fresh-start open PRs: 14 — 47, 48, 49, 51, 52, 53, 54, 55, 56, 57, 58, 312, 428, 429
- gh-pages branch: HTTP 404 Not Found (does not exist)
- Pages https://mhvnsnt.github.io/Mochiichao-Diamond-Version-2d-fresh-start/ : HTTP 404, 9115 B, title "Site not found · GitHub Pages", md5 1eb970ce5a18bec7165f016df8238566 (saved to hidden_files/wh_batch2866_run0372_worker_pages.html)
Playable/deployable: NOT claimed (Pages does not serve the game).

## Previous batch
- BATCH-2865-WALK-LAND-SUMMARY.md — 11262 B, md5 2d0033e196a8272bfefccd1be90316b9, 100 lines (read in full this session)

## Manifest/inventory/loader (read-only, unmodified)
- wiring-manifest.json — 158555 B, md5 5fea771be977af36996052af5091355d
- retarget-manifest.json — 318263 B, md5 1ed2f6bc64156d5afc676e660f85bd35
- INVENTORY.md — 64015 B, md5 a34f1491b0711723af27593d4d720659
- wiring-loader.ts — 10850 B, md5 e0f9940cc2ec8c0958dcc8f4378d37a9

## Loader check (own .mts, bun rc=0)
- Script: hidden_files/wh_batch2866_run0372_worker_loader_check.mts — 3482 B, md5 1fb3b48e50a7bc09ca05c062b1f7fcd8
- Log: hidden_files/wh_batch2866_run0372_worker_loader_check.log — 2223 B, md5 775fe86989c968809f2f8724cf1bda24, 20 lines
- clips_total=128; pending_not_wired=3 (intro, attack-kick (from 143_24), A_TPose) — all deliberately unwired with full-frame proofs in the manifest
- retarget-manifest: clips=125; wiring retarget_status {pending: 128}
- verification counts: 111 verified-direct-preview + 10 verified-joint-render + 5 partial-direct-preview + 2 verified-fk-stick-render = 128
- human-player: 88 actions, 88 resolved; human-npc: 88 actions, 88 resolved
- RUN first-resolved (both slots): quat-run | Sprint_Loop | frames 0-16 | staging/assets/free-pull-1/quaternius/gltf-animations/glTF/AnimationLibrary_Godot_Standard.gltf | preview previews/run.png | verified-direct-preview
- strict action=="run" clips: 2
  - index 2 quat-run | Sprint_Loop | frames 0-16 | verified-direct-preview | preview previews/run.png | characters [human-player, human-npc]
  - index 116 cj-run-02-03 | 02_03 (cape-jones motion) | frames 1-174 | verified-direct-preview | preview previews/b5-run-0203-88-side.png | characters [human-player, human-npc]
- RUN family derived firsthand from manifest (action/id/clip_name contains run): 2 clips across 1 action — run 2; no additional run-family variants beyond the 2 strict clips
- pending checks: intro -> reason present (len 1687), playClip null both slots; attack-kick -> reason absent (exact-match), playClip null; A_TPose -> reason present (len 143), playClip null; attack-kick (from 143_24) -> reason present (len 1227), playClip null
- missing previews=0, missing staged=0

## RUN eye-check (viewed firsthand with muse.read, 2/2 PASS)
- previews/run.png — 375270 B, md5 448f38ba530accb837cbf80d920beece — orange mannequin leaning forward mid-sprint, front leg reaching down, back leg trailing bent, arms pumped at sides. PASS (unambiguous sprint/run pose).
- previews/b5-run-0203-88-side.png — 332679 B, md5 f181f997392b69949674b4c00ca00eec — grey stick skeleton in side view in a wide running stride, legs split front and back, arms bent and pumped. PASS (side run).
Eye-check: 2/2 = 100.00% PASS (2 strict run clips; no run variants to check).

## Inventory coverage (this run, firsthand)
- All CANDIDATE animation sources in INVENTORY.md are staged locally and wired: 16 CMU fighting BVH + 1 lambada BVH + 9 community FBX + Quaternius UAL1 FBX + UAL glTF/bin + UAL2 GLB (AshLane-prototype) + cape-jones 15 BVH + 1 sit FBX + show/UAL/wired-clips indexes + skeletons/bone maps. Wired clips 128/128 = 100.00%; pending-not-wired 3/3 deliberate (intro, attack-kick from 143_24, A_TPose).
- Not pulled by design: 8 Quaternius CC0 part GLBs (part meshes, not animation clips — task scope is animation GLBs/indexes only); all RESTRICTED material (cape-jones baked GLBs, T3/T7/WWF/WMXIX/Urban Reign banks, MADE JSONs, owner motion bank, roster/game meshes) stays unpulled; local-only rules unchanged.
- Hard limits held: local staging only, no GitHub push, no work-clone git changes, no src/assets changes, no Kaggle, no payments. Manifest/loader unmodified this run (no new batch to wire).

## Counts
- Before land file: lane-home files 4331, BATCH-*.md 2751, *-LAND-SUMMARY.md 319, recursive files 5444 (find . -type f). Note: lane count includes worker-probe-run0372-b.txt created by this run's gate probes.
- After land file (expected): lane-home files 4332, BATCH-*.md 2752, *-LAND-SUMMARY.md 320, recursive files 5445

## Owed (counts + percentages)
- Actions wired: 88/88 = 100.00% resolved per slot (human-player, human-npc); 0 owed
- Clips wired: 128 total; verification split 111 verified-direct-preview + 10 verified-joint-render + 5 partial-direct-preview + 2 verified-fk-stick-render = 128/128 = 100.00% with a preview on disk
- Retarget: 0/128 = 0.00% retargeted; 128/128 = 100.00% still pending — owed in full (blocked on rigging-coordinator target rigs; not attempted by this lane)
- Pending not wired: 3 (intro, attack-kick (from 143_24), A_TPose) — 0/3 = 0.00% wired, by design (no clean source segment / bind pose; closed at full-frame level in batches 8/9)
- Upstream drift: 0/62 = 0.00% changed; 0 owed from drift
- Loader: 88/88 = 100.00% resolved both slots; 0 owed
- Eye-check: 2/2 = 100.00% PASS; 0 owed
- Pages: HTTP 404; playable/deployable owed (not claimed)
- Open PRs on fresh-start: 14 still open (incl. #428, #429); 0 merged by this worker
- Next in chain: 2867 DANCE

## Guardrails
Local staging only. NO GitHub push, NO PR, NO repo writes, NO git commits, NO deletions, NO overwrites. Manifest/INVENTORY/loader read-only. CMU/open + Quaternius CC0 motion only. No Pokemon/Sonic proprietary files. No held confirmation items decided. Playable/deployable NOT claimed.
