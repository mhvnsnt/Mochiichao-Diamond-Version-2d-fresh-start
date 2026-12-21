import json, sys
sys.path.insert(0, "/opt/muse/skills/custom-connector-setup/bin")
from dynamic_credentials import add_surrogate_to_request
import urllib.request
class NoRedirect(urllib.request.HTTPRedirectHandler):
    def redirect_request(self, *args): raise RuntimeError("redirect refused")
def get(path):
    req = urllib.request.Request("https://api.github.com"+path)
    req.add_header("Accept","application/vnd.github+json"); req.add_header("X-GitHub-Api-Version","2022-11-28"); req.add_header("User-Agent","Muse-GitHub-Api")
    add_surrogate_to_request(req, "custom.github-api", allowed_hosts=["api.github.com"])
    with urllib.request.build_opener(NoRedirect()).open(req, timeout=30) as r:
        return json.loads(r.read().decode())
repo = "mhvnsnt/Mochiichao-Diamond-Version-2d-fresh-start"
pr = get(f"/repos/{repo}/pulls/312")
files = get(f"/repos/{repo}/pulls/312/files?per_page=100")
print("PR", pr["number"], "|", pr["title"])
print("state:", pr["state"], "| draft:", pr.get("draft"), "| mergeable_state:", pr.get("mergeable_state"), "| merged:", pr.get("merged"))
print("head:", pr["head"]["ref"], pr["head"]["sha"][:7], "| base:", pr["base"]["ref"])
print("created:", pr["created_at"], "| updated:", pr["updated_at"])
print("files:", len(files))
for f in files:
    print(" ", f["status"], f["filename"], f"+{f['additions']}/-{f['deletions']}")
print("body:", (pr.get("body") or "")[:600])
