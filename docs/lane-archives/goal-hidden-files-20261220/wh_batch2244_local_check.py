"""Batch 2244 local verification (read-only)."""
import hashlib
import json
import os

BASE = "/home/hatch/workspace/mochiichao-work/western-heart-anims"
MAN = os.path.join(BASE, "wiring-manifest.json")

data = open(MAN, "rb").read()
print("manifest md5", hashlib.md5(data).hexdigest())
man = json.loads(data)
print("counts block:", json.dumps(man.get("counts", {}), sort_keys=True))

total_files = 0
total_bytes = 0
for sub in ("staging", "staging-ual2", "staging-cape-jones"):
    d = os.path.join(BASE, sub)
    for root, _dirs, files in os.walk(d):
        for f in files:
            p = os.path.join(root, f)
            total_files += 1
            total_bytes += os.path.getsize(p)
print("staging totals:", total_files, "files /", total_bytes, "bytes")

clips = man.get("clips", [])
print("clips:", len(clips))
missing_stage = [c.get("id", c.get("name")) for c in clips
                 if not os.path.exists(os.path.join(BASE, c["staged_path"]))
                 for c in [c] if "staged_path" in c]
# resolve staged_path relative to BASE; also try as given
missing = []
missing_prev = []
for c in clips:
    sp = c.get("staged_path")
    if sp:
        p = sp if os.path.isabs(sp) else os.path.join(BASE, sp)
        if not os.path.exists(p):
            missing.append(c.get("id", c.get("name", sp)))
    pr = c.get("preview") or c.get("preview_path") or c.get("preview_ref")
    if pr:
        p = pr if os.path.isabs(pr) else os.path.join(BASE, pr)
        if not os.path.exists(p):
            missing_prev.append(c.get("id", c.get("name", pr)))
print("missing staged_path:", len(missing), missing[:5])
print("missing preview refs:", len(missing_prev), missing_prev[:5])

prev_dir = os.path.join(BASE, "previews")
n_prev = sum(len(fs) for _, _, fs in os.walk(prev_dir))
print("previews files:", n_prev)

statuses = {}
for c in clips:
    statuses[c.get("retarget_status", "?")] = statuses.get(c.get("retarget_status", "?"), 0) + 1
print("retarget_status:", statuses)
print("pending_not_wired:", man.get("pending_not_wired"))
print("batch4_not_wired:", man.get("batch4_not_wired"))
