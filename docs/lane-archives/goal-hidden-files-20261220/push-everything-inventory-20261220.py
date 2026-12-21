#!/usr/bin/env python3
"""Inventory lane scope dirs: relpath, size, ext, git blob sha. Read-only on scope."""
import hashlib, json, os, sys
from collections import Counter

SCOPES = {
    "human-characters": "/home/hatch/workspace/mochiichao-work/human-characters",
    "animation-wiring": "/home/hatch/workspace/mochiichao-work/western-heart-anims",
    "goal-files": "/home/hatch/workspace/goals/mochiichao-fresh-start-repo/files",
    "goal-hidden-files": "/home/hatch/workspace/goals/mochiichao-fresh-start-repo/hidden_files",
}
OUT = "/home/hatch/workspace/goals/mochiichao-fresh-start-repo/hidden_files/push-everything-inventory-20261220.json"

def blob_sha(path, size):
    h = hashlib.sha1()
    h.update(b"blob %d\0" % size)
    with open(path, "rb") as f:
        for chunk in iter(lambda: f.read(1 << 20), b""):
            h.update(chunk)
    return h.hexdigest()

result = {}
for name, root in SCOPES.items():
    files = []
    exts = Counter(); ext_bytes = Counter(); total = 0
    for dirpath, dirnames, filenames in os.walk(root):
        dirnames[:] = [d for d in dirnames if d not in (".git", "node_modules", "__pycache__")]
        for fn in filenames:
            p = os.path.join(dirpath, fn)
            try:
                size = os.path.getsize(p)
            except OSError:
                continue
            rel = os.path.relpath(p, root)
            ext = os.path.splitext(fn)[1].lower() or "(none)"
            exts[ext] += 1; ext_bytes[ext] += size; total += size
            files.append({"rel": rel, "size": size, "sha": blob_sha(p, size)})
    files.sort(key=lambda x: x["rel"])
    result[name] = {"root": root, "count": len(files), "bytes": total, "files": files}
    print(f"== {name}: {len(files)} files, {total} bytes")
    for ext, c in exts.most_common(15):
        print(f"   {ext}: {c} files, {ext_bytes[ext]} bytes")
    big = sorted(files, key=lambda x: -x["size"])[:10]
    for b in big:
        print(f"   BIG {b['size']:>12} {b['rel']}")

with open(OUT, "w") as f:
    json.dump(result, f)
print("wrote", OUT, os.path.getsize(OUT))
