#!/usr/bin/env python3
"""UI Art lane snapshot check — mirrors ui-art-check-20261113-2058.json."""
import json, subprocess, sys

HELPER = "/home/hatch/workspace/custom-connectors/custom.github-api/bin/github_api.py"
REPO = "mhvnsnt/Mochiichao-Diamond-Version-2d-fresh-start"
BASE = f"/repos/{REPO}"
KEYFILES = {
    "lockedV32Menu.ts": "src/lib/lockedV32Menu.ts",
    "fonts.ts": "src/lib/fonts.ts",
    "dayNight.ts": "src/lib/dayNight.ts",
    "dayNightMenuVariants.ts": "src/lib/dayNightMenuVariants.ts",
    "titleScreenPresets.ts": "src/lib/titleScreenPresets.ts",
    "menuSkins.ts": "src/lib/menuSkins.ts",
    "menuEditorExport.ts": "src/lib/menuEditorExport.ts",
}

def gh(path):
    r = subprocess.run([sys.executable, HELPER, "read", "--path", path],
                       capture_output=True, text=True, timeout=60)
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
for n in (137, 151):
    p = gh(f"{BASE}/pulls/{n}")
    out[f"pr{n}"] = {"state": p["state"], "merged": p.get("merged", False),
                     "merged_at": p.get("merged_at"), "title": p["title"]}
tree = gh(f"{BASE}/git/trees/main?recursive=1")
items = tree.get("tree", [])
out["tree_count"] = len(items)
out["tree_blobs"] = sum(1 for i in items if i["type"] == "blob")
out["tree_truncated"] = tree.get("truncated", False)
out["ui_paths_count"] = sum(1 for i in items if any(s in i["path"] for s in
    ("menu", "Menu", "title", "Title", "font", "Font", "skin", "Skin", "dayNight", "preset", "Preset")))
kf = {}
for name, path in KEYFILES.items():
    match = [i for i in items if i["path"] == path]
    if match:
        kf[name] = {"found": True, "path": path, "sha": match[0]["sha"], "size": match[0].get("size")}
    else:
        kf[name] = {"found": False, "path": path}
out["keyfiles"] = kf
print(json.dumps(out, indent=2))
