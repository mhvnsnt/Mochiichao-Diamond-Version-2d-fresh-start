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
        body = e.read().decode()[:500]
        return e.code, {"error": body}
REPO = "mhvnsnt/Mochiichao-Diamond-Version-2d-fresh-start"
out = {}
s, main = get(f"/repos/{REPO}/branches/main")
out["main"] = {"status": s, "sha": main.get("commit",{}).get("sha"), "protected": main.get("protected")}
s, prs = get(f"/repos/{REPO}/pulls?state=open&per_page=100")
if isinstance(prs, list):
    out["open_prs"] = [{"number": p["number"], "title": p["title"], "state": p["state"], "head": p["head"]["ref"], "base": p["base"]["ref"], "mergeable_state": p.get("mergeable_state")} for p in prs]
    out["open_pr_count"] = len(prs)
else:
    out["open_prs_error"] = prs
for n in (101, 99, 100, 76, 74, 20):
    s, p = get(f"/repos/{REPO}/pulls/{n}")
    out[f"pr_{n}"] = {"status": s, "state": p.get("state"), "merged": p.get("merged"), "merge_commit_sha": p.get("merge_commit_sha"), "mergeable_state": p.get("mergeable_state"), "title": p.get("title"), "head_sha": (p.get("head") or {}).get("sha")}
# sprite count on main tree (recursive, truncated-safe)
s, tree = get(f"/repos/{REPO}/git/trees/main?recursive=1")
if isinstance(tree, dict) and "tree" in tree:
    sprites = [t["path"] for t in tree["tree"] if t["path"].startswith("src/assets/sprites-2d/")]
    out["main_tree"] = {"total_entries": len(tree["tree"]), "truncated": tree.get("truncated"), "sprite_files": len(sprites)}
else:
    out["main_tree_error"] = tree
json.dump(out, open("/home/hatch/workspace/goals/mochiichao-fresh-start-repo/hidden_files/autonomous-check-20261029-1035.json","w"), indent=1)
print(json.dumps(out, indent=1)[:4000])
