import base64,hashlib,json,sys,time,urllib.request,urllib.error
sys.path.insert(0,"/opt/muse/skills/custom-connector-setup/bin")
from dynamic_credentials import add_surrogate_to_request
R="mhvnsnt/Mochiichao-Diamond-Version-2d-fresh-start"; BRANCH="muse/hud-touch-size-20261212"
class NoRedirect(urllib.request.HTTPRedirectHandler):
 def redirect_request(self,*a): raise RuntimeError("redirect refused")
def call(method,path,payload=None):
 data=json.dumps(payload).encode() if payload is not None else None
 req=urllib.request.Request("https://api.github.com"+path,data=data,method=method)
 req.add_header("Accept","application/vnd.github+json");req.add_header("X-GitHub-Api-Version","2022-11-28");req.add_header("User-Agent","Muse-GitHub-Api-autonomous-20261212-0835")
 if data: req.add_header("Content-Type","application/json")
 add_surrogate_to_request(req,"custom.github-api",allowed_hosts=["api.github.com"])
 try:
  with urllib.request.build_opener(NoRedirect()).open(req,timeout=60) as r:
   b=r.read();return r.status,(json.loads(b.decode()) if b else {})
 except urllib.error.HTTPError as e: return e.code,e.read().decode(errors="replace")[:600]
def blob_sha(d): return hashlib.sha1(b"blob "+str(len(d)).encode()+b"\x00"+d).hexdigest()
st,main=call("GET",f"/repos/{R}/commits/main"); assert st==200
MAIN=main["sha"]; print("main",MAIN[:8],flush=True)
path="src/components/game/GameShell.tsx"
st,f=call("GET",f"/repos/{R}/contents/{path}?ref=main"); assert st==200
txt=base64.b64decode(f["content"]).decode()
# WorldHud only: 11px sublabels -> 12px (text-xs), Team/Menu/wallet to 48px touch height
assert txt.count('text-[11px]')==3, txt.count('text-[11px]')
txt=txt.replace('text-[11px]','text-xs')
old='<div className="game-panel px-3 py-2 font-bold text-yellow-300 text-sm">{wallet} CR</div>'
new='<div className="game-panel px-3 py-2 font-bold text-yellow-300 text-sm min-h-[48px] flex items-center">{wallet} CR</div>'
assert txt.count(old)==1; txt=txt.replace(old,new)
for label,fn in [("Team","onRoster"),("Menu","onMenu")]:
 old=f'<button onClick={{{fn}}} className="game-button px-3 py-2 text-sm">{label}</button>'
 new=f'<button onClick={{{fn}}} className="game-button px-3 py-2 text-sm min-h-[48px]">{label}</button>'
 assert txt.count(old)==1,(label,txt.count(old)); txt=txt.replace(old,new)
data=txt.encode(); print(path,"old",f["sha"],f["size"],"new",blob_sha(data),len(data),flush=True)
st,blob=call("POST",f"/repos/{R}/git/blobs",{"content":base64.b64encode(data).decode(),"encoding":"base64"})
assert st==201 and blob["sha"]==blob_sha(data),(st,blob)
st,ref=call("POST",f"/repos/{R}/git/refs",{"ref":f"refs/heads/{BRANCH}","sha":MAIN}); print("branch",st,flush=True); assert st in (201,422),ref
st,head=call("GET",f"/repos/{R}/commits/{BRANCH}"); assert st==200 and head["sha"]==MAIN,head.get("sha")
st,tree=call("POST",f"/repos/{R}/git/trees",{"base_tree":head["commit"]["tree"]["sha"],"tree":[{"path":path,"mode":"100644","type":"blob","sha":blob["sha"]}]}); assert st==201,(st,tree)
msg="World HUD: 48px touch targets and 12px sublabels for phone play\n\nPhone-size playtest is still owed (no device emulation in the browser toolset), so this closes the static risks found in code instead of claiming a phone pass: WorldHud Team/Menu buttons were px-3 py-2 text-sm (about 36px tall, under the 48px touch size index.css sets as --menu-touch-size) and the time/party/goal sublabels were 11px. Buttons and the wallet panel now use min-h-[48px]; sublabels use text-xs (12px). Pause panel checked and left alone: w-full max-w-sm inside a p-4 container already fits a 390px phone. 1 file, 0 file deletions.\n"
st,commit=call("POST",f"/repos/{R}/git/commits",{"message":msg,"tree":tree["sha"],"parents":[MAIN]}); assert st==201,(st,commit)
st,ref=call("PATCH",f"/repos/{R}/git/refs/heads/{BRANCH}",{"sha":commit["sha"],"force":False}); assert st==200,(st,ref)
st,pr=call("POST",f"/repos/{R}/pulls",{"title":"World HUD: 48px touch targets and 12px sublabels for phone play","head":BRANCH,"base":"main","body":"Static phone-risk fix (phone playtest still owed, no device emulation available): WorldHud Team/Menu buttons were ~36px tall vs the 48px touch size in index.css, sublabels were 11px. Now min-h-[48px] buttons/wallet and text-xs sublabels in `src/components/game/GameShell.tsx` only. Pause panel already fits 390px (w-full max-w-sm in p-4), untouched.\n\n1 file, 0 file deletions."})
print("pr",st,pr.get("number"),pr.get("html_url"),flush=True); assert st==201,pr
num=pr["number"]
for i in range(40):
 time.sleep(15)
 st,p=call("GET",f"/repos/{R}/pulls/{num}")
 st,checks=call("GET",f"/repos/{R}/commits/{commit['sha']}/check-runs?per_page=100")
 runs=[(c["name"],c["status"],c["conclusion"]) for c in checks.get("check_runs",[])]
 print(i,"mergeable",p.get("mergeable"),p.get("mergeable_state"),runs,flush=True)
 if runs and all(s=="completed" for _,s,_ in runs):
  assert all(c in ("success","neutral","skipped") for _,_,c in runs),runs
  break
else: raise SystemExit("checks timeout")
st,p=call("GET",f"/repos/{R}/pulls/{num}"); assert p["mergeable"] and p["mergeable_state"]=="clean",p["mergeable_state"]
st,files=call("GET",f"/repos/{R}/pulls/{num}/files?per_page=100")
print("files",[(x["filename"],x["status"],x["additions"],x["deletions"]) for x in files],flush=True)
assert all(x["status"]!="removed" for x in files)
st,m=call("PUT",f"/repos/{R}/pulls/{num}/merge",{"merge_method":"merge"}); print("merge",st,m,flush=True); assert st==200,m
st,main2=call("GET",f"/repos/{R}/commits/main"); print("new main",main2["sha"][:8],main2["commit"]["message"].splitlines()[0],flush=True)
st,f2=call("GET",f"/repos/{R}/contents/{path}?ref=main")
print("blob on main",f2["sha"],f2["size"],"expected",blob_sha(data),len(data),flush=True); assert f2["sha"]==blob_sha(data) and f2["size"]==len(data)
print(json.dumps({"pr":num,"main":main2["sha"],"blob":f2["sha"],"size":f2["size"]}))
