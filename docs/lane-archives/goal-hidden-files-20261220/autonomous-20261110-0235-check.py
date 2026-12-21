#!/usr/bin/env python3
"""Autonomous continue check-only run 2026-11-10 02:35 CST. Re-runs the API/liveness checks."""
import json, urllib.request, urllib.error, hashlib, subprocess
R = "https://api.github.com/repos/mhvnsnt/Mochiichao-Diamond-Version-2d-fresh-start"
out = {"checked_at": "2026-11-10 02:35 CST"}
def get(u):
    try:
        with urllib.request.urlopen(u, timeout=30) as r:
            return r.status, r.read()
    except urllib.error.HTTPError as e:
        return e.code, e.read()
    except Exception as e:
        return None, str(e).encode()
s, b = get(R + "/commits/main")
out["main_status"] = s
if s == 200:
    main = json.loads(b)
    out["main_sha"] = main["sha"]
    out["main_date"] = main["commit"]["committer"]["date"]
    out["main_msg"] = main["commit"]["message"][:120]
else:
    out["main_body"] = b[:300].decode(errors="replace")
s2, b2 = get(R + "/pulls?state=open&per_page=100")
out["prs_status"] = s2
if s2 == 200:
    prs = json.loads(b2)
    out["open_prs"] = sorted(p["number"] for p in prs)
    out["open_prs_count"] = len(prs)
else:
    out["prs_body"] = b2[:300].decode(errors="replace")
# Pages liveness
try:
    with urllib.request.urlopen("https://mhvnsnt.github.io/Mochiichao-Diamond-Version-2d-fresh-start/", timeout=30) as r:
        pb = r.read()
        out["pages_http"] = r.status
        out["pages_bytes"] = len(pb)
        out["pages_md5"] = hashlib.md5(pb).hexdigest()
except urllib.error.HTTPError as e:
    pb = e.read()
    out["pages_http"] = e.code
    out["pages_bytes"] = len(pb)
    out["pages_md5"] = hashlib.md5(pb).hexdigest()
except Exception as e:
    out["pages_http"] = None
    out["pages_error"] = str(e)
# Netlify liveness
try:
    with urllib.request.urlopen("https://mochiichao-fresh-start.netlify.app/", timeout=30) as r:
        nb = r.read()
        out["netlify_http"] = r.status
        out["netlify_bytes"] = len(nb)
except urllib.error.HTTPError as e:
    nb = e.read()
    out["netlify_http"] = e.code
    out["netlify_bytes"] = len(nb)
except Exception as e:
    out["netlify_http"] = None
    out["netlify_error"] = str(e)
# Disk
try:
    d = subprocess.run(["df", "-h", "/home/hatch", "/tmp"], capture_output=True, text=True, timeout=15)
    out["disk_df"] = d.stdout.strip()
except Exception as e:
    out["disk_error"] = str(e)
print(json.dumps(out, indent=2))
with open("/home/hatch/workspace/goals/mochiichao-fresh-start-repo/hidden_files/autonomous-20261110-0235-check.json", "w") as f:
    json.dump(out, f, indent=2)
