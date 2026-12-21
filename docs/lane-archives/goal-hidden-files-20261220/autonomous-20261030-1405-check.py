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
        with urllib.request.build_opener(NoRedirect()).open(req, timeout=90) as r:
            return r.status, json.loads(r.read().decode())
    except urllib.error.HTTPError as e:
        return e.code, {"error": e.read().decode()[:300]}
    except Exception as e:
        return 0, {"error": str(e)[:300]}
R="mhvnsnt/Mochiichao-Diamond-Version-2d-fresh-start"
s, repo = get(f"/repos/{R}")
print("repo:", s, "private=", repo.get("private"), "fork=", repo.get("fork"), "default=", repo.get("default_branch"), "has_pages=", repo.get("has_pages"))
s, br = get(f"/repos/{R}/branches/main")
print("main:", s, br.get("commit",{}).get("sha"), br.get("commit",{}).get("commit",{}).get("message","")[:160])
s, pulls = get(f"/repos/{R}/pulls?state=open&per_page=100")
print("open PRs:", s, len(pulls) if isinstance(pulls,list) else pulls)
for p in pulls if isinstance(pulls,list) else []:
    print(f"  #{p['number']} {p['title'][:100]} head={p['head']['sha'][:8]} mergeable={p.get('mergeable_state')}")
s, commits = get(f"/repos/{R}/commits?sha=main&per_page=5")
print("recent commits:")
for c in commits if isinstance(commits,list) else []:
    print(f"  {c['sha'][:8]} {c['commit']['message'].splitlines()[0][:110]}")
s, closed = get(f"/repos/{R}/pulls?state=closed&per_page=5&sort=updated&direction=desc")
print("recent closed PRs:")
for p in closed if isinstance(closed,list) else []:
    print(f"  #{p['number']} merged={p.get('merged_at')} {p['title'][:100]}")
s, pages = get(f"/repos/{R}/pages")
print("pages API:", s, pages if s!=200 else {k: pages.get(k) for k in ("status","url","html_url","build_type")})
s, ghp = get(f"/repos/{R}/branches/gh-pages")
print("gh-pages branch:", s, ghp.get("commit",{}).get("sha") if isinstance(ghp,dict) else ghp)
main_sha = br.get("commit",{}).get("sha")
tree_entries = None; sprites = None
if main_sha:
    s, tree = get(f"/repos/{R}/git/trees/{main_sha}?recursive=1")
    if isinstance(tree, dict) and "tree" in tree:
        tree_entries = len(tree["tree"])
        sprites = sum(1 for t in tree["tree"] if t["path"].startswith("src/assets/sprites-2d/") and t["type"]=="blob")
    print("tree:", s, "entries=", tree_entries, "sprites=", sprites, "truncated=", tree.get("truncated") if isinstance(tree,dict) else None)
out={"main": main_sha, "tree_entries": tree_entries, "sprites": sprites,
     "open_prs": [[p["number"], p["title"]] for p in pulls] if isinstance(pulls,list) else pulls,
     "repo_private": repo.get("private"), "repo_fork": repo.get("fork"),
     "pages_status": pages, "gh_pages_branch": ghp}
json.dump(out, open("/home/hatch/workspace/goals/mochiichao-fresh-start-repo/hidden_files/autonomous-check-20261030-1405.json","w"), indent=1)
print("written autonomous-check-20261030-1405.json")
