# BATCH-2859-DANCE-LAND-SUMMARY

Verdict: LANDED (local staging only)
Chain: 2858 RUN -> 2859 DANCE -> next 2860 GUARD (settled rotation WALK/RUN/DANCE/GUARD)
Run: 2026-12-05 03:37 CST animation-wiring-continue, worker series run0337 (job mochiichao-animation-wiring-continue)
Date landed: 2026-12-05

## Gate probes (run0337, FULL-OK)
- a) hidden_files/worker-probe-run0337-a.txt — 55 B, md5 090c1dee5aaad3a0a169533439af6e0b, create rc=0, append rc=0, tails "probe A create run0337 2858 RUN" / "probe A append run0337"
- b) lane worker-probe-run0337-b.txt — 55 B, md5 e50788d1e2628cfad138b4c40ae93560, create rc=0, append rc=0, tails "probe B create run0337 2858 RUN" / "probe B append run0337"
- c) /tmp/worker-probe-run0337-c.txt — 55 B, md5 8aef9c76547c750da4960d85374a3d7f, create rc=0, append rc=0, tails "probe C create run0337 2858 RUN" / "probe C append run0337"
- d) ~/worker-probe-run0337-d.txt — 55 B, md5 5d58503566b8ef589e1133ccb5389553, create rc=0, append rc=0, tails "probe D create run0337 2858 RUN" / "probe D append run0337"
- bulk hidden_files/worker-bulk-run0337.txt — 5500 B exact, md5 23350b3ee6f02028c2d68babc7aa78b9, rc=0
Gate: PASS (4/4 probes + bulk, no EDQUOT/ENOSPC). Probes were tagged for the 2858 slot this run opened on; see duplicate note below.

## Duplicate note (2858 landed by a parallel run; this run corroborated it firsthand)
This run opened on slot 2858 RUN (duplicate guard at open: BATCH-2858* absent, rc=2). During the run, a parallel worker (run0305, 03:35 CST) landed BATCH-2858-RUN-LAND-SUMMARY.md (8305 B, md5 573fb1b4f90c3047e440940a3fa95bd2, 85 lines). This run did NOT overwrite it. Instead this run verified it firsthand: upstream json md5 624099ffcbf609e540dd7239aad7c87d identical, RUN loader numbers identical (clips 128, pending 3, resolved 88/88 both slots, strict run index 2 + 116), and the same 2 strict-run previews viewed firsthand with the same PASS reads and identical preview md5s/sizes (run.png 375270 B 448f38ba; b5-run-0203-88-side.png 332679 B f181f997). 2858 RUN is corroborated by two independent runs. This run then continued the chain to 2859 DANCE (duplicate guard re-checked immediately before landing: BATCH-2859* absent, rc=2).

## Fresh upstream (own script)
- Script: hidden_files/fetch_upstream_2858_run0337_worker.py — 2706 B, md5 c3917c66f92c5f8012b340472f917b8e, rc=0 (dynamic_credentials add_surrogate_to_request, custom.github-api, api.github.com only, redirects disabled; connector proven firsthand: github_api.py me -> login mhvnsnt)
- Output: hidden_files/wh_batch2858_run0337_worker_upstream.json — 9200 B, md5 624099ffcbf609e540dd7239aad7c87d
- 6 dirs, 62 entries: AshLane-prototype/public/motion/ual 5; cape-jones mocap-cmu 15; cape-jones mocap-sit 2; western-heart anims/show/cape-jones 13; western-heart fighting 16; western-heart oss/community 11
- cmp vs wh_batch2857_run0300_worker_upstream.json: IDENTICAL (cmp rc=0)
- cmp vs wh_batch2857_run0330_parent_fresh_upstream.json: IDENTICAL (cmp rc=0)
- Changed: 0/62 = 0.00%. No drift; nothing new pulled or wired. No unwired CANDIDATE batch exists upstream this run.

## Repo state (from same script + curl)
- western-heart main: 39c142e5add6e38fc4afa3833681181f5ea13155, 2026-12-05T03:07:36Z, Merge PR #1889 workshop/studio system
- fresh-start main: 4d43886e6b0122c8160409a41c6a2b096ec63fed, 2026-12-05T02:59:21Z, Merge PR #432 docs workshop/studio system
- fresh-start open PRs: 14 — 47, 48, 49, 51, 52, 53, 54, 55, 56, 57, 58, 312, 428, 429
- gh-pages branch: HTTP 404 Not Found (does not exist)
- Pages https://mhvnsnt.github.io/Mochiichao-Diamond-Version-2d-fresh-start/ : HTTP 404, 9115 B, title "Site not found · GitHub Pages", md5 1eb970ce5a18bec7165f016df8238566
Playable/deployable: NOT claimed (Pages does not serve the game).

## Previous batch
- BATCH-2858-RUN-LAND-SUMMARY.md — 8305 B, md5 573fb1b4f90c3047e440940a3fa95bd2, 85 lines (read in full this session)
- BATCH-2857-WALK-LAND-SUMMARY.md — 8135 B, md5 9c22aa864dd2f0f5ca603255e81e243a, 84 lines (read in full this session)

## Manifest/inventory/loader (read-only, unmodified)
- wiring-manifest.json — 158555 B, md5 5fea771be977af36996052af5091355d
- retarget-manifest.json — 318263 B, md5 1ed2f6bc64156d5afc676e660f85bd35
- INVENTORY.md — 64015 B, md5 a34f1491b0711723af27593d4d720659
- wiring-loader.ts — 10850 B, md5 e0f9940cc2ec8c0958dcc8f4378d37a9

## Loader check (own .mts, bun rc=0)
- Script: hidden_files/wh_batch2859_run0337_worker_loader_check.mts — 2459 B, md5 ccdcf3e09529fd82222b2c25397fe9db
- Log: hidden_files/wh_batch2859_run0337_worker_loader_check.log — 2844 B, md5 f04a8e07923dbbdf041cd23e53bdc90d
- clips_total=128; pending_not_wired=3 (intro, attack-kick (from 143_24), A_TPose) — all deliberately unwired with full-frame proofs in the manifest
- retarget-manifest: clips=125; wiring retarget_status {pending: 128}
- verification counts: 111 verified-direct-preview + 10 verified-joint-render + 5 partial-direct-preview + 2 verified-fk-stick-render = 128
- human-player: 88 actions, 88 resolved; human-npc: 88 actions, 88 resolved
- DANCE first-resolved (both slots): cmu-dance-lambada | cmu_55_02_lambada_loop | frames 1-72 (preview 36) | staging/tools/anim-retarget/mocap/cmu_55_02_lambada_loop.bvh | preview previews/b2-dance-lambada-36.png | verified-direct-preview
- strict action=="dance" clips: 3
  - index 28 cmu-dance-lambada | cmu_55_02_lambada_loop | frames 1-72 (preview 36) | verified-direct-preview | preview previews/b2-dance-lambada-36.png | characters [human-player, human-npc]
  - index 39 quat-dance | Dance_Loop | frames 0-24 | verified-direct-preview | preview previews/b3-quat-Dance_Loop.png | characters [human-player, human-npc]
  - index 126 cj-dance-15-04 | 15_04 dance loop (multi-activity trial, dance window) | frames 12625-13100 | verified-fk-stick-render | preview previews/b1073-dance-1504-12800.png | characters [human-player, human-npc]
- pending checks: intro -> reason present (len 1687), playClip null both slots; attack-kick -> pendingReason absent (exact-match), playClip null; A_TPose -> reason present (len 143), playClip null; attack-kick (from 143_24) -> reason present (len 1227), playClip null

## DANCE eye-check (viewed firsthand with muse.read, 3/3 PASS)
- previews/b2-dance-lambada-36.png — 337824 B, md5 8605a798974b15b0f1d8233aeb517660 — grey stick skeleton with arms wide (one raised), stepping legs, hips shifted in a dance step. PASS (unambiguous dance gesture).
- previews/b3-quat-Dance_Loop.png — 382405 B, md5 f1500b40824357b35d2ae56fbfc26bb8 — orange mannequin mid-frame standing step, arms slightly out. Mid-frame alone is subtle (per manifest note), so also viewed 0.25 (389154 B, md5 ea1992b79493d035eb6b57dfaad09aed: stepping, arms swinging out) and 0.75 (389479 B, md5 1019c8997737a573ecf24fa0a8632601: opposite step) firsthand. PASS on the three-frame read (subtle stepping dance loop, honestly not exuberant).
- previews/b1073-dance-1504-12800.png — 58265 B, md5 07a02d3dcc2744c334f1f20431e937db — two-panel FK stick render (front x-y / side z-y, no Blender), arms up/wide, legs split in a stepping pose. PASS (dance-window stick pose; FK-stick class, not a Blender render).
Eye-check: 3/3 = 100.00% PASS.

## Inventory coverage (this run, firsthand)
- All CANDIDATE animation sources in INVENTORY.md are staged locally and wired: 16 CMU fighting BVH + 1 lambada BVH + 9 community FBX + Quaternius UAL1 FBX + UAL glTF/bin + UAL2 GLB (AshLane-prototype) + cape-jones 15 BVH + 1 sit FBX + show/UAL/wired-clips indexes + skeletons/bone maps. Wired clips 128/128 = 100.00%; pending-not-wired 3/3 deliberate (intro, attack-kick from 143_24, A_TPose).
- Not pulled by design: 8 Quaternius CC0 part GLBs (part meshes, not animation clips — task scope is animation GLBs/indexes only); all RESTRICTED material (cape-jones baked GLBs, T3/T7/WWF/WMXIX/Urban Reign banks, MADE JSONs, owner motion bank, roster/game meshes) stays unpulled; local-only rules unchanged.
- Hard limits held: local staging only, no GitHub push, no work-clone git changes, no src/assets changes, no Kaggle, no payments. Manifest/loader unmodified this run (no new batch to wire).

## Counts
- Before land file: lane-home files 4315, BATCH-*.md 2744, *-LAND-SUMMARY.md 312, recursive files 5428 (find . -type f). Note: lane count includes worker-probe-run0337-b.txt created by this run's gate probes.
- After land file (expected): lane-home files 4316, BATCH-*.md 2745, *-LAND-SUMMARY.md 313, recursive files 5429

## Owed (counts + percentages)
- Actions wired: 88/88 = 100.00% resolved per slot (human-player, human-npc); 0 owed
- Clips wired: 128 total; verification split 111 verified-direct-preview + 10 verified-joint-render + 5 partial-direct-preview + 2 verified-fk-stick-render = 128/128 = 100.00% with a preview on disk
- Retarget: 0/128 = 0.00% retargeted; 128/128 = 100.00% still pending — owed in full (blocked on rigging-coordinator target rigs; not attempted by this lane)
- Pending not wired: 3 (intro, attack-kick (from 143_24), A_TPose) — 0/3 = 0.00% wired, by design (no clean source segment / bind pose; closed at full-frame level in batches 8/9)
- Upstream drift: 0/62 = 0.00% changed; 0 owed from drift
- Loader: 88/88 = 100.00% resolved both slots; 0 owed
- Eye-check: 3/3 = 100.00% PASS; 0 owed
- Pages: HTTP 404; playable/deployable owed (not claimed)
- Open PRs on fresh-start: 14 still open (incl. #428, #429); 0 merged by this worker
- Next in chain: 2860 GUARD

## Guardrails
Local staging only. NO GitHub push, NO PR, NO repo writes, NO git commits, NO deletions, NO overwrites. Manifest/INVENTORY/loader read-only. CMU/open + Quaternius CC0 motion only. No Pokemon/Sonic proprietary files. No held confirmation items decided. Playable/deployable NOT claimed.
