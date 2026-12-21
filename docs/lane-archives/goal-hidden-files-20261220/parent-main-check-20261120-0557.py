"""Parent main-head + open-PRs check, autonomous-continue run 2026-11-20 ~05:57 CST."""
import json
import sys
import urllib.request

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
    with urllib.request.build_opener(NoRedirect()).open(req, timeout=30) as r:
        return json.loads(r.read().decode())


repo = "mhvnsnt/Mochiichao-Diamond-Version-2d-fresh-start"
head = get(f"/repos/{repo}/commits/main")
print("HEAD:", head["sha"], head["commit"]["author"]["date"], head["commit"]["message"].splitlines()[0][:80])
prs = get(f"/repos/{repo}/pulls?state=open&per_page=100")
print("OPEN PRs:", len(prs), [p["number"] for p in prs])
pages = get(f"/repos/{repo}/pages")
print("PAGES:", pages.get("status"), pages.get("html_url"))
