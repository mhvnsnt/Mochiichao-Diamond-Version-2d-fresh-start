# Batch 2347 summary — 2026-11-17 21:40 CST (CHECK-ONLY)

- Upstream check: ALL 6 DIRS IDENTICAL vs batch 2346 (md5 81dbbd3c) — 316th consecutive upstream-identical check. First attempt succeeded, no 504 retry needed.
- Manifest a0ae2efd, 127 clips wired, staging 58 files / 115,629,453 B exact, previews 205, pending 4, batch4_not_wired 1 (A_TPose).
- Loader PASS (Node v24.22.1, vocab 83). attack-punch resolves quat-attack-punch (Punch_Jab).
- Eye-check KICK PASS: previews/b2-fbxjoint-14405-146-side.png (640x640, md5 16d2f337, 334,385 B) — grey joint-render stick figure, side view, mid front-kick: kicking leg extended forward at hip height, support leg planted vertical, arms up in guard, torso upright, support foot on the ground plane. Matches front-kick family (CMU 144_05, frame 146, first apex).
- Live main head 76adf22d (PR #427, 2026-11-13) unchanged; open PRs 12, same set [47, 48, 49, 51, 52, 53, 54, 55, 56, 57, 58, 312].
- Live Pages still HTTP 404 (curl this run, 9,115 B) — no JS filename to compare; Pages API 404, gh-pages branch absent. Known since 2026-11-07: no Pages site configured; restore needs Pages re-enabled + a fresh gh-pages publish. Restore decision posted to Mars ~21:28, pending his answer — not re-asked.
- Gate probes 2140a/b FULL-OK ~21:40 — event-19 clearance (reboot #12 ~21:13) holding, uptime 30 min, disk 37G free / 76%, /tmp 27M used / 486M free.
- No GitHub push, no work-clone changes, no src/assets/ changes. Next eye-check: SIT (rotation wraps). Next run pre-authored: wh_batch2348_check_run.py.
