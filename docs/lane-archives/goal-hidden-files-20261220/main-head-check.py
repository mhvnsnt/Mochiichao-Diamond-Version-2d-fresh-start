"""Check-only main-head + open-PRs probe for the autonomous-continue cron.

Uses the custom.github-api connector's surrogate credential helper
(same pattern as wh_batch2135_check_run.py). Read-only.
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
print("MAIN", main["sha"][:8], main["commit"]["committer"]["date"],
      main["commit"]["message"].split("\n")[0][:80])

prs = get(f"/repos/{REPO}/pulls?state=open&per_page=100")
print("OPEN_PRS", sorted(p["number"] for p in prs), "count", len(prs))

try:
    ghp = get(f"/repos/{REPO}/branches/gh-pages")
    print("GH_PAGES_BRANCH", ghp["name"], ghp["commit"]["sha"][:8])
except Exception as e:
    print("GH_PAGES_BRANCH 404/absent:", e)
