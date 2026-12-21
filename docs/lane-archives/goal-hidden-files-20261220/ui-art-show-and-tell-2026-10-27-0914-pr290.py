import json, sys
sys.path.insert(0, "/opt/muse/skills/custom-connector-setup/bin")
from dynamic_credentials import add_surrogate_to_request
import urllib.request
class NoRedirect(urllib.request.HTTPRedirectHandler):
    def redirect_request(self, *args): raise RuntimeError("redirect refused")
def get(path):
    req = urllib.request.Request("https://api.github.com"+path)
    req.add_header("Accept", "application/vnd.github+json")
    req.add_header("X-GitHub-Api-Version", "2022-11-28")
    req.add_header("User-Agent", "Muse-GitHub-Api")
    add_surrogate_to_request(req, "custom.github-api", allowed_hosts=["api.github.com"])
    with urllib.request.build_opener(NoRedirect()).open(req, timeout=30) as r:
        return json.loads(r.read().decode())
R = "mhvnsnt/Mochiichao-Diamond-Version-2d-fresh-start"
pr = get(f"/repos/{R}/pulls/290")
print("TITLE:", pr["title"])
print("BODY:", (pr.get("body") or "")[:1000])
print("BASE:", pr["base"]["ref"], "HEADBRANCH:", pr["head"]["ref"])
files = get(f"/repos/{R}/pulls/290/files?per_page=100")
for f in files:
    print("FILE:", f["filename"], f["status"], "+" + str(f["additions"]), "-" + str(f["deletions"]))
