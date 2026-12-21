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
for repo in ("mhvnsnt/western-heart", "mhvnsnt/Mochiichao-Diamond-Version-2d-fresh-start"):
    c = get(f"/repos/{repo}/commits/main")
    print(json.dumps({"repo": repo, "main_sha": c["sha"], "date": c["commit"]["committer"]["date"], "message": c["commit"]["message"][:100]}))
prs = get("/repos/mhvnsnt/Mochiichao-Diamond-Version-2d-fresh-start/pulls?state=open&per_page=100")
print(json.dumps({"open_pr_count": len(prs), "numbers": sorted([p["number"] for p in prs])}))
for n in (428, 429):
    p = get(f"/repos/mhvnsnt/Mochiichao-Diamond-Version-2d-fresh-start/pulls/{n}")
    print(json.dumps({"pr": n, "state": p["state"], "title": p["title"][:80], "mergeable_state": p.get("mergeable_state"), "mergeable": p.get("mergeable"), "head": p["head"]["ref"], "base": p["base"]["ref"]}))
