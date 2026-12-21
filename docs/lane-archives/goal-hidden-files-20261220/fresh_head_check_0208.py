#!/usr/bin/env python3
"""Read-only fresh-start repo check for the 02:08 CST autonomous-continue run:
main head + open PRs via custom.github-api helper. No writes to the repo."""
import json, subprocess

HELPER = "/home/hatch/workspace/custom-connectors/custom.github-api/bin/github_api.py"
REPO = "mhvnsnt/Mochiichao-Diamond-Version-2d-fresh-start"

def gh(path):
    r = subprocess.run(["python3", HELPER, "read", "--path", path],
                       capture_output=True, text=True, timeout=60)
    if r.returncode != 0:
        return {"error": (r.stdout.strip() or r.stderr.strip())[:300]}
    try:
        return json.loads(r.stdout)
    except Exception:
        return {"error": "non-JSON response: " + r.stdout[:200]}

branch = gh(f"/repos/{REPO}/branches/main")
pulls = gh(f"/repos/{REPO}/pulls?state=open&per_page=100")
out = {}
if isinstance(branch, dict) and "commit" in branch:
    c = branch["commit"]
    out["head_sha"] = c.get("sha")
    out["head_message"] = (c.get("commit", {}).get("message") or "").split("\n")[0]
    out["head_date"] = c.get("commit", {}).get("committer", {}).get("date")
else:
    out["head_error"] = str(branch)[:300]
if isinstance(pulls, list):
    out["open_prs"] = sorted(p["number"] for p in pulls)
    out["open_pr_count"] = len(pulls)
else:
    out["prs_error"] = str(pulls)[:300]
print(json.dumps(out, indent=2, sort_keys=True))
