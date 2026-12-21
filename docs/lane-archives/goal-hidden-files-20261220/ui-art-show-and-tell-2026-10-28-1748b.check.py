import json, sys, urllib.request, urllib.error
sys.path.insert(0, "/opt/muse/skills/custom-connector-setup/bin")
from dynamic_credentials import add_surrogate_to_request
class NoRedirect(urllib.request.HTTPRedirectHandler):
    def redirect_request(self, *args): raise RuntimeError("redirect refused")
def get(path):
    req = urllib.request.Request("https://api.github.com"+path)
    req.add_header("Accept","application/vnd.github+json"); req.add_header("X-GitHub-Api-Version","2022-11-28"); req.add_header("User-Agent","Muse-GitHub-Api")
    add_surrogate_to_request(req, "custom.github-api", allowed_hosts=["api.github.com"])
    try:
        with urllib.request.build_opener(NoRedirect()).open(req, timeout=30) as r:
            return json.loads(r.read().decode())
    except urllib.error.HTTPError as e:
        return {"_error": e.code, "body": e.read().decode("utf-8", errors="replace")[:400]}
R = "mhvnsnt/Mochiichao-Diamond-Version-2d-fresh-start"
main = get(f"/repos/{R}/branches/main")
print("MAIN", main.get("commit",{}).get("sha","")[:8], main.get("commit",{}).get("commit",{}).get("message","")[:120])
ghp = get(f"/repos/{R}/branches/gh-pages")
print("GHPAGES", ghp.get("commit",{}).get("sha","")[:8], ghp.get("commit",{}).get("commit",{}).get("message","")[:120])
# recently closed PRs (merged or closed since #88)
closed = get(f"/repos/{R}/pulls?state=closed&per_page=20&sort=updated&direction=desc")
for p in closed:
    print("CLOSED", p["number"], p.get("merged_at"), (p.get("title") or "")[:120])
# recent commits on main
commits = get(f"/repos/{R}/commits?sha=main&per_page=10")
for c in commits:
    print("COMMIT", (c.get("sha") or "")[:8], (c.get("commit",{}).get("message","")[:120]))
