import json, sys, urllib.request, urllib.error
sys.path.insert(0, "/opt/muse/skills/custom-connector-setup/bin")
from dynamic_credentials import add_surrogate_to_request
class NoRedirect(urllib.request.HTTPRedirectHandler):
    def redirect_request(self, *args): raise RuntimeError("redirect refused")
def get(path):
    req = urllib.request.Request("https://api.github.com" + path)
    req.add_header("Accept", "application/vnd.github+json")
    req.add_header("X-GitHub-Api-Version", "2022-11-28")
    req.add_header("User-Agent", "Muse-GitHub-Api")
    add_surrogate_to_request(req, "custom.github-api", allowed_hosts=["api.github.com"])
    with urllib.request.build_opener(NoRedirect()).open(req, timeout=30) as r:
        return json.loads(r.read().decode())
branch = get("/repos/mhvnsnt/Mochiichao-Diamond-Version-2d-fresh-start/branches/main")
print("head sha", branch["commit"]["sha"][:8], branch["commit"]["commit"]["message"][:80])
print("head date", branch["commit"]["commit"]["committer"]["date"])
prs = get("/repos/mhvnsnt/Mochiichao-Diamond-Version-2d-fresh-start/pulls?state=open&per_page=100")
print("open PRs", len(prs), sorted(p["number"] for p in prs))
try:
    pages = get("/repos/mhvnsnt/Mochiichao-Diamond-Version-2d-fresh-start/pages")
    print("pages", pages)
except urllib.error.HTTPError as e:
    print("pages API", e.code, "(not enabled, same as before)")
