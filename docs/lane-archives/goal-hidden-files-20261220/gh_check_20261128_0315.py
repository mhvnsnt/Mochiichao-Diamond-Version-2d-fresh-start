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
    req.add_header("User-Agent", "Muse-GitHub-Api")
    add_surrogate_to_request(req, "custom.github-api", allowed_hosts=["api.github.com"])
    with urllib.request.build_opener(NoRedirect()).open(req, timeout=30) as resp:
        return json.loads(resp.read().decode("utf-8"))
me = get("/user")
print(json.dumps({"login": me.get("login"), "id": me.get("id")}))
for REPO in ["mhvnsnt/Mochiichao-Diamond-Version-2d-fresh-start", "mhvnsnt/western-heart"]:
    try:
        repo = get(f"/repos/{REPO}")
        c = get(f"/repos/{REPO}/commits/main")
        print(json.dumps({"repo": REPO, "private": repo.get("private"), "fork": repo.get("fork"), "has_pages": repo.get("has_pages"), "main_sha": c["sha"], "date": c["commit"]["committer"]["date"], "message": c["commit"]["message"][:160]}))
    except Exception as e:
        print(json.dumps({"repo": REPO, "error": str(e)[:200]}))
REPO = "mhvnsnt/Mochiichao-Diamond-Version-2d-fresh-start"
prs = get(f"/repos/{REPO}/pulls?state=open&per_page=100")
print(json.dumps({"open_pr_count": len(prs), "open_pr_numbers": sorted([p["number"] for p in prs])}))
for p in sorted(prs, key=lambda x: x["number"]):
    if p["number"] in (428, 429):
        print(json.dumps({"pr": p["number"], "title": p["title"][:120], "state": p["state"], "updated_at": p["updated_at"]}))
try:
    pg = get(f"/repos/{REPO}/pages")
    print(json.dumps({"pages": pg}))
except Exception as e:
    print(json.dumps({"pages_error": str(e)[:200]}))
for path in ["src/lib/titleCardEffects.ts", "docs/title-backgrounds-layer-map.md"]:
    try:
        f = get(f"/repos/{REPO}/contents/{path}?ref=main")
        print(json.dumps({"file": path, "size": f.get("size"), "sha": f.get("sha")}))
    except Exception as e:
        print(json.dumps({"file": path, "error": str(e)[:200]}))
