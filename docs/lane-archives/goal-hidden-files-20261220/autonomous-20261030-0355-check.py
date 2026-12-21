import sys, json, urllib.request, urllib.error
sys.path.insert(0, "/opt/muse/skills/custom-connector-setup/bin")
from dynamic_credentials import add_surrogate_to_request
class NoRedirect(urllib.request.HTTPRedirectHandler):
    def redirect_request(self, *args):
        raise RuntimeError("redirect refused")
def get(path):
    url="https://api.github.com"+path
    req=urllib.request.Request(url)
    req.add_header("Accept","application/vnd.github+json"); req.add_header("X-GitHub-Api-Version","2022-11-28"); req.add_header("User-Agent","Muse-GitHub-Api")
    add_surrogate_to_request(req,"custom.github-api",allowed_hosts=["api.github.com"])
    try:
        with urllib.request.build_opener(NoRedirect()).open(req,timeout=30) as r:
            return json.loads(r.read().decode())
    except urllib.error.HTTPError as e:
        return {"error":e.code,"body":e.read().decode()[:500]}
repo="/repos/mhvnsnt/Mochiichao-Diamond-Version-2d-fresh-start"
for label,path in [("main_branch",repo+"/branches/main"),("gh_pages_branch",repo+"/branches/gh-pages"),("open_prs",repo+"/pulls?state=open&per_page=100"),("recent_commits",repo+"/commits?per_page=10&sha=main")]:
    d=get(path)
    if isinstance(d,dict) and "error" in d:
        print(label, d); continue
    if label=="main_branch":
        c=d.get("commit",{}); print(label, d.get("name"), c.get("sha"), c.get("commit",{}).get("message","")[:120], c.get("commit",{}).get("committer",{}).get("date"))
    elif label=="gh_pages_branch":
        c=d.get("commit",{}); print(label, c.get("sha"), c.get("commit",{}).get("message","")[:120], c.get("commit",{}).get("committer",{}).get("date"))
    elif label=="open_prs":
        print(label, "count", len(d))
        for pr in d: print(" PR",pr["number"],pr["title"][:110],"head:",pr["head"]["ref"],"mergeable_state:",pr.get("mergeable_state"))
    elif label=="recent_commits":
        for cm in d: print(" commit",cm["sha"][:12],cm["commit"]["message"].split("\n")[0][:110],cm["commit"]["committer"]["date"])
