#!/usr/bin/env python3
"""Autonomous continue check-only run — AUTHENTICATED GitHub checks.
Created 2026-11-12 04:00 CST after the unauthenticated API (60/hr, shared egress IP)
was exhausted. Use this script (or the github_api.py read calls) for all future
runs — do NOT go back to unauthenticated api.github.com calls.
Usage: python3 autonomous-20261112-0425-check.py   (writes /tmp/check-HHMM.out)"""
import json, subprocess, hashlib, re, sys
sys.path.insert(0, "/home/hatch/workspace/custom-connectors/custom.github-api/bin")
import importlib.util
spec = importlib.util.spec_from_file_location(
    "gh", "/home/hatch/workspace/custom-connectors/custom.github-api/bin/github_api.py")
gh = importlib.util.module_from_spec(spec)
spec.loader.exec_module(gh)
import urllib.request, urllib.error
R = "/repos/mhvnsnt/Mochiichao-Diamond-Version-2d-fresh-start"
# github_api.get() exits(1) on HTTP error; wrap reads that may 404 (gh-pages).
def read(path):
    try:
        return gh.get(path)
    except SystemExit:
        return None
main = read(R + "/commits/main")
prs = read(R + "/pulls?state=open&per_page=100")
def pr(n):
    return read(f"{R}/pulls/{n}")
def runs(sha):
    d = read(f"{R}/commits/{sha}/check-runs") or {}
    return [{"name": c["name"], "conclusion": c["conclusion"], "status": c["status"]}
            for c in d.get("check_runs", [])]
p407, p408, p409 = pr(407), pr(408), pr(409)
ghb = read(R + "/branches/gh-pages")
pages = subprocess.run(["curl", "-s", "-o", "/tmp/pages-0425.html", "-w", "%{http_code} %{size_download}",
                        "https://mhvnsnt.github.io/Mochiichao-Diamond-Version-2d-fresh-start/"],
                       capture_output=True, text=True).stdout.strip()
md5 = hashlib.md5(open("/tmp/pages-0425.html", "rb").read()).hexdigest()
net = subprocess.run(["curl", "-s", "-o", "/tmp/netlify-0425.html", "-w", "%{http_code}",
                      "https://mochiichao-fresh-start.netlify.app/"],
                     capture_output=True, text=True).stdout.strip()
netbody = open("/tmp/netlify-0425.html", "rb").read().decode(errors="replace")
rid = re.search(r'"request_id":"([^"]+)"', netbody)
out = {
    "main_head": main["sha"], "main_date": main["commit"]["committer"]["date"],
    "main_message": main["commit"]["message"][:120],
    "open_pr_count": len(prs),
    "open_prs": [{"number": p["number"], "head": p["head"]["sha"]} for p in prs],
    "pr407": {"head": p407["head"]["sha"], "mergeable": p407.get("mergeable"),
              "mergeable_state": p407.get("mergeable_state"), "runs": runs(p407["head"]["sha"])},
    "pr408": {"head": p408["head"]["sha"], "mergeable": p408.get("mergeable"),
              "mergeable_state": p408.get("mergeable_state"), "runs": runs(p408["head"]["sha"])},
    "pr409": {"head": p409["head"]["sha"], "mergeable": p409.get("mergeable"),
              "mergeable_state": p409.get("mergeable_state"), "runs": runs(p409["head"]["sha"])},
    "gh_pages_branch": (ghb or {}).get("name"),
    "pages_http": pages, "pages_md5": md5,
    "netlify_http": net, "netlify_request_id": rid.group(1) if rid else None,
    "netlify_body_snippet": netbody[:200],
}
with open("/tmp/check-0425.out", "w") as f:
    json.dump(out, f, indent=2)
print(json.dumps(out, indent=2))
