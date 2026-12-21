import json, sys
sys.path.insert(0, "/opt/muse/skills/custom-connector-setup/bin")
from dynamic_credentials import add_surrogate_to_request
import urllib.request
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
commits = get(f"/repos/{R}/commits?sha=main&per_page=12")
pulls_open = get(f"/repos/{R}/pulls?state=open&per_page=100")
out = {"main_sha": main["commit"]["sha"], "main_commit_date": main["commit"]["commit"]["committer"]["date"],
 "recent_commits": [{"sha": c["sha"], "msg": c["commit"]["message"].splitlines()[0], "date": c["commit"]["committer"]["date"]} for c in commits],
 "open_prs": [{"number": p["number"], "title": p["title"], "merged_at": p.get("merged_at")} for p in pulls_open]}
for n in [278,279,280,281,282,283,284]:
    try:
        d = get(f"/repos/{R}/pulls/{n}")
        out[f"pr{n}"] = {"state": d["state"], "merged": d.get("merged"), "merged_at": d.get("merged_at"), "merge_sha": d.get("merge_commit_sha"), "title": d["title"], "additions": d.get("additions"), "deletions": d.get("deletions"), "changed_files": d.get("changed_files")}
    except Exception as e:
        out[f"pr{n}"] = {"error": str(e)}
print(json.dumps(out, indent=1))
json.dump(out, open("/home/hatch/workspace/goals/mochiichao-fresh-start-repo/hidden_files/sprite-art-show-and-tell-2026-10-27-0736.json","w"), indent=1)
