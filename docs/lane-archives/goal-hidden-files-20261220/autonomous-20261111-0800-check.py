#!/usr/bin/env python3
"""Autonomous continue check-only run 2026-11-11 08:00 CST.
Authenticated github-api helper reads (unauthenticated API hits the
shared-IP rate limit 403). Pages/Netlify stay plain fetches.
Tries to write check.json into hidden_files; on quota failure falls
back to /tmp and prints JSON to stdout either way. Output filename is
derived from the run timestamp (see STAMP below)."""
import json, urllib.request, urllib.error, hashlib, subprocess, sys, os
HF = "/home/hatch/workspace/goals/mochiichao-fresh-start-repo/hidden_files"
# Output filename is derived from the run timestamp so a sed-copied
# next run writes its own file, never this run's (22:15 bug: hardcoded
# 2215 in the write path overwrote the prior run's file).
TS = "2026-11-11 08:00 CST"
STAMP = TS[:10].replace("-", "") + "-" + TS[11:16].replace(":", "")
OUT_JSON = f"autonomous-{STAMP}-check.json"
HELPER = "/home/hatch/workspace/custom-connectors/custom.github-api/bin/github_api.py"
R = "/repos/mhvnsnt/Mochiichao-Diamond-Version-2d-fresh-start"
def gh(path):
    r = subprocess.run([sys.executable, HELPER, "read", "--path", path],
                       capture_output=True, text=True, timeout=60)
    try:
        return json.loads(r.stdout)
    except Exception:
        return {"_raw_stdout": r.stdout, "_stderr": r.stderr, "_rc": r.returncode}
def get(u):
    req = urllib.request.Request(u)
    try:
        with urllib.request.urlopen(req, timeout=30) as resp:
            return resp.status, resp.read()
    except urllib.error.HTTPError as e:
        return e.code, e.read()
main = gh(R + "/commits/main")
prs = gh(R + "/pulls?state=open&per_page=100")
repo = gh(R)
ghp = gh(R + "/branches/gh-pages")
s5, b5 = get("https://mhvnsnt.github.io/Mochiichao-Diamond-Version-2d-fresh-start/")
s6, b6 = get("https://mochiichao-fresh-start.netlify.app/")
df = subprocess.run(["df", "-h", "/home/hatch", "/tmp"], capture_output=True, text=True).stdout
prs_list = prs if isinstance(prs, list) else []
out = {
 "checked_at": "2026-11-11 08:00 CST",
 "auth": "github-api helper (authenticated)",
 "main_status": 200 if isinstance(main, dict) and "sha" in main else main.get("error", "unknown"),
 "main_sha": main.get("sha") if isinstance(main, dict) else None,
 "main_date": main.get("commit", {}).get("committer", {}).get("date") if isinstance(main, dict) else None,
 "main_msg": (main.get("commit", {}).get("message", "")[:120]) if isinstance(main, dict) else None,
 "prs_status": 200 if prs_list else prs.get("error", "unknown") if isinstance(prs, dict) else "unknown",
 "open_prs_count": len(prs_list),
 "open_prs": sorted(p["number"] for p in prs_list),
 "open_pr_heads_7char": {str(p["number"]): p["head"]["sha"][:7] for p in prs_list},
 "repo_status": 200 if isinstance(repo, dict) and "full_name" in repo else repo.get("error", "unknown") if isinstance(repo, dict) else "unknown",
 "repo_private": repo.get("private") if isinstance(repo, dict) else None,
 "repo_fork": repo.get("fork") if isinstance(repo, dict) else None,
 "repo_description": repo.get("description") if isinstance(repo, dict) else None,
 "gh_pages_branch_status": ghp.get("error", 200) if isinstance(ghp, dict) else "unknown",
 "pages_http": s5, "pages_bytes": len(b5),
 "pages_md5": hashlib.md5(b5).hexdigest(),
 "netlify_http": s6, "netlify_bytes": len(b6),
 "netlify_md5": hashlib.md5(b6).hexdigest(),
 "disk_df": df.strip(),
 "workers_in_flight": 0,
}
print(json.dumps(out, indent=2, sort_keys=True))
try:
    with open(os.path.join(HF, OUT_JSON), "w") as f:
        json.dump(out, f, indent=2, sort_keys=True)
    print("HF_WRITE_OK", OUT_JSON)
except OSError as e:
    print("HF_WRITE_FAIL", e)
    with open(f"/tmp/{OUT_JSON}", "w") as f:
        json.dump(out, f, indent=2, sort_keys=True)
    print("TMP_FALLBACK_OK", f"/tmp/{OUT_JSON}")
