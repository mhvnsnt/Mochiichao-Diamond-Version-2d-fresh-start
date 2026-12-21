import json, urllib.request

REPO = "mhvnsnt/Mochiichao-Diamond-Version-2d-fresh-start"
BASE = f"https://api.github.com/repos/{REPO}"

def get(path):
    req = urllib.request.Request(BASE + path, headers={"User-Agent": "mochiichao-autonomous-check"})
    try:
        with urllib.request.urlopen(req, timeout=20) as r:
            return r.status, json.load(r)
    except urllib.error.HTTPError as e:
        return e.code, None

out = {}
s, repo = get("")
out["repo_private"] = repo.get("private") if repo else None
out["repo_fork"] = repo.get("fork") if repo else None
out["repo_has_pages"] = repo.get("has_pages") if repo else None
out["repo_default_branch"] = repo.get("default_branch") if repo else None
s, main = get("/commits/main")
out["main_head_sha"] = main["sha"] if main else None
out["main_head_msg"] = main["commit"]["message"].split("\n")[0] if main else None
out["main_head_date"] = main["commit"]["committer"]["date"] if main else None
s, prs = get("/pulls?state=open&per_page=100")
out["open_prs"] = [p["number"] for p in prs] if prs else None
out["open_pr_count"] = len(prs) if prs else None
s, pages = get("/pages")
out["pages_api_status"] = s
s, ghp = get("/branches/gh-pages")
out["gh_pages_branch_status"] = s
# live site
req = urllib.request.Request("https://mhvnsnt.github.io/Mochiichao-Diamond-Version-2d-fresh-start/", headers={"User-Agent": "mochiichao-autonomous-check"})
try:
    with urllib.request.urlopen(req, timeout=20) as r:
        out["live_pages_status"] = r.status
except urllib.error.HTTPError as e:
    out["live_pages_status"] = e.code
except Exception as e:
    out["live_pages_status"] = f"error:{e}"

with open("/home/hatch/workspace/goals/mochiichao-fresh-start-repo/hidden_files/autonomous-continue-20261106-0515.json", "w") as f:
    json.dump(out, f, indent=1)
print(json.dumps(out, indent=1))
