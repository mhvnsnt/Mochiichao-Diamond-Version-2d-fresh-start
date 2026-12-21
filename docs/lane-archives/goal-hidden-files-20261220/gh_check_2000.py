import json, sys, urllib.request, urllib.error
sys.path.insert(0, "/opt/muse/skills/custom-connector-setup/bin")
from dynamic_credentials import add_surrogate_to_request
REPO = "mhvnsnt/Mochiichao-Diamond-Version-2d-fresh-start"
BASE = "https://api.github.com/repos/" + REPO
class NoRedirect(urllib.request.HTTPRedirectHandler):
    def redirect_request(self, *a): raise RuntimeError("redirect refused")
def get(path):
    req = urllib.request.Request(BASE + path)
    req.add_header("Accept", "application/vnd.github+json")
    req.add_header("X-GitHub-Api-Version", "2022-11-28")
    req.add_header("User-Agent", "Muse-GitHub-Api")
    add_surrogate_to_request(req, "custom.github-api", allowed_hosts=["api.github.com"])
    try:
        with urllib.request.build_opener(NoRedirect()).open(req, timeout=30) as r:
            return r.status, json.loads(r.read().decode())
    except urllib.error.HTTPError as e:
        return e.code, {"error": e.read().decode()[:300]}
out = {}
s, repo = get("")
out["pushed_at"] = repo.get("pushed_at"); out["has_pages"] = repo.get("has_pages")
s, commit = get("/commits/main")
c = commit.get("commit", {}) if isinstance(commit, dict) else {}
out["main_short"] = (commit.get("sha") or "")[:8]
out["main_date"] = c.get("committer", {}).get("date")
out["main_message"] = (c.get("message") or "")[:120]
s, prs = get("/pulls?state=open&per_page=100")
out["open_prs"] = sorted([{"n": p["number"], "title": p["title"][:80], "updated": p["updated_at"]} for p in prs], key=lambda x: x["n"]) if isinstance(prs, list) else {"error": prs}
s, pages = get("/pages")
out["pages_status"] = s; out["pages_body"] = pages if s != 200 else {"status": pages.get("status")}
print(json.dumps(out, indent=1)[:4000])
