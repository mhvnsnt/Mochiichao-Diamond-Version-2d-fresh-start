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
for sha in ["7769803b72326b8c5dae73b21777c0270600902c","b0de24933abacabd93f785c66cfe39e90b658d0a","93114e0d"]:
    s,c=get(f"/repos/{R}/commits/{sha}"); out[f"commit_{sha[:7]}"]={"status":s,"msg":(c.get("commit",{}).get("message","")[:120] if isinstance(c,dict) else c[:100]),"parents":len(c.get("parents",[])) if isinstance(c,dict) else None}
    print("commit", sha[:7], out[f"commit_{sha[:7]}"])
s,br=get(f"/repos/{R}/branches?per_page=100"); out["branches_count_page1"]=len(br) if isinstance(br,list) else br
print("branches page1", out["branches_count_page1"])
s,closed=get(f"/repos/{R}/pulls?state=closed&per_page=5"); out["closed_recent"]=[{"number":p["number"],"title":p["title"][:100],"closed":p.get("closed_at")} for p in closed] if isinstance(closed,list) else closed
print("closed recent", out["closed_recent"])
s,tree=get(f"/repos/{R}/git/trees/b0de24933abacabd93f785c66cfe39e90b658d0a?recursive=1")
if isinstance(tree,dict) and "tree" in tree:
    out["new_main_tree_entries"]=len(tree["tree"]); out["new_main_tree_truncated"]=tree.get("truncated")
    sprites=[t["path"] for t in tree["tree"] if t["path"].startswith("src/assets/sprites-2d/")]
    out["new_main_sprite_files"]=len(sprites)
    print("tree entries", out["new_main_tree_entries"], "sprites", out["new_main_sprite_files"], "truncated", out["new_main_tree_truncated"])
else:
    out["tree_error"]=str(tree)[:300]; print("tree error", out["tree_error"])
json.dump(out, open("/home/hatch/workspace/goals/mochiichao-fresh-start-repo/hidden_files/autonomous-20261030-0420b.json","w"), indent=1)
print("written 0420b.json")
