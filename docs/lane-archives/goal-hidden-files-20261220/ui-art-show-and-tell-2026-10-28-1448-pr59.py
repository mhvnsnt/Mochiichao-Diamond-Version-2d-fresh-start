import json, sys, urllib.request
sys.path.insert(0, "/opt/muse/skills/custom-connector-setup/bin")
from dynamic_credentials import add_surrogate_to_request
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
pr = get(f"/repos/{R}/pulls/59")
files = get(f"/repos/{R}/pulls/59/files?per_page=100")
print(json.dumps({"number": pr["number"], "title": pr["title"], "merged_at": pr.get("merged_at"),
 "additions": pr.get("additions"), "deletions": pr.get("deletions"), "changed_files": pr.get("changed_files"),
 "head": pr["head"]["sha"], "base": pr["base"]["sha"],
 "files": [{"filename": f["filename"], "additions": f["additions"], "deletions": f["deletions"], "status": f["status"]} for f in files]}, indent=1))
