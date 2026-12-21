#!/usr/bin/env python3
"""Sprite Art show-and-tell check, 2026-11-12 18:36 CST. Read-only."""
import json, sys, urllib.request, urllib.error
sys.path.insert(0, "/opt/muse/skills/custom-connector-setup/bin")
from dynamic_credentials import add_surrogate_to_request
OWNER = "mhvnsnt"
REPO = "Mochiichao-Diamond-Version-2d-fresh-start"

def call(path):
    req = urllib.request.Request("https://api.github.com" + path, method="GET")
    req.add_header("Accept", "application/vnd.github+json")
    req.add_header("X-GitHub-Api-Version", "2022-11-28")
    req.add_header("User-Agent", "Muse-GitHub-Api")
    add_surrogate_to_request(req, "custom.github-api", allowed_hosts=["api.github.com"])
    try:
        with urllib.request.urlopen(req, timeout=120) as resp:
            return resp.status, json.loads(resp.read().decode() or "{}")
    except urllib.error.HTTPError as e:
        return e.code, json.loads(e.read().decode() or "{}")

out = {}
s, main = call(f"/repos/{OWNER}/{REPO}/branches/main")
out["main_status"] = s
if s == 200:
    out["main_sha"] = main["commit"]["sha"]
    out["main_date"] = main["commit"]["commit"]["committer"]["date"]
    out["main_msg"] = main["commit"]["commit"]["message"][:120]

s, prs = call(f"/repos/{OWNER}/{REPO}/pulls?state=open&per_page=100")
out["prs_status"] = s
if s == 200:
    out["open_pr_count"] = len(prs)
    out["open_prs"] = sorted(p["number"] for p in prs)
    out["open_pr_heads"] = {str(p["number"]): p["head"]["sha"][:7] for p in prs}
    out["open_pr_titles"] = {str(p["number"]): p["title"][:80] for p in prs}

for n in (407, 408, 409, 411):
    s, pr = call(f"/repos/{OWNER}/{REPO}/pulls/{n}")
    d = {"status": s}
    if s == 200:
        d.update({"head": pr["head"]["sha"][:7], "mergeable": pr.get("mergeable"),
                  "mergeable_state": pr.get("mergeable_state"), "merged": pr.get("merged"),
                  "state": pr.get("state")})
        s2, cr = call(f"/repos/{OWNER}/{REPO}/commits/{pr['head']['sha']}/check-runs?per_page=100")
        if s2 == 200:
            d["runs"] = [{"name": r["name"], "conclusion": r.get("conclusion"),
                          "status": r.get("status")} for r in cr.get("check_runs", [])]
        else:
            d["runs_error"] = s2
    out[f"pr{n}"] = d

print(json.dumps(out, indent=2))
