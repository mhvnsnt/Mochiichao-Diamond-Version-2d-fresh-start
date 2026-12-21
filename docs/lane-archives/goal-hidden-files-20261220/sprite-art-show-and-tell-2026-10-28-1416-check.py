import json, urllib.request, sys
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
print("MAIN:", main["commit"]["sha"], main["commit"]["commit"]["message"].splitlines()[0], main["commit"]["commit"]["committer"]["date"])
cmp = get(f"/repos/{R}/compare/fe8b8f841972865a0f701202f1983104c223dcbb...main")
print("COMPARE:", cmp.get("ahead_by"), "commits,", len(cmp.get("files",[])), "files")
print("PATHS:", [f["filename"] for f in cmp.get("files",[])])
for c in cmp.get("commits",[]):
    print(" COMMIT:", c["sha"][:12], c["commit"]["message"].splitlines()[0], c["commit"]["committer"]["date"])
pulls = get(f"/repos/{R}/pulls?state=open&per_page=100")
print("OPEN_PRS:", len(pulls))
for p in pulls: print(" PR:", p["number"], p["title"], p.get("created_at"))
closed = get(f"/repos/{R}/pulls?state=closed&per_page=10&sort=updated&direction=desc")
print("CLOSED:", json.dumps([{"number": p["number"], "title": p["title"], "merged_at": p.get("merged_at")} for p in closed]))
for p in pulls:
    d = get(f"/repos/{R}/pulls/{p['number']}")
    print(" DETAIL:", p["number"], "created", d.get("created_at"), "mergeable", d.get("mergeable"), "mstate", d.get("mergeable_state"), "merged", d.get("merged"), "head", (d.get("head") or {}).get("sha"), "files", d.get("changed_files"), "add", d.get("additions"), "del", d.get("deletions"))
