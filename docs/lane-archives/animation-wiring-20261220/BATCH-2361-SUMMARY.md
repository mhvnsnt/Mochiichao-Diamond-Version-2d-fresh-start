# BATCH 2361 SUMMARY (parallel-duplicate verification)

- 330th consecutive upstream-identical check; md5 81dbbd3c; all 6 dirs identical vs 2360.
- Manifest a0ae2efd; 127 clips wired; staging 58 files / 115,629,453 B; previews 205; pending 4; batch4_not_wired 1 (A_TPose).
- Loader check PASS (vocab 83; idle -> quat-idle, attack-punch -> quat-attack-punch, sit-couch -> cj-sit-couch-113-15, guard -> cmu-guard-13-17, dance -> cmu-dance-lambada; intro/attack-kick null).
- Eye-check SIT PASS (previews/b5-sit-1305-2501-side.png, 640x640, md5 0d80b122): seated stick figure — hips low, thighs horizontal forward, shins vertical, feet on ground plane, torso upright; reads as a sit, distinct from idle/walk/guard.
- Main 76adf22d (PR #427, 2026-11-13) unchanged; open PRs 12, same set [47, 48, 49, 51, 52, 53, 54, 55, 56, 57, 58, 312]; Pages API 404, gh-pages 404; live Pages HTTP 404, 9,115 B, md5 1eb970ce (identical body to prior runs).
- Event-21 clearance HOLDING: probes 0031a/b FULL-OK ~00:31, disk 37G free / 76%, uptime 21 min, same boot (06:09:55 UTC), no new reboot.
- This run is a parallel duplicate: the ~00:28 run already landed batch 2361 (same result; its eye-check used previews/sit.png). This record is supplementary, not a second verification claim.
- Next: batch 2362, eye-check DANCE, script pre-authored (wh_batch2362_check_run.py, py_compile OK).
