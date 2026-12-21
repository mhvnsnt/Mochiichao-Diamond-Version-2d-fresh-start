import json, sys
sys.path.insert(0, "/opt/muse/skills/custom-connector-setup/bin")
from dynamic_credentials import add_surrogate_to_request
import urllib.request
class NoRedirect(urllib.request.HTTPRedirectHandler):
    def redirect_request(self, *args): raise RuntimeError("redirect refused")
def get(path):
    req = urllib.request.Request("https://api.github.com"+path)
    req.add_header("Accept","application/vnd.github+json")
    req.add_header("X-GitHub-Api-Version","2022-11-28")
    req.add_header("User-Agent","Muse-GitHub-Api")
    add_surrogate_to_request(req, "custom.github-api", allowed_hosts=["api.github.com"])
    with urllib.request.build_opener(NoRedirect()).open(req, timeout=30) as r:
        return json.loads(r.read().decode())
R = "mhvnsnt/Mochiichao-Diamond-Version-2d-fresh-start"
repo = get(f"/repos/{R}")
main = get(f"/repos/{R}/branches/main")
commits = get(f"/repos/{R}/commits?sha=main&per_page=5")
pulls_open = get(f"/repos/{R}/pulls?state=open&per_page=100")
pulls_closed = get(f"/repos/{R}/pulls?state=closed&per_page=5")
out = {"main": main["commit"]["sha"], "main_commit_date": main["commit"]["commit"]["committer"]["date"],
 "repo_private": repo["private"], "repo_fork": repo["fork"],
 "recent_commits": [[c["sha"], c["commit"]["committer"]["date"], c["commit"]["message"].splitlines()[0]] for c in commits],
 "open_prs": [[p["number"], p["title"], p["head"]["sha"]] for p in pulls_open],
 "closed_recent": [[p["number"], p.get("merged_at"), p["title"]] for p in pulls_closed]}
print(json.dumps(out, indent=1))
json.dump(out, open("/home/hatch/workspace/goals/mochiichao-fresh-start-repo/hidden_files/sprite-art-check-20261101-1616cst.json","w"), indent=1)
