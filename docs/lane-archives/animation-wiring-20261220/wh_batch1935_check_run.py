#!/usr/bin/env python3
"""Batch 1935 upstream re-list: 6 dirs via custom.github-api Contents API.
Single attempt per dir; saves fresh record and diffs vs 1934 on name/sha/size/type."""
import json, subprocess, sys

DIRS = [
    ("mhvnsnt", "western-heart", "anims/show/cape-jones"),
    ("mhvnsnt", "western-heart", "assets/free-pull-1/cmu-mocap/fighting"),
    ("mhvnsnt", "western-heart", "game/assets/anim/oss/community"),
    ("mhvnsnt", "cape-jones", "3d-assets/animation/mocap-cmu"),
    ("mhvnsnt", "cape-jones", "3d-assets/animation/mocap-sit"),
    ("mhvnsnt", "AshLane-prototype", "public/motion/ual"),
]
HELPER = "/home/hatch/workspace/custom-connectors/custom.github-api/bin/github_api.py"
OUT = "/home/hatch/workspace/goals/mochiichao-fresh-start-repo/hidden_files/wh_batch1935_fresh_upstream.json"
PREV = "/home/hatch/workspace/goals/mochiichao-fresh-start-repo/hidden_files/wh_batch1934_fresh_upstream.json"

def contents(owner, repo, path):
    p = f"/repos/{owner}/{repo}/contents/{path}"
    r = subprocess.run(["python3", HELPER, "read", "--path", p],
                       capture_output=True, text=True, timeout=60)
    if r.returncode != 0:
        return {"error": r.stdout.strip() or r.stderr.strip()}
    try:
        data = json.loads(r.stdout)
    except Exception:
        return {"error": "non-JSON response: " + r.stdout[:200]}
    if isinstance(data, dict) and "error" in data:
        return {"error": str(data)}
    return [{"name": e.get("name"), "sha": e.get("sha"),
             "size": e.get("size"), "type": e.get("type")} for e in data]

result = {}
errors = []
for owner, repo, path in DIRS:
    key = f"{owner}/{repo}/{path}"
    entries = contents(owner, repo, path)
    if isinstance(entries, dict) and "error" in entries:
        errors.append((key, entries["error"]))
        result[key] = []
    else:
        result[key] = sorted(entries, key=lambda e: e["name"])
    print(f"{key}: {len(result[key])} entries" + ("  ERROR: " + entries["error"] if isinstance(entries, dict) else ""))

with open(OUT, "w") as f:
    json.dump(result, f, indent=2, sort_keys=True)
print("saved:", OUT)

prev = json.load(open(PREV))
diffs = []
for key in sorted(set(result) | set(prev)):
    a, b = result.get(key), prev.get(key)
    if a != b:
        diffs.append(key)
        sa = {(e["name"]): e for e in (a or [])}
        sb = {(e["name"]): e for e in (b or [])}
        for n in sorted(set(sa) | set(sb)):
            if sa.get(n) != sb.get(n):
                print(f"DIFF {key}/{n}: 1934={sb.get(n)} 1935={sa.get(n)}")
if not diffs:
    print("ALL 6 DIRS IDENTICAL vs 1934 (name/sha/size/type)")
else:
    print("CHANGED DIRS:", diffs)
if errors:
    print("ERRORS:", errors)
    sys.exit(2)
