#!/usr/bin/env python3
"""Autonomous continue check run 2110, 2026-11-12. Read-only GitHub API checks."""
import json, subprocess

HELPER = ["python3", "/home/hatch/workspace/custom-connectors/custom.github-api/bin/github_api.py", "read"]

def read(path):
    r = subprocess.run(HELPER + ["--path", path], capture_output=True, text=True, timeout=60)
    try:
        return json.loads(r.stdout)
    except Exception:
        return {"raw_stdout": r.stdout, "raw_stderr": r.stderr, "rc": r.returncode}

out = {"run": "2110", "date": "2026-11-12"}
repo = read("/repos/mhvnsnt/Mochiichao-Diamond-Version-2d-fresh-start")
out["repo_private"] = repo.get("private")
out["repo_fork"] = repo.get("fork")
main = read("/repos/mhvnsnt/Mochiichao-Diamond-Version-2d-fresh-start/branches/main")
out["main_sha"] = main.get("commit", {}).get("sha")
out["main_date"] = main.get("commit", {}).get("commit", {}).get("committer", {}).get("date")
out["main_msg"] = main.get("commit", {}).get("commit", {}).get("message", "").split("\n")[0]
prs = read("/repos/mhvnsnt/Mochiichao-Diamond-Version-2d-fresh-start/pulls?state=open&per_page=100")
if isinstance(prs, list):
    out["open_pr_count"] = len(prs)
    out["open_prs"] = sorted(p["number"] for p in prs)
    out["open_pr_heads"] = {p["number"]: (p["head"]["sha"] or "")[:7] for p in prs}
else:
    out["open_prs_error"] = prs
print(json.dumps(out, indent=2))
with open("/tmp/autonomous-20261112-2110-check.json", "w") as f:
    json.dump(out, f, indent=2)
