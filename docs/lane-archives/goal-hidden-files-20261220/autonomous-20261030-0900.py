import json, sys, urllib.request
sys.path.insert(0, "/opt/muse/skills/custom-connector-setup/bin")
from dynamic_credentials import add_surrogate_to_request
class NoRedirect(urllib.request.HTTPRedirectHandler):
    def redirect_request(self, *args): raise RuntimeError("redirect refused")
def get(path):
    req = urllib.request.Request("https://api.github.com"+path)
    req.add_header("Accept","application/vnd.github+json"); req.add_header("X-GitHub-Api-Version","2022-11-28"); req.add_header("User-Agent","Muse-GitHub-Api")
    add_surrogate_to_request(req, "custom.github-api", allowed_hosts=["api.github.com"])
    with urllib.request.build_opener(NoRedirect()).open(req, timeout=30) as r:
        return json.loads(r.read().decode())
repo = "mhvnsnt/Mochiichao-Diamond-Version-2d-fresh-start"
main = get(f"/repos/{repo}")
print("repo private:", main.get("private"), "fork:", main.get("fork"), "default_branch:", main.get("default_branch"))
branch = get(f"/repos/{repo}/branches/main")
print("main sha:", branch["commit"]["sha"])
print("main commit msg:", branch["commit"]["commit"]["message"][:120])
print("main commit date:", branch["commit"]["commit"]["committer"]["date"])
prs = get(f"/repos/{repo}/pulls?state=open&per_page=100")
print("open PRs:", len(prs))
for p in sorted(prs, key=lambda x: x["number"]):
    print(f"  #{p['number']} {p['title'][:100]} head={p['head']['ref']} sha={p['head']['sha'][:12]} mergeable={p.get('mergeable_state')}")
tree = get(f"/repos/{repo}/git/trees/{branch['commit']['sha']}?recursive=1")
paths = [t["path"] for t in tree.get("tree", [])]
sprites = [p for p in paths if p.startswith("src/assets/sprites-2d/")]
print("tree entries:", len(paths), "sprite files:", len(sprites))
out = {"main_sha": branch["commit"]["sha"], "main_msg": branch["commit"]["commit"]["message"],
       "main_date": branch["commit"]["commit"]["committer"]["date"],
       "private": main.get("private"), "fork": main.get("fork"),
       "open_prs": [{"n": p["number"], "title": p["title"], "head": p["head"]["ref"], "sha": p["head"]["sha"]} for p in prs],
       "tree_entries": len(paths), "sprite_files": len(sprites)}
json.dump(out, open("/home/hatch/workspace/goals/mochiichao-fresh-start-repo/hidden_files/autonomous-20261030-0900.json","w"), indent=1)
print("written autonomous-20261030-0900.json")
