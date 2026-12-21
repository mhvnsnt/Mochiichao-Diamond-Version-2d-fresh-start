import importlib.util, json
spec = importlib.util.spec_from_file_location("gh", "/home/hatch/workspace/custom-connectors/custom.github-api/bin/github_api.py")
gh = importlib.util.module_from_spec(spec); spec.loader.exec_module(gh)
R = "/repos/mhvnsnt/Mochiichao-Diamond-Version-2d-fresh-start"
repo = gh.get(R)
branch = gh.get(R + "/branches/main")
commits = gh.get(R + "/commits?sha=main&per_page=5")
open_prs = gh.get(R + "/pulls?state=open&per_page=30")
closed = gh.get(R + "/pulls?state=closed&per_page=5")
out = {
 "main": branch.get("commit", {}).get("sha"),
 "main_commit_date": (commits[0].get("commit", {}).get("committer", {}) or {}).get("date") if isinstance(commits, list) and commits else None,
 "repo_private": repo.get("private"), "repo_fork": repo.get("fork"),
 "recent_commits": [[c.get("sha"), (c.get("commit", {}).get("committer", {}) or {}).get("date"), (c.get("commit", {}) or {}).get("message", "")[:120]] for c in commits] if isinstance(commits, list) else commits,
 "open_prs": [[p.get("number"), p.get("title"), (p.get("head", {}) or {}).get("sha")] for p in open_prs] if isinstance(open_prs, list) else open_prs,
 "closed_recent": [[p.get("number"), p.get("merged_at"), p.get("title")] for p in closed] if isinstance(closed, list) else closed,
}
print(json.dumps(out, indent=1))
with open("/home/hatch/workspace/goals/mochiichao-fresh-start-repo/hidden_files/autonomous-check-20261102-0140.json", "w") as f:
    json.dump(out, f, indent=1)
