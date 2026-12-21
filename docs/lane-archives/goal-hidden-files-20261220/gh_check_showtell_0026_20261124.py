"""Fresh main-head + open-PRs check for the 00:26 run 2026-11-24.

Same credential pattern as prior show-and-tell gh_check scripts: surrogate via
dynamic_credentials, api.github.com only, no redirects. Writes trimmed summary
JSON to hidden_files/gh_check_0026_20261124.out.json.
"""
import json
import sys
import urllib.request
import urllib.error

sys.path.insert(0, "/opt/muse/skills/custom-connector-setup/bin")
from dynamic_credentials import add_surrogate_to_request

REPO = "mhvnsnt/Mochiichao-Diamond-Version-2d-fresh-start"
BASE = "https://api.github.com/repos/" + REPO


class NoRedirect(urllib.request.HTTPRedirectHandler):
    def redirect_request(self, *args):
        raise RuntimeError("redirect refused")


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
out["repo_pushed_at"] = repo.get("pushed_at") if isinstance(repo, dict) else repo
out["repo_default_branch"] = repo.get("default_branch") if isinstance(repo, dict) else None

s, commit = get("/commits/main")
c = commit.get("commit", {}) if isinstance(commit, dict) else {}
out["main_sha"] = commit.get("sha")
out["main_short"] = (commit.get("sha") or "")[:8]
out["main_date"] = c.get("committer", {}).get("date")
out["main_message"] = (c.get("message") or "")[:160]

s, prs = get("/pulls?state=open&per_page=100")
if isinstance(prs, list):
    out["open_prs"] = sorted(
        [{"number": p["number"], "title": p["title"][:80], "updated_at": p["updated_at"]}
         for p in prs],
        key=lambda x: x["number"],
    )
else:
    out["open_prs"] = {"error": prs}

# Sprite-art lane open PRs of interest: #408, #409 (walk-manifest fixes, open since 2026-11-11)
for n in (408, 409):
    s, pr = get(f"/pulls/{n}")
    if isinstance(pr, dict):
        out[f"pr_{n}"] = {"state": pr.get("state"), "merged": pr.get("merged"),
                          "mergeable": pr.get("mergeable"),
                          "mergeable_state": pr.get("mergeable_state"),
                          "updated_at": pr.get("updated_at"),
                          "head_sha": (pr.get("head") or {}).get("sha")}
    else:
        out[f"pr_{n}"] = {"error": pr}

with open("/home/hatch/workspace/goals/mochiichao-fresh-start-repo/hidden_files/gh_check_0026_20261124.out.json", "w") as f:
    json.dump(out, f, indent=2)
print(json.dumps(out, indent=2))
