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
FRESH = "mhvnsnt/Mochiichao-Diamond-Version-2d-fresh-start"
s, b = get(f"/repos/{FRESH}/branches/main")
main = {"status": s, "sha": b.get("commit",{}).get("sha"), "date": (b.get("commit",{}).get("commit") or {}).get("committer",{}).get("date")}
s, lst = get(f"/repos/{FRESH}/pulls?state=open&per_page=100")
opens = [{"number": p["number"], "title": p["title"]} for p in lst] if isinstance(lst, list) else {"error": lst}
out = {"main": main, "open_count": len(opens) if isinstance(opens, list) else None, "open": opens}
s2, tree = get(f"/repos/{FRESH}/git/trees/main?recursive=1")
if isinstance(tree, dict):
    tr = tree.get("tree", [])
    out["tree_entries"] = len(tr)
    out["sprites_2d_blobs"] = sum(1 for t in tr if t.get("path","").startswith("src/assets/sprites-2d/") and t.get("type")=="blob")
s3, closed = get(f"/repos/{FRESH}/pulls?state=closed&per_page=5&sort=updated&direction=desc")
out["recent_closed"] = [{"number": p["number"], "title": p["title"], "merged_at": p.get("merged_at")} for p in closed] if isinstance(closed, list) else closed
json.dump(out, open("/home/hatch/workspace/goals/mochiichao-fresh-start-repo/hidden_files/sprite-art-show-and-tell-2026-10-31-2046.json","w"), indent=1)
print(json.dumps(out, indent=1)[:4000])
