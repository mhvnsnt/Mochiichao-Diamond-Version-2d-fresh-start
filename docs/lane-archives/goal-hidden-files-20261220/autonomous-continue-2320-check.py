"""Autonomous-continue 23:20 check (2026-11-14).

Authenticated GitHub API read of main head + open PRs for
mhvnsnt/Mochiichao-Diamond-Version-2d-fresh-start, via the
custom.github-api surrogate credential helper. No writes except
stdout; the run log lands separately.
"""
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


REPO = "mhvnsnt/Mochiichao-Diamond-Version-2d-fresh-start"
branch = get(f"/repos/{REPO}/branches/main")
print("main_sha", branch["commit"]["sha"])
print("main_commit_date", branch["commit"]["commit"]["committer"]["date"])
print("main_message", branch["commit"]["commit"]["message"].splitlines()[0][:120])

prs = get(f"/repos/{REPO}/pulls?state=open&per_page=100")
print("open_prs", len(prs), sorted(p["number"] for p in prs))
