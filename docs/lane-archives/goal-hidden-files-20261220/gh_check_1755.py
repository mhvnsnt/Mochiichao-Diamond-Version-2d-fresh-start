#!/usr/bin/env python3
"""Read-only GitHub checks, 2026-11-16 17:55 run. Never prints credentials."""
import json, sys, urllib.request, urllib.error
sys.path.insert(0, "/opt/muse/skills/custom-connector-setup/bin")
from dynamic_credentials import add_surrogate_to_request

def call(method, path):
    req = urllib.request.Request("https://api.github.com" + path, method=method)
    req.add_header("Accept", "application/vnd.github+json")
    req.add_header("X-GitHub-Api-Version", "2022-11-28")
    req.add_header("User-Agent", "Muse-GitHub-Api")
    add_surrogate_to_request(req, "custom.github-api", allowed_hosts=["api.github.com"])
    try:
        with urllib.request.build_opener().open(req, timeout=120) as resp:
            body = resp.read().decode()
            return resp.status, json.loads(body) if body else {}
    except urllib.error.HTTPError as e:
        return e.code, {"error": e.read().decode()[:300]}

PUB = "mhvnsnt/Mochiichao-Diamond-Version-2d-fresh-start"
s, b = call("GET", f"/repos/{PUB}/branches/main")
print(f"main: status={s} sha={b.get('commit',{}).get('sha') if isinstance(b,dict) else b} msg={(b.get('commit',{}).get('commit',{}).get('message','')[:80] if isinstance(b,dict) else '')!r}")
s, b = call("GET", f"/repos/{PUB}")
print(f"repo: status={s} has_pages={b.get('has_pages')} private={b.get('private')} fork={b.get('fork')} default={b.get('default_branch')}")
s, b = call("GET", f"/repos/{PUB}/git/ref/heads/gh-pages")
print(f"gh-pages branch: status={s} {'sha='+b['object']['sha'][:12] if s==200 else b}")
s, b = call("GET", f"/repos/{PUB}/pages")
print(f"pages api: status={s} {str(b)[:300]}")
s, b = call("GET", f"/repos/{PUB}/pulls?state=open&per_page=100")
if s == 200:
    print(f"OPEN PRs: {len(b)}")
    for pr in b:
        print(f"  #{pr['number']} {pr['head']['ref']} title={pr['title']!r}")
else:
    print("open PR list failed", s, b)
