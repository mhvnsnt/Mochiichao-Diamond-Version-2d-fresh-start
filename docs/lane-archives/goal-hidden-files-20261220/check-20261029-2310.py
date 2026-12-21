#!/usr/bin/env python3
"""Read-only autonomous-continue check, 2026-10-29 23:10 CDT run.
Main head, open PRs, sprite count on main. No writes to the repo."""
import json, sys, urllib.error, urllib.request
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
print("main_sha:", main_sha)
_, tree = get(f"/repos/{OWNER}/{REPO}/git/trees/{main_sha}?recursive=1")
entries = tree.get("tree", [])
sprites = [e for e in entries if e.get("type") == "blob" and e["path"].startswith("src/assets/sprites-2d/")]
print("tree_entries:", len(entries), "truncated:", tree.get("truncated"))
print("sprites_on_main:", len(sprites))
_, prs = get(f"/repos/{OWNER}/{REPO}/pulls?state=open&per_page=100")
print("open_prs:", len(prs))
for p in prs:
    print(f"PR #{p['number']} mergeable_state={p.get('mergeable_state')} title={p['title']!r} head={p['head']['ref']} updated={p['updated_at']}")
out = {"main_sha": main_sha, "tree_entries": len(entries), "sprites_on_main": len(sprites),
       "open_prs": [{"number": p["number"], "title": p["title"], "mergeable_state": p.get("mergeable_state"), "head": p["head"]["ref"], "updated_at": p["updated_at"]} for p in prs]}
with open("/home/hatch/workspace/goals/mochiichao-fresh-start-repo/hidden_files/check-20261029-2310.json", "w") as fh:
    json.dump(out, fh, indent=1)
print("wrote check json")
