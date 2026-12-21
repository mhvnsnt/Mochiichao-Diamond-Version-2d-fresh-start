#!/usr/bin/env python3
"""Worker run0407 fresh upstream fetch for batch 2873 WALK.
Uses dynamic_credentials add_surrogate_to_request, custom.github-api,
api.github.com only, redirects disabled."""
import json, sys, urllib.request, urllib.error
sys.path.insert(0, "/opt/muse/skills/custom-connector-setup/bin")
from dynamic_credentials import add_surrogate_to_request

class NoRedirect(urllib.request.HTTPRedirectHandler):
    def redirect_request(self, *args):
        raise RuntimeError("redirect refused, verify the endpoint")

def get(path):
    url = "https://api.github.com" + path
    req = urllib.request.Request(url)
    req.add_header("Accept", "application/vnd.github+json")
    req.add_header("X-GitHub-Api-Version", "2022-11-28")
    req.add_header("User-Agent", "Muse-GitHub-Api")
    add_surrogate_to_request(req, "custom.github-api", allowed_hosts=["api.github.com"])
    with urllib.request.build_opener(NoRedirect()).open(req, timeout=30) as resp:
        return json.loads(resp.read().decode("utf-8"))

def get_status(path):
    url = "https://api.github.com" + path
    req = urllib.request.Request(url)
    req.add_header("Accept", "application/vnd.github+json")
    req.add_header("X-GitHub-Api-Version", "2022-11-28")
    req.add_header("User-Agent", "Muse-GitHub-Api")
    add_surrogate_to_request(req, "custom.github-api", allowed_hosts=["api.github.com"])
    try:
        with urllib.request.build_opener(NoRedirect()).open(req, timeout=30) as resp:
            return resp.status, json.loads(resp.read().decode("utf-8"))
    except urllib.error.HTTPError as e:
        return e.code, {"error": e.code}

DIRS = [
    ("mhvnsnt/AshLane-prototype", "public/motion/ual"),
    ("mhvnsnt/cape-jones", "3d-assets/animation/mocap-cmu"),
    ("mhvnsnt/cape-jones", "3d-assets/animation/mocap-sit"),
    ("mhvnsnt/western-heart", "anims/show/cape-jones"),
    ("mhvnsnt/western-heart", "assets/free-pull-1/cmu-mocap/fighting"),
    ("mhvnsnt/western-heart", "game/assets/anim/oss/community"),
]
out = {}
for repo, path in DIRS:
    key = f"{repo}/{path}"
    items = get(f"/repos/{repo}/contents/{path}")
    if isinstance(items, dict):
        print(json.dumps({"error": "not a dir listing", "key": key})); sys.exit(1)
    out[key] = [{"name": i["name"], "sha": i["sha"], "size": i["size"], "type": i["type"]} for i in items]

dest = "/home/hatch/workspace/goals/mochiichao-fresh-start-repo/hidden_files/wh_batch2873_run0407_worker_upstream.json"
with open(dest, "w") as f:
    json.dump(out, f, indent=2, sort_keys=True)
total = sum(len(v) for v in out.values())
print(json.dumps({"dirs": len(out), "entries": total, "per_dir": {k: len(v) for k, v in out.items()}}))

for repo in ("mhvnsnt/western-heart", "mhvnsnt/Mochiichao-Diamond-Version-2d-fresh-start"):
    c = get(f"/repos/{repo}/commits/main")
    print(json.dumps({"repo": repo, "main_sha": c["sha"], "date": c["commit"]["committer"]["date"], "message": c["commit"]["message"][:100]}))

prs = get("/repos/mhvnsnt/Mochiichao-Diamond-Version-2d-fresh-start/pulls?per_page=100")
print(json.dumps({"open_prs": len(prs), "numbers": sorted([p["number"] for p in prs]),
                  "titles": {str(p["number"]): p["title"][:80] for p in prs}}))

code, _ = get_status("/repos/mhvnsnt/Mochiichao-Diamond-Version-2d-fresh-start/branches/gh-pages")
print(json.dumps({"gh_pages_status": code}))

for path in ("src/lib/titleCardEffects.ts", "docs/title-backgrounds-layer-map.md"):
    code, body = get_status(f"/repos/mhvnsnt/Mochiichao-Diamond-Version-2d-fresh-start/contents/{path}")
    info = {"path": path, "status": code}
    if code == 200 and isinstance(body, dict):
        info["sha"] = body.get("sha"); info["size"] = body.get("size")
    print(json.dumps(info))
