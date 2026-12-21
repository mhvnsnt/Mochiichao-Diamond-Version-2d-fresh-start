#!/usr/bin/env python3
"""Autonomous continue 10:20 check: main head, gh-pages, open PRs, PR #499/#501, recently closed PRs (read-only)."""
import json, sys, urllib.error, urllib.request
sys.path.insert(0, "/opt/muse/skills/custom-connector-setup/bin")
from dynamic_credentials import add_surrogate_to_request

OWNER = "mhvnsnt"; REPO = "Mochiichao-Diamond-Version-2d-fresh-start"
OUT = "/home/hatch/workspace/goals/mochiichao-fresh-start-repo/hidden_files/autonomous-continue-2026-10-28-1020-check.json"

class NoRedirect(urllib.request.HTTPRedirectHandler):
    def redirect_request(self, *args):
        raise RuntimeError("redirect refused")

def call(method, path):
    req = urllib.request.Request("https://api.github.com" + path, method=method)
    req.add_header("Accept", "application/vnd.github+json")
    req.add_header("X-GitHub-Api-Version", "2022-11-28")
    req.add_header("User-Agent", "Muse-GitHub-Api")
    add_surrogate_to_request(req, "custom.github-api", allowed_hosts=["api.github.com"])
    try:
        with urllib.request.build_opener(NoRedirect()).open(req, timeout=180) as resp:
            body = resp.read().decode()
            return resp.status, json.loads(body) if body else {}
    except urllib.error.HTTPError as e:
        print(f"HTTP {e.code} {method} {path}: {e.read().decode()[:500]}", flush=True)
        raise

def main():
    _, main = call("GET", f"/repos/{OWNER}/{REPO}/branches/main")
    main_sha = main["commit"]["sha"]
    print("MAIN:", main_sha, main["commit"]["commit"]["message"][:200])
    _, gp = call("GET", f"/repos/{OWNER}/{REPO}/branches/gh-pages")
    print("GH-PAGES:", gp["commit"]["sha"])
    _, prs = call("GET", f"/repos/{OWNER}/{REPO}/pulls?state=open&per_page=100")
    print("OPEN PRs:", [(p["number"], p["title"][:60]) for p in prs])
    _, closed = call("GET", f"/repos/{OWNER}/{REPO}/pulls?state=closed&per_page=10")
    merged_recent = [(p["number"], p.get("merged_at"), p["title"][:60]) for p in closed if p.get("merged_at")]
    print("RECENT MERGED:", merged_recent)
    result = {"main_sha": main_sha, "main_message": main["commit"]["commit"]["message"],
              "gh_pages_sha": gp["commit"]["sha"],
              "open_prs": [p["number"] for p in prs],
              "recent_merged": merged_recent}
    for n in (499, 501):
        _, p = call("GET", f"/repos/{OWNER}/{REPO}/pulls/{n}")
        _, files = call("GET", f"/repos/{OWNER}/{REPO}/pulls/{n}/files")
        print(f"PR{n}:", p["state"], p.get("mergeable"), p.get("mergeable_state"),
              "head:", p["head"]["sha"][:8], "base:", p["base"]["sha"][:8],
              "files:", [(f["filename"], f["additions"], f["deletions"]) for f in files])
        result[f"pr{n}"] = {"state": p["state"], "mergeable": p.get("mergeable"),
                            "mergeable_state": p.get("mergeable_state"),
                            "head": p["head"]["sha"], "base": p["base"]["sha"],
                            "files": [(f["filename"], f["additions"], f["deletions"]) for f in files]}
    with open(OUT, "w") as f:
        json.dump(result, f, indent=2)
    print("WROTE", OUT)
    return 0

if __name__ == "__main__":
    sys.exit(main())
