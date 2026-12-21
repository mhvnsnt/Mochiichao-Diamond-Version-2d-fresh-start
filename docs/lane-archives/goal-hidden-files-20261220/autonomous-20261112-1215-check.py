#!/usr/bin/env python3
"""Autonomous-continue 12:00 check, 2026-11-12. Fresh GitHub API + Pages + Netlify.
Writes /home/hatch/workspace/goals/mochiichao-fresh-start-repo/hidden_files/autonomous-20261112-1215-check.json (+ pages/netlify snapshots)."""
import json, subprocess, urllib.request, urllib.error, hashlib, sys

HELPER = ["python3", "/home/hatch/workspace/custom-connectors/custom.github-api/bin/github_api.py", "read", "--path"]
REPO = "mhvnsnt/Mochiichao-Diamond-Version-2d-fresh-start"
out = {"run": "1215", "date": "2026-11-12"}

def gh(path):
    r = subprocess.run(HELPER + [path], capture_output=True, text=True, timeout=60)
    try:
        return json.loads(r.stdout)
    except Exception:
        return {"error": "non-json", "stdout": r.stdout[:500], "stderr": r.stderr[:500], "rc": r.returncode}

def curl(url):
    req = urllib.request.Request(url, headers={"User-Agent": "Muse-check/1.0"})
    try:
        with urllib.request.urlopen(req, timeout=30) as resp:
            body = resp.read()
            return {"status": resp.status, "bytes": len(body),
                    "md5": hashlib.md5(body).hexdigest(), "body_head": body[:400].decode("utf-8", "replace")}
    except urllib.error.HTTPError as e:
        body = e.read()
        return {"status": e.code, "bytes": len(body),
                "md5": hashlib.md5(body).hexdigest(), "body_head": body[:400].decode("utf-8", "replace")}
    except Exception as e:
        return {"status": "error", "error": str(e)}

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

pages = curl("https://mhvnsnt.github.io/Mochiichao-Diamond-Version-2d-fresh-start/")
out["pages"] = {k: v for k, v in pages.items() if k != "body_head"}
out["pages_head"] = pages.get("body_head", "")[:200]
netlify = curl("https://mochiichao-fresh-start.netlify.app/")
out["netlify"] = {k: v for k, v in netlify.items() if k != "body_head"}
out["netlify_head"] = netlify.get("body_head", "")[:200]

with open("/home/hatch/workspace/goals/mochiichao-fresh-start-repo/hidden_files/autonomous-20261112-1215-check.json", "w") as f:
    json.dump(out, f, indent=2)
with open("/home/hatch/workspace/goals/mochiichao-fresh-start-repo/hidden_files/pages-1215.html", "wb") as f:
    try:
        with urllib.request.urlopen(urllib.request.Request(
                "https://mhvnsnt.github.io/Mochiichao-Diamond-Version-2d-fresh-start/",
                headers={"User-Agent": "Muse-check/1.0"}), timeout=30) as resp:
            f.write(resp.read())
    except urllib.error.HTTPError as e:
        f.write(e.read())
    except Exception as e:
        f.write(str(e).encode())
with open("/home/hatch/workspace/goals/mochiichao-fresh-start-repo/hidden_files/netlify-1215.html", "wb") as f:
    try:
        with urllib.request.urlopen(urllib.request.Request(
                "https://mochiichao-fresh-start.netlify.app/",
                headers={"User-Agent": "Muse-check/1.0"}), timeout=30) as resp:
            f.write(resp.read())
    except urllib.error.HTTPError as e:
        f.write(e.read())
    except Exception as e:
        f.write(str(e).encode())
print(json.dumps(out, indent=2))
