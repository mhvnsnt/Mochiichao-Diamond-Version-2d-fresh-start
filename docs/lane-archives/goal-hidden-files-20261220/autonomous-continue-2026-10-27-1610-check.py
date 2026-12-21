import json, sys, urllib.request
sys.path.insert(0, "/opt/muse/skills/custom-connector-setup/bin")
from dynamic_credentials import add_surrogate_to_request

class NoRedirect(urllib.request.HTTPRedirectHandler):
    def redirect_request(self, *args):
        raise RuntimeError("redirect refused")

def get(path):
    req = urllib.request.Request("https://api.github.com" + path)
    req.add_header("Accept", "application/vnd.github+json")
    req.add_header("X-GitHub-Api-Version", "2022-11-28")
    req.add_header("User-Agent", "Muse-GitHub-Api")
    add_surrogate_to_request(req, "custom.github-api", allowed_hosts=["api.github.com"])
    with urllib.request.build_opener(NoRedirect()).open(req, timeout=30) as r:
        return json.loads(r.read().decode())

REPO = "mhvnsnt/Mochiichao-Diamond-Version-2d-fresh-start"
main = get(f"/repos/{REPO}/branches/main")
commits = get(f"/repos/{REPO}/commits?sha=main&per_page=5")
prs = get(f"/repos/{REPO}/pulls?state=open&per_page=100")
ghp = get(f"/repos/{REPO}/branches/gh-pages")
pr337 = get(f"/repos/{REPO}/pulls/337")
pr338 = get(f"/repos/{REPO}/pulls/338")
pr339 = get(f"/repos/{REPO}/pulls/339")
out = {
    "main_head": {"sha": main["commit"]["sha"], "msg": main["commit"]["commit"]["message"][:200],
                  "date": main["commit"]["commit"]["committer"]["date"]},
    "main_commits": [{"sha": c["sha"], "msg": c["commit"]["message"].splitlines()[0],
                      "date": c["commit"]["committer"]["date"]} for c in commits],
    "gh_pages": {"sha": ghp["commit"]["sha"], "msg": ghp["commit"]["commit"]["message"][:200]},
    "open_count": len(prs),
    "open_prs": [{"n": p["number"], "title": p["title"], "head": p["head"]["sha"][:8],
                  "updated": p["updated_at"]} for p in prs],
    "pr338": {"mergeable": pr338.get("mergeable"), "mergeable_state": pr338.get("mergeable_state"), "merged": pr338.get("merged"), "merged_at": pr338.get("merged_at"), "merge_commit": (pr338.get("merge_commit_sha") or "")[:12], "head": pr338["head"]["sha"][:8], "updated": pr338["updated_at"]},
    "pr339": {"mergeable": pr339.get("mergeable"), "mergeable_state": pr339.get("mergeable_state"), "merged": pr339.get("merged"), "additions": pr339.get("additions"), "deletions": pr339.get("deletions"), "changed_files": pr339.get("changed_files"), "head": pr339["head"]["sha"][:8], "updated": pr339["updated_at"]},
    "pr337": {"mergeable": pr337.get("mergeable"), "mergeable_state": pr337.get("mergeable_state"),
              "head": pr337["head"]["sha"][:8], "updated": pr337["updated_at"]},
}
json.dump(out, open("/home/hatch/workspace/goals/mochiichao-fresh-start-repo/hidden_files/autonomous-continue-2026-10-27-1610.json", "w"), indent=1)
print("main:", out["main_head"]["sha"], "|", out["main_head"]["msg"])
print("gh-pages:", out["gh_pages"]["sha"], "|", out["gh_pages"]["msg"])
print("open PRs:", out["open_count"])
print("pr337:", out["pr337"])
print("pr338:", out["pr338"])
print("pr339:", out["pr339"])
for p in out["open_prs"]:
    print(f"  #{p['n']} {p['title']}")
