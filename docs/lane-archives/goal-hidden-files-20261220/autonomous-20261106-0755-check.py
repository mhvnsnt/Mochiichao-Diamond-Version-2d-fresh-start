import json, subprocess, urllib.request, urllib.error

REPO = "mhvnsnt/Mochiichao-Diamond-Version-2d-fresh-start"
BASE = f"https://api.github.com/repos/{REPO}"
HELPER = "/home/hatch/workspace/custom-connectors/custom.github-api/bin/github_api.py"

def auth_get(path):
    r = subprocess.run(["python3", HELPER, "read", "--path", path],
                       capture_output=True, text=True, timeout=60)
    try:
        return json.loads(r.stdout)
    except Exception:
        return {"_error": r.stdout[:300] + r.stderr[:300]}

def get(path):
    req = urllib.request.Request(BASE + path, headers={"User-Agent": "mochiichao-autonomous-check"})
    try:
        with urllib.request.urlopen(req, timeout=20) as resp:
            return resp.status, json.load(resp)
    except urllib.error.HTTPError as e:
        return e.code, None
    except Exception as e:
        return f"error:{e}", None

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
s, ghp = get("/branches/gh-pages")
out["gh_pages_branch_status"] = s
req = urllib.request.Request("https://mhvnsnt.github.io/Mochiichao-Diamond-Version-2d-fresh-start/",
                             headers={"User-Agent": "mochiichao-autonomous-check"})
try:
    with urllib.request.urlopen(req, timeout=20) as resp:
        out["live_pages_status"] = resp.status
except urllib.error.HTTPError as e:
    out["live_pages_status"] = e.code
except Exception as e:
    out["live_pages_status"] = f"error:{e}"

with open("/home/hatch/workspace/goals/mochiichao-fresh-start-repo/hidden_files/autonomous-continue-20261106-0755.json", "w") as f:
    json.dump(out, f, indent=1)
print(json.dumps(out, indent=1))
