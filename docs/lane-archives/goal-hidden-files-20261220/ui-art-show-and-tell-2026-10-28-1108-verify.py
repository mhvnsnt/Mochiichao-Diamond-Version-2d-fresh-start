import json, sys
sys.path.insert(0, "/opt/muse/skills/custom-connector-setup/bin")
from dynamic_credentials import add_surrogate_to_request
import urllib.request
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
repo = get(f"/repos/{R}")
print("REPO:", repo.get("full_name"), "id:", repo.get("id"), "private:", repo.get("private"), "open_issues:", repo.get("open_issues_count"), "default:", repo.get("default_branch"), "created:", repo.get("created_at"), "pushed:", repo.get("pushed_at"))
for n in (501, 14):
    try:
        p = get(f"/repos/{R}/pulls/{n}")
        print(f"PR {n}:", p.get("title"), "| state:", p.get("state"), "| merged:", p.get("merged"), "| merged_at:", p.get("merged_at"), "| head:", (p.get("head") or {}).get("sha","")[:8], "| created:", p.get("created_at"))
    except Exception as e:
        print(f"PR {n} ERROR:", e)
for sha in ("28a425fc6e26018f35d0374afe4d9c48b4008c91", "7e5145683c403cffc90cd441dafa20e48490affc"):
    try:
        c = get(f"/repos/{R}/commits/{sha}")
        files = c.get("files", [])
        print(f"COMMIT {sha[:8]}:", c["commit"]["message"].splitlines()[0][:110], "| files:", len(files))
        for f in files[:25]: print("   ", f.get("filename"))
    except Exception as e:
        print(f"COMMIT {sha[:8]} ERROR:", e)
