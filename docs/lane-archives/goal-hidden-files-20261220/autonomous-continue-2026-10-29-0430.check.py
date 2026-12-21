import json, sys, urllib.request, urllib.error, base64, re, time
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
def get_retry(path, tries=4):
    for i in range(tries):
        d = get(path)
        if "_error" not in d: return d
        print("RETRY", path, d["_error"], "attempt", i+1)
        time.sleep(5*(i+1))
    return d
R = "mhvnsnt/Mochiichao-Diamond-Version-2d-fresh-start"
repo = get_retry(f"/repos/{R}")
print("REPO", repo.get("private"), repo.get("default_branch"), "has_pages", repo.get("has_pages"))
main = get_retry(f"/repos/{R}/commits?sha=main&per_page=5")
print("MAIN_COMMITS", [(c["sha"][:8], (c["commit"]["message"] or "").splitlines()[0][:120], c["commit"]["committer"]["date"]) for c in main] if isinstance(main, list) else main)
lst = get_retry(f"/repos/{R}/pulls?state=open&per_page=100")
details = {}
for p in lst:
    d = get_retry(f"/repos/{R}/pulls/{p['number']}")
    if "_error" in d:
        details[p["number"]] = {"number": p["number"], "title": p.get("title"), "head": (p.get("head",{}).get("sha","")[:8]), "detail_error": d}
    else:
        details[p["number"]] = {"number": p["number"], "title": d.get("title"), "head": d.get("head",{}).get("sha","")[:8],
            "mergeable": d.get("mergeable"), "mergeable_state": d.get("mergeable_state"),
            "additions": d.get("additions"), "deletions": d.get("deletions"), "changed_files": d.get("changed_files"),
            "created_at": d.get("created_at"), "updated_at": d.get("updated_at"), "state": d.get("state")}
    print(" ", details[p["number"]])
print("OPEN_COUNT", len(lst))
idx = get_retry(f"/repos/{R}/contents/index.html?ref=gh-pages")
if isinstance(idx, dict) and "content" in idx:
    txt = base64.b64decode(idx["content"]).decode("utf-8", errors="replace")
    print("GH_PAGES_INDEX_JS", re.findall(r'assets/index-[^\"]+\.js', txt))
else:
    print("GH_PAGES_INDEX", idx)
out = {"repo_private": repo.get("private"), "has_pages": repo.get("has_pages"),
       "main_commits": [(c["sha"], (c["commit"]["message"] or "").splitlines()[0][:120], c["commit"]["committer"]["date"]) for c in main] if isinstance(main, list) else main,
       "open_details": details}
json.dump(out, open("/home/hatch/workspace/goals/mochiichao-fresh-start-repo/hidden_files/autonomous-continue-2026-10-29-0430.json","w"), indent=1)
print("done")
