#!/usr/bin/env python3
# Upstream fetch for batch 2977 WALK - worker animw1137 - 2026-12-05 11:37 CST scheduled run (job mochiichao-animation-wiring-continue)
import json, sys, urllib.request
sys.path.insert(0, "/opt/muse/skills/custom-connector-setup/bin")
from dynamic_credentials import add_surrogate_to_request

class NoRedirect(urllib.request.HTTPRedirectHandler):
    def redirect_request(self, *args):
        raise RuntimeError("redirect refused")

def get(path):
    url = "https://api.github.com" + path
    req = urllib.request.Request(url)
    req.add_header("Accept", "application/vnd.github+json")
    req.add_header("X-GitHub-Api-Version", "2022-11-28")
    req.add_header("User-Agent", "Muse-GitHub-Api-2977-animw1137")
    add_surrogate_to_request(req, "custom.github-api", allowed_hosts=["api.github.com"])
    with urllib.request.build_opener(NoRedirect()).open(req, timeout=30) as resp:
        return json.loads(resp.read().decode("utf-8"))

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

dest = "/home/hatch/workspace/goals/mochiichao-fresh-start-repo/hidden_files/wh_batch2977_walk_animw1137_upstream.json"
with open(dest, "w") as f:
    json.dump(out, f, indent=2, sort_keys=True)
total = sum(len(v) for v in out.values())
print(json.dumps({"dirs": len(out), "entries": total, "per_dir": {k: len(v) for k, v in out.items()}}))

u = get("/user")
print(json.dumps({"user_login": u.get("login"), "user_id": u.get("id")}))

for repo in ("mhvnsnt/western-heart", "mhvnsnt/Mochiichao-Diamond-Version-2d-fresh-start"):
    c = get(f"/repos/{repo}/commits/main")
    print(json.dumps({"repo": repo, "main_sha": c["sha"], "date": c["commit"]["committer"]["date"], "message": c["commit"]["message"][:120]}))

prs = get("/repos/mhvnsnt/Mochiichao-Diamond-Version-2d-fresh-start/pulls?per_page=100")
print(json.dumps({"open_prs": len(prs), "numbers": sorted([p["number"] for p in prs]), "titles": {str(p["number"]): p["title"][:80] for p in prs}}))

try:
    b = get("/repos/mhvnsnt/Mochiichao-Diamond-Version-2d-fresh-start/branches/gh-pages")
    print(json.dumps({"gh_pages": "exists", "sha": b["commit"]["sha"]}))
except Exception as e:
    print(json.dumps({"gh_pages": "error", "detail": str(e)[:300]}))

try:
    pg = get("/repos/mhvnsnt/Mochiichao-Diamond-Version-2d-fresh-start/pages")
    print(json.dumps({"pages": "exists", "status": pg.get("status")}))
except Exception as e:
    print(json.dumps({"pages": "error", "detail": str(e)[:300]}))

for p in ("src/lib/titleCardEffects.ts", "docs/title-backgrounds-layer-map.md"):
    f = get(f"/repos/mhvnsnt/Mochiichao-Diamond-Version-2d-fresh-start/contents/{p}")
    print(json.dumps({"path": p, "size": f.get("size"), "sha": f.get("sha")}))
