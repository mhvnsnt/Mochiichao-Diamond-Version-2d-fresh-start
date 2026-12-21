import json, sys, base64, urllib.request
sys.path.insert(0, "/opt/muse/skills/custom-connector-setup/bin")
from dynamic_credentials import add_surrogate_to_request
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
main = get(f"/repos/{R}/branches/main")
ghp = get(f"/repos/{R}/branches/gh-pages")
idx = get(f"/repos/{R}/contents/index.html?ref=gh-pages")
html = base64.b64decode(idx["content"]).decode(errors="replace")
pulls = get(f"/repos/{R}/pulls?state=open&per_page=100")
commits = get(f"/repos/{R}/commits?sha=main&per_page=5")
out = {
 "main_sha": main["commit"]["sha"],
 "main_commit_date": main["commit"]["commit"]["committer"]["date"],
 "main_message": main["commit"]["commit"]["message"].splitlines()[0][:160],
 "gh_pages_sha": ghp["commit"]["sha"],
 "gh_pages_commit_date": ghp["commit"]["commit"]["committer"]["date"],
 "gh_pages_index_js_refs": [l.strip() for l in html.splitlines() if "index-" in l and ".js" in l],
 "open_pr_count": len(pulls),
 "open_prs": [{"number": p["number"], "title": p["title"][:100]} for p in pulls],
 "recent_commits": [{"sha": c["sha"][:8], "date": c["commit"]["committer"]["date"], "msg": c["commit"]["message"].splitlines()[0][:120]} for c in commits],
}
print(json.dumps(out, indent=1))
json.dump(out, open("/home/hatch/workspace/goals/mochiichao-fresh-start-repo/hidden_files/autonomous-continue-2026-10-27-2140.json","w"), indent=1)
