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
s, main = req("GET", f"/repos/{REPO}/git/ref/heads/main")
print("MAIN:", s, (main.get("object") or {}).get("sha"))
s, repo = req("GET", f"/repos/{REPO}")
print("REPO:", s, "private:", repo.get("private"), "fork:", repo.get("fork"))
s, pr411 = req("GET", f"/repos/{REPO}/pulls/411")
print("PR411:", s, pr411.get("state"), "merged_at:", pr411.get("merged_at"), "merge_commit:", (pr411.get("merge_commit_sha") or "")[:7])
s, prs = req("GET", f"/repos/{REPO}/pulls?state=open&per_page=100")
print("OPEN PRs:", s, sorted([p["number"] for p in prs]) if isinstance(prs, list) else prs)
s, lib = req("GET", f"/repos/{REPO}/contents/src/lib?ref=main")
if isinstance(lib, list):
    for f in lib:
        print("  lib:", f["name"], f["type"], f.get("size"))
else:
    print("LIB LIST FAIL:", s, lib)
s, gen = req("GET", f"/repos/{REPO}/contents/src/lib/generated?ref=main")
if isinstance(gen, list):
    for f in gen:
        print("  gen:", f["name"], f.get("size"))
else:
    print("GEN LIST FAIL:", s, gen)
