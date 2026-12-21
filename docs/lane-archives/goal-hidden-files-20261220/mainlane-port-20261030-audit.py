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
        return e.code, {"error": e.read().decode()[:500]}
BASE="/home/hatch/workspace/goals/mochiichao-fresh-start-repo/hidden_files/"
F="mhvnsnt/Mochiichao-Diamond-Version-2d-fresh-start"
C="mhvnsnt/Mochiichao-Crystal-Version-2d"
def branch(repo, name):
    s,b=get(f"/repos/{repo}/branches/{name}")
    sha=b.get('commit',{}).get('sha') if isinstance(b,dict) else None
    print(f"{repo} {name}: {s} {sha}")
    return sha
def tree(repo, sha):
    s,t=get(f"/repos/{repo}/git/trees/{sha}?recursive=1")
    entries=t.get('tree',[]) if isinstance(t,dict) else []
    print(f"  tree {s} entries={len(entries)} truncated={t.get('truncated')}")
    blobs={e['path']:(e['sha'],e.get('size')) for e in entries if e['type']=='blob'}
    return blobs
out={}
for repo, label in [(F,"fresh"),(C,"crystal")]:
    s,r=get(f"/repos/{repo}"); print(f"{label} repo: {s} private={r.get('private')} fork={r.get('fork')} default={r.get('default_branch')} size_kb={r.get('size')} has_pages={r.get('has_pages')}")
    out[f"{label}_repo"]={"private":r.get('private'),"fork":r.get('fork'),"default":r.get('default_branch'),"size_kb":r.get('size'),"has_pages":r.get('has_pages')}
refs={}
refs['fresh_main']=branch(F,"main")
refs['fresh_m1_playable']=branch(F,"feat/m1-playable-start")
refs['fresh_m1_dojo1']=branch(F,"feat/m1-dojo1-playthrough")
refs['crystal_main']=branch(C,"main")
refs['crystal_m1_playable']=branch(C,"feat/m1-playable-start")
refs['crystal_m1_dojo1']=branch(C,"feat/m1-dojo1-playthrough")
refs['crystal_m1_cover']=branch(C,"feat/m1-cover")
out['refs']=refs
s,prs=get(f"/repos/{C}/pulls?state=open&per_page=100")
print(f"crystal open PRs: {s} {len(prs) if isinstance(prs,list) else prs}")
for p in prs if isinstance(prs,list) else []:
    print(f"  Crystal #{p['number']} {p['title'][:110]} base={p['base']['ref']} head={p['head']['ref']}@{p['head']['sha'][:8]}")
out['crystal_open_prs']=[[p['number'],p['title'],p['base']['ref'],p['head']['ref']] for p in prs] if isinstance(prs,list) else []
s,prs2=get(f"/repos/{F}/pulls?state=open&per_page=100")
print(f"fresh open PRs: {s} {len(prs2) if isinstance(prs2,list) else prs2}")
for p in prs2 if isinstance(prs2,list) else []:
    print(f"  Fresh #{p['number']} {p['title'][:110]} base={p['base']['ref']} head={p['head']['ref']}@{p['head']['sha'][:8]}")
out['fresh_open_prs']=[[p['number'],p['title'],p['base']['ref'],p['head']['ref']] for p in prs2] if isinstance(prs2,list) else []
# Pages
s,pg=get(f"/repos/{C}/pages"); print(f"crystal pages API: {s} {pg}")
out['crystal_pages']=pg
s,gh=get(f"/repos/{C}/branches/gh-pages"); print(f"crystal gh-pages: {s} {gh.get('commit',{}).get('sha') if isinstance(gh,dict) else gh}")
trees={}
for key, (repo, sha) in {
 'fresh_main':(F,refs['fresh_main']),
 'crystal_main':(C,refs['crystal_main']),
 'crystal_m1_playable':(C,refs['crystal_m1_playable']),
 'crystal_m1_dojo1':(C,refs['crystal_m1_dojo1']),
 'crystal_m1_cover':(C,refs['crystal_m1_cover']),
}.items():
    print(f"tree {key} {sha}")
    trees[key]=tree(repo, sha)
    json.dump(trees[key], open(BASE+f"mainlane-port-tree-{key}.json","w"))
    out[f"{key}_blobs"]=len(trees[key])
fm=trees['fresh_main']
for dest in ['crystal_main','crystal_m1_playable','crystal_m1_dojo1','crystal_m1_cover']:
    d=trees[dest]
    missing=[p for p in fm if p not in d]
    differ=[p for p in fm if p in d and d[p][0]!=fm[p][0]]
    extra=[p for p in d if p not in fm]
    print(f"DIFF fresh_main -> {dest}: missing={len(missing)} differ={len(differ)} extra_on_dest={len(extra)} identical={len(fm)-len(missing)-len(differ)}")
    out[f"diff_{dest}"]={"missing":len(missing),"differ":len(differ),"extra":len(extra),"identical":len(fm)-len(missing)-len(differ),
      "missing_paths":missing,"differ_paths":differ,"extra_paths":extra}
json.dump(out, open(BASE+"mainlane-port-20261030-audit.json","w"), indent=1)
print("written audit json + tree jsons")
