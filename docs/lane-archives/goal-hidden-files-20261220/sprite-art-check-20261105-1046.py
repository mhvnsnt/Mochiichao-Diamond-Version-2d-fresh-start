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
        return {"_error": e.code, "body": e.read().decode("utf-8", errors="replace")[:500]}
R = "mhvnsnt/Mochiichao-Diamond-Version-2d-fresh-start"
main = get(f"/repos/{R}/commits?sha=main&per_page=5")
print("MAIN_COMMITS", [(c["sha"][:8], (c["commit"]["message"] or "").splitlines()[0][:120], c["commit"]["committer"]["date"]) for c in main] if isinstance(main, list) else main)
lst = get(f"/repos/{R}/pulls?state=open&per_page=100")
print("OPEN_COUNT", len(lst) if isinstance(lst, list) else lst)
if isinstance(lst, list):
    for p in lst:
        print("OPEN", p["number"], (p.get("head",{}).get("sha") or "")[:8], p.get("title","")[:120], p.get("updated_at"))
closed = get(f"/repos/{R}/pulls?state=closed&per_page=10&sort=updated&direction=desc")
print("CLOSED_RECENT", [(p["number"], p.get("title","")[:100], p.get("merged_at")) for p in closed] if isinstance(closed, list) else closed)
# sprite-art files on main? list main tree filtered for sprite-art / sprites-bake paths
tree = get(f"/repos/{R}/git/trees/main?recursive=1")
if isinstance(tree, dict) and "tree" in tree:
    paths = [t["path"] for t in tree["tree"]]
    sa = [p for p in paths if "sprite" in p.lower() or "sprites-bake" in p.lower()]
    print("TREE total", len(paths), "sprite_paths", len(sa))
    for p in sa[:40]: print("SA_PATH", p)
else:
    print("TREE_ERR", tree)
print("done")
