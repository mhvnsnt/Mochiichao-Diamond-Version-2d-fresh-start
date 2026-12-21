import json, sys, urllib.request, urllib.error
sys.path.insert(0, "/opt/muse/skills/custom-connector-setup/bin")
from dynamic_credentials import add_surrogate_to_request
class NoRedirect(urllib.request.HTTPRedirectHandler):
    def redirect_request(self, *args): raise RuntimeError("redirect refused")
def get(path):
    req = urllib.request.Request("https://api.github.com"+path)
    req.add_header("Accept","application/vnd.github+json")
    req.add_header("X-GitHub-Api-Version","2022-11-28"); req.add_header("User-Agent","Muse-GitHub-Api")
    add_surrogate_to_request(req, "custom.github-api", allowed_hosts=["api.github.com"])
    try:
        with urllib.request.build_opener(NoRedirect()).open(req, timeout=60) as r:
            return r.status, json.loads(r.read().decode())
    except urllib.error.HTTPError as e:
        return e.code, {"error": e.read().decode()[:500]}
REPO = "mhvnsnt/Mochiichao-Diamond-Version-2d-fresh-start"
out = {}
s, c = get(f"/repos/{REPO}/commits/1d321542f554a7b6adbb7c1d0761908547638682")
out["main_commit"] = {"status": s, "message": (c.get("commit") or {}).get("message"), "author_date": ((c.get("commit") or {}).get("author") or {}).get("date")}
for n in (106, 107, 109, 110, 111):
    s, p = get(f"/repos/{REPO}/pulls/{n}")
    out[f"pr_{n}"] = {"status": s, "state": p.get("state"), "merged": p.get("merged"), "merge_commit_sha": p.get("merge_commit_sha"), "title": p.get("title")}
json.dump(out, open("/home/hatch/workspace/goals/mochiichao-fresh-start-repo/hidden_files/autonomous-check-20261029-1150b.json","w"), indent=1)
print(json.dumps(out, indent=1))
