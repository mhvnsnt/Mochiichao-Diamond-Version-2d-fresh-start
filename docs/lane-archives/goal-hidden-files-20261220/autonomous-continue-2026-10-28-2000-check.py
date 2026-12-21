import json, sys, urllib.request, urllib.error, base64, re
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
        return {"_error": e.code, "body": e.read().decode("utf-8", errors="replace")[:500]}
R = "mhvnsnt/Mochiichao-Diamond-Version-2d-fresh-start"
main = get(f"/repos/{R}/commits?sha=main&per_page=5")
print("MAIN_COMMITS", [(c["sha"], (c["commit"]["message"] or "").splitlines()[0][:120], c["commit"]["committer"]["date"]) for c in main] if isinstance(main, list) else main)
lst = get(f"/repos/{R}/pulls?state=open&per_page=100")
print("OPEN_COUNT", len(lst) if isinstance(lst, list) else lst)
print("OPEN_NUMS", sorted([p["number"] for p in lst]) if isinstance(lst, list) else None)
for n in (98, 99, 100):
    d = get(f"/repos/{R}/pulls/{n}")
    print("PR", n, d.get("title"), d.get("state"), d.get("merged"), (d.get("merge_commit_sha") or "")[:8] if isinstance(d, dict) else d)
idx = get(f"/repos/{R}/contents/index.html?ref=gh-pages")
if isinstance(idx, dict) and "content" in idx:
    txt = base64.b64decode(idx["content"]).decode("utf-8", errors="replace")
    print("GH_PAGES_INDEX_JS", re.findall(r'assets/index-[^"]+\.js', txt))
else:
    print("GH_PAGES_INDEX", idx)
repo = get(f"/repos/{R}")
print("REPO", {k: repo.get(k) for k in ("private", "default_branch", "has_pages")})
json.dump({"main": main, "open": [p["number"] for p in lst] if isinstance(lst, list) else lst},
          open("/home/hatch/workspace/goals/mochiichao-fresh-start-repo/hidden_files/autonomous-continue-2026-10-28-2000.json","w"), indent=1)
print("done")
