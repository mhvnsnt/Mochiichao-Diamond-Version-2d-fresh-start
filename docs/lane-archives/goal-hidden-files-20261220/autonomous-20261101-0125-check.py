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
        return e.code, {"error": e.read().decode()[:300]}
R="mhvnsnt/Mochiichao-Diamond-Version-2d-fresh-start"
s,repo=get(f"/repos/{R}"); print(f"repo: {s} private={repo.get('private')} fork={repo.get('fork')} default={repo.get('default_branch')} has_pages={repo.get('has_pages')}")
s,main=get(f"/repos/{R}/branches/main"); print(f"main: {s} {main.get('commit',{}).get('sha')} {main.get('commit',{}).get('commit',{}).get('message','')[:120]}")
s,prs=get(f"/repos/{R}/pulls?state=open&per_page=20"); print(f"open PRs: {s} {len(prs) if isinstance(prs,list) else prs}")
for p in prs if isinstance(prs,list) else []: print(f"  #{p['number']} {p['title']} head={p['head']['sha'][:8]}")
s,closed=get(f"/repos/{R}/pulls?state=closed&per_page=5&sort=updated&direction=desc"); print("recent closed PRs:")
for p in closed if isinstance(closed,list) else []: print(f"  #{p['number']} merged={p.get('merged_at')} {p['title'][:100]}")
s,pages=get(f"/repos/{R}/pages"); print(f"pages API: {s} {pages}")
s,gh=get(f"/repos/{R}/branches/gh-pages"); print(f"gh-pages branch: {s} {gh.get('commit',{}).get('sha') if isinstance(gh,dict) and 'commit' in gh else gh}")
out={"main":main.get('commit',{}).get('sha'),
 "open_prs":[[p['number'],p['title']] for p in prs] if isinstance(prs,list) else [],
 "recent_closed":[[p['number'],p.get('merged_at'),p['title']] for p in closed] if isinstance(closed,list) else [],
 "repo_private":repo.get('private'),"repo_fork":repo.get('fork'),"has_pages":repo.get('has_pages'),
 "pages_status":pages,"gh_pages_branch":gh if not isinstance(gh,dict) or 'error' in gh else gh.get('commit',{}).get('sha')}
json.dump(out, open("/home/hatch/workspace/goals/mochiichao-fresh-start-repo/hidden_files/autonomous-check-20261101-0125.json","w"), indent=1)
print("written autonomous-check-20261101-0125.json")
