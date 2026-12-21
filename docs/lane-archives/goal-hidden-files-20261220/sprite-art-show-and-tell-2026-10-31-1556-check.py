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
def branch(repo):
    s, b = get(f"/repos/{repo}/branches/main")
    return {"status": s, "sha": b.get("commit",{}).get("sha"), "commit_date": (b.get("commit",{}).get("commit") or {}).get("committer",{}).get("date")}
def prs(repo):
    s, lst = get(f"/repos/{repo}/pulls?state=open&per_page=100")
    if isinstance(lst, list):
        return [{"number": p["number"], "title": p["title"], "head": p["head"]["ref"], "head_sha": p["head"]["sha"]} for p in lst]
    return {"error": lst}
def one(repo, n):
    s, p = get(f"/repos/{repo}/pulls/{n}")
    return {"status": s, "state": p.get("state"), "merged": p.get("merged"), "mergeable": p.get("mergeable"), "mergeable_state": p.get("mergeable_state"), "merge_commit_sha": p.get("merge_commit_sha"), "title": p.get("title"), "head_sha": (p.get("head") or {}).get("sha")}
FRESH = "mhvnsnt/Mochiichao-Diamond-Version-2d-fresh-start"
CRYSTAL = "mhvnsnt/Mochiichao-Crystal-Version-2d"
out = {}
out["fresh_main"] = branch(FRESH)
out["fresh_open"] = prs(FRESH)
out["fresh_open_count"] = len(out["fresh_open"]) if isinstance(out["fresh_open"], list) else None
out["crystal_main"] = branch(CRYSTAL)
out["crystal_open"] = prs(CRYSTAL)
out["crystal_open_count"] = len(out["crystal_open"]) if isinstance(out["crystal_open"], list) else None
for n in (171, 172, 173):
    out[f"crystal_pr_{n}"] = one(CRYSTAL, n)
s, tree = get(f"/repos/{FRESH}/git/trees/main?recursive=1")
if isinstance(tree, dict) and "tree" in tree:
    sprites = [t["path"] for t in tree["tree"] if t["path"].startswith("src/assets/sprites-2d/")]
    out["main_tree"] = {"total_entries": len(tree["tree"]), "truncated": tree.get("truncated"), "sprite_files": len(sprites)}
else:
    out["main_tree_error"] = tree
json.dump(out, open("/home/hatch/workspace/goals/mochiichao-fresh-start-repo/hidden_files/sprite-art-show-and-tell-2026-10-31-1556.json","w"), indent=1)
print(json.dumps(out, indent=1)[:8000])
