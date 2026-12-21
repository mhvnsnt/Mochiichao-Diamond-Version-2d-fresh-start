#!/usr/bin/env python3
"""Verify PR #426 merge on main: list PR files, compare blob SHA + size on main tree."""
import json, sys, urllib.request, urllib.error
sys.path.insert(0, "/opt/muse/skills/custom-connector-setup/bin")
from dynamic_credentials import add_surrogate_to_request
OWNER = "mhvnsnt"
REPO = "Mochiichao-Diamond-Version-2d-fresh-start"

class NoRedirect(urllib.request.HTTPRedirectHandler):
    def redirect_request(self, *args):
        raise RuntimeError("redirect refused")

def call(path):
    req = urllib.request.Request("https://api.github.com" + path, method="GET")
    req.add_header("Accept", "application/vnd.github+json")
    req.add_header("X-GitHub-Api-Version", "2022-11-28")
    req.add_header("User-Agent", "Muse-GitHub-Api")
    add_surrogate_to_request(req, "custom.github-api", allowed_hosts=["api.github.com"])
    with urllib.request.build_opener(NoRedirect()).open(req, timeout=180) as resp:
        body = resp.read().decode()
        return resp.status, json.loads(body) if body else {}

_, main = call(f"/repos/{OWNER}/{REPO}/branches/main")
main_sha = main["commit"]["sha"]
print("MAIN:", main_sha)
_, mc = call(f"/repos/{OWNER}/{REPO}/commits/{main_sha}")
print("MERGE COMMIT:", mc["commit"]["message"].splitlines()[0])
print("AUTHOR:", mc["commit"]["author"]["name"], "| COMMITTER:", mc["commit"]["committer"]["name"],
      "| DATE:", mc["commit"]["committer"]["date"])
_, files = call(f"/repos/{OWNER}/{REPO}/pulls/426/files?per_page=100")
print("PR426 FILES:", len(files))
_, tree = call(f"/repos/{OWNER}/{REPO}/git/trees/{main_sha}?recursive=1")
by_path = {t["path"]: t for t in tree.get("tree", [])}
ok = 0
for f in files:
    t = by_path.get(f["filename"])
    if t and t.get("sha") == f["sha"]:
        print(f"  MATCH {f['filename']} sha={f['sha'][:8]}")
        ok += 1
    else:
        print(f"  MISMATCH/MISSING {f['filename']} pr_sha={f.get('sha')} main={t.get('sha') if t else None}")
print(f"BLOB VERIFICATION: {ok}/{len(files)} MATCH on main {main_sha[:8]}")
