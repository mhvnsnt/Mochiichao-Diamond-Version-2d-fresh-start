#!/usr/bin/env python3
import json, subprocess, sys
H = "~/workspace/custom-connectors/custom.github-api/bin/github_api.py"
import os
H = os.path.expanduser(H)
def read(path):
    r = subprocess.run(["python3", H, "read", "--path", path], capture_output=True, text=True, timeout=60)
    if r.returncode != 0:
        return {"_error": r.stdout[-500:] + r.stderr[-500:]}
    try:
        return json.loads(r.stdout)
    except Exception as e:
        return {"_parse_error": str(e), "raw_head": r.stdout[:300]}
me = subprocess.run(["python3", H, "me"], capture_output=True, text=True, timeout=60)
try:
    me_j = json.loads(me.stdout)
    print(f"ME login={me_j.get('login')} id={me_j.get('id')} rc={me.returncode}")
except Exception:
    print(f"ME rc={me.returncode} out={me.stdout[:200]} err={me.stderr[:200]}")
main = read("/repos/mhvnsnt/Mochiichao-Diamond-Version-2d-fresh-start/commits/main")
if "_error" in main or "_parse_error" in main:
    print("MAIN ERROR", main)
else:
    print(f"MAIN sha={main.get('sha')} date={main.get('commit',{}).get('author',{}).get('date')} msg={(main.get('commit',{}).get('message') or '')[:120]!r}")
prs = read("/repos/mhvnsnt/Mochiichao-Diamond-Version-2d-fresh-start/pulls?state=open&per_page=30")
if isinstance(prs, list):
    print(f"OPEN_PRS count={len(prs)}")
    for p in prs:
        print(f" PR#{p.get('number')} {p.get('title','')[:90]!r} updated={p.get('updated_at')} head={p.get('head',{}).get('ref')}")
else:
    print("PRS ERROR", str(prs)[:500])
closed = read("/repos/mhvnsnt/Mochiichao-Diamond-Version-2d-fresh-start/pulls?state=closed&per_page=10&sort=updated&direction=desc")
if isinstance(closed, list):
    print(f"CLOSED_RECENT count={len(closed)}")
    for p in closed:
        print(f" PR#{p.get('number')} merged={bool(p.get('merged_at'))} merged_at={p.get('merged_at')} {p.get('title','')[:80]!r}")
else:
    print("CLOSED ERROR", str(closed)[:500])
repo = read("/repos/mhvnsnt/Mochiichao-Diamond-Version-2d-fresh-start")
if isinstance(repo, dict) and "full_name" in repo:
    print(f"REPO private={repo.get('private')} fork={repo.get('fork')} has_pages={repo.get('has_pages')} open_issues={repo.get('open_issues_count')} pushed={repo.get('pushed_at')}")
else:
    print("REPO ERROR", str(repo)[:500])
