#!/usr/bin/env python3
"""Read-only GitHub state check for the fresh-start repo, reusing the
custom.github-api connector's surrogate credential flow (same as bin/github_api.py).
No writes, no merges, no publishes. Usage: gh_pr_check.py <repo> [pr-numbers...]
Prints: open PR list, main head, gh-pages head, and per-PR state/mergeable/files."""
import json, sys, urllib.request, urllib.error
sys.path.insert(0, "/opt/muse/skills/custom-connector-setup/bin")
from dynamic_credentials import add_surrogate_to_request

REPO = sys.argv[1] if len(sys.argv) > 1 else "mhvnsnt/Mochiichao-Diamond-Version-2d-fresh-start"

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
    try:
        with urllib.request.build_opener(NoRedirect()).open(req, timeout=30) as resp:
            body = resp.read()
            return json.loads(body.decode("utf-8")) if body else {}
    except urllib.error.HTTPError as e:
        return {"error": e.code, "body": e.read().decode("utf-8", errors="replace")}

out = {}
out["open_prs"] = [
    {"number": p["number"], "title": p["title"], "head": p["head"]["ref"],
     "head_sha": p["head"]["sha"], "base": p["base"]["ref"], "url": p["html_url"],
     "created_at": p["created_at"], "updated_at": p["updated_at"]}
    for p in get(f"/repos/{REPO}/pulls?state=open&per_page=50")
    if isinstance(p, dict) and "number" in p
] if True else []
main = get(f"/repos/{REPO}/branches/main")
out["main"] = {"sha": main.get("commit", {}).get("sha"), "protected": main.get("protected")}
ghp = get(f"/repos/{REPO}/branches/gh-pages")
out["gh_pages"] = {"sha": ghp.get("commit", {}).get("sha")} if "commit" in ghp else ghp
out["prs"] = {}
for n in sys.argv[2:]:
    pr = get(f"/repos/{REPO}/pulls/{n}")
    files = get(f"/repos/{REPO}/pulls/{n}/files?per_page=100")
    out["prs"][n] = {
        "state": pr.get("state"), "merged": pr.get("merged"),
        "mergeable": pr.get("mergeable"), "mergeable_state": pr.get("mergeable_state"),
        "merge_commit_sha": pr.get("merge_commit_sha"), "merged_at": pr.get("merged_at"),
        "title": pr.get("title"), "head_sha": (pr.get("head") or {}).get("sha"),
        "head_ref": (pr.get("head") or {}).get("ref"),
        "additions": pr.get("additions"), "deletions": pr.get("deletions"),
        "changed_files": pr.get("changed_files"),
        "files": [f["filename"] for f in files if isinstance(f, dict) and "filename" in f],
    }
print(json.dumps(out, indent=2))
