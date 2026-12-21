#!/usr/bin/env python3
"""Check-only verification for autonomous-continue run 2026-11-06 10:15 CST.
Re-verifies the facts recorded in autonomous-continue-20261106-1015.json
against live GitHub API + Pages, so a later run can re-check this run.
Read-only: no repo writes, no publishes, no PRs."""
import json
import subprocess
import urllib.request

REPO = "mhvnsnt/Mochiichao-Diamond-Version-2d-fresh-start"
EXPECTED_HEAD = "1af28b384d6351435e8e7fe3ba31706a6a1cd252"
EXPECTED_OPEN = [47, 48, 49, 50, 51, 52, 53, 54, 55, 56, 57, 58, 223, 312, 363]


def gh(path):
    with urllib.request.urlopen(
        f"https://api.github.com/repos/{REPO}/{path}", timeout=20
    ) as r:
        return json.load(r)


def main():
    head = gh("commits/main")
    assert head["sha"] == EXPECTED_HEAD, f"main head moved: {head['sha']}"
    prs = gh("pulls?state=open&per_page=100")
    nums = sorted(p["number"] for p in prs)
    assert nums == EXPECTED_OPEN, f"open PR set changed: {nums}"
    repo = gh("")
    assert repo["has_pages"] is False, "has_pages flipped"
    assert repo["private"] is False, "repo visibility flipped"
    code = subprocess.run(
        ["curl", "-s", "-o", "/dev/null", "-w", "%{http_code}", "-m", "20",
         f"https://mhvnsnt.github.io/{REPO.split('/')[1]}/"],
        capture_output=True, text=True, timeout=30,
    ).stdout.strip()
    assert code == "404", f"Pages HTTP changed: {code}"
    print("10:15 check OK: head, open PRs (15), has_pages=false, Pages 404 all match log.")


if __name__ == "__main__":
    main()
