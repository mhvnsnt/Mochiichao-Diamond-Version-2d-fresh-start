#!/usr/bin/env python3
"""Autonomous continue check-only run 2026-11-10 09:10 CST. Re-runs the API/liveness checks.
Derived from the 08:45 script in hidden_files (autonomous-20261110-0845-check.py),
plus repo-metadata and gh-pages-branch checks for the visibility flag raised 08:50."""
import json, urllib.request, urllib.error, hashlib, subprocess
R = "/repos/mhvnsnt/Mochiichao-Diamond-Version-2d-fresh-start"
H = ["python3", "/home/hatch/workspace/custom-connectors/custom.github-api/bin/github_api.py", "read", "--path"]
out = {"checked_at": "2026-11-10 09:10 CST"}

def gh(path):
    r = subprocess.run(H + [path], capture_output=True, text=True, timeout=60)
    try:
        return r.returncode, json.loads(r.stdout)
    except Exception:
        return r.returncode, {"raw": r.stdout[:300], "stderr": r.stderr[:300]}

rc, main = gh(R + "/commits/main")
out["main_rc"] = rc
if rc == 0 and isinstance(main, dict) and "sha" in main:
    out["main_status"] = 200
    out["main_sha"] = main["sha"]
    out["main_date"] = main["commit"]["committer"]["date"]
    out["main_msg"] = main["commit"]["message"][:120]
else:
    out["main_status"] = None
    out["main_body"] = json.dumps(main)[:300]

rc2, prs = gh(R + "/pulls?state=open&per_page=100")
out["prs_rc"] = rc2
if rc2 == 0 and isinstance(prs, list):
    out["prs_status"] = 200
    out["open_prs"] = sorted(p["number"] for p in prs)
    out["open_prs_count"] = len(prs)
else:
    out["prs_status"] = None
    out["prs_body"] = json.dumps(prs)[:300]

rc3, repo = gh(R)
out["repo_rc"] = rc3
if rc3 == 0 and isinstance(repo, dict) and "full_name" in repo:
    out["repo_status"] = 200
    out["repo_private"] = repo.get("private")
    out["repo_fork"] = repo.get("fork")
    out["repo_description"] = (repo.get("description") or "")[:160]
    out["repo_default_branch"] = repo.get("default_branch")
    out["repo_pushed_at"] = repo.get("pushed_at")
else:
    out["repo_status"] = None
    out["repo_body"] = json.dumps(repo)[:300]

rc4, ghp = gh(R + "/branches/gh-pages")
out["gh_pages_rc"] = rc4
if rc4 == 0 and isinstance(ghp, dict) and "name" in ghp:
    out["gh_pages_branch"] = True
    out["gh_pages_sha"] = ghp.get("commit", {}).get("sha")
else:
    out["gh_pages_branch"] = False
    out["gh_pages_body"] = json.dumps(ghp)[:200]

def fetch(u):
    try:
        with urllib.request.urlopen(u, timeout=30) as r:
            b = r.read()
            return r.status, len(b), hashlib.md5(b).hexdigest(), None
    except urllib.error.HTTPError as e:
        b = e.read()
        return e.code, len(b), hashlib.md5(b).hexdigest(), None
    except Exception as e:
        return None, None, None, str(e)

s, n, m, e = fetch("https://mhvnsnt.github.io/Mochiichao-Diamond-Version-2d-fresh-start/")
out["pages_http"] = s; out["pages_bytes"] = n; out["pages_md5"] = m; out["pages_error"] = e
s, n, m, e = fetch("https://mochiichao-fresh-start.netlify.app/")
out["netlify_http"] = s; out["netlify_bytes"] = n; out["netlify_error"] = e

try:
    d = subprocess.run(["df", "-h", "/home/hatch", "/tmp"], capture_output=True, text=True, timeout=15)
    out["disk_df"] = d.stdout.strip()
except Exception as e:
    out["disk_error"] = str(e)

print(json.dumps(out, indent=2))
with open("/tmp/autonomous-20261110-0910-check.json", "w") as f:
    json.dump(out, f, indent=2)
