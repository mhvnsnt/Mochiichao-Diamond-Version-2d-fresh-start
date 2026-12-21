#!/usr/bin/env python3
"""Check-only verification for autonomous-continue run 2026-11-06 10:40 CST.
Re-verifies the facts in autonomous-continue-20261106-1040.json against
live GitHub API (authenticated helper) + Pages, so a later run can re-check.
Read-only: no repo writes, no publishes, no PRs.
NOTE: unauthenticated api.github.com calls hit 403 rate-limit this run;
use the authenticated helper (custom.github-api) for all GitHub reads."""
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
    code = subprocess.run(
        ["curl", "-s", "-o", "/dev/null", "-w", "%{http_code}", "-m", "20",
         f"https://mhvnsnt.github.io/{REPO.split('/')[1]}/"],
        capture_output=True, text=True, timeout=30,
    ).stdout.strip()
    assert code == "404", f"Pages HTTP changed: {code}"
    print("10:40 check OK: head, open PRs (15), has_pages=false, Pages 404 all match log.")

if __name__ == "__main__":
    main()
