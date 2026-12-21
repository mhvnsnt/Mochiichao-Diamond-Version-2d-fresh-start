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
commits=get(f"/repos/{R}/commits?sha=main&per_page=5")
closed=get(f"/repos/{R}/pulls?state=closed&per_page=5")
opens=get(f"/repos/{R}/pulls?state=open&per_page=100")
print("MAIN_COMMITS", [(c["sha"][:8], c["commit"]["message"][:80], c["commit"]["author"]["date"]) for c in commits] if isinstance(commits, list) else commits)
print("CLOSED_RECENT", [(p["number"], p["title"][:80], p.get("merged_at")) for p in closed] if isinstance(closed, list) else closed)
print("OPEN_COUNT", len(opens) if isinstance(opens, list) else opens)
if isinstance(opens, list):
    print("OPEN_NUMS", sorted(p["number"] for p in opens))
head=commits[0]["sha"] if isinstance(commits, list) and commits else ""
tree=get(f"/repos/{R}/git/trees/{head}?recursive=1") if head else {}
if isinstance(tree, dict) and "tree" in tree:
    sprites=[e for e in tree["tree"] if e["path"].startswith("src/assets/sprites-2d/")]
    print("TREE total", len(tree["tree"]), "truncated:", tree.get("truncated"), "sprites-2d:", len(sprites))
else:
    print("TREE error:", tree)
# files of any PR merged since 19:06 watermark (head 86a58da4) — check closed PRs newer than #343
for p in (closed if isinstance(closed, list) else []):
    if p["number"] > 343:
        files=get(f"/repos/{R}/pulls/{p['number']}/files?per_page=100")
        print("NEW_MERGED_PR", p["number"], [(f["filename"]) for f in files] if isinstance(files, list) else files)
print("done")
