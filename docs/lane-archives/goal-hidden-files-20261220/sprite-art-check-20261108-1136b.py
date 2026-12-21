import json, sys
sys.path.insert(0, "/opt/muse/skills/custom-connector-setup/bin")
from dynamic_credentials import add_surrogate_to_request
import urllib.request, urllib.error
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
    except Exception as e:
        return {"error": str(e)[:200]}
R="mhvnsnt/Mochiichao-Diamond-Version-2d-fresh-start"
# closed PRs recently, and PR #50 state
for n in [50,392,393,394,395,396,391]:
    p = get(f"/repos/{R}/pulls/{n}")
    print(n, "| state:", p.get("state"), "| merged:", p.get("merged"), "| merged_at:", p.get("merged_at"), "| merge_sha:", (p.get("merge_commit_sha") or "")[:12], "|", (p.get("title") or "")[:100])
    if p.get("merged"):
        f = get(f"/repos/{R}/pulls/{n}/files?per_page=100")
        if isinstance(f, list):
            print("   files:", len(f), "sprite-art paths:", [x["filename"] for x in f if "sprite" in x["filename"].lower() or "bake" in x["filename"].lower() or "sheet" in x["filename"].lower()])
            print("   all:", [x["filename"] for x in f][:20])
# recent commits on main
c = get(f"/repos/{R}/commits?sha=main&per_page=10")
if isinstance(c, list):
    for x in c:
        print("COMMIT", x["sha"][:12], x["commit"]["committer"]["date"], x["commit"]["message"].split("\n")[0][:110])
