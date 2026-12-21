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
        return e.code, e.read().decode()[:300]
repo = "mhvnsnt/Mochiichao-Diamond-Version-2d-fresh-start"
s, main = get(f"/repos/{repo}/branches/main")
print("main branch status:", s)
if s == 200:
    print("main sha:", main["commit"]["sha"])
    print("main commit date:", main["commit"]["commit"]["committer"]["date"])
    print("main message:", main["commit"]["commit"]["message"][:200])
s2, prs = get(f"/repos/{repo}/pulls?state=open&per_page=100")
print("open PRs status:", s2)
if s2 == 200:
    print("open PR count:", len(prs))
    for p in prs:
        print(f"  #{p['number']} {p['title'][:90]} | head={p['head']['ref']} | mergeable={p.get('mergeable')} state={p.get('mergeable_state')}")
s3, tree = get(f"/repos/{repo}/git/trees/{main['commit']['sha']}?recursive=1") if s == 200 else (None, None)
if s3 == 200:
    sprites = [t["path"] for t in tree["tree"] if t["path"].startswith("src/assets/sprites-2d/")]
    print("tree entries:", len(tree["tree"]), "sprite files:", len(sprites))
    sp = get(f"/repos/{repo}/contents/src/lib/generated/species.json")
    print("species.json status:", sp[0])
json.dump({"main": main if s == 200 else main, "prs": [{"number": p["number"], "title": p["title"], "head": p["head"]["ref"]} for p in prs] if s2 == 200 else prs}, open("/home/hatch/workspace/goals/mochiichao-fresh-start-repo/hidden_files/autonomous-20261030-0315.json","w"), indent=1)
