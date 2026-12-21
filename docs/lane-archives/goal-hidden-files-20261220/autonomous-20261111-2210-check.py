#!/usr/bin/env python3
"""Autonomous continue check-only run 2026-11-11 22:10 CST. Re-runs the API/liveness checks."""
import json, urllib.request, urllib.error
R = "https://api.github.com/repos/mhvnsnt/Mochiichao-Diamond-Version-2d-fresh-start"
def get(u):
    try:
        with urllib.request.urlopen(u, timeout=30) as r:
            return r.status, r.read()
    except urllib.error.HTTPError as e:
        return e.code, e.read()
s, b = get(R + "/commits/main")
main = json.loads(b)
s2, b2 = get(R + "/pulls?state=open&per_page=100")
prs = json.loads(b2)
s3, b3 = get(R + "/pulls/407")
p407 = json.loads(b3)
s4, b4 = get(R + "/branches/gh-pages")
gh = json.loads(b4) if s4 == 200 else None
import subprocess
pages = subprocess.run(["curl", "-s", "-o", "/tmp/pages-2210.html", "-w", "%{http_code} %{size_download}",
                        "https://mhvnsnt.github.io/Mochiichao-Diamond-Version-2d-fresh-start/"],
                       capture_output=True, text=True).stdout.strip()
out = {
    "main_head": main["sha"],
    "main_date": main["commit"]["committer"]["date"],
    "main_message": main["commit"]["message"][:120],
    "open_pr_count": len(prs),
    "open_prs": [{"number": p["number"], "head": p["head"]["sha"],
                  "title": p["title"][:60]} for p in prs],
    "pr407": {"number": p407["number"], "state": p407["state"],
              "head": p407["head"]["sha"], "mergeable": p407.get("mergeable"),
              "mergeable_state": p407.get("mergeable_state")},
    "gh_pages_branch": gh["name"] if gh else None,
    "gh_pages_error": None if gh else {"error": s4, "body": b4.decode()[:200]},
    "pages_http": pages,
}
with open("/tmp/check-2210.out", "w") as f:
    json.dump(out, f, indent=2)
print(json.dumps(out, indent=2))
