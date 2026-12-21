"""Autonomous-continue 08:50 check: main head, open PRs, gh-pages, Pages site."""
import json, sys, urllib.request, urllib.error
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
            return r.status, json.loads(r.read().decode())
    except urllib.error.HTTPError as e:
        body = e.read().decode()
        try:
            return e.code, json.loads(body)
        except Exception:
            return e.code, {"raw": body[:300]}

REPO = "mhvnsnt/Mochiichao-Diamond-Version-2d-fresh-start"
s, main = get(f"/repos/{REPO}/branches/main")
print("main branch:", s, main.get("commit", {}).get("sha"), main.get("commit", {}).get("commit", {}).get("message", "")[:80] if isinstance(main.get("commit"), dict) else "")
s, prs = get(f"/repos/{REPO}/pulls?state=open&per_page=100")
nums = sorted(p["number"] for p in prs) if isinstance(prs, list) else prs
print("open PRs:", s, len(prs) if isinstance(prs, list) else prs, nums)
s, ghp = get(f"/repos/{REPO}/branches/gh-pages")
print("gh-pages branch:", s, ghp.get("message", "") if isinstance(ghp, dict) else ghp)
s, pages = get(f"/repos/{REPO}/pages")
print("pages API:", s, pages.get("message", "") if isinstance(pages, dict) else pages)
s, rl = get("/rate_limit")
print("rate core remaining:", rl.get("resources", {}).get("core", {}).get("remaining"))
