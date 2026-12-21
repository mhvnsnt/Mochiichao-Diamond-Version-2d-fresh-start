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
print("MAIN_COMMITS", [(c["sha"][:8], (c["commit"]["message"] or "").splitlines()[0][:120], c["commit"]["committer"]["date"]) for c in main] if isinstance(main, list) else main)
lst = get(f"/repos/{R}/pulls?state=open&per_page=100")
print("OPEN_COUNT", len(lst) if isinstance(lst, list) else lst)
details = {}
if isinstance(lst, list):
    for p in lst:
        d = get(f"/repos/{R}/pulls/{p['number']}")
        details[p["number"]] = {"title": d.get("title"), "head": (d.get("head",{}).get("sha") or "")[:8],
            "mergeable": d.get("mergeable"), "mergeable_state": d.get("mergeable_state"),
            "additions": d.get("additions"), "deletions": d.get("deletions")}
        print(" ", p["number"], details[p["number"]]["head"], d.get("mergeable"), d.get("mergeable_state"), (d.get("title") or "")[:120])
idx = get(f"/repos/{R}/contents/index.html?ref=gh-pages")
js = None
if isinstance(idx, dict) and "content" in idx:
    txt = base64.b64decode(idx["content"]).decode("utf-8", errors="replace")
    js = re.findall(r'assets/index-[^"]+\.js', txt)
    print("GH_PAGES_INDEX_JS", js)
else:
    print("GH_PAGES_INDEX", idx)
json.dump({"main": main if isinstance(main, list) else main, "open_details": details, "gh_pages_js": js},
          open("/home/hatch/workspace/goals/mochiichao-fresh-start-repo/hidden_files/autonomous-continue-2026-10-30-0150.json","w"), indent=1)
print("done")
