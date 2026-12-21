#!/usr/bin/env python3
"""Check-only: main head, sprites dir, open PRs + mergeable_state. No writes to GitHub."""
import json, sys, urllib.request, urllib.error
sys.path.insert(0, "/opt/muse/skills/custom-connector-setup/bin")
from dynamic_credentials import add_surrogate_to_request
REPO = "mhvnsnt/Mochiichao-Diamond-Version-2d-fresh-start"
class NoRedirect(urllib.request.HTTPRedirectHandler):
    def redirect_request(self, *args):
        raise RuntimeError("redirect refused")
def get(path):
    req = urllib.request.Request("https://api.github.com" + path)
    req.add_header("Accept", "application/vnd.github+json")
    req.add_header("X-GitHub-Api-Version", "2022-11-28")
    req.add_header("User-Agent", "Muse-GitHub-Api")
    add_surrogate_to_request(req, "custom.github-api", allowed_hosts=["api.github.com"])
    try:
        with urllib.request.build_opener(NoRedirect()).open(req, timeout=30) as resp:
            body = resp.read()
            return resp.status, (json.loads(body.decode()) if body else {})
    except urllib.error.HTTPError as e:
        body = e.read().decode("utf-8", errors="replace")
        try:
            return e.code, json.loads(body)
        except Exception:
            return e.code, {"raw": body}
out = {}
s, main = get(f"/repos/{REPO}/commits/main")
out["main"] = {"status": s, "sha": main.get("sha") if isinstance(main, dict) else None,
               "commit_date": main.get("commit", {}).get("committer", {}).get("date") if isinstance(main, dict) else None}
s, sprites = get(f"/repos/{REPO}/contents/src/assets/sprites-2d")
out["sprites2d_on_main"] = {"count": len(sprites)} if isinstance(sprites, list) else {"status": s}
s, prs = get(f"/repos/{REPO}/pulls?state=open&per_page=100")
prs_out = []
if isinstance(prs, list):
    for pr in prs:
        d = {"number": pr["number"], "title": pr.get("title"),
             "head": pr.get("head", {}).get("ref"), "head_sha": pr.get("head", {}).get("sha"),
             "base": pr.get("base", {}).get("ref")}
        # mergeable_state only for the restore-line PRs (rate-friendly, matches prior runs)
        if pr["number"] in (99, 100, 101):
            s2, det = get(f"/repos/{REPO}/pulls/{pr['number']}")
            if isinstance(det, dict):
                d["mergeable_state"] = det.get("mergeable_state")
        prs_out.append(d)
out["open_prs"] = prs_out
out["open_pr_count"] = len(prs_out)
print(json.dumps(out, indent=2))
