import json, sys, urllib.request, urllib.error
sys.path.insert(0, "/opt/muse/skills/custom-connector-setup/bin")
from dynamic_credentials import add_surrogate_to_request
class NoRedirect(urllib.request.HTTPRedirectHandler):
    def redirect_request(self, *args): raise RuntimeError("redirect refused")
def get(path):
    req = urllib.request.Request("https://api.github.com"+path)
    req.add_header("Accept","application/vnd.github+json"); req.add_header("X-GitHub-Api-Version","2022-11-28"); req.add_header("User-Agent","Muse-GitHub-Api")
    add_surrogate_to_request(req, "custom.github-api", allowed_hosts=["api.github.com"])
    with urllib.request.build_opener(NoRedirect()).open(req, timeout=30) as r:
        return json.loads(r.read().decode())
repo = get("/repos/mhvnsnt/Mochiichao-Diamond-Version-2d-fresh-start")
print("repo private:", repo.get("private"), "fork:", repo.get("fork"), "has_pages:", repo.get("has_pages"))
branch = get("/repos/mhvnsnt/Mochiichao-Diamond-Version-2d-fresh-start/branches/main")
head = branch["commit"]["sha"]
print("main head:", head)
print("main head commit date:", branch["commit"]["commit"]["committer"]["date"])
prs = get("/repos/mhvnsnt/Mochiichao-Diamond-Version-2d-fresh-start/pulls?state=open&per_page=100")
print("open PRs:", len(prs), sorted([p["number"] for p in prs]))
for p in sorted(prs, key=lambda x: -x["number"])[:3]:
    print("  PR", p["number"], p["title"][:90], "updated", p["updated_at"])
out = {"main_head": head, "private": repo.get("private"), "fork": repo.get("fork"),
       "has_pages": repo.get("has_pages"), "open_prs": sorted([p["number"] for p in prs])}
json.dump(out, open("/home/hatch/workspace/goals/mochiichao-fresh-start-repo/hidden_files/autonomous-continue-20261106-0920.json","w"), indent=1)
print("written")
