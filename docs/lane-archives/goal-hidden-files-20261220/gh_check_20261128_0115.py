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
REPO = "mhvnsnt/Mochiichao-Diamond-Version-2d-fresh-start"
repo = get(f"/repos/{REPO}")
print(json.dumps({"repo": REPO, "private": repo.get("private"), "fork": repo.get("fork"), "default_branch": repo.get("default_branch"), "pushed_at": repo.get("pushed_at")}))
c = get(f"/repos/{REPO}/commits/main")
print(json.dumps({"main_sha": c["sha"], "date": c["commit"]["committer"]["date"], "message": c["commit"]["message"][:160]}))
prs = get(f"/repos/{REPO}/pulls?state=open&per_page=100")
print(json.dumps({"open_pr_count": len(prs), "open_pr_numbers": sorted([p["number"] for p in prs])}))
# pages
try:
    pg = get(f"/repos/{REPO}/pages")
    print(json.dumps({"pages": pg}))
except Exception as e:
    print(json.dumps({"pages_error": str(e)[:200]}))
