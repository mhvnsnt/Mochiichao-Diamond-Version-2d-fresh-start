#!/usr/bin/env python3
"""Autonomous continue check-only run 2026-11-11 18:20 CST.
Verifies main head, open PRs, PR #407 state, gh-pages branch, Pages HTTP status.
Read-only; no push/merge/delete."""
import json, subprocess, sys, urllib.request

HELPER = "/home/hatch/workspace/custom-connectors/custom.github-api/bin/github_api.py"
REPO = "mhvnsnt/Mochiichao-Diamond-Version-2d-fresh-start"

def gh(path):
    r = subprocess.run([sys.executable, HELPER, "read", "--path", path],
                       capture_output=True, text=True, timeout=60)
    try:
        return json.loads(r.stdout)
    except Exception:
        return {"_raw": r.stdout, "_err": r.stderr, "_rc": r.returncode}

out = {}

main = gh(f"/repos/{REPO}/commits/main")
out["main_head"] = main.get("sha") if isinstance(main, dict) else None
out["main_date"] = (main.get("commit", {}) or {}).get("committer", {}).get("date") if isinstance(main, dict) else None
out["main_message"] = (main.get("commit", {}) or {}).get("message", "")[:120] if isinstance(main, dict) else None
if not out["main_head"]:
    out["main_error"] = main

prs = gh(f"/repos/{REPO}/pulls?state=open&per_page=100")
if isinstance(prs, list):
    out["open_pr_count"] = len(prs)
    out["open_prs"] = [{"number": p["number"], "head": (p.get("head") or {}).get("sha"),
                        "title": p.get("title", "")[:60]} for p in prs]
else:
    out["open_pr_error"] = prs

pr407 = gh(f"/repos/{REPO}/pulls/407")
if isinstance(pr407, dict) and "number" in pr407:
    out["pr407"] = {"number": pr407["number"], "state": pr407.get("state"),
                    "head": (pr407.get("head") or {}).get("sha"),
                    "mergeable": pr407.get("mergeable"),
                    "mergeable_state": pr407.get("mergeable_state")}
else:
    out["pr407_error"] = pr407

ghpages = gh(f"/repos/{REPO}/branches/gh-pages")
out["gh_pages_branch"] = ghpages.get("name") if isinstance(ghpages, dict) and "name" in ghpages else None
out["gh_pages_error"] = ghpages if out["gh_pages_branch"] is None else None

# Pages HTTP status (unauthenticated curl, read-only)
try:
    r = subprocess.run(["curl", "-s", "-o", "/tmp/pages-1820.html", "-w", "%{http_code} %{size_download}",
                        "https://mhvnsnt.github.io/Mochiichao-Diamond-Version-2d-fresh-start/"],
                       capture_output=True, text=True, timeout=60)
    out["pages_http"] = r.stdout.strip()
except Exception as e:
    out["pages_http_error"] = str(e)

print(json.dumps(out, indent=2))
