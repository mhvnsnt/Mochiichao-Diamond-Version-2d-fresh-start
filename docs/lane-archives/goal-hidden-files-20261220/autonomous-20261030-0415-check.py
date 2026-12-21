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
out = {}
main = get("/repos/mhvnsnt/Mochiichao-Diamond-Version-2d-fresh-start/branches/main")
out["main"] = {"sha": main["commit"]["sha"], "msg": main["commit"]["commit"]["message"][:160], "date": main["commit"]["commit"]["committer"]["date"]}
print("main", out["main"])
try:
    gp = get("/repos/mhvnsnt/Mochiichao-Diamond-Version-2d-fresh-start/branches/gh-pages")
    out["gh_pages"] = {"sha": gp["commit"]["sha"], "msg": gp["commit"]["commit"]["message"][:160], "date": gp["commit"]["commit"]["committer"]["date"]}
    print("gh-pages", out["gh_pages"])
except Exception as e:
    out["gh_pages_error"] = str(e); print("gh-pages error", e)
prs = get("/repos/mhvnsnt/Mochiichao-Diamond-Version-2d-fresh-start/pulls?state=open&per_page=100")
out["open_prs"] = [{"number": p["number"], "title": p["title"][:120], "head": p["head"]["ref"]} for p in prs]
print("open_prs", len(prs), [p["number"] for p in prs])
commits = get("/repos/mhvnsnt/Mochiichao-Diamond-Version-2d-fresh-start/commits?sha=main&per_page=5")
out["recent_commits"] = [{"sha": c["sha"][:12], "msg": c["commit"]["message"][:120], "date": c["commit"]["committer"]["date"]} for c in commits]
for c in out["recent_commits"]: print("commit", c)
json.dump(out, open("/home/hatch/workspace/goals/mochiichao-fresh-start-repo/hidden_files/autonomous-20261030-0415.json","w"), indent=1)
print("written autonomous-20261030-0415.json")
