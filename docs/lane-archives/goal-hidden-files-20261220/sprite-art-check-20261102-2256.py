import json, sys, urllib.request, urllib.error
sys.path.insert(0, "/opt/muse/skills/custom-connector-setup/bin")
from dynamic_credentials import add_surrogate_to_request
class NoRedirect(urllib.request.HTTPRedirectHandler):
    def redirect_request(self, *args):
        raise RuntimeError("redirect refused")
def get(path):
    req = urllib.request.Request("https://api.github.com" + path)
    req.add_header("Accept", "application/vnd.github+json")
    req.add_header("X-GitHub-Api-Version", "2022-11-28")
    req.add_header("User-Agent", "Muse-GitHub-Api")
    add_surrogate_to_request(req, "custom.github-api", allowed_hosts=["api.github.com"])
    try:
        with urllib.request.build_opener(NoRedirect()).open(req, timeout=30) as r:
            return json.loads(r.read().decode())
    except urllib.error.HTTPError as e:
        return {"_http_error": e.code}
repo = "mhvnsnt/Mochiichao-Diamond-Version-2d-fresh-start"
commits = get(f"/repos/{repo}/commits?sha=main&per_page=5")
prs = get(f"/repos/{repo}/pulls?state=open&per_page=20")
out = {
  "main": commits[0]["sha"] if isinstance(commits, list) and commits else None,
  "main_commit_date": commits[0]["commit"]["committer"]["date"] if isinstance(commits, list) and commits else None,
  "main_message": commits[0]["commit"]["message"][:200] if isinstance(commits, list) and commits else None,
  "recent_commits": [[c["sha"][:8], c["commit"]["committer"]["date"], c["commit"]["message"][:120]] for c in commits] if isinstance(commits, list) else commits,
  "open_prs": [[p["number"], p["title"][:120]] for p in prs] if isinstance(prs, list) else prs,
  "run": "2026-11-02 22:56 CST",
}
json.dump(out, open("/home/hatch/workspace/goals/mochiichao-fresh-start-repo/hidden_files/sprite-art-check-20261102-2256.json", "w"), indent=2)
print(json.dumps(out, indent=2))
