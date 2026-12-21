#!/usr/bin/env python3
"""Check-only verification for autonomous-continue run 2026-11-06 11:50 CST.
Re-verifies main head + open PR set + repo flags via authenticated GitHub API,
plus disk. Read-only: no repo writes, no publishes, no PRs."""
import json, subprocess, shutil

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
    total, used, free = shutil.disk_usage("/home/hatch")
    tmp = shutil.disk_usage("/tmp")
    print(f"11:50 check OK: head {head['sha'][:8]}, open PRs (15) unchanged, "
          f"has_pages=false, private=false; disk free {free//2**30}G "
          f"({used*100//total}% used); /tmp free {tmp.free//2**20}M "
          f"({tmp.used*100//tmp.total}% used).")

if __name__ == "__main__":
    main()
