import json, sys, urllib.request, urllib.error
sys.path.insert(0, "/opt/muse/skills/custom-connector-setup/bin")
from dynamic_credentials import add_surrogate_to_request
class NoRedirect(urllib.request.HTTPRedirectHandler):
    def redirect_request(self, *args):
        raise RuntimeError("redirect refused")
def get(path):
    req = urllib.request.Request("https://api.github.com" + path)
    req.add_header("Accept", "application/vnd.github+json")
    req.add_header("X-GitHub-Api-Version", "2022-11-28")
    req.add_header("User-Agent", "Muse-GitHub-Api")
    add_surrogate_to_request(req, "custom.github-api", allowed_hosts=["api.github.com"])
    try:
        with urllib.request.build_opener(NoRedirect()).open(req, timeout=30) as r:
            return json.loads(r.read().decode())
    except urllib.error.HTTPError as e:
        return {"_error": e.code, "body": e.read().decode("utf-8", errors="replace")[:400]}
R = "mhvnsnt/Mochiichao-Diamond-Version-2d-fresh-start"
repo = get(f"/repos/{R}")
print("REPO", {k: repo.get(k) for k in ("private", "fork", "created_at", "pushed_at", "default_branch", "has_pages")})
main = get(f"/repos/{R}/commits?sha=main&per_page=3")
if isinstance(main, list):
    for c in main:
        print("MAIN", c["sha"], c["commit"]["committer"]["date"], (c["commit"]["message"] or "").splitlines()[0][:160])
else:
    print("MAIN_ERROR", main)
lst = get(f"/repos/{R}/pulls?state=open&per_page=100")
print("OPEN_COUNT", len(lst) if isinstance(lst, list) else lst)
if isinstance(lst, list):
    for p in lst:
        print("OPEN_PR", p["number"], p["title"][:120], p["head"]["sha"][:8])
old = get("/repos/mhvnsnt/Mochiichao-Diamond-Version-2d-fresh-start/commits/7769803b72326b8c5dae73b21777c0270600902c")
print("OLD_HEAD_LOOKUP", old.get("sha") if isinstance(old, dict) else old)
