#!/usr/bin/env python3
"""Shared GitHub API helper for push-everything (surrogate auth, no token printed)."""
import json, sys, time, urllib.request, urllib.error
sys.path.insert(0, "/opt/muse/skills/custom-connector-setup/bin")
from dynamic_credentials import add_surrogate_to_request

OWNER = "mhvnsnt"
REPO = "Mochiichao-Diamond-Version-2d-fresh-start"
MIRROR = "Mochiichao-Diamond-Version-2d--mirror"

class ApiError(Exception):
    def __init__(self, code, body):
        super().__init__(f"API {code}: {body[:400]}")
        self.code = code; self.body = body

def api(method, path, data=None, repo=REPO, timeout=120):
    url = f"https://api.github.com/repos/{OWNER}/{repo}{path}" if path.startswith("/") else path
    req = urllib.request.Request(
        url,
        data=json.dumps(data).encode() if data is not None else None,
        headers={"Accept": "application/vnd.github+json",
                 "X-GitHub-Api-Version": "2022-11-28",
                 "User-Agent": "muse-push-everything-human-lane",
                 **({"Content-Type": "application/json"} if data is not None else {})},
        method=method)
    add_surrogate_to_request(req, "custom.github-api", allowed_hosts=["api.github.com"])
    try:
        with urllib.request.urlopen(req, timeout=timeout) as r:
            body = r.read()
            return r.status, (json.loads(body.decode()) if body else {}), dict(r.headers)
    except urllib.error.HTTPError as e:
        raise ApiError(e.code, e.read().decode(errors="replace"))

def rate_remaining():
    _, d, _ = api("GET", "https://api.github.com/rate_limit")
    c = d["resources"]["core"]
    return c["remaining"], c["reset"]

def main_head(repo=REPO):
    _, d, _ = api("GET", "/branches/main", repo=repo)
    return d["commit"]["sha"], d["commit"]["commit"]["tree"]["sha"]
