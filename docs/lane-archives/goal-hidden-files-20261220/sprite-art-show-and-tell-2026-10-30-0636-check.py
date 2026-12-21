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
out = {}
s, repo = get(f"/repos/{REPO}")
out["repo"] = {"status": s, "private": repo.get("private"), "fork": repo.get("fork"), "created_at": repo.get("created_at"), "pushed_at": repo.get("pushed_at"), "has_pages": repo.get("has_pages")}
s, main = get(f"/repos/{REPO}/branches/main")
out["main"] = {"status": s, "sha": main.get("commit",{}).get("sha"), "commit_date": (main.get("commit",{}).get("commit") or {}).get("committer",{}).get("date")}
s, prs = get(f"/repos/{REPO}/pulls?state=open&per_page=100")
if isinstance(prs, list):
    out["open_prs"] = [{"number": p["number"], "title": p["title"], "head": p["head"]["ref"], "head_sha": p["head"]["sha"], "base": p["base"]["ref"]} for p in prs]
    out["open_pr_count"] = len(prs)
else:
    out["open_prs_error"] = prs
for n in (99, 100, 101, 4):
    s, p = get(f"/repos/{REPO}/pulls/{n}")
    out[f"pr_{n}"] = {"status": s, "state": p.get("state"), "merged": p.get("merged"), "merge_commit_sha": p.get("merge_commit_sha"), "title": p.get("title"), "head_sha": (p.get("head") or {}).get("sha")}
s, tree = get(f"/repos/{REPO}/git/trees/main?recursive=1")
if isinstance(tree, dict) and "tree" in tree:
    sprites = [t["path"] for t in tree["tree"] if t["path"].startswith("src/assets/sprites-2d/")]
    dorowani = [t["path"] for t in tree["tree"] if "dorowani" in t["path"] and t["path"].startswith("src/assets/sprites-2d/")]
    out["main_tree"] = {"total_entries": len(tree["tree"]), "truncated": tree.get("truncated"), "sprite_files": len(sprites)}
    out["dorowani_on_main"] = dorowani[:40]
    out["dorowani_count"] = len(dorowani)
else:
    out["main_tree_error"] = tree
s, c = get(f"/repos/{REPO}/contents/src/assets/sprites-2d")
out["sprites2d_contents"] = {"status": s, "type": type(c).__name__, "count": len(c) if isinstance(c, list) else None}
json.dump(out, open("/home/hatch/workspace/goals/mochiichao-fresh-start-repo/hidden_files/sprite-art-show-and-tell-2026-10-30-0636.json","w"), indent=1)
print(json.dumps(out, indent=1)[:6000])
