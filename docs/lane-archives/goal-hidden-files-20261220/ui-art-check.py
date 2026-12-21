#!/usr/bin/env python3
"""UI Art show-and-tell check: read-only GitHub API snapshot of the
canonical repo (mhvnsnt/Mochiichao-Diamond-Version-2d-fresh-start).
Outputs JSON to stdout. Compares against a previous JSON file if given.
Usage: python3 ui-art-check.py [prev_json_path]"""
import json, subprocess, sys

HELPER = "/home/hatch/workspace/custom-connectors/custom.github-api/bin/github_api.py"
REPO = "mhvnsnt/Mochiichao-Diamond-Version-2d-fresh-start"
BASE = f"/repos/{REPO}"

KEYFILES = [
    "lockedV32Menu.ts",
    "fonts.ts",
    "dayNight.ts",
    "dayNightMenuVariants.ts",
    "titleScreenPresets.ts",
    "menuSkins.ts",
    "menuEditorExport.ts",
]

def gh(path):
    r = subprocess.run(
        ["python3", HELPER, "read", "--path", path],
        capture_output=True, text=True, timeout=120,
    )
    if r.returncode != 0:
        raise RuntimeError(f"GET {path} failed: {r.stdout.strip()} {r.stderr.strip()}")
    return json.loads(r.stdout)

def main():
    out = {}
    branch = gh(f"{BASE}/branches/main")
    out["main_head"] = branch["commit"]["sha"]
    out["main_message"] = branch["commit"]["commit"]["message"].split("\n")[0]
    out["main_date"] = branch["commit"]["commit"]["committer"]["date"]
    commits = gh(f"{BASE}/commits?per_page=5&sha=main")
    out["recent_commits"] = [
        {"sha": c["sha"][:12], "date": c["commit"]["committer"]["date"],
         "msg": c["commit"]["message"].split("\n")[0][:100]}
        for c in commits
    ]
    pulls = gh(f"{BASE}/pulls?state=open&per_page=100")
    out["open_pulls"] = sorted(
        [{"number": p["number"], "title": p["title"][:80], "created": p["created_at"]}
         for p in pulls],
        key=lambda p: p["number"],
    )
    out["open_pulls_count"] = len(pulls)
    for n in (137, 151):
        pr = gh(f"{BASE}/pulls/{n}")
        out[f"pr{n}"] = {
            "state": pr["state"], "merged": bool(pr.get("merged_at")),
            "merged_at": pr.get("merged_at"), "title": pr["title"][:100],
        }
    tree = gh(f"{BASE}/git/trees/main?recursive=1")
    entries = tree.get("tree", [])
    out["tree_count"] = len(entries)
    out["tree_blobs"] = sum(1 for e in entries if e["type"] == "blob")
    out["tree_truncated"] = tree.get("truncated", False)
    ui_paths = [e["path"] for e in entries
                if any(seg in e["path"].lower() for seg in
                       ("menu", "title", "skin", "font", "daynight", "preset", "ui/"))]
    out["ui_paths_count"] = len(ui_paths)
    keyfiles = {}
    for name in KEYFILES:
        hits = [e for e in entries if e["path"].endswith("/" + name) or e["path"] == name]
        if not hits:
            keyfiles[name] = {"found": False}
            continue
        e = hits[0]
        keyfiles[name] = {"found": True, "path": e["path"], "sha": e["sha"],
                          "size": e.get("size")}
    out["keyfiles"] = keyfiles
    print(json.dumps(out, indent=2))
    if len(sys.argv) > 1:
        with open(sys.argv[1]) as f:
            prev = json.load(f)
        diffs = []
        for k in out:
            if prev.get(k) != out[k]:
                diffs.append(k)
        print("\nDIFF vs prev:", json.dumps(diffs), file=sys.stderr)

if __name__ == "__main__":
    main()
