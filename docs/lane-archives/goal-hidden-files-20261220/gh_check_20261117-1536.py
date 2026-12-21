import json, urllib.request, os
tok = os.environ.get("GH_TOKEN") or os.environ.get("GITHUB_TOKEN")
hdr = {"Accept":"application/vnd.github+json","User-Agent":"sprite-art-check"}
if tok: hdr["Authorization"] = "Bearer "+tok
def get(u):
    r = urllib.request.urlopen(urllib.request.Request(u, headers=hdr), timeout=30)
    return json.load(r)
main = get("https://api.github.com/repos/mhvnsnt/Mochiichao-Diamond-Version-2d-fresh-start/commits/main")
prs = get("https://api.github.com/repos/mhvnsnt/Mochiichao-Diamond-Version-2d-fresh-start/pulls?state=open&per_page=100")
out = {"main_head": main["sha"], "main_date": main["commit"]["committer"]["date"], "main_msg": main["commit"]["message"][:120], "open_prs": len(prs), "open_prs_set": sorted(p["number"] for p in prs)}
print(json.dumps(out, indent=1))
open("gh_check_20261117-1536.out.json","w").write(json.dumps(out, indent=1))
