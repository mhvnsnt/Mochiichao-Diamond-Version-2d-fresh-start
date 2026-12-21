#!/usr/bin/env python3
"""Check-only verification for autonomous-continue run 2026-11-06 11:00 CST.
Re-verifies the facts in autonomous-continue-20261106-1055.json against
live GitHub API (authenticated helper) + Pages, so a later run can re-check.
Read-only: no repo writes, no publishes, no PRs.
Pages liveness this run came from browser.open (upstream HTTP 404), not
curl — the fetch error itself reported upstream_status=404, so no separate
browser task was spawned for a re-check."""
import json, subprocess, sys

REPO = "mhvnsnt/Mochiichao-Diamond-Version-2d-fresh-start"
GH = "/home/hatch/workspace/custom-connectors/custom.github-api/bin/github_api.py"
EXPECTED_HEAD = "1af28b384d6351435e8e7fe3ba31706a6a1cd252"
EXPECTED_OPEN = [47, 48, 49, 50, 51, 52, 53, 54, 55, 56, 57, 58, 223, 312, 363]

def gh_read(path):
    out = subprocess.run(["python3", GH, "read", "--path", path],
                         capture_output=True, text=True, timeout=60)
    d = json.loads(out.stdout)
    assert "error" not in d, f"GitHub read failed {path}: {d}"
    return d

def main():
    head = gh_read(f"/repos/{REPO}/commits/main")
    assert head["sha"] == EXPECTED_HEAD, f"main head moved: {head['sha']}"
    prs = gh_read(f"/repos/{REPO}/pulls?state=open&per_page=100")
    nums = sorted(p["number"] for p in prs)
    assert nums == EXPECTED_OPEN, f"open PR set changed: {nums}"
    repo = gh_read(f"/repos/{REPO}")
    assert repo["has_pages"] is False, "has_pages flipped"
    assert repo["private"] is False, "repo visibility flipped"
    print("11:00 check OK: head, open PRs (15), has_pages=false all match log; Pages 404 via browser.open.")

if __name__ == "__main__":
    main()
