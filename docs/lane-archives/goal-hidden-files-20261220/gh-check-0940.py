#!/usr/bin/env python3
"""Autonomous-continue check 2026-11-13 ~09:40 CST: main head, open PRs, PR #426 gate, Pages/Netlify liveness (curl in shell)."""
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
    with urllib.request.build_opener(NoRedirect()).open(req, timeout=180) as resp:
        body = resp.read().decode()
        return resp.status, json.loads(body) if body else {}

_, main = call(f"/repos/{OWNER}/{REPO}/branches/main")
print("MAIN:", main["commit"]["sha"], "|", main["commit"]["commit"]["message"].splitlines()[0])
_, prs = call(f"/repos/{OWNER}/{REPO}/pulls?state=open&per_page=100")
print("OPEN PRs:", len(prs))
for p in prs:
    print(f"  #{p['number']} {p['title'][:90]} | head={p['head']['ref']} | mergeable_state={p.get('mergeable_state')}")
_, p426 = call(f"/repos/{OWNER}/{REPO}/pulls/426")
print("PR426:", p426["state"], "merged:", p426["merged"], "mergeable:", p426.get("mergeable"),
      "mergeable_state:", p426.get("mergeable_state"), "| head", p426["head"]["sha"], "|", p426["title"])
_, checks = call(f"/repos/{OWNER}/{REPO}/commits/{p426['head']['sha']}/check-runs?per_page=20")
print("PR426 check-runs:")
for c in checks.get("check_runs", []):
    print(f"  {c['name']}: status={c['status']} conclusion={c['conclusion']}")
_, combined = call(f"/repos/{OWNER}/{REPO}/commits/{p426['head']['sha']}/status")
print("PR426 combined status:", combined.get("state"), "| statuses:", len(combined.get("statuses", [])))
