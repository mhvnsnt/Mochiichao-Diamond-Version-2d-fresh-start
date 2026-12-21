import json, urllib.request, sys
sys.path.insert(0, "/opt/muse/skills/custom-connector-setup/bin")
from dynamic_credentials import add_surrogate_to_request
class NoRedirect(urllib.request.HTTPRedirectHandler):
    def redirect_request(self, *args): raise RuntimeError("redirect refused")
def get(path):
    req = urllib.request.Request("https://api.github.com"+path)
    req.add_header("Accept","application/vnd.github+json")
    req.add_header("X-GitHub-Api-Version","2022-11-28")
    req.add_header("User-Agent","Muse-GitHub-Api")
    add_surrogate_to_request(req, "custom.github-api", allowed_hosts=["api.github.com"])
    with urllib.request.build_opener(NoRedirect()).open(req, timeout=30) as r:
        return json.loads(r.read().decode())
R = "mhvnsnt/Mochiichao-Diamond-Version-2d-fresh-start"
main = get(f"/repos/{R}/branches/main")
print("MAIN:", main["commit"]["sha"], main["commit"]["commit"]["message"].splitlines()[0], main["commit"]["commit"]["committer"]["date"])
try:
    tree = get(f"/repos/{R}/git/trees/{main['commit']['sha']}?recursive=1")
    print("MAIN_TREE:", tree.get("truncated"), len(tree.get("tree",[])), "entries")
    print("MAIN_SPRITES:", sum(1 for t in tree.get("tree",[]) if t["path"].startswith("src/assets/sprites-2d/")))
except Exception as e:
    print("MAIN_TREE_ERR:", e)
for sha in ["b803f13db828a1a7633f21199f65e345a9722c17"]:
    try:
        c = get(f"/repos/{R}/commits/{sha}")
        print("OLD_HEAD_REACHABLE:", sha[:12], c["commit"]["message"].splitlines()[0])
    except Exception as e:
        print("OLD_HEAD_ERR:", sha[:12], e)
pulls = get(f"/repos/{R}/pulls?state=open&per_page=100")
print("OPEN_PRS:", len(pulls))
for p in pulls: print(" PR:", p["number"], p["title"])
