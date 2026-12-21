#!/usr/bin/env python3
# Parent GitHub check - 2026-12-05 09:15 CST autonomous-continue run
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
    req.add_header("User-Agent", "Muse-GitHub-Api-parent-0915")
    add_surrogate_to_request(req, "custom.github-api", allowed_hosts=["api.github.com"])
    with urllib.request.build_opener(NoRedirect()).open(req, timeout=30) as resp:
        return json.loads(resp.read().decode("utf-8"))

u = get("/user")
print(json.dumps({"user_login": u.get("login"), "user_id": u.get("id")}))

r = get("/repos/mhvnsnt/Mochiichao-Diamond-Version-2d-fresh-start")
print(json.dumps({"repo": "mhvnsnt/Mochiichao-Diamond-Version-2d-fresh-start", "private": r.get("private"), "fork": r.get("fork"), "visibility": r.get("visibility")}))

for repo in ("mhvnsnt/western-heart", "mhvnsnt/Mochiichao-Diamond-Version-2d-fresh-start"):
    c = get(f"/repos/{repo}/commits/main")
    print(json.dumps({"repo": repo, "main_sha": c["sha"], "date": c["commit"]["committer"]["date"], "message": c["commit"]["message"][:120]}))

prs = get("/repos/mhvnsnt/Mochiichao-Diamond-Version-2d-fresh-start/pulls?per_page=100")
print(json.dumps({"open_prs": len(prs), "numbers": sorted([p["number"] for p in prs])}))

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
