#!/usr/bin/env python3
"""Check-only verification for autonomous-continue run 2026-11-06 12:10 CST.
Re-verifies main head + open PR set + repo flags via authenticated GitHub API,
plus disk and Pages HTTP status. Read-only: no repo writes, no publishes, no PRs."""
import json, subprocess, shutil, urllib.request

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
        "run": "2026-11-06 12:10 CST",
        "main_head": head["sha"],
        "main_head_changed_since_1150": not head_ok,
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
quota probe 2026-11-06T18:14:06Z

# --- RUN LOG 2026-11-06 12:10 CST (appended here because new-file creation is
# blocked by disk quota; canonical copy at /tmp/autonomous-20261106-1210-log.md) ---
# Check-only run; browser liveness #33 delegated.
# GitHub API: main head UNCHANGED 1af28b38 (PR #366 merge, 2026-11-06T16:00:09Z).
# Open PRs still 15, same set [47,48,49,50,51,52,53,54,55,56,57,58,223,312,363].
# Repo has_pages=false, private=false — contradicts MEMORY.md 2026-10-28 swap record.
# Pages: curl HTTP 404 (9,115 bytes). Browser liveness #33 DONE 12:11-12:12 CST
# (browser-task:80eaf78b, <1m): STILL 404 "Site not found - GitHub Pages", no game
# content/canvas/JS. 33rd straight 404 today. v5.3 playtest still blocked; Pages
# rebuild held on Mars's public-vs-private repo call.
# No workers in flight at run start. No new human-characters / title-bg-work /
# goal files since 12:05 (only other check jobs' own artifacts: ui-art 12:08,
# sprite-art check 12:06).
# DISK: 37G free / 73% used; /tmp 486M free (4%). Workspace 129G total:
# mochiichao-work 74G, cape-jones-rig 21G, goal repo dir 372M; hidden_files 20,571 entries.
# QUOTA BLOCKER: new-file creation on /home/hatch fails "Disk quota exceeded"
# from ~12:11 CST (file-write tool 2x, heredoc, cp all failed); appends to
# existing files WORK (probe APPEND OK). df shows 38G avail, so this is a
# quota (likely file-count), not raw disk full. hidden_files log + memory
# append: memory append done this run; hidden_files log lives in /tmp +
# this comment until new-file creation works again.
# No PR batch started (check-only per body step 2). Next step unchanged:
# audit-plan coding PR once gate-verified; v5.3 fixes 0/6 = 0%.
# Human lane status sent to chat 0dbbe749 (submission bc19b60b).
