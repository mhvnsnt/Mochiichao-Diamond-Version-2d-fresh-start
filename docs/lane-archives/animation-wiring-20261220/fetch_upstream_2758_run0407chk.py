#!/usr/bin/env python3
"""Fresh upstream fetch for BATCH 2758 DANCE check run0407chk (2026-11-28 04:07 CST).
Same pattern as fetch_upstream_2758_run0405_land.py: 6 candidate dirs via the
custom.github-api credential route (dynamic_credentials, api.github.com only,
no redirects). Fresh fetch only — no earlier JSON copied back.
Check-only run: 2758 DANCE already landed by parallel run0405; this fetch
verifies upstream independently, no land file written by this run.
"""
import json, sys, urllib.request, urllib.error
sys.path.insert(0, "/opt/muse/skills/custom-connector-setup/bin")
from dynamic_credentials import add_surrogate_to_request

class NoRedirect(urllib.request.HTTPRedirectHandler):
    def redirect_request(self, *args):
        raise RuntimeError("redirect refused, verify the endpoint")

def get(path):
    url = "https://api.github.com" + path
    req = urllib.request.Request(url)
    req.add_header("Accept", "application/vnd.github+json")
    req.add_header("X-GitHub-Api-Version", "2022-11-28")
    req.add_header("User-Agent", "Muse-GitHub-Api")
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

out = {}
for repo, path in DIRS:
    key = f"{repo}/{path}"
    items = get(f"/repos/{repo}/contents/{path}")
    if isinstance(items, dict):
        print(json.dumps({"error": "not a dir listing", "key": key, "resp": items}))
        sys.exit(1)
    out[key] = [{"name": i["name"], "sha": i["sha"], "size": i["size"], "type": i["type"]}
                for i in items]

dest = "/home/hatch/workspace/goals/mochiichao-fresh-start-repo/hidden_files/wh_batch2758_run0407chk_fresh_upstream.json"
with open(dest, "w") as f:
    json.dump(out, f, indent=2, sort_keys=True)

total = sum(len(v) for v in out.values())
print(json.dumps({"dirs": len(out), "entries": total, "per_dir": {k: len(v) for k, v in out.items()}}))

for repo in ("mhvnsnt/western-heart", "mhvnsnt/Mochiichao-Diamond-Version-2d-fresh-start"):
    c = get(f"/repos/{repo}/commits/main")
    print(json.dumps({"repo": repo, "main_sha": c["sha"], "date": c["commit"]["committer"]["date"],
                      "message": c["commit"]["message"][:80]}))
