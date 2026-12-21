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
            return r.status, json.loads(r.read().decode())
    except urllib.error.HTTPError as e:
        return e.code, {"error": e.read().decode()[:300]}
R="mhvnsnt/Mochiichao-Diamond-Version-2d-fresh-start"
s, repo = get(f"/repos/{R}")
print("repo:", s, "private=", repo.get("private"), "fork=", repo.get("fork"), "default=", repo.get("default_branch"), "has_pages=", repo.get("has_pages"))
s, br = get(f"/repos/{R}/branches/main")
print("main:", s, br.get("commit",{}).get("sha"), br.get("commit",{}).get("commit",{}).get("message","")[:120])
s, pulls = get(f"/repos/{R}/pulls?state=open&per_page=100")
print("open PRs:", s, len(pulls) if isinstance(pulls,list) else pulls)
for p in pulls if isinstance(pulls,list) else []:
    print(f"  #{p['number']} {p['title'][:100]} head={p['head']['sha'][:8]} mergeable={p.get('mergeable_state')}")
s, commits = get(f"/repos/{R}/commits?sha=main&per_page=5")
print("recent commits:")
for c in commits if isinstance(commits,list) else []:
    print(f"  {c['sha'][:8]} {c['commit']['message'].splitlines()[0][:110]}")
s, pulls_c = get(f"/repos/{R}/pulls?state=closed&per_page=5&sort=updated&direction=desc")
print("recent closed PRs:")
for p in pulls_c if isinstance(pulls_c,list) else []:
    print(f"  #{p['number']} merged={p.get('merged_at')} {p['title'][:100]}")
out={"repo":repo,"branch":br,"open_pulls":pulls,"commits":commits,"closed_pulls":pulls_c}
json.dump(out, open("/home/hatch/workspace/goals/mochiichao-fresh-start-repo/hidden_files/autonomous-20261030-1035.json","w"), indent=1)
print("written autonomous-20261030-1035.json")
