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
        return {"error": e.code, "body": e.read().decode()[:500]}
R="mhvnsnt/Mochiichao-Diamond-Version-2d-fresh-start"
pages=get(f"/repos/{R}/pages")
print("PAGES ENDPOINT:", json.dumps(pages)[:800])
branches=get(f"/repos/{R}/branches?per_page=100")
if isinstance(branches, list):
    names=[b["name"] for b in branches]
    print("BRANCH COUNT (first 100):", len(names))
    print("gh-pages present:", "gh-pages" in names)
    print("sample branches:", names[:10])
else:
    print("BRANCHES error:", branches)
