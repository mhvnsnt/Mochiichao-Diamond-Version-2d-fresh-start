#!/usr/bin/env python3
"""Merge PR #412 after gate green + mergeable clean — 22:20 run."""
import json, sys, urllib.request, urllib.error
sys.path.insert(0, "/opt/muse/skills/custom-connector-setup/bin")
from dynamic_credentials import add_surrogate_to_request
REPO = "mhvnsnt/Mochiichao-Diamond-Version-2d-fresh-start"
class NoRedirect(urllib.request.HTTPRedirectHandler):
    def redirect_request(self, *a): raise RuntimeError("redirect refused")
def req(method, path, payload=None):
    url = "https://api.github.com" + path
    data = json.dumps(payload).encode() if payload is not None else None
    r = urllib.request.Request(url, data=data, method=method)
    r.add_header("Accept", "application/vnd.github+json")
    r.add_header("X-GitHub-Api-Version", "2022-11-28")
    r.add_header("User-Agent", "Muse-GitHub-Api")
    if data: r.add_header("Content-Type", "application/json")
    add_surrogate_to_request(r, "custom.github-api", allowed_hosts=["api.github.com"])
    try:
        with urllib.request.build_opener(NoRedirect()).open(r, timeout=120) as resp:
            body = resp.read()
            return resp.status, json.loads(body.decode()) if body else {}
    except urllib.error.HTTPError as e:
        return e.code, {"body": e.read().decode(errors="replace")[:800]}
s, res = req("PUT", f"/repos/{REPO}/pulls/412/merge",
             {"merge_method": "merge", "commit_title": "Battle-math: live wild-encounter damage tests (v5.2 acceptance 3-6)"})
print("MERGE PUT:", s)
print(json.dumps(res, indent=2)[:1500])
with open("/home/hatch/workspace/goals/mochiichao-fresh-start-repo/hidden_files/battle-math-pwr-20261112-pr412-merge-2220.json", "w") as f:
    json.dump({"status": s, "result": res}, f, indent=2)
