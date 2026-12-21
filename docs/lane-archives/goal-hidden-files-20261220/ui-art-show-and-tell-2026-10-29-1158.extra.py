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
repo = get(f"/repos/{R}")
print("REPO", repo.get("private"), repo.get("visibility"), repo.get("default_branch"))
main = get(f"/repos/{R}/commits?sha=main&per_page=15")
if isinstance(main, list):
    for c in main:
        print("MAIN", c["sha"][:8], c["commit"]["committer"]["date"], (c["commit"]["message"] or "").splitlines()[0][:140])
else: print("MAIN_ERR", main)
for path in ["src/lib/lockedV32Menu.ts","src/lib/fonts.ts","src/assets/fonts/"]:
    d = get(f"/repos/{R}/contents/{path}?ref=main")
    if isinstance(d, list): print("FILEDIR", path, len(d), "entries")
    elif isinstance(d, dict): print("FILE", path, d.get("size"), (d.get("sha") or "")[:12])
    else: print("FILE_ERR", path, d)
for n in (105, 116, 137):
    d = get(f"/repos/{R}/pulls/{n}")
    print("PR", n, d.get("state"), d.get("merged"), (d.get("merge_commit_sha") or "")[:8], d.get("merged_at"), (d.get("title") or "")[:130])
