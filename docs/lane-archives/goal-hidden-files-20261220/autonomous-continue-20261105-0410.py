import json, sys, urllib.request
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
main = get(f"/repos/{repo}/commits/main")
prs = get(f"/repos/{repo}/pulls?state=open&per_page=100")
print("MAIN", main["sha"][:7], main["commit"]["committer"]["date"], main["commit"]["message"].split("\n")[0])
print("OPEN_PRS", len(prs))
for p in prs:
    print(" PR", p["number"], p["title"][:90], "| head:", p["head"]["ref"], "| mergeable:", p.get("mergeable_state"))
json.dump({"main_sha": main["sha"], "main_date": main["commit"]["committer"]["date"],
           "main_msg": main["commit"]["message"].split("\n")[0],
           "open_prs": [{"number": p["number"], "title": p["title"], "head": p["head"]["ref"], "mergeable_state": p.get("mergeable_state")} for p in prs]},
          open("/home/hatch/workspace/goals/mochiichao-fresh-start-repo/hidden_files/autonomous-continue-20261105-0410.json","w"), indent=1)
