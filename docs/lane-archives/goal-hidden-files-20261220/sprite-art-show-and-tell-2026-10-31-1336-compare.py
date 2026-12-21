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
s, c = get(f"/repos/{REPO}/commits/c5dcf7ff86d04832340f779f650f5552cfaf966c")
print("commit", s, (c.get("commit") or {}).get("message"), "files:", [f["filename"] for f in c.get("files",[])])
s, cmp = get(f"/repos/{REPO}/compare/03f8e1d221bb26e9bdc6448cf9a66e8ee57954a9...c5dcf7ff86d04832340f779f650f5552cfaf966c")
print("compare", s, "ahead", cmp.get("ahead_by"), "files:", [f["filename"] for f in cmp.get("files",[])])
json.dump({"commit": c, "compare_files": [f["filename"] for f in cmp.get("files",[])]}, open("/home/hatch/workspace/goals/mochiichao-fresh-start-repo/hidden_files/sprite-art-show-and-tell-2026-10-31-1336-compare.json","w"), indent=1)
