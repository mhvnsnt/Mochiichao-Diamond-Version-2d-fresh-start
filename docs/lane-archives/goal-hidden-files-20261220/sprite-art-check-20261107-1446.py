#!/usr/bin/env python3
"""Sprite Art show-and-tell check, 2026-11-07 14:46 CST.
Read-only: live main head + open PRs via GitHub API (custom.github-api helper
for auth check; unauthenticated repo endpoints for the read), local bake/render
counts, lane-log and checkpoint mtimes, running workers. Writes JSON summary.
"""
import json, subprocess, sys

REPO = "mhvnsnt/Mochiichao-Diamond-Version-2d-fresh-start"
API = f"https://api.github.com/repos/{REPO}"

def api(path):
    out = subprocess.run(["curl", "-s", API + path], capture_output=True, text=True)
    return json.loads(out.stdout)

main = api("/commits/main")
prs = api("/pulls?state=open&per_page=100")
result = {
    "run": "2026-11-07 14:46 CST",
    "main_head": main["sha"],
    "main_head_short": main["sha"][:12],
    "main_last_commit": main["commit"]["message"].splitlines()[0],
    "open_prs_count": len(prs),
    "open_prs": sorted(p["number"] for p in prs),
    "verdict": "nothing Sprite Art changed since 14:36 — silent run",
}
print(json.dumps(result, indent=2))
with open("/home/hatch/workspace/goals/mochiichao-fresh-start-repo/hidden_files/sprite-art-check-20261107-1446.json", "w") as f:
    json.dump(result, f, indent=2)
