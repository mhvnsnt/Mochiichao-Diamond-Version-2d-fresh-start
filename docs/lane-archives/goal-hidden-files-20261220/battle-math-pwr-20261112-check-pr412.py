#!/usr/bin/env python3
"""Check PR #412 gate state (budgets + guard checks, mergeable) — 22:16 run.

Read-only. Reuses the auth pattern from battle-math-pwr-20261112-open-pr.py.
"""
import json, sys, urllib.request, urllib.error
sys.path.insert(0, "/opt/muse/skills/custom-connector-setup/bin")
from dynamic_credentials import add_surrogate_to_request

REPO = "mhvnsnt/Mochiichao-Diamond-Version-2d-fresh-start"

class NoRedirect(urllib.request.HTTPRedirectHandler):
    def redirect_request(self, *a):
        raise RuntimeError("redirect refused")

def req(method, path, payload=None):
    url = "https://api.github.com" + path
    data = json.dumps(payload).encode() if payload is not None else None
    r = urllib.request.Request(url, data=data, method=method)
    r.add_header("Accept", "application/vnd.github+json")
    r.add_header("X-GitHub-Api-Version", "2022-11-28")
    r.add_header("User-Agent", "Muse-GitHub-Api")
    if data:
        r.add_header("Content-Type", "application/json")
    add_surrogate_to_request(r, "custom.github-api", allowed_hosts=["api.github.com"])
    try:
        with urllib.request.build_opener(NoRedirect()).open(r, timeout=120) as resp:
            body = resp.read()
            return resp.status, json.loads(body.decode()) if body else {}
    except urllib.error.HTTPError as e:
        return e.code, {"body": e.read().decode(errors="replace")[:800]}

s, pr = req("GET", f"/repos/{REPO}/pulls/412")
print("PR GET:", s)
print(" state:", pr.get("state"), "| merged:", pr.get("merged"),
      "| mergeable:", pr.get("mergeable"),
      "| mergeable_state:", pr.get("mergeable_state"))
print(" head:", pr.get("head", {}).get("sha"), "| base:", pr.get("base", {}).get("sha"))
print(" title:", pr.get("title"))
head = pr.get("head", {}).get("sha")
if head:
    s2, runs = req("GET", f"/repos/{REPO}/commits/{head}/check-runs?per_page=50")
    print("check-runs GET:", s2)
    for cr in runs.get("check_runs", []):
        print("  -", cr.get("name"), "| status:", cr.get("status"),
              "| conclusion:", cr.get("conclusion"))
    s3, suites = req("GET", f"/repos/{REPO}/commits/{head}/check-suites?per_page=20")
    print("check-suites GET:", s3)
    for cs in suites.get("check_suites", []):
        print("  suite:", cs.get("app", {}).get("slug"), "| status:", cs.get("status"),
              "| conclusion:", cs.get("conclusion"))
with open("/home/hatch/workspace/goals/mochiichao-fresh-start-repo/hidden_files/battle-math-pwr-20261112-pr412-gate-2216.json", "w") as f:
    json.dump({"pr": pr, "check_runs": runs if head else {}, "check_suites": suites if head else {}}, f, indent=2)
print("saved gate snapshot")
