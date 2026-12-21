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
            return r.status, json.loads(r.read().decode())
    except urllib.error.HTTPError as e:
        return e.code, {"error": e.read().decode(errors="replace")}
out={}
s, main = get("/repos/mhvnsnt/Mochiichao-Diamond-Version-2d-fresh-start/branches/main")
out["branch_main"] = {"status": s, "sha": main.get("commit",{}).get("sha") if isinstance(main,dict) else None,
  "message": main.get("commit",{}).get("commit",{}).get("message") if isinstance(main,dict) else None,
  "parents": main.get("commit",{}).get("parents") if isinstance(main,dict) else None}
s, prs = get("/repos/mhvnsnt/Mochiichao-Diamond-Version-2d-fresh-start/pulls?state=open&per_page=50")
out["open_prs_status"] = s
out["open_prs"] = [{"number":p["number"],"title":p["title"],"state":p["state"],"head":p["head"]["ref"],"base":p["base"]["ref"],"merged":p.get("merged_at")} for p in prs] if isinstance(prs,list) else prs
for n in (99,100,101):
    s, pr = get(f"/repos/mhvnsnt/Mochiichao-Diamond-Version-2d-fresh-start/pulls/{n}")
    out[f"pr{n}"] = {"status": s, "state": pr.get("state"), "merged": pr.get("merged"), "mergeable_state": pr.get("mergeable_state"), "title": pr.get("title"), "head_sha": pr.get("head",{}).get("sha"), "base": pr.get("base",{}).get("ref")} if isinstance(pr,dict) else pr
s, sp = get("/repos/mhvnsnt/Mochiichao-Diamond-Version-2d-fresh-start/contents/src/assets/sprites-2d?ref=main")
out["sprites_dir"] = {"status": s, "count": len(sp) if isinstance(sp,list) else None, "raw": sp if not isinstance(sp,list) else None}
s, doc = get("/repos/mhvnsnt/Mochiichao-Diamond-Version-2d-fresh-start/contents/docs/FREE-STACK-PRODUCTION-NOTES.md?ref=main")
out["free_stack_doc"] = {"status": s, "size": doc.get("size") if isinstance(doc,dict) else None}
json.dump(out, open("/home/hatch/workspace/goals/mochiichao-fresh-start-repo/hidden_files/autonomous_20261029_0225.json","w"), indent=1)
print(json.dumps(out, indent=1)[:4000])
