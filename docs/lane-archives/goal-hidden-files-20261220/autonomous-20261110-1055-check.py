#!/usr/bin/env python3
"""Autonomous continue check-only run 2026-11-10 10:55 CST."""
import json, urllib.request, hashlib, subprocess, os
R = "https://api.github.com/repos/mhvnsnt/Mochiichao-Diamond-Version-2d-fresh-start"
def get(u, headers=None):
    req = urllib.request.Request(u, headers=headers or {})
    try:
        with urllib.request.urlopen(req, timeout=30) as r:
            return r.status, r.read()
    except urllib.error.HTTPError as e:
        return e.code, e.read()
s, b = get(R + "/commits/main")
main = json.loads(b)
s2, b2 = get(R + "/pulls?state=open&per_page=100")
prs = json.loads(b2)
s3, b3 = get(R)
repo = json.loads(b3)
s4, b4 = get(R + "/branches/gh-pages")
s5, b5 = get("https://mhvnsnt.github.io/Mochiichao-Diamond-Version-2d-fresh-start/")
s6, b6 = get("https://mochiichao-fresh-start.netlify.app/")
df = subprocess.run(["df", "-h", "/home/hatch", "/tmp"], capture_output=True, text=True).stdout
out = {
 "checked_at": "2026-11-10 10:55 CST",
 "main_status": s, "main_sha": main["sha"],
 "main_date": main["commit"]["committer"]["date"],
 "main_msg": main["commit"]["message"][:120],
 "prs_status": s2, "open_prs_count": len(prs),
 "open_prs": sorted(p["number"] for p in prs),
 "open_pr_heads_7char": {p["number"]: p["head"]["sha"][:7] for p in prs},
 "repo_status": s3, "repo_private": repo.get("private"), "repo_fork": repo.get("fork"),
 "repo_description": repo.get("description"),
 "gh_pages_branch_status": s4,
 "pages_http": s5, "pages_bytes": len(b5),
 "pages_md5": hashlib.md5(b5).hexdigest(),
 "netlify_http": s6, "netlify_bytes": len(b6),
 "disk_df": df.strip(),
 "workers_in_flight": 0,
}
print(json.dumps(out, indent=2, sort_keys=True))
with open("autonomous-20261110-1055-check.json", "w") as f:
    json.dump(out, f, indent=2, sort_keys=True)
