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
    except Exception as e:
        return {"error": str(e)[:200]}
R="mhvnsnt/Mochiichao-Diamond-Version-2d-fresh-start"
pr = get(f"/repos/{R}/pulls/389")
files = get(f"/repos/{R}/pulls/389/files?per_page=100")
print("PR #389 state:", pr.get("state"), "| merged:", pr.get("merged"), "| merge_sha:", pr.get("merge_commit_sha"), "| merged_at:", pr.get("merged_at"))
print("title:", pr.get("title")); print("additions:", pr.get("additions"), "deletions:", pr.get("deletions"))
if isinstance(files, list):
    print("files:", len(files))
    for f in files: print("  ", f["filename"], f.get("status"), "+", f.get("additions"), "-", f.get("deletions"))
else:
    print("files error:", files)
json.dump({"pr": pr, "files": files}, open("sprite-art-check-20261108-0346-pr389.json","w"), indent=1, default=str)
