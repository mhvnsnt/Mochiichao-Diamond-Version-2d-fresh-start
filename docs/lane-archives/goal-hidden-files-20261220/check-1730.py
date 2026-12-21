"""Autonomous-continue 17:30 CST check-only run.

Probe 1730 (create + append in the same exec), live GitHub API main-head +
open-PRs check, Pages curl check, attempt-33 lock check. No dispatch:
dispatch is owned by the parallel parent; this parent probes, verifies,
and delivers only.
"""
import hashlib
import json
import os
import sys
import urllib.error
import urllib.request

sys.path.insert(0, "/opt/muse/skills/custom-connector-setup/bin")
from dynamic_credentials import add_surrogate_to_request

HF = "/home/hatch/workspace/goals/mochiichao-fresh-start-repo/hidden_files"


class NoRedirect(urllib.request.HTTPRedirectHandler):
    def redirect_request(self, *args):
        raise RuntimeError("redirect refused")


def gh(path):
    req = urllib.request.Request("https://api.github.com" + path)
    req.add_header("Accept", "application/vnd.github+json")
    req.add_header("X-GitHub-Api-Version", "2022-11-28")
    req.add_header("User-Agent", "Muse-GitHub-Api")
    add_surrogate_to_request(req, "custom.github-api", allowed_hosts=["api.github.com"])
    with urllib.request.build_opener(NoRedirect()).open(req, timeout=30) as r:
        return json.loads(r.read().decode())


# --- probe 1730: create + append, verified on disk in this same exec ---
probe_path = os.path.join(HF, "parent-probe-1730.txt")
with open(probe_path, "w") as f:
    f.write("parent probe 1730 23:30:00\n")
probe_size = os.path.getsize(probe_path)
probe_mtime = os.path.getmtime(probe_path)
with open(os.path.join(HF, "parent-probe-1825.txt"), "a") as f:
    f.write("[1730] FULL-OK create 23:30 CST\n")
tail = open(os.path.join(HF, "parent-probe-1825.txt")).read().splitlines()[-1]
print(f"PROBE create={probe_size}B mtime={probe_mtime} tail={tail!r}")

# --- live GitHub API: main head + open PRs ---
main = gh("/repos/mhvnsnt/Mochiichao-Diamond-Version-2d-fresh-start/commits/main")
sha = main["sha"]
print(f"MAIN sha={sha}")
prs = gh("/repos/mhvnsnt/Mochiichao-Diamond-Version-2d-fresh-start/pulls?state=open&per_page=100")
nums = sorted(p["number"] for p in prs)
print(f"OPEN_PRS count={len(nums)} nums={nums}")

# --- Pages live check ---
try:
    req = urllib.request.Request("https://mhvnsnt.github.io/Mochiichao-Diamond-Version-2d-fresh-start/")
    with urllib.request.urlopen(req, timeout=30) as r:
        body = r.read()
        status = r.status
except urllib.error.HTTPError as e:
    body = e.read()
    status = e.code
print(f"PAGES status={status} bytes={len(body)} md5={hashlib.md5(body).hexdigest()}")

# --- attempt-33 lock ---
lock = os.path.exists(os.path.join(HF, "api-sync-33.lock"))
print(f"LOCK api-sync-33.lock exists={lock}")
