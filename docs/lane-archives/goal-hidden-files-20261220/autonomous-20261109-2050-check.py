import json, sys, urllib.request, urllib.error, shutil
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
    except Exception as e:
        return {"error": str(e)[:200]}
def curl_status(url):
    req = urllib.request.Request(url, headers={"User-Agent":"Muse-check"})
    try:
        with urllib.request.build_opener(NoRedirect()).open(req, timeout=30) as r:
            body = r.read()
            return {"status": r.status, "bytes": len(body), "final_url": r.geturl()}
    except urllib.error.HTTPError as e:
        return {"status": e.code, "bytes": len(e.read()), "final_url": url}
    except Exception as e:
        return {"status": str(e)[:100], "bytes": 0, "final_url": url}
R="mhvnsnt/Mochiichao-Diamond-Version-2d-fresh-start"
repo=get(f"/repos/{R}")
mb=get(f"/repos/{R}/branches/main")
pulls=get(f"/repos/{R}/pulls?state=open&per_page=100")
out={}
out["checked_at_cst"]="2026-11-09 20:50 CST"
out["main_sha"]=mb.get("commit",{}).get("sha","")[:7]
out["main_full_sha"]=mb.get("commit",{}).get("sha","")
out["main_msg"]=mb.get("commit",{}).get("commit",{}).get("message","")
out["main_date"]=mb.get("commit",{}).get("commit",{}).get("committer",{}).get("date")
out["repo_private"]=repo.get("private"); out["repo_fork"]=repo.get("fork")
out["repo_has_pages"]=repo.get("has_pages"); out["repo_size_kb"]=repo.get("size")
if isinstance(pulls, list):
    out["open_pr_count"]=len(pulls)
    out["open_prs"]=[{"number":p["number"],"title":p["title"],"head":p["head"]["sha"][:7]} for p in pulls]
else:
    out["open_pr_count"]=-1; out["open_prs_error"]=pulls
out["pages"]=curl_status("https://mhvnsnt.github.io/Mochiichao-Diamond-Version-2d-fresh-start/")
out["netlify"]=curl_status("https://mochiichao-fresh-start.netlify.app/")
out["disk_home_free_gb"]=round(shutil.disk_usage("/home/hatch").free/1e9,1)
out["disk_tmp_free_mb"]=round(shutil.disk_usage("/tmp").free/1e6,1)
print(json.dumps(out, indent=1))
json.dump(out, open("/home/hatch/workspace/goals/mochiichao-fresh-start-repo/hidden_files//tmp/autonomous-20261109-2050-check.json","w"), indent=1, default=str)
print("written hidden_files//tmp/autonomous-20261109-2050-check.json")
