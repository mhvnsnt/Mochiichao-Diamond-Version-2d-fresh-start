#!/usr/bin/env python3
import json, subprocess, os
def run(path):
    r = subprocess.run(["python3", os.path.expanduser("~/workspace/custom-connectors/custom.github-api/bin/github_api.py"), "read", "--path", path], capture_output=True, text=True, timeout=60)
    out = r.stdout.strip()
    try:
        return json.loads(out), r.returncode
    except Exception as e:
        return {"parse_error": str(e), "raw_head": out[:500]}, r.returncode
me_r = subprocess.run(["python3", os.path.expanduser("~/workspace/custom-connectors/custom.github-api/bin/github_api.py"), "me"], capture_output=True, text=True, timeout=60)
try:
    me = json.loads(me_r.stdout); login = me.get("login")
except Exception:
    login = None
main, rc1 = run("/repos/mhvnsnt/Mochiichao-Diamond-Version-2d-fresh-start/commits/main")
prs, rc2 = run("/repos/mhvnsnt/Mochiichao-Diamond-Version-2d-fresh-start/pulls?state=open&per_page=100")
pages, rc3 = run("/repos/mhvnsnt/Mochiichao-Diamond-Version-2d-fresh-start/pages")
result = {
    "login": login,
    "main_sha": main.get("sha") if isinstance(main, dict) else None,
    "main_date": ((main.get("commit") or {}).get("committer") or {}).get("date") if isinstance(main, dict) else None,
    "main_message": ((main.get("commit") or {}).get("message") or "")[:200] if isinstance(main, dict) else None,
    "open_pr_numbers": sorted([p.get("number") for p in prs]) if isinstance(prs, list) else None,
    "open_pr_count": len(prs) if isinstance(prs, list) else None,
    "pages_error": pages.get("error") if isinstance(pages, dict) else None,
    "me_rc": me_r.returncode,
    "rc": [rc1, rc2, rc3],
    "note": "Fresh firsthand API reads this run (me + commits/main + pulls + pages) via custom.github-api helper read."
}
print(json.dumps(result, indent=2))
with open(os.path.expanduser("~/workspace/goals/mochiichao-fresh-start-repo/hidden_files/sprite-art-github-20261205-0516.json"), "w") as f:
    json.dump(result, f, indent=2)
