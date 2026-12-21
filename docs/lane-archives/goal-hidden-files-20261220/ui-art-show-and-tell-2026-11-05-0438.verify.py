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
        return {"_error": e.code, "body": e.read().decode("utf-8", errors="replace")[:300]}
R = "mhvnsnt/Mochiichao-Diamond-Version-2d-fresh-start"
f315 = get(f"/repos/{R}/pulls/315/files?per_page=100")
print("PR315_FILES", [(f.get("filename"), f.get("status"), f.get("additions"), f.get("deletions")) for f in f315] if isinstance(f315,list) else f315)
p315 = get(f"/repos/{R}/pulls/315")
print("PR315", p315.get("state"), p315.get("merged"), p315.get("merged_at"), p315.get("title"))
p223 = get(f"/repos/{R}/pulls/223")
print("PR223_RECHECK", p223.get("state"), p223.get("mergeable"), p223.get("mergeable_state"), (p223.get("head",{}).get("sha") or "")[:8], p223.get("updated_at"))
print("done")
