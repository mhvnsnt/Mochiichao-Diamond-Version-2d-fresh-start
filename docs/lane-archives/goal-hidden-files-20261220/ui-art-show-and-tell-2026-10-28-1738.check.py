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
        return {"_error": e.code, "body": e.read().decode("utf-8", errors="replace")[:500]}
R = "mhvnsnt/Mochiichao-Diamond-Version-2d-fresh-start"
out = {}
out["main"] = get(f"/repos/{R}/branches/main")
out["gh_pages"] = get(f"/repos/{R}/branches/gh-pages")
out["recent_commits"] = get(f"/repos/{R}/commits?sha=main&since=2026-10-28T22:26:32Z&per_page=30")
out["open_prs"] = get(f"/repos/{R}/pulls?state=open&per_page=100")
out["ui_prs"] = {}
for n in (62, 6, 5):
    out["ui_prs"][str(n)] = get(f"/repos/{R}/pulls/{n}")
out["gh_pages_index"] = get(f"/repos/{R}/contents/index.html?ref=gh-pages")
json.dump(out, open("/home/hatch/workspace/goals/mochiichao-fresh-start-repo/hidden_files/ui-art-show-and-tell-2026-10-28-1738.json","w"), indent=1)
main = out["main"]
print("MAIN", main.get("commit",{}).get("sha"), main.get("commit",{}).get("commit",{}).get("message"), main.get("commit",{}).get("commit",{}).get("committer",{}).get("date"))
print("GH-PAGES", out["gh_pages"].get("commit",{}).get("sha"), out["gh_pages"].get("commit",{}).get("commit",{}).get("committer",{}).get("date"))
rc = out["recent_commits"]
print("RECENT_COMMITS", len(rc) if isinstance(rc, list) else rc)
if isinstance(rc, list):
    for c in rc:
        print(" ", c["sha"][:8], c["commit"]["committer"]["date"], c["commit"]["message"].split("\n")[0][:140])
prs = out["open_prs"]
print("OPEN_PRS", len(prs) if isinstance(prs, list) else prs)
if isinstance(prs, list):
    for p in prs:
        print(" ", p["number"], p["head"]["sha"][:8], p["mergeable"], p["mergeable_state"], p["title"][:120])
for n, p in out["ui_prs"].items():
    print("UI_PR", n, p.get("state"), p.get("head",{}).get("sha","")[:8], p.get("mergeable"), p.get("mergeable_state"), p.get("additions"), p.get("deletions"), p.get("changed_files"), p.get("title","")[:120])
idx = out["gh_pages_index"]
import base64
if isinstance(idx, dict) and "content" in idx:
    txt = base64.b64decode(idx["content"]).decode("utf-8", errors="replace")
    import re
    print("GH_PAGES_INDEX_JS", re.findall(r'assets/index-[^"]+\.js', txt))
else:
    print("GH_PAGES_INDEX", str(idx)[:300])
