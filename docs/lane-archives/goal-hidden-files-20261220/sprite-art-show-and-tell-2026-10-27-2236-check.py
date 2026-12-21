#!/usr/bin/env python3
"""Sprite-art show-and-tell 2026-10-27 22:06 CDT check. Read-only GitHub API, base = 22:16 head."""
import json, sys, urllib.request
sys.path.insert(0, "/opt/muse/skills/custom-connector-setup/bin")
from dynamic_credentials import add_surrogate_to_request
OWNER = "mhvnsnt"; REPO = "Mochiichao-Diamond-Version-2d-fresh-start"
BASE = "https://api.github.com"
class NoRedirect(urllib.request.HTTPRedirectHandler):
    def redirect_request(self, *args):
        raise RuntimeError("redirect refused")
def get(path):
    req = urllib.request.Request(BASE + path, method="GET")
    req.add_header("Accept", "application/vnd.github+json")
    req.add_header("X-GitHub-Api-Version", "2022-11-28")
    req.add_header("User-Agent", "Muse-GitHub-Api")
    add_surrogate_to_request(req, "custom.github-api", allowed_hosts=["api.github.com"])
    with urllib.request.build_opener(NoRedirect()).open(req, timeout=120) as resp:
        raw = resp.read().decode()
        return resp.status, json.loads(raw) if raw else {}
_, branch = get(f"/repos/{OWNER}/{REPO}/branches/main")
main_sha = branch["commit"]["sha"]
main_msg = branch["commit"]["commit"]["message"].split("\n")[0]
main_date = branch["commit"]["commit"]["committer"]["date"]
print("main_sha:", main_sha)
print("main_msg:", main_msg)
print("main_date:", main_date)
base = "892750b557329191a25040b08b4fa35755c178ae"
_, comp = get(f"/repos/{OWNER}/{REPO}/compare/{base}...{main_sha}")
files = comp.get("files", [])
print("compare_commits:", len(comp.get("commits", [])))
print("compare_files:", len(files))
for f in files:
    print("FILE", f["filename"], f["status"])
merges = [c["sha"][:8] + " " + c["commit"]["message"].split("\n")[0] for c in comp.get("commits", []) if c["commit"]["message"].startswith("Merge")]
print("merges:", merges)
_, prs = get(f"/repos/{OWNER}/{REPO}/pulls?state=open&per_page=100")
print("open_prs:", len(prs))
for p in prs:
    print("PR", p["number"], p["title"][:110])
out = {"main_sha": main_sha, "main_msg": main_msg, "main_date": main_date,
       "compare_files": [f["filename"] for f in files],
       "compare_commits": len(comp.get("commits", [])),
       "merges": merges,
       "open_prs": [(p["number"], p["title"]) for p in prs]}
with open("/tmp/sprite_show_20261027_2236.json", "w") as fh:
    json.dump(out, fh, indent=1)
print("wrote /tmp/sprite_show_20261027_2236.json")
