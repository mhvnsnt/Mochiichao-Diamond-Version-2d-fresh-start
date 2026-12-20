#!/usr/bin/env python3
"""Gate-check PR 169 (white-box fix), merge if clean, re-verify main."""
import json, sys, urllib.request, urllib.error
sys.path.insert(0, "/opt/muse/skills/custom-connector-setup/bin")
from dynamic_credentials import add_surrogate_to_request
OWNER = "mhvnsnt"
REPO = "Mochiichao-Diamond-Version-2d-fresh-start"
PR = 169
ATLASES = ["dojo-student", "garden-keeper", "krix", "liberation-front",
           "mom-black", "mom-east-asian", "mom-latina", "mom-white",
           "player-a", "shopkeeper", "syndicate-grunt", "tech-tinkerer"]
EXPECTED = sorted([f"src/assets/human-characters/in-game-sheets/{a}-atlas-64x64.png"
                   for a in ATLASES] + ["docs/human-atlas-whitebox-fix-20261026.md"])


class NoRedirect(urllib.request.HTTPRedirectHandler):
    def redirect_request(self, *args):
        raise RuntimeError("redirect refused")


def call(method, path, payload=None):
    data = json.dumps(payload).encode() if payload is not None else None
    req = urllib.request.Request("https://api.github.com" + path, data=data, method=method)
    req.add_header("Accept", "application/vnd.github+json")
    req.add_header("X-GitHub-Api-Version", "2022-11-28")
    req.add_header("User-Agent", "Muse-GitHub-Api")
    if data:
        req.add_header("Content-Type", "application/json")
    add_surrogate_to_request(req, "custom.github-api", allowed_hosts=["api.github.com"])
    try:
        with urllib.request.build_opener(NoRedirect()).open(req, timeout=180) as resp:
            body = resp.read().decode()
            return resp.status, json.loads(body) if body else {}
    except urllib.error.HTTPError as e:
        print(f"HTTP {e.code} {method} {path}: {e.read().decode()[:600]}", flush=True)
        raise


_, pr = call("GET", f"/repos/{OWNER}/{REPO}/pulls/{PR}")
print(f"gate: mergeable={pr.get('mergeable')} state={pr.get('mergeable_state')} "
      f"additions={pr.get('additions')} deletions={pr.get('deletions')} "
      f"changed={pr.get('changed_files')} merged={pr.get('merged')}", flush=True)
if pr.get("merged"):
    print("ALREADY MERGED, no merge call made", flush=True)
    sys.exit(0)
if (pr.get("mergeable") is not True or pr.get("mergeable_state") != "clean"
        or pr.get("deletions") != 0 or pr.get("changed_files") != 13):
    print("ABORT: gate dirty/unknown", flush=True)
    sys.exit(2)
_, files = call("GET", f"/repos/{OWNER}/{REPO}/pulls/{PR}/files?per_page=100")
names = sorted(f["filename"] for f in files)
assert names == EXPECTED, f"file list mismatch: {names}"
print("file list matches expected 13 files, 0 deletions", flush=True)
_, merged = call("PUT", f"/repos/{OWNER}/{REPO}/pulls/{PR}/merge",
                 {"merge_method": "merge"})
print("merged:", merged.get("merged"), "sha:", merged.get("sha"), flush=True)
if not merged.get("merged"):
    print("ABORT merge failed:", json.dumps(merged)[:500], flush=True)
    sys.exit(3)
_, main = call("GET", f"/repos/{OWNER}/{REPO}/branches/main")
print("new main sha:", main["commit"]["sha"], flush=True)
