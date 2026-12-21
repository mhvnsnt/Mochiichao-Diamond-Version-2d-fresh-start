import json, sys, urllib.request
sys.path.insert(0, "/opt/muse/skills/custom-connector-setup/bin")
from dynamic_credentials import add_surrogate_to_request
class NoRedirect(urllib.request.HTTPRedirectHandler):
    def redirect_request(self, *args): raise RuntimeError("redirect refused")
def get(path):
    req = urllib.request.Request("https://api.github.com" + path)
    req.add_header("Accept", "application/vnd.github+json"); req.add_header("X-GitHub-Api-Version", "2022-11-28"); req.add_header("User-Agent", "Muse-GitHub-Api")
    add_surrogate_to_request(req, "custom.github-api", allowed_hosts=["api.github.com"])
    with urllib.request.build_opener(NoRedirect()).open(req, timeout=30) as resp:
        return json.loads(resp.read().decode("utf-8"))
R = "mhvnsnt/Mochiichao-Diamond-Version-2d-fresh-start"
commits = get(f"/repos/{R}/commits?sha=main&per_page=6")
for c in commits:
    print(c["sha"][:8], c["commit"]["committer"]["date"], c["commit"]["message"].split("\n")[0][:160])
prs = get(f"/repos/{R}/pulls?state=closed&per_page=10&sort=updated&direction=desc")
print("--- recently updated closed PRs ---")
for p in prs:
    print(p["number"], p.get("merged_at"), p.get("state"), (p["title"] or "")[:120])
