#!/usr/bin/env python3
"""Sprite Art lane snapshot check — 2026-11-13 19:26 CST run (regenerated after tmp wipe)."""
import json, subprocess, sys

HELPER = "/home/hatch/workspace/custom-connectors/custom.github-api/bin/github_api.py"
REPO = "mhvnsnt/Mochiichao-Diamond-Version-2d-fresh-start"
BASE = f"/repos/{REPO}"

def gh(path):
    r = subprocess.run([sys.executable, HELPER, "read", "--path", path],
                       capture_output=True, text=True, timeout=90)
    if r.returncode != 0:
        raise RuntimeError(f"GET {path} failed: {r.stdout} {r.stderr}")
    return json.loads(r.stdout)

out = {}
main = gh(f"{BASE}/commits/main")
out["main_head"] = main["sha"]
out["main_message"] = main["commit"]["message"].split("\n")[0]
out["main_date"] = main["commit"]["committer"]["date"]
commits = gh(f"{BASE}/commits?per_page=5&sha=main")
out["recent_commits"] = [{"sha": c["sha"][:12], "date": c["commit"]["committer"]["date"],
                          "msg": c["commit"]["message"].split("\n")[0]} for c in commits]
pulls = gh(f"{BASE}/pulls?state=open&per_page=100")
out["open_pulls"] = [{"number": p["number"], "title": p["title"],
                      "created": p["created_at"]} for p in pulls]
out["open_pulls_count"] = len(pulls)
tree = gh(f"{BASE}/git/trees/main?recursive=1")
items = tree.get("tree", [])
out["tree_count"] = len(items)
out["tree_truncated"] = tree.get("truncated", False)
sprite_paths = [i for i in items if any(s in i["path"] for s in
    ("sprites-2d", "sprites-bake", "sprite-art", "sprites/", "sprite_stack", "shadowLayer"))]
out["sprite_paths_count"] = len(sprite_paths)
print(json.dumps(out, indent=2))
