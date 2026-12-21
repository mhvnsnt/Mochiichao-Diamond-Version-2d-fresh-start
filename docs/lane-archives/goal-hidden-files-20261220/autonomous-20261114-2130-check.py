"""Autonomous-continue 21:30 run check (2026-11-14).

Authenticated GitHub API read: main head + open PRs for
mhvnsnt/Mochiichao-Diamond-Version-2d-fresh-start.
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
main = get(f"/repos/{REPO}/commits/main")
print("main_sha:", main["sha"])
print("main_committer_date:", main["commit"]["committer"]["date"])
print("main_message:", main["commit"]["message"].splitlines()[0][:120])
prs = get(f"/repos/{REPO}/pulls?state=open&per_page=100")
print("open_prs_count:", len(prs))
print("open_prs:", sorted(p["number"] for p in prs))
print("pushed_at_check_done")
