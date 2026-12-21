import json, sys, urllib.request, urllib.error
sys.path.insert(0, "/opt/muse/skills/custom-connector-setup/bin")
from dynamic_credentials import add_surrogate_to_request
REPO = "mhvnsnt/Mochiichao-Diamond-Version-2d-fresh-start"
class NoRedirect(urllib.request.HTTPRedirectHandler):
    def redirect_request(self, *a): raise RuntimeError("redirect refused")
def req(method, path, payload=None):
    url = "https://api.github.com" + path
    data = json.dumps(payload).encode() if payload is not None else None
    r = urllib.request.Request(url, data=data, method=method)
    r.add_header("Accept", "application/vnd.github+json")
    r.add_header("X-GitHub-Api-Version", "2022-11-28")
    r.add_header("User-Agent", "Muse-GitHub-Api")
    if data: r.add_header("Content-Type", "application/json")
    add_surrogate_to_request(r, "custom.github-api", allowed_hosts=["api.github.com"])
    try:
        with urllib.request.build_opener(NoRedirect()).open(r, timeout=60) as resp:
            body = resp.read()
            return resp.status, json.loads(body.decode()) if body else {}
    except urllib.error.HTTPError as e:
        return e.code, {"body": e.read().decode(errors="replace")[:500]}
s, pr = req("GET", f"/repos/{REPO}/pulls/411")
print("PR:", s, pr.get("number"), pr.get("state"), "| head:", (pr.get("head") or {}).get("sha"), "| base:", (pr.get("base") or {}).get("sha", "")[:7], "| mergeable:", pr.get("mergeable"), "| mergeable_state:", pr.get("mergeable_state"))
print("additions:", pr.get("additions"), "deletions:", pr.get("deletions"), "changed_files:", pr.get("changed_files"))
s, files = req("GET", f"/repos/{REPO}/pulls/411/files?per_page=100")
for f in files if isinstance(files, list) else []:
    print(" ", f["status"], f["filename"], f"+{f['additions']}/-{f['deletions']}")
s, main = req("GET", f"/repos/{REPO}/git/ref/heads/main")
print("main still:", main.get("object", {}).get("sha"))
