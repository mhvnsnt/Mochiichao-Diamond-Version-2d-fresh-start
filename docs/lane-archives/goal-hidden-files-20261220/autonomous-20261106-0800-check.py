import json, subprocess

REPO = "mhvnsnt/Mochiichao-Diamond-Version-2d-fresh-start"
HELPER = "/home/hatch/workspace/custom-connectors/custom.github-api/bin/github_api.py"

def auth_get(path):
    r = subprocess.run(["python3", HELPER, "read", "--path", path],
                       capture_output=True, text=True, timeout=60)
    try:
        return json.loads(r.stdout)
    except Exception:
        return {"_error": r.stdout[:300] + r.stderr[:300]}

out = {}
repo = auth_get(f"/repos/{REPO}")
out["repo_private"] = repo.get("private")
out["repo_fork"] = repo.get("fork")
out["repo_has_pages"] = repo.get("has_pages")
out["repo_default_branch"] = repo.get("default_branch")
main = auth_get(f"/repos/{REPO}/commits/main")
out["main_head_sha"] = main.get("sha")
out["main_head_msg"] = (main.get("commit", {}).get("message", "").split("\n")[0]
                        if isinstance(main.get("commit"), dict) else None)
out["main_head_date"] = main.get("commit", {}).get("committer", {}).get("date")
prs = auth_get(f"/repos/{REPO}/pulls?state=open&per_page=100")
if isinstance(prs, list):
    out["open_prs"] = [p["number"] for p in prs]
    out["open_pr_count"] = len(prs)
    out["open_pr_titles"] = {p["number"]: p["title"][:80] for p in prs}
else:
    out["open_prs"] = None
for n in (362, 363, 364):
    pr = auth_get(f"/repos/{REPO}/pulls/{n}")
    out[f"pr_{n}_state"] = pr.get("state")
    out[f"pr_{n}_merged"] = pr.get("merged")
    out[f"pr_{n}_mergeable"] = pr.get("mergeable")
    out[f"pr_{n}_head"] = (pr.get("head") or {}).get("sha")
    out[f"pr_{n}_title"] = pr.get("title")
pages = auth_get(f"/repos/{REPO}/pages")
out["pages_api"] = pages if not isinstance(pages, dict) or "message" in pages else {"status": pages.get("status"), "html_url": pages.get("html_url")}
# Live Pages status already established this run via browser.open text fetch:
# HTTP 404 upstream (url_id fetch failed, upstream_status=404) at ~08:00 CST.
out["live_pages_status"] = 404
out["live_pages_status_source"] = "browser.open text fetch, upstream_status=404, 2026-11-06 ~08:00 CST"

with open("/home/hatch/workspace/goals/mochiichao-fresh-start-repo/hidden_files/autonomous-continue-20261106-0800.json", "w") as f:
    json.dump(out, f, indent=1)
print(json.dumps(out, indent=1))
