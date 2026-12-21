#!/usr/bin/env python3
"""Autonomous-continue 10-min check: main head, open PRs, Pages/Netlify liveness, disk.
Uses the registered custom.github-api helper (read subcommand) — no raw tokens.
Writes JSON to hidden_files/autonomous-YYYYMMDD-HHMM-check.json."""
import json, subprocess, sys, urllib.request, urllib.error, datetime, os

REPO = "mhvnsnt/Mochiichao-Diamond-Version-2d-fresh-start"
HELPER = "/home/hatch/workspace/custom-connectors/custom.github-api/bin/github_api.py"
HF = "/home/hatch/workspace/goals/mochiichao-fresh-start-repo/hidden_files"
now = datetime.datetime.now(datetime.timezone(datetime.timedelta(hours=-6)))
stamp = now.strftime("%Y%m%d-%H%M")

def gh(path):
    r = subprocess.run([sys.executable, HELPER, "read", "--path", path],
                       capture_output=True, text=True, timeout=60)
    try:
        return json.loads(r.stdout)
    except Exception:
        return {"error": "non-json", "stdout": r.stdout[:500], "stderr": r.stderr[:500]}

def fetch(url):
    req = urllib.request.Request(url, headers={"User-Agent": "Muse-check/1.0"})
    try:
        with urllib.request.urlopen(req, timeout=30) as resp:
            body = resp.read()
            return {"status": resp.status, "bytes": len(body), "final_url": resp.geturl()}
    except urllib.error.HTTPError as e:
        body = e.read()
        return {"status": e.code, "bytes": len(body), "final_url": e.geturl()}
    except Exception as e:
        return {"status": None, "bytes": 0, "error": str(e)[:200]}

def disk(path):
    st = os.statvfs(path)
    return round(st.f_bavail * st.f_frsize / (1024**3), 1), round(st.f_bavail * st.f_frsize / (1024**2), 1)

repo = gh(f"/repos/{REPO}")
main = gh(f"/repos/{REPO}/commits/main")
prs = gh(f"/repos/{REPO}/pulls?state=open&per_page=100")

out = {
    "checked_at_cst": now.strftime("%Y-%m-%d %H:%M:%S CST"),
    "main_sha": (main.get("sha") or "")[:7] if isinstance(main, dict) else None,
    "main_msg": (main.get("commit", {}).get("message", "")[:120]) if isinstance(main, dict) else None,
    "main_date": (main.get("commit", {}).get("committer", {}).get("date")) if isinstance(main, dict) else None,
    "repo_private": repo.get("private") if isinstance(repo, dict) else None,
    "repo_fork": repo.get("fork") if isinstance(repo, dict) else None,
    "repo_has_pages": repo.get("has_pages") if isinstance(repo, dict) else None,
    "repo_size_kb": repo.get("size") if isinstance(repo, dict) else None,
    "open_prs": [{"number": p["number"], "title": p["title"], "head": (p.get("head", {}) or {}).get("sha", "")[:7]}
                 for p in prs] if isinstance(prs, list) else prs,
    "open_pr_count": len(prs) if isinstance(prs, list) else None,
    "pages": fetch("https://mhvnsnt.github.io/Mochiichao-Diamond-Version-2d-fresh-start/"),
    "netlify": fetch("https://mochiichao-fresh-start.netlify.app/"),
}
home_gb, _ = disk("/home/hatch")
_, tmp_mb = disk("/tmp")
out["disk_home_free_gb"] = home_gb
out["disk_tmp_free_mb"] = tmp_mb

path = os.path.join(HF, f"autonomous-{stamp}-check.json")
with open(path, "w") as f:
    json.dump(out, f, indent=1)
print(json.dumps(out, indent=1))
print("WROTE", path)
