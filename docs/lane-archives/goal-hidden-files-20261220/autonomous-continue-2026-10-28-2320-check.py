import json, sys, urllib.request, urllib.error, base64, re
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
repo = get(f"/repos/{R}")
print("REPO", repo.get("private"), repo.get("fork"), repo.get("default_branch"), repo.get("has_pages"))
main = get(f"/repos/{R}/commits?sha=main&per_page=5")
print("MAIN_COMMITS", [(c["sha"][:8], (c["commit"]["message"] or "").splitlines()[0][:120], c["commit"]["committer"]["date"], len(c.get("parents", []))) for c in main] if isinstance(main, list) else main)
tree = get(f"/repos/{R}/git/trees/main?recursive=1")
if isinstance(tree, dict) and "tree" in tree:
    paths = [t["path"] for t in tree["tree"]]
    print("MAIN_TREE_COUNT", len(paths), "TOP", sorted(set(p.split("/")[0] for p in paths)), "SPRITES", sum(1 for p in paths if p.startswith("src/assets/sprites-2d/")))
else:
    print("MAIN_TREE_ERR", tree)
lst = get(f"/repos/{R}/pulls?state=open&per_page=100")
print("OPEN_COUNT", len(lst) if isinstance(lst, list) else lst)
details = {}
for p in lst if isinstance(lst, list) else []:
    d = get(f"/repos/{R}/pulls/{p['number']}")
    details[p["number"]] = {"title": d.get("title"), "head": (d.get("head",{}).get("sha") or "")[:8], "base": d.get("base",{}).get("ref"),
        "mergeable": d.get("mergeable"), "mergeable_state": d.get("mergeable_state"),
        "additions": d.get("additions"), "deletions": d.get("deletions"), "changed_files": d.get("changed_files"),
        "created_at": d.get("created_at"), "updated_at": d.get("updated_at")}
    print(" PR", p["number"], details[p["number"]]["head"], d.get("mergeable"), d.get("mergeable_state"), (d.get("title") or "")[:120])
idx = get(f"/repos/{R}/contents/index.html?ref=gh-pages")
if isinstance(idx, dict) and "content" in idx:
    txt = base64.b64decode(idx["content"]).decode("utf-8", errors="replace")
    print("GH_PAGES_INDEX_JS", re.findall(r'assets/index-[^"]+\.js', txt))
else:
    print("GH_PAGES_INDEX_ERR", idx)
json.dump({"repo": {k: repo.get(k) for k in ("private","fork","default_branch","has_pages")}, "main_commits": main if isinstance(main, list) else main, "open_details": details}, open("/home/hatch/workspace/goals/mochiichao-fresh-start-repo/hidden_files/autonomous-continue-2026-10-28-2320.json","w"), indent=1)
print("done")
