#!/usr/bin/env python3
"""Autonomous continue check-only run 2026-11-12 10:40 CST.
Adapted from autonomous-20261112-1030-check.py (authenticated GitHub API).
Outputs written to hidden_files (durable) — /tmp gets wiped at quota-clearance
boundaries, so snapshots live here now.
Usage: python3 autonomous-20261112-1040-check.py"""
import json, subprocess, hashlib, re, sys
import importlib.util
spec = importlib.util.spec_from_file_location(
    "gh", "/home/hatch/workspace/custom-connectors/custom.github-api/bin/github_api.py")
gh = importlib.util.module_from_spec(spec)
spec.loader.exec_module(gh)
R = "/repos/mhvnsnt/Mochiichao-Diamond-Version-2d-fresh-start"
HF = "/home/hatch/workspace/goals/mochiichao-fresh-start-repo/hidden_files"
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
pages = subprocess.run(["curl", "-s", "-o", HF + "/pages-1040.html", "-w", "%{http_code} %{size_download}",
                        "https://mhvnsnt.github.io/Mochiichao-Diamond-Version-2d-fresh-start/"],
                       capture_output=True, text=True).stdout.strip()
md5 = hashlib.md5(open(HF + "/pages-1040.html", "rb").read()).hexdigest()
net = subprocess.run(["curl", "-s", "-o", HF + "/netlify-1040.html", "-w", "%{http_code}",
                      "https://mochiichao-fresh-start.netlify.app/"],
                     capture_output=True, text=True).stdout.strip()
netbody = open(HF + "/netlify-1040.html", "rb").read().decode(errors="replace")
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
with open(HF + "/autonomous-20261112-1040-check.json", "w") as f:
    json.dump(out, f, indent=2)
print(json.dumps(out, indent=2))
