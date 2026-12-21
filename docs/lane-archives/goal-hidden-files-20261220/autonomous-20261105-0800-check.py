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
            return r.status, json.loads(r.read().decode())
    except urllib.error.HTTPError as e:
        return e.code, None
repo = "mhvnsnt/Mochiichao-Diamond-Version-2d-fresh-start"
out = {}
s, r = get(f"/repos/{repo}")
out["repo_status"] = s
if r:
    out["default_branch"] = r.get("default_branch")
    out["private"] = r.get("private"); out["fork"] = r.get("fork")
    out["has_pages"] = r.get("has_pages")
    out["description"] = r.get("description")
s, r = get(f"/repos/{repo}/branches/main")
out["main_status"] = s
if r:
    out["main_sha"] = r["commit"]["sha"]
    out["main_msg"] = r["commit"]["commit"]["message"][:120]
    out["main_date"] = r["commit"]["commit"]["committer"]["date"]
s, prs = get(f"/repos/{repo}/pulls?state=open&per_page=100")
out["open_prs_status"] = s
if prs is not None:
    out["open_prs"] = sorted(p["number"] for p in prs)
    out["open_pr_count"] = len(prs)
s, _ = get(f"/repos/{repo}/pages")
out["pages_api_status"] = s
s, _ = get(f"/repos/{repo}/branches/gh-pages")
out["gh_pages_branch_status"] = s
# recent merged PRs (closed, last 5)
s, closed = get(f"/repos/{repo}/pulls?state=closed&per_page=5&sort=updated&direction=desc")
out["closed_status"] = s
if closed is not None:
    out["recent_closed"] = [{"n": p["number"], "merged": p.get("merged_at"), "title": (p.get("title") or "")[:80]} for p in closed]
print(json.dumps(out, indent=2))
