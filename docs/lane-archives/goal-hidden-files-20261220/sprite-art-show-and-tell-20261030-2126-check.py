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
            return r.status, json.loads(r.read().decode())
    except urllib.error.HTTPError as e:
        return e.code, {"error": e.read().decode()[:500]}
REPO = "mhvnsnt/Mochiichao-Diamond-Version-2d-fresh-start"
s, main = get(f"/repos/{REPO}/branches/main")
print("MAIN", s, main.get("commit",{}).get("sha"))
s, prs = get(f"/repos/{REPO}/pulls?state=open&per_page=100")
if isinstance(prs, list):
    print("OPEN", [(p["number"], p["title"], p["head"]["sha"][:8]) for p in prs])
else:
    print("OPEN_ERR", prs)
s, prs = get(f"/repos/{REPO}/pulls?state=closed&per_page=10&sort=updated&direction=desc")
if isinstance(prs, list):
    print("CLOSED", [(p["number"], p["title"], p.get("merged_at")) for p in prs])
else:
    print("CLOSED_ERR", prs)
s, tree = get(f"/repos/{REPO}/git/trees/main?recursive=1")
if isinstance(tree, dict) and "tree" in tree:
    sp = [t["path"] for t in tree["tree"] if t["path"].startswith("src/assets/sprites-2d/")]
    print("TREE", len(tree["tree"]), "sprites-2d", len(sp))
else:
    print("TREE_ERR", tree)
