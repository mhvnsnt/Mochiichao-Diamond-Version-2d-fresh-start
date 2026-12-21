#!/usr/bin/env python3
"""Autonomous continue check-only run 2026-11-11 23:40 CST. Re-runs the API/liveness checks."""
import json, urllib.request, urllib.error, subprocess, hashlib
R = "https://api.github.com/repos/mhvnsnt/Mochiichao-Diamond-Version-2d-fresh-start"
def get(u):
    try:
        with urllib.request.urlopen(u, timeout=30) as r:
            return r.status, r.read()
    except urllib.error.HTTPError as e:
        return e.code, e.read()
s, b = get(R + "/commits/main")
main = json.loads(b)
s2, b2 = get(R + "/pulls?state=open&per_page=100")
prs = json.loads(b2)
def pr(n):
    st, bb = get(R + f"/pulls/{n}")
    return json.loads(bb) if st == 200 else {"error": st}
def runs(sha):
    st, bb = get(R + f"/commits/{sha}/check-runs")
    if st != 200:
        return {"error": st}
    d = json.loads(bb)
    return [{"name": c["name"], "conclusion": c["conclusion"], "status": c["status"]}
            for c in d.get("check_runs", [])]
p407, p408, p409 = pr(407), pr(408), pr(409)
s4, b4 = get(R + "/branches/gh-pages")
gh = json.loads(b4) if s4 == 200 else None
pages = subprocess.run(["curl", "-s", "-o", "/tmp/pages-2340.html", "-w", "%{http_code} %{size_download}",
                        "https://mhvnsnt.github.io/Mochiichao-Diamond-Version-2d-fresh-start/"],
                       capture_output=True, text=True).stdout.strip()
md5 = hashlib.md5(open("/tmp/pages-2340.html", "rb").read()).hexdigest()
net = subprocess.run(["curl", "-s", "-o", "/tmp/netlify-2340.html", "-w", "%{http_code}",
                      "https://mochiichao-fresh-start.netlify.app/"],
                     capture_output=True, text=True).stdout.strip()
netbody = open("/tmp/netlify-2340.html", "rb").read().decode(errors="replace")
import re
rid = re.search(r"request_id[^\"<]*", netbody)
out = {
    "main_head": main["sha"],
    "main_date": main["commit"]["committer"]["date"],
    "main_message": main["commit"]["message"][:120],
    "open_pr_count": len(prs),
    "open_prs": [{"number": p["number"], "head": p["head"]["sha"]} for p in prs],
    "pr407": {"head": p407["head"]["sha"], "mergeable": p407.get("mergeable"),
              "mergeable_state": p407.get("mergeable_state"), "runs": runs(p407["head"]["sha"])},
    "pr408": {"head": p408["head"]["sha"], "mergeable": p408.get("mergeable"),
              "mergeable_state": p408.get("mergeable_state"), "runs": runs(p408["head"]["sha"])},
    "pr409": {"head": p409["head"]["sha"], "mergeable": p409.get("mergeable"),
              "mergeable_state": p409.get("mergeable_state"), "runs": runs(p409["head"]["sha"])},
    "gh_pages_branch": gh["name"] if gh else None,
    "pages_http": pages, "pages_md5": md5,
    "netlify_http": net, "netlify_request_id": rid.group(0) if rid else None,
    "netlify_body_snippet": netbody[:200],
}
with open("/tmp/check-2340.out", "w") as f:
    json.dump(out, f, indent=2)
print(json.dumps(out, indent=2))
