import base64,hashlib,json,sys,time,urllib.request,urllib.error
sys.path.insert(0,"/opt/muse/skills/custom-connector-setup/bin")
from dynamic_credentials import add_surrogate_to_request
R="mhvnsnt/Mochiichao-Diamond-Version-2d-fresh-start"; BRANCH="muse/hud-contrast-20261212"
class NoRedirect(urllib.request.HTTPRedirectHandler):
 def redirect_request(self,*a): raise RuntimeError("redirect refused")
def call(method,path,payload=None):
 data=json.dumps(payload).encode() if payload is not None else None
 req=urllib.request.Request("https://api.github.com"+path,data=data,method=method)
 req.add_header("Accept","application/vnd.github+json");req.add_header("X-GitHub-Api-Version","2022-11-28");req.add_header("User-Agent","Muse-autonomous-20261212-1255")
 if data: req.add_header("Content-Type","application/json")
 add_surrogate_to_request(req,"custom.github-api",allowed_hosts=["api.github.com"])
 try:
  with urllib.request.build_opener(NoRedirect()).open(req,timeout=60) as r:
   b=r.read();return r.status,(json.loads(b.decode()) if b else {})
 except urllib.error.HTTPError as e: return e.code,e.read().decode(errors="replace")[:600]
def blob_sha(d): return hashlib.sha1(b"blob "+str(len(d)).encode()+b"\x00"+d).hexdigest()
st,main=call("GET",f"/repos/{R}/commits/main"); assert st==200
MAIN=main["sha"]; print("main",MAIN[:8],flush=True)
assert MAIN.startswith("83febc97"), MAIN
edits={
 "src/components/game/GameShell.tsx":[
  ('{timeLabel && <div className="text-xs text-slate-300">{timeLabel}</div>}',
   '{timeLabel && <div className="text-xs text-slate-100 font-semibold">{timeLabel}</div>}',1),
  ('<div className="text-xs text-slate-300">{party.length === 0 ? \'No partner yet\' : `${party.length} in team`}</div>',
   '<div className="text-xs text-slate-100 font-semibold">{party.length === 0 ? \'No partner yet\' : `${party.length} in team`}</div>',1),
 ],
}
tree_items=[]; expected={}
for path,repls in edits.items():
 st,f=call("GET",f"/repos/{R}/contents/{path}?ref=main"); assert st==200,(path,st)
 txt=base64.b64decode(f["content"]).decode()
 for old,new,n in repls:
  assert txt.count(old)==n,(path,old[:60],txt.count(old))
  txt=txt.replace(old,new)
 data=txt.encode(); expected[path]=(blob_sha(data),len(data))
 print(path,"old",f["sha"][:8],f["size"],"new",blob_sha(data)[:8],len(data),flush=True)
 st,blob=call("POST",f"/repos/{R}/git/blobs",{"content":base64.b64encode(data).decode(),"encoding":"base64"})
 assert st==201 and blob["sha"]==blob_sha(data),(st,blob)
 tree_items.append({"path":path,"mode":"100644","type":"blob","sha":blob["sha"]})
st,ref=call("POST",f"/repos/{R}/git/refs",{"ref":f"refs/heads/{BRANCH}","sha":MAIN}); print("branch",st,flush=True); assert st in (201,422),ref
st,head=call("GET",f"/repos/{R}/commits/{BRANCH}"); assert st==200 and head["sha"]==MAIN,head.get("sha")
st,tree=call("POST",f"/repos/{R}/git/trees",{"base_tree":head["commit"]["tree"]["sha"],"tree":tree_items}); assert st==201,(st,tree)
msg="World HUD: brighter team/time labels (contrast)\n\nDesktop playtest 2026-12-12 of PR #474 build passed 5/5 but noted the top-left HUD team count read dark/low-contrast on its dark panel. Time and team-count lines go slate-300 to slate-100 with font-semibold, same size/position/wording, matching PR #473 announcements fix. PRESS START white-on-snow is baked into title artwork/video (DOM prompt removed 2026-10-27 per Mars); locked default title untouched pending Mars/art. 1 file, 0 file deletions. Phone-size playtest still owed.\n"
st,commit=call("POST",f"/repos/{R}/git/commits",{"message":msg,"tree":tree["sha"],"parents":[MAIN]}); assert st==201,(st,commit)
st,ref=call("PATCH",f"/repos/{R}/git/refs/heads/{BRANCH}",{"sha":commit["sha"],"force":False}); assert st==200,(st,ref)
st,pr=call("POST",f"/repos/{R}/pulls",{"title":"World HUD: brighter team/time labels (contrast)","head":BRANCH,"base":"main","body":"Playtest of PR #474 build (PASS 5/5) noted HUD team count dark/low-contrast. Time + team lines slate-300 -> slate-100 font-semibold, same size/spot/wording. PRESS START white-on-snow is baked into title art/video, locked title untouched pending Mars/art. 1 file, 0 deletions. Phone playtest still owed."})
print("pr",st,pr.get("number"),pr.get("html_url"),flush=True); assert st==201,pr
num=pr["number"]
for i in range(48):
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
for path,(sha,size) in expected.items():
 st,f2=call("GET",f"/repos/{R}/contents/{path}?ref=main")
 print("blob on main",path,f2["sha"][:8],f2["size"],"expected",sha[:8],size,flush=True)
 assert f2["sha"]==sha and f2["size"]==size
print("PRNUM",num)
