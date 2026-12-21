import json, sys, urllib.request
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
            return r.status, json.loads(r.read().decode())
    except urllib.error.HTTPError as e:
        return e.code, e.read().decode()[:300]
R="mhvnsnt/Mochiichao-Diamond-Version-2d-fresh-start"
out={}
s,repo=get(f"/repos/{R}"); out["repo"]={"status":s,"private":repo.get("private"),"fork":repo.get("fork"),"created":repo.get("created_at"),"pushed":repo.get("pushed_at"),"default":repo.get("default_branch"),"size":repo.get("size")}
print("repo", out["repo"])
s,main=get(f"/repos/{R}/branches/main"); out["main_branch"]={"status":s,"sha":main.get("commit",{}).get("sha") if isinstance(main,dict) else main}
print("main branch", out["main_branch"])
s,commits=get(f"/repos/{R}/commits?per_page=5"); out["recent_commits"]=[{"sha":c["sha"][:12],"date":c["commit"]["committer"]["date"],"msg":c["commit"]["message"][:120]} for c in commits] if isinstance(commits,list) else commits
print("recent commits", out["recent_commits"])
s,prs=get(f"/repos/{R}/pulls?state=open&per_page=20"); out["open_prs"]=[{"number":p["number"],"title":p["title"][:100],"head":p["head"]["ref"],"state":p.get("state")} for p in prs] if isinstance(prs,list) else prs
print("open PRs", out["open_prs"])
s,br=get(f"/repos/{R}/branches?per_page=100"); out["branches"]=[b["name"] for b in br] if isinstance(br,list) else br
print("branches", out["branches"])
s,gp=get(f"/repos/{R}/branches/gh-pages"); out["gh_pages_branch"]={"status":s}
print("gh-pages", out["gh_pages_branch"])
s,old=get(f"/repos/{R}/commits/7769803b72326b8c5dae73b21777c0270600902c"); out["old_head_reachable"]={"status":s}
print("old head", out["old_head_reachable"])
main_sha = out["main_branch"].get("sha")
if main_sha:
    s,tree=get(f"/repos/{R}/git/trees/{main_sha}?recursive=1")
    if isinstance(tree,dict) and "tree" in tree:
        out["main_tree_entries"]=len(tree["tree"]); out["main_tree_truncated"]=tree.get("truncated")
        out["main_sprite_files"]=len([t["path"] for t in tree["tree"] if t["path"].startswith("src/assets/sprites-2d/")])
        print("tree entries", out["main_tree_entries"], "sprites", out["main_sprite_files"], "truncated", out["main_tree_truncated"])
    else:
        out["tree_error"]=str(tree)[:300]; print("tree error", out["tree_error"])
json.dump(out, open("/home/hatch/workspace/goals/mochiichao-fresh-start-repo/hidden_files/autonomous-20261030-0515.json","w"), indent=1)
print("written 0515.json")
