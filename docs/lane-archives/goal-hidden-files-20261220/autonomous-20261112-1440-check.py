#!/usr/bin/env python3
"""Autonomous-continue 14:35 check, 2026-11-12. Fresh GitHub API + Pages + Netlify.
Writes /tmp/autonomous-1440/autonomous-20261112-1440-check.json (+ pages/netlify snapshots);
caller tries to copy into hidden_files (home-disk creates were quota-blocked 13:00-13:15)."""
import json, subprocess, urllib.request, urllib.error, hashlib, os

HELPER = ["python3", "/home/hatch/workspace/custom-connectors/custom.github-api/bin/github_api.py", "read", "--path"]
REPO = "mhvnsnt/Mochiichao-Diamond-Version-2d-fresh-start"
OUTDIR = "/tmp/autonomous-1440"
os.makedirs(OUTDIR, exist_ok=True)
out = {"run": "1440", "date": "2026-11-12"}

def gh(path):
    r = subprocess.run(HELPER + [path], capture_output=True, text=True, timeout=60)
    try:
        return json.loads(r.stdout)
    except Exception:
        return {"error": "non-json", "stdout": r.stdout[:500], "stderr": r.stderr[:500], "rc": r.returncode}

def fetch(url):
    req = urllib.request.Request(url, headers={"User-Agent": "Muse-check/1.0"})
    try:
        with urllib.request.urlopen(req, timeout=30) as resp:
            body = resp.read()
            return resp.status, body
    except urllib.error.HTTPError as e:
        return e.code, e.read()
    except Exception as e:
        return "error", str(e).encode()

main = gh(f"/repos/{REPO}/branches/main")
out["main_head"] = main.get("commit", {}).get("sha")
out["main_date"] = main.get("commit", {}).get("commit", {}).get("committer", {}).get("date")
prs = gh(f"/repos/{REPO}/pulls?state=open&per_page=100")
if isinstance(prs, list):
    out["open_pr_count"] = len(prs)
    out["open_prs"] = [{"number": p["number"], "head": p["head"]["sha"][:7],
                        "mergeable": p.get("mergeable"), "mergeable_state": p.get("mergeable_state")} for p in prs]
else:
    out["open_prs_error"] = prs
ghp = gh(f"/repos/{REPO}/branches/gh-pages")
out["gh_pages"] = ghp.get("name") if isinstance(ghp, dict) and "name" in ghp else ghp

for key, sha in (("pr407", "eea2b5a"), ("pr408", "cc6a395"), ("pr409", "89fe948")):
    runs = gh(f"/repos/{REPO}/commits/{sha}/check-runs")
    cr = runs.get("check_runs", []) if isinstance(runs, dict) else []
    out[key] = [{"name": c.get("name"), "status": c.get("status"), "conclusion": c.get("conclusion")} for c in cr]

status, body = fetch("https://mhvnsnt.github.io/Mochiichao-Diamond-Version-2d-fresh-start/")
out["pages"] = {"status": status, "bytes": len(body), "md5": hashlib.md5(body).hexdigest()}
out["pages_head"] = body[:200].decode("utf-8", "replace")
with open(f"{OUTDIR}/pages-1440.html", "wb") as f:
    f.write(body)
status, body = fetch("https://mochiichao-fresh-start.netlify.app/")
out["netlify"] = {"status": status, "bytes": len(body), "md5": hashlib.md5(body).hexdigest()}
out["netlify_head"] = body[:300].decode("utf-8", "replace")
with open(f"{OUTDIR}/netlify-1440.html", "wb") as f:
    f.write(body)

with open(f"{OUTDIR}/autonomous-20261112-1440-check.json", "w") as f:
    json.dump(out, f, indent=2)
print(json.dumps(out, indent=2))
