import sys, json, urllib.request
sys.path.insert(0, "/opt/muse/skills/custom-connector-setup/bin")
from dynamic_credentials import add_surrogate_to_request

class NoRedirect(urllib.request.HTTPRedirectHandler):
    def redirect_request(self, *args):
        raise RuntimeError("redirect refused")

def get(path):
    url = "https://api.github.com" + path
    req = urllib.request.Request(url)
    req.add_header("Accept", "application/vnd.github+json")
    req.add_header("X-GitHub-Api-Version", "2022-11-28")
    req.add_header("User-Agent", "Muse-GitHub-Api")
    add_surrogate_to_request(req, "custom.github-api", allowed_hosts=["api.github.com"])
    with urllib.request.build_opener(NoRedirect()).open(req, timeout=60) as resp:
        return json.loads(resp.read().decode("utf-8"))

repo = "mhvnsnt/Mochiichao-Diamond-Version-2d-fresh-start"
main = get(f"/repos/{repo}/branches/main")
print("MAIN", main["commit"]["sha"], main["commit"]["commit"]["message"][:120])
prs = get(f"/repos/{repo}/pulls?state=open&per_page=100")
print("OPEN_PRS", len(prs))
for p in prs:
    print("PR", p["number"], p["title"][:100], "mergeable_state=", p.get("mergeable_state"), "head=", p["head"]["ref"])
tree = get(f"/repos/{repo}/git/trees/{main['commit']['sha']}?recursive=1")
sprites = [t for t in tree["tree"] if t["path"].startswith("src/assets/sprites-2d/")]
print("TREE_ENTRIES", len(tree["tree"]), "SPRITES", len(sprites))

try:
    gh = get(f"/repos/{repo}/branches/gh-pages")
    print("GHPAGES", gh["commit"]["sha"], gh["commit"]["commit"]["message"][:120])
except Exception as e:
    print("GHPAGES_ERROR", type(e).__name__, str(e)[:300])
try:
    pages = get(f"/repos/{repo}/pages")
    print("PAGES_API", json.dumps(pages)[:600])
except Exception as e:
    print("PAGES_API_ERROR", type(e).__name__, str(e)[:300])
