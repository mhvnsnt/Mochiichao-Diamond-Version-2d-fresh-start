#!/usr/bin/env python3
"""Autonomous continue check-only run 2026-11-10 01:40 CST. Re-runs the API/liveness checks."""
import json, urllib.request
R = "https://api.github.com/repos/mhvnsnt/Mochiichao-Diamond-Version-2d-fresh-start"
def get(u):
    with urllib.request.urlopen(u, timeout=30) as r:
        return r.status, r.read()
s, b = get(R + "/commits/main")
main = json.loads(b)
s2, b2 = get(R + "/pulls?state=open&per_page=100")
prs = json.loads(b2)
print("main_sha:", main["sha"])
print("main_date:", main["commit"]["committer"]["date"])
print("main_msg:", main["commit"]["message"][:120])
print("open_prs:", len(prs), sorted(p["number"] for p in prs))
