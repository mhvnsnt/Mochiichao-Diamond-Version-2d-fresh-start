#!/usr/bin/env python3
"""Probe: does the `budgets` check fail on MAIN head too, or only on PR heads?
Read-only GitHub API. Run 2026-11-12 10:25 CST."""
import json, importlib.util
spec = importlib.util.spec_from_file_location(
    "gh", "/home/hatch/workspace/custom-connectors/custom.github-api/bin/github_api.py")
gh = importlib.util.module_from_spec(spec)
spec.loader.exec_module(gh)
R = "/repos/mhvnsnt/Mochiichao-Diamond-Version-2d-fresh-start"
def runs(sha):
    d = gh.get(f"{R}/commits/{sha}/check-runs") or {}
    return [{"name": c["name"], "conclusion": c.get("conclusion"),
             "status": c.get("status"),
             "output_title": (c.get("output") or {}).get("title"),
             "output_summary": ((c.get("output") or {}).get("summary") or "")[:400]}
            for c in d.get("check_runs", [])]
main_sha = "cce252c3206926b2e8202c35a6dcce063b837ea7"
pr407_sha = "eea2b5a305d8d0985547095ced9dc432456c8298"
out = {"main_head": runs(main_sha), "pr407_head": runs(pr407_sha)}
print(json.dumps(out, indent=2))
with open("/home/hatch/workspace/goals/mochiichao-fresh-start-repo/hidden_files/budgets-main-probe-20261112-1025.json", "w") as f:
    json.dump(out, f, indent=2)
