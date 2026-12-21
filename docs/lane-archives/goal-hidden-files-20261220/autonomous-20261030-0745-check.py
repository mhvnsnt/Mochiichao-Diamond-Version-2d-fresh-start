import json, sys, urllib.request, urllib.error
sys.path.insert(0, "/opt/muse/skills/custom-connector-setup/bin")
from dynamic_credentials import add_surrogate_to_request
class NoRedirect(urllib.request.HTTPRedirectHandler):
    def redirect_request(self, *args): raise RuntimeError("redirect refused")
def get(path):
    req = urllib.request.Request("https://api.github.com"+path)
    req.add_header("Accept","application/vnd.github+json"); req.add_header("X-GitHub-Api-Version","2022-11-28"); req.add_header("User-Agent","Muse-GitHub-Api")
    add_surrogate_to_request(req, "custom.github-api", allowed_hosts=["api.github.com"])
    try:
        with urllib.request.build_opener(NoRedirect()).open(req, timeout=60) as r:
            return json.loads(r.read().decode())
    except urllib.error.HTTPError as e:
        return {"error": e.code, "body": e.read().decode()[:500]}
    except Exception as e:
        return {"error": "exception", "body": str(e)[:500]}
R="mhvnsnt/Mochiichao-Diamond-Version-2d-fresh-start"
out={}
out["repo"]=get(f"/repos/{R}")
out["main_branch"]=get(f"/repos/{R}/branches/main")
out["main_commit"]=get(f"/repos/{R}/commits/main")
out["open_pulls"]=get(f"/repos/{R}/pulls?state=open&per_page=100")
out["pr28"]=get(f"/repos/{R}/pulls/28")
out["recent_closed"]=get(f"/repos/{R}/pulls?state=closed&per_page=10&sort=updated&direction=desc")
main_sha=out["main_branch"].get("commit",{}).get("sha")
print("MAIN:", main_sha)
print("MAIN MSG:", out["main_branch"].get("commit",{}).get("commit",{}).get("message","")[:160])
print("REPO private:", out["repo"].get("private"), "fork:", out["repo"].get("fork"), "default:", out["repo"].get("default_branch"))
print("MAIN COMMIT author date:", out["main_commit"].get("commit",{}).get("author",{}).get("date"), "parents:", [p["sha"][:8] for p in out["main_commit"].get("parents",[])])
pulls=out["open_pulls"]
if isinstance(pulls, list):
    print("OPEN PRs:", len(pulls))
    for p in pulls: print("  #", p["number"], p["title"][:110], "| mergeable_state:", p.get("mergeable_state"), "| head:", p["head"]["sha"][:8], "| base:", p["base"]["ref"])
else: print("OPEN PRs error:", pulls)
print("PR28:", out["pr28"].get("state"), "merged:", out["pr28"].get("merged"), "merged_at:", out["pr28"].get("merged_at"), "head:", out["pr28"].get("head",{}).get("sha"))
if isinstance(out["recent_closed"], list):
    for p in out["recent_closed"][:5]: print("  CLOSED #", p["number"], p.get("merged_at"), p["title"][:100])
# main tree (sprite count only)
if main_sha:
    t=get(f"/repos/{R}/git/trees/{main_sha}?recursive=1")
    if isinstance(t, dict) and "tree" in t:
        sprites=[e for e in t["tree"] if e["path"].startswith("src/assets/sprites-2d/")]
        print("MAIN TREE entries:", len(t["tree"]), "truncated:", t.get("truncated"), "sprites-2d:", len(sprites))
        out["main_tree_summary"]={"entries": len(t["tree"]), "truncated": t.get("truncated"), "sprites": len(sprites)}
    else: print("MAIN TREE error:", t)
json.dump(out, open("/home/hatch/workspace/goals/mochiichao-fresh-start-repo/hidden_files/autonomous-20261030-0745-check.json","w"), indent=1, default=str)
print("written check json")
