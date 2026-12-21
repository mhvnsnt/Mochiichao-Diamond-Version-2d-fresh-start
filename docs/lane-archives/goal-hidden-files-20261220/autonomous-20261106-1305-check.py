#!/usr/bin/env python3
"""Check-only verification for autonomous-continue run 2026-11-06 13:05 CST.
Re-verifies main head + open PR set + repo flags via authenticated GitHub API,
plus disk and Pages HTTP status. Read-only: no repo writes, no publishes, no PRs."""
import json, subprocess, shutil, urllib.request, urllib.error

REPO = "mhvnsnt/Mochiichao-Diamond-Version-2d-fresh-start"
GH = "/home/hatch/workspace/custom-connectors/custom.github-api/bin/github_api.py"
EXPECTED_HEAD = "1af28b384d6351435e8e7fe3ba31706a6a1cd252"
EXPECTED_OPEN = [47, 48, 49, 50, 51, 52, 53, 54, 55, 56, 57, 58, 223, 312, 363]
PAGES = "https://mhvnsnt.github.io/Mochiichao-Diamond-Version-2d-fresh-start/"

def gh_read(path):
    out = subprocess.run(["python3", GH, "read", "--path", path],
                         capture_output=True, text=True, timeout=60)
    d = json.loads(out.stdout)
    assert "error" not in d, f"GitHub read failed {path}: {d}"
    return d

def main():
    head = gh_read(f"/repos/{REPO}/commits/main")
    head_ok = head["sha"] == EXPECTED_HEAD
    prs = gh_read(f"/repos/{REPO}/pulls?state=open&per_page=100")
    nums = sorted(p["number"] for p in prs)
    prs_ok = nums == EXPECTED_OPEN
    repo = gh_read(f"/repos/{REPO}")
    total, used, free = shutil.disk_usage("/home/hatch")
    tmp = shutil.disk_usage("/tmp")
    try:
        with urllib.request.urlopen(PAGES, timeout=30) as r:
            pages = r.status
            pages_bytes = len(r.read())
    except urllib.error.HTTPError as e:
        pages = e.code
        pages_bytes = len(e.read())
    print(json.dumps({
        "run": "2026-11-06 13:05 CST",
        "main_head": head["sha"],
        "main_head_changed_since_1230": not head_ok,
        "main_head_date": head.get("commit", {}).get("committer", {}).get("date"),
        "open_prs": nums,
        "open_prs_count": len(nums),
        "open_prs_changed": not prs_ok,
        "repo_private": repo["private"],
        "repo_fork": repo["fork"],
        "repo_has_pages": repo["has_pages"],
        "pages_http": pages,
        "pages_bytes": pages_bytes,
        "disk_free_gb": free // 2**30,
        "disk_used_pct": used * 100 // total,
        "tmp_free_mb": tmp.free // 2**20,
        "tmp_used_pct": tmp.used * 100 // tmp.total,
        "next_step": "audit-plan coding PR once gate-verified; v5.3 fixes 0/6 = 0% until v5.3 lands and re-playtests",
        "v53_playtest": "blocked (Pages 404)" if pages == 404 else f"Pages HTTP {pages} — recheck",
        "check_only": True,
    }, indent=2))

if __name__ == "__main__":
    main()
