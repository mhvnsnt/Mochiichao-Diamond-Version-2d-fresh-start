#!/usr/bin/env python3
"""Fresh upstream fetch for batch 2875 DANCE check, animwchk worker (2026-12-05).
Six candidate dirs via GitHub API using the custom.github-api credential
route (dynamic_credentials, api.github.com only, redirects disabled).
Fresh fetch only. Also prints fresh-start main head and open PR count.
"""
import json, sys, urllib.request
sys.path.insert(0, "/opt/muse/skills/custom-connector-setup/bin")
from dynamic_credentials import add_surrogate_to_request

class NoRedirect(urllib.request.HTTPRedirectHandler):
    def redirect_request(self, *args):
        raise RuntimeError("redirect refused, verify the endpoint")

def api_get(path):
    url = "https://api.github.com" + path
    req = urllib.request.Request(url)
    req.add_header("Accept", "application/vnd.github+json")
    req.add_header("X-GitHub-Api-Version", "2022-11-28")
    req.add_header("User-Agent", "Muse-GitHub-Api-animwchk-batch2875")
    add_surrogate_to_request(req, "custom.github-api", allowed_hosts=["api.github.com"])
    with urllib.request.build_opener(NoRedirect()).open(req, timeout=30) as resp:
        return json.loads(resp.read().decode("utf-8"))

DIRS = [
    ("mhvnsnt/AshLane-prototype", "public/motion/ual"),
    ("mhvnsnt/cape-jones", "3d-assets/animation/mocap-cmu"),
    ("mhvnsnt/cape-jones", "3d-assets/animation/mocap-sit"),
    ("mhvnsnt/western-heart", "anims/show/cape-jones"),
    ("mhvnsnt/western-heart", "assets/free-pull-1/cmu-mocap/fighting"),
    ("mhvnsnt/western-heart", "game/assets/anim/oss/community"),
]

result = {}
for repo, path in DIRS:
    key = repo + "/" + path
    items = api_get("/repos/" + repo + "/contents/" + path)
    if isinstance(items, dict):
        print(json.dumps({"error": "not a dir listing", "key": key}))
        sys.exit(1)
    result[key] = [
        {"name": it["name"], "sha": it["sha"], "size": it["size"], "type": it["type"]}
        for it in items
    ]

dest = "/home/hatch/workspace/goals/mochiichao-fresh-start-repo/hidden_files/wh_batch2875_animwchk_worker_upstream.json"
with open(dest, "w") as fh:
    json.dump(result, fh, indent=2, sort_keys=True)

total = sum(len(v) for v in result.values())
print(json.dumps({"dirs": len(result), "entries": total,
                  "per_dir": {k: len(v) for k, v in result.items()}}))

fs = "mhvnsnt/Mochiichao-Diamond-Version-2d-fresh-start"
commit = api_get("/repos/" + fs + "/commits/main")
print(json.dumps({"repo": fs, "main_sha": commit["sha"],
                  "date": commit["commit"]["committer"]["date"],
                  "message": commit["commit"]["message"][:80]}))

prs = api_get("/repos/" + fs + "/pulls?state=open&per_page=100")
print(json.dumps({"repo": fs, "open_prs": len(prs),
                  "pr_numbers": sorted([p["number"] for p in prs])}))

wh = "mhvnsnt/western-heart"
commit2 = api_get("/repos/" + wh + "/commits/main")
print(json.dumps({"repo": wh, "main_sha": commit2["sha"],
                  "date": commit2["commit"]["committer"]["date"],
                  "message": commit2["commit"]["message"][:80]}))
