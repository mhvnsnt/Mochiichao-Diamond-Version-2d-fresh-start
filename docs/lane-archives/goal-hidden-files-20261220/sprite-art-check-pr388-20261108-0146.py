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
pr=get(f"/repos/{R}/pulls/388")
print("PR #388:", pr.get("title"), "| merged:", pr.get("merged"), "| merged_at:", pr.get("merged_at"), "| merge_sha:", pr.get("merge_commit_sha"), "| files:", pr.get("changed_files"), "| +", pr.get("additions"), "/ -", pr.get("deletions"))
files=get(f"/repos/{R}/pulls/388/files?per_page=100")
if isinstance(files, list):
    for f in files: print("  ", f["status"], f["filename"], f.get("additions"),"+/",f.get("deletions"),"-")
    json.dump(files, open("sprite-art-check-pr388-20261108-0146-files.json","w"), indent=1, default=str)
else:
    print("files error:", files)
