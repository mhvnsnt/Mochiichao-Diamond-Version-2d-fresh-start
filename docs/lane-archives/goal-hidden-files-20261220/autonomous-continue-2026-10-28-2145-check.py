import json, sys, urllib.request, urllib.error, base64, re
sys.path.insert(0, "/opt/muse/skills/custom-connector-setup/bin")
from dynamic_credentials import add_surrogate_to_request
class NoRedirect(urllib.request.HTTPRedirectHandler):
    def redirect_request(self, *args):
        raise RuntimeError("redirect refused")
def get(path):
    req = urllib.request.Request("https://api.github.com" + path)
    req.add_header("Accept", "application/vnd.github+json")
    req.add_header("X-GitHub-Api-Version", "2022-11-28")
    req.add_header("User-Agent", "Muse-GitHub-Api")
    add_surrogate_to_request(req, "custom.github-api", allowed_hosts=["api.github.com"])
    try:
        with urllib.request.build_opener(NoRedirect()).open(req, timeout=30) as r:
            return json.loads(r.read().decode())
    except urllib.error.HTTPError as e:
        return {"_error": e.code, "body": e.read().decode("utf-8", errors="replace")[:400]}
R = "mhvnsnt/Mochiichao-Diamond-Version-2d-fresh-start"
main = get(f"/repos/{R}/commits?sha=main&per_page=1")
if isinstance(main, list) and main:
    c = main[0]
    print("MAIN_HEAD", c["sha"], c["commit"]["committer"]["date"], (c["commit"]["message"] or "").splitlines()[0][:140])
else:
    print("MAIN_HEAD_ERROR", main)
lst = get(f"/repos/{R}/pulls?state=open&per_page=100")
print("OPEN_COUNT", len(lst) if isinstance(lst, list) else lst)
print("OPEN_NUMS", sorted([p["number"] for p in lst]) if isinstance(lst, list) else None)
idx = get(f"/repos/{R}/contents/index.html?ref=gh-pages")
if isinstance(idx, dict) and "content" in idx:
    txt = base64.b64decode(idx["content"]).decode("utf-8", errors="replace")
    print("GH_PAGES_INDEX_JS", re.findall(r'assets/index-[^"]+\.js', txt))
else:
    print("GH_PAGES_INDEX", idx)
repo = get(f"/repos/{R}")
print("REPO", {k: repo.get(k) for k in ("private", "default_branch", "has_pages")})
json.dump({"main_sha": main[0]["sha"] if isinstance(main, list) and main else None,
           "open": [p["number"] for p in lst] if isinstance(lst, list) else lst},
          open("/home/hatch/workspace/goals/mochiichao-fresh-start-repo/hidden_files/autonomous-continue-2026-10-28-2145.json", "w"), indent=1)
print("done")
