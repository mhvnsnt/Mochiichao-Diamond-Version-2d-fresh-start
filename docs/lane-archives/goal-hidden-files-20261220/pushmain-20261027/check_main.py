import json, sys, urllib.request
sys.path.insert(0, "/opt/muse/skills/custom-connector-setup/bin")
from dynamic_credentials import add_surrogate_to_request
OWNER="mhvnsnt"; REPO="Mochiichao-Diamond-Version-2d-fresh-start"
class NR(urllib.request.HTTPRedirectHandler):
    def redirect_request(self,*a): raise RuntimeError("redirect refused")
def call(p):
    req=urllib.request.Request("https://api.github.com"+p, method="GET")
    req.add_header("Accept","application/vnd.github+json"); req.add_header("X-GitHub-Api-Version","2022-11-28"); req.add_header("User-Agent","Muse-GitHub-Api")
    add_surrogate_to_request(req,"custom.github-api",allowed_hosts=["api.github.com"])
    with urllib.request.build_opener(NR()).open(req,timeout=180) as r: return json.loads(r.read().decode())
m=call(f"/repos/{OWNER}/{REPO}/branches/main")
print("MAIN:", m["commit"]["sha"], m["commit"]["commit"]["message"][:160].replace("\n"," | "))
g=call(f"/repos/{OWNER}/{REPO}/branches/gh-pages")
print("GH-PAGES:", g["commit"]["sha"])
prs=call(f"/repos/{OWNER}/{REPO}/pulls?state=open&per_page=100")
print("OPEN:", len(prs))
for p in prs: print(f"#{p['number']} {p['title'][:90]} head={p['head']['sha'][:8]} draft={p.get('draft')}")
t=call(f"/repos/{OWNER}/{REPO}/git/trees/{m['commit']['sha']}?recursive=1")
print("TREE entries:", len(t.get("tree",[])), "truncated:", t.get("truncated"))
with open("/home/hatch/workspace/goals/mochiichao-fresh-start-repo/hidden_files/pushmain-20261027/main_tree.json","w") as f: json.dump(t,f)
