#!/usr/bin/env python3
"""Read-only GitHub check for autonomous-continue runs (GETs only)."""
import json, sys, urllib.request, urllib.error
sys.path.insert(0, "/opt/muse/skills/custom-connector-setup/bin")
from dynamic_credentials import add_surrogate_to_request
OWNER = "mhvnsnt"
REPO = "Mochiichao-Diamond-Version-2d-fresh-start"

class NoRedirect(urllib.request.HTTPRedirectHandler):
    def redirect_request(self, *args):
        raise RuntimeError("redirect refused")

def call(path):
    req = urllib.request.Request("https://api.github.com" + path, method="GET")
    req.add_header("Accept", "application/vnd.github+json")
    req.add_header("X-GitHub-Api-Version", "2022-11-28")
    req.add_header("User-Agent", "Muse-GitHub-Api")
    add_surrogate_to_request(req, "custom.github-api", allowed_hosts=["api.github.com"])
    try:
        with urllib.request.build_opener(NoRedirect()).open(req, timeout=180) as resp:
            body = resp.read().decode()
            return resp.status, json.loads(body) if body else {}
    except urllib.error.HTTPError as e:
        print(f"HTTP {e.code} GET {path}: {e.read().decode()[:400]}", flush=True)
        raise

_, main = call(f"/repos/{OWNER}/{REPO}/branches/main")
print("MAIN:", main["commit"]["sha"], "|", main["commit"]["commit"]["message"].splitlines()[0])
_, prs = call(f"/repos/{OWNER}/{REPO}/pulls?state=open&per_page=100")
print("OPEN PRs:", len(prs))
for p in prs:
    print(f"  #{p['number']} {p['title'][:100]} | head={p['head']['ref']} | mergeable_state={p.get('mergeable_state')}")
_, gh = call(f"/repos/{OWNER}/{REPO}/branches/gh-pages")
print("GH-PAGES:", gh["commit"]["sha"], "|", gh["commit"]["commit"]["message"].splitlines()[0])
_, p104 = call(f"/repos/{OWNER}/{REPO}/pulls/104")
print("PR104:", p104["state"], "merged:", p104["merged"], "mergeable:", p104.get("mergeable"),
      "mergeable_state:", p104.get("mergeable_state"), "|", p104["title"][:100])
