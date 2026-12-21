import json, sys
sys.path.insert(0, "/opt/muse/skills/custom-connector-setup/bin")
from dynamic_credentials import add_surrogate_to_request
import urllib.request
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
R = "mhvnsnt/Mochiichao-Diamond-Version-2d-fresh-start"
main = get(f"/repos/{R}/branches/main")
pulls = get(f"/repos/{R}/pulls?state=open&per_page=100")
out = {
    "main_sha": main["commit"]["sha"],
    "main_msg": main["commit"]["commit"]["message"].splitlines()[0][:160],
    "main_date": main["commit"]["commit"]["committer"]["date"],
    "open_pr_count": len(pulls),
    "open_prs": [p["number"] for p in pulls],
}
print(json.dumps(out, indent=1))
json.dump(out, open("/home/hatch/workspace/goals/mochiichao-fresh-start-repo/hidden_files/sprite-art-show-and-tell-2026-10-27-1706.json", "w"), indent=1)
commits = get(f"/repos/{R}/commits?sha=main&per_page=5")
print("COMMITS:" + json.dumps([{"sha": c["sha"][:8], "date": c["commit"]["committer"]["date"], "msg": c["commit"]["message"].splitlines()[0][:120]} for c in commits]))
closed = get(f"/repos/{R}/pulls?state=closed&per_page=10&sort=updated&direction=desc")
print("CLOSED:" + json.dumps([{"number": p["number"], "title": p["title"], "merged_at": p.get("merged_at")} for p in closed]))
