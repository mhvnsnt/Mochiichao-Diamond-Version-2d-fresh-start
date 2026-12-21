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
repo = get(f"/repos/{R}")
print("REPO", repo.get("private"), repo.get("default_branch"), "has_pages=", repo.get("has_pages"))
main = get(f"/repos/{R}/commits?sha=main&per_page=5")
print("MAIN_COMMITS", [(c["sha"][:8], (c["commit"]["message"] or "").splitlines()[0][:120], c["commit"]["committer"]["date"]) for c in main] if isinstance(main, list) else main)
lst = get(f"/repos/{R}/pulls?state=open&per_page=100")
print("OPEN_COUNT", len(lst) if isinstance(lst, list) else lst)
if isinstance(lst, list):
    for p in lst:
        print(" OPEN", p["number"], (p.get("head",{}).get("sha") or "")[:8], p.get("draft"), (p.get("title") or "")[:110])
for n in (94, 96, 97, 98):
    d = get(f"/repos/{R}/pulls/{n}")
    print("PR", n, d.get("title"), d.get("state"), "merged=", d.get("merged"), "merge_sha=", (d.get("merge_commit_sha") or "")[:8], d.get("_error",""))
closed = get(f"/repos/{R}/pulls?state=closed&per_page=10&sort=updated&direction=desc")
print("CLOSED_RECENT", [(p["number"], (p.get("title") or "")[:90], p.get("merged_at")) for p in closed] if isinstance(closed, list) else closed)
idx = get(f"/repos/{R}/contents/index.html?ref=gh-pages")
if isinstance(idx, dict) and "content" in idx:
    txt = base64.b64decode(idx["content"]).decode("utf-8", errors="replace")
    print("GH_PAGES_INDEX_JS", re.findall(r'assets/index-[^"]+\.js', txt))
else:
    print("GH_PAGES_INDEX", idx)
json.dump({"repo_private": repo.get("private"), "has_pages": repo.get("has_pages"),
           "main": [(c["sha"], (c["commit"]["message"] or "").splitlines()[0], c["commit"]["committer"]["date"]) for c in main] if isinstance(main, list) else main,
           "open": [(p["number"], (p.get("head",{}).get("sha") or ""), p.get("draft"), p.get("title")) for p in lst] if isinstance(lst, list) else lst,
           "closed_recent": [(p["number"], p.get("title"), p.get("merged_at")) for p in closed] if isinstance(closed, list) else closed},
          open("/home/hatch/workspace/goals/mochiichao-fresh-start-repo/hidden_files/autonomous-continue-2026-10-28-1855.json","w"), indent=1)
print("done")
