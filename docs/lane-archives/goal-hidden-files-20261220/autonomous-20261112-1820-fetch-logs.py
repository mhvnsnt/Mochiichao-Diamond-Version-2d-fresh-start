#!/usr/bin/env python3
"""Fetch Actions job logs for PR #409 budgets job (typecheck failure).
Uses the same dynamic_credentials surrogate as github_api.py (api.github.com
is the registered host). The logs endpoint 302-redirects to a pre-signed URL;
capture the Location, then fetch it without auth. Save + grep for TS errors."""
import sys, urllib.request, urllib.error, zipfile, io, re
sys.path.insert(0, "/opt/muse/skills/custom-connector-setup/bin")
from dynamic_credentials import add_surrogate_to_request

import os
JOB_ID = os.environ.get("JOB_ID", "130981511115")
PREFIX = os.environ.get("PREFIX", "pr409")
REPO = "mhvnsnt/Mochiichao-Diamond-Version-2d-fresh-start"
OUTDIR = "/home/hatch/workspace/goals/mochiichao-fresh-start-repo/hidden_files"

class RedirectCaptured(Exception):
    def __init__(self, url):
        self.url = url

class CaptureRedirect(urllib.request.HTTPRedirectHandler):
    def redirect_request(self, req, fp, code, msg, headers, newurl):
        raise RedirectCaptured(newurl)

url = f"https://api.github.com/repos/{REPO}/actions/jobs/{JOB_ID}/logs"
req = urllib.request.Request(url)
req.add_header("Accept", "application/vnd.github+json")
req.add_header("X-GitHub-Api-Version", "2022-11-28")
req.add_header("User-Agent", "Muse-GitHub-Api")
add_surrogate_to_request(req, "custom.github-api", allowed_hosts=["api.github.com"])
opener = urllib.request.build_opener(CaptureRedirect())
try:
    with opener.open(req, timeout=30) as resp:
        print("UNEXPECTED non-redirect:", resp.status)
        sys.exit(1)
except RedirectCaptured as rc:
    print("redirect to:", rc.url[:120], "...")
    data = urllib.request.urlopen(rc.url, timeout=60).read()
    print("log bytes:", len(data))
    text = data.decode("utf-8", errors="replace")
    with open(f"{OUTDIR}/{PREFIX}-budgets-job-log.txt", "w") as f:
        f.write(text)
    print("log chars:", len(text))
    errs = [l for l in text.splitlines() if "error TS" in l]
    print("TS error lines:", len(errs))
    for l in errs[:40]:
        print(l)
    # also print the typecheck step tail
    m = re.search(r"##\[group\]Run npx tsc --noEmit.*?(?=##\[group\]Run|\Z)", text, re.S)
    if m:
        tail = m.group(0)
        print("--- typecheck step tail (last 3000 chars) ---")
        print(tail[-3000:])
