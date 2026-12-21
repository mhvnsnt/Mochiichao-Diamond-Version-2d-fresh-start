import json, sys, base64, urllib.request
sys.path.insert(0, "/opt/muse/skills/custom-connector-setup/bin")
from dynamic_credentials import add_surrogate_to_request
class NoRedirect(urllib.request.HTTPRedirectHandler):
    def redirect_request(self, *args): raise RuntimeError("redirect refused")
def get(path):
    req = urllib.request.Request("https://api.github.com"+path)
    req.add_header("Accept","application/vnd.github+json")
    req.add_header("X-GitHub-Api-Version","2022-11-28")
    req.add_header("User-Agent","Muse-GitHub-Api")
    add_surrogate_to_request(req, "custom.github-api", allowed_hosts=["api.github.com"])
    with urllib.request.build_opener(NoRedirect()).open(req, timeout=30) as r:
        return json.loads(r.read().decode())
R = "mhvnsnt/Mochiichao-Diamond-Version-2d-fresh-start"
main = get(f"/repos/{R}/branches/main")
ghp = get(f"/repos/{R}/branches/gh-pages")
idx = get(f"/repos/{R}/contents/index.html?ref=gh-pages")
html = base64.b64decode(idx["content"]).decode(errors="replace")
boots = get(f"/repos/{R}/contents/boot-sounds?ref=gh-pages")
pulls = get(f"/repos/{R}/pulls?state=open&per_page=100")
out = {
 "main_sha": main["commit"]["sha"],
 "main_commit_date": main["commit"]["commit"]["committer"]["date"],
 "gh_pages_sha": ghp["commit"]["sha"],
 "gh_pages_commit_date": ghp["commit"]["commit"]["committer"]["date"],
 "gh_pages_index_js_refs": [l.strip() for l in html.splitlines() if "index-" in l and ".js" in l],
 "boot_sounds_entries": sorted(e["name"] for e in boots) if isinstance(boots, list) else boots,
 "open_pr_count": len(pulls),
 "open_prs": [{"number": p["number"], "title": p["title"], "head": p["head"]["sha"][:8],
               "base": p["base"]["sha"][:8] if p["base"].get("sha") else None,
               "updated_at": p["updated_at"], "draft": p["draft"]} for p in pulls],
}
for p in pulls:
    d = get(f"/repos/{R}/pulls/{p['number']}")
    pr = next(x for x in out["open_prs"] if x["number"] == p["number"])
    pr.update({"mergeable": d.get("mergeable"), "mergeable_state": d.get("mergeable_state"),
               "additions": d.get("additions"), "deletions": d.get("deletions"),
               "changed_files": d.get("changed_files"), "created_at": d.get("created_at")})
print(json.dumps(out, indent=1))
json.dump(out, open("/home/hatch/workspace/goals/mochiichao-fresh-start-repo/hidden_files/autonomous-continue-2026-10-28-1550-check.json","w"), indent=1)

# Extra: recent main commits + recently closed PRs (merged)
commits = get(f"/repos/{R}/commits?sha=main&per_page=10")
print("COMMITS:" + json.dumps([{"sha": c["sha"][:8], "date": c["commit"]["committer"]["date"], "msg": c["commit"]["message"].splitlines()[0][:120]} for c in commits]))
closed = get(f"/repos/{R}/pulls?state=closed&per_page=15&sort=updated&direction=desc")
print("CLOSED:" + json.dumps([{"number": p["number"], "title": p["title"], "merged_at": p.get("merged_at"), "updated_at": p["updated_at"]} for p in closed]))
