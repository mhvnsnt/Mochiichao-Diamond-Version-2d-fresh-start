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
repo = "mhvnsnt/Mochiichao-Diamond-Version-2d-fresh-start"
head = get(f"/repos/{repo}/commits?per_page=1&sha=main")[0]
print("MAIN HEAD:", head["sha"], head["commit"]["committer"]["date"], head["commit"]["message"].splitlines()[0])
prs = get(f"/repos/{repo}/pulls?state=open&per_page=100")
print("OPEN PRS:", len(prs), sorted(p["number"] for p in prs))
for p in sorted(prs, key=lambda x: x["number"]):
    print(" PR", p["number"], p["title"][:80], "mergeable_state=", p.get("mergeable_state"))
