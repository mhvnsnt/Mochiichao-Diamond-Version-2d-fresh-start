# Run log — sprite-art show-and-tell 03:56 CST (2026-11-22)

- WRITE COLLAPSE CLEARED via VM reboot #60 at 09:50:58 UTC (03:50:58 CST), btime 1795341058 (was 1795333823, reboot #59, Nov 22 07:50:23 UTC). This lane's last FULL-OK was the 02:26 check; the 03:36 check reported the EDQUOT block to the lane and the 03:46 run also ran pre-reboot.
- Clearance verified firsthand: gate probes sa0356a/b FULL-OK on home root, goal hidden_files, and /tmp (creates + appends rc=0, tails verified) + 5,500 B bulk hidden_files/sprite-art-bulk-0356.txt md5 aea4136523edd9484b1cd6bf5f95a022. Disk 37G free / 76%.
- /tmp was wiped by the reboot — the 03:36 run's staged /tmp records (/tmp/sprite-art-check-20261122-0336.json, /tmp/run-log-20261122-0336-sprite-art.md) are gone; they were check-only records, nothing to re-land. No BATCH-2584* land file anywhere; 2584 DANCE still unlanded (animation-wiring lane's next dispatch, not this lane).
- NO new sprite-art progress since 02:26: main head 76adf22da68cbbcc081406d88465a8e1ec7d85aa (PR #427 merge, 2026-11-13) unchanged via live GitHub API; open PRs 14, same set [47,48,49,51,52,53,54,55,56,57,58,312,428,429]; #428 + #429 still open pending Mars. Bake counts identical: 534 png / 375 json / 206 rigged / 170 webp (2d-sheets) / 250 webp (sprite-art dir); v2-proof 67 files (66 png + 1 non-png). No file in sprites-bake or sprite-art newer than 02:06 CST; lane log mtime Nov 17 22:48 unchanged; CHECKPOINT-V2-VERIFICATION.md (Oct 27) and CHECKPOINT-COORDINATOR.md (Oct 26) unchanged. sheets-v2/dorowani 27 png; sheets-v2/gabu 27 png top level; Gabu 31/31 carried as standing figure.
- No Blender/bake processes; no active sprite-art workers. Pages 404 standing blocker (last live check 02:23–02:24 CST today).
- No continuation spawned: remaining owed items still Mars-gated (Phase A walk-gate) or unverified as spawn-ready (Wispkin V1-as-main restore, title spot_check), same as Nov 20 check.
- Lane message sent to the Sprite Art lane chat (e982873e) reporting the clearance + unchanged art state; submission recorded below.
- Records: sprite-art-check-20261122-0356.json, this run log, daily-log entry. Probe files cleaned.
- Next: 04:06 check.
- Lane message submission: 283baa20-c2ee-46c5-aeca-82bbe211cdba.
