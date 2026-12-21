#!/usr/bin/env python3
"""Autonomous continue check-only run 2026-11-10 02:15 CST. Re-runs the API/liveness checks."""
import json, urllib.request, urllib.error
R = "https://api.github.com/repos/mhvnsnt/Mochiichao-Diamond-Version-2d-fresh-start"
def get(u):
    try:
        with urllib.request.urlopen(u, timeout=30) as r:
            return r.status, r.read()
    except urllib.error.HTTPError as e:
        return e.code, e.read()
s, b = get(R + "/commits/main")
print("main_status:", s)
if s == 200:
    main = json.loads(b)
    print("main_sha:", main["sha"])
    print("main_date:", main["commit"]["committer"]["date"])
    print("main_msg:", main["commit"]["message"][:120])
else:
    print("main_body:", b[:300])
s2, b2 = get(R + "/pulls?state=open&per_page=100")
print("prs_status:", s2)
if s2 == 200:
    prs = json.loads(b2)
    print("open_prs:", len(prs), sorted(p["number"] for p in prs))
else:
    print("prs_body:", b2[:300])
