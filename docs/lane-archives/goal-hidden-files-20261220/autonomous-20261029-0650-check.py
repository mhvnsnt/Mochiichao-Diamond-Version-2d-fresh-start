#!/usr/bin/env python3
"""Check-only: main head, sprites dir, FREE-STACK doc, open PRs. No writes to GitHub."""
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
out["main_status"] = s
out["main_sha"] = main.get("sha") if isinstance(main, dict) else None
out["main_message"] = main.get("commit", {}).get("message") if isinstance(main, dict) else None
out["main_parents"] = len(main.get("parents", [])) if isinstance(main, dict) else None

s, sprites = get(f"/repos/{REPO}/contents/src/assets/sprites-2d")
out["sprites_status"] = s
out["sprites_count"] = len(sprites) if isinstance(sprites, list) else None

s, doc = get(f"/repos/{REPO}/contents/docs/FREE-STACK-PRODUCTION-NOTES.md")
out["doc_status"] = s
out["doc_size"] = doc.get("size") if isinstance(doc, dict) else None

s, prs = get(f"/repos/{REPO}/pulls?state=open&per_page=100")
out["prs_status"] = s
prs_out = []
if isinstance(prs, list):
    for pr in prs:
        n = pr["number"]
        s2, detail = get(f"/repos/{REPO}/pulls/{n}")
        prs_out.append({
            "number": n, "title": pr.get("title"),
            "head": pr.get("head", {}).get("sha"),
            "mergeable_state": detail.get("mergeable_state") if isinstance(detail, dict) else None,
            "mergeable": detail.get("mergeable") if isinstance(detail, dict) else None,
        })
out["open_prs"] = prs_out
out["open_pr_count"] = len(prs_out)
print(json.dumps(out, indent=2))
