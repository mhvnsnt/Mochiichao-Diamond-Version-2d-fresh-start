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
        with urllib.request.build_opener(NoRedirect()).open(req, timeout=30) as r:
            return json.loads(r.read().decode())
    except urllib.error.HTTPError as e:
        return {"error": e.code, "body": e.read().decode()[:500]}
R="mhvnsnt/Mochiichao-Diamond-Version-2d-fresh-start"
out={}
out["repo"]=get(f"/repos/{R}")
out["main_branch"]=get(f"/repos/{R}/branches/main")
out["open_pulls"]=get(f"/repos/{R}/pulls?state=open&per_page=100")
for n in (99,100,101):
    out[f"pr{n}"]=get(f"/repos/{R}/pulls/{n}")
    out[f"pr{n}_checks"]=get(f"/repos/{R}/commits/{out[f'pr{n}'].get('head',{}).get('sha','')}/check-runs") if out[f"pr{n}"].get("head") else {}
# main tree recursive count (may be large; use truncated flag)
out["main_tree"]=get(f"/repos/{R}/git/trees/{out['main_branch'].get('commit',{}).get('sha','')}?recursive=1")
def summarize(d):
    if isinstance(d, dict) and "error" in d: return d
    return d
print("MAIN:", out["main_branch"].get("commit",{}).get("sha"), out["main_branch"].get("commit",{}).get("commit",{}).get("message","")[:120])
print("REPO private:", out["repo"].get("private"), "fork:", out["repo"].get("fork"), "default:", out["repo"].get("default_branch"))
pulls=out["open_pulls"]
if isinstance(pulls, list):
    print("OPEN PRs:", len(pulls))
    for p in pulls: print(" ", p["number"], p["title"][:100], "| state:", p.get("mergeable_state"), "| head:", p["head"]["sha"][:8], "| base:", p["base"]["ref"])
else: print("OPEN PRs error:", pulls)
for n in (99,100,101):
    p=out[f"pr{n}"]
    print(f"PR{n}:", p.get("state"), p.get("merged"), "mergeable:", p.get("mergeable"), "mergeable_state:", p.get("mergeable_state"), "head:", p.get("head",{}).get("sha"), "base:", p.get("base",{}).get("ref"))
t=out["main_tree"]
if isinstance(t, dict) and "tree" in t:
    sprites=[e for e in t["tree"] if e["path"].startswith("src/assets/sprites-2d/")]
    print("MAIN TREE entries:", len(t["tree"]), "truncated:", t.get("truncated"), "sprites-2d:", len(sprites))
    print("FREE-STACK doc present:", any(e["path"]=="docs/FREE-STACK-PRODUCTION-NOTES.md" for e in t["tree"]))
else: print("MAIN TREE error:", t)
out["gh_pages"]=get(f"/repos/{R}/branches/gh-pages")
print("GH-PAGES:", out["gh_pages"].get("commit",{}).get("sha") if isinstance(out["gh_pages"],dict) else out["gh_pages"])
json.dump(out, open("/home/hatch/workspace/goals/mochiichao-fresh-start-repo/hidden_files/autonomous-20261029-0755-check.json","w"), indent=1, default=str)
print("written check json")
