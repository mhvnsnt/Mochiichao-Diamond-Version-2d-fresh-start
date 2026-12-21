import base64,hashlib,json,sys,time,urllib.request,urllib.error
sys.path.insert(0,"/opt/muse/skills/custom-connector-setup/bin")
from dynamic_credentials import add_surrogate_to_request
R="mhvnsnt/Mochiichao-Diamond-Version-2d-fresh-start"; BRANCH="muse/phone-touch-dex-20261212"
class NoRedirect(urllib.request.HTTPRedirectHandler):
 def redirect_request(self,*a): raise RuntimeError("redirect refused")
def call(method,path,payload=None):
 data=json.dumps(payload).encode() if payload is not None else None
 req=urllib.request.Request("https://api.github.com"+path,data=data,method=method)
 req.add_header("Accept","application/vnd.github+json");req.add_header("X-GitHub-Api-Version","2022-11-28");req.add_header("User-Agent","Muse-GitHub-Api-autonomous-20261212-0955")
 if data: req.add_header("Content-Type","application/json")
 add_surrogate_to_request(req,"custom.github-api",allowed_hosts=["api.github.com"])
 try:
  with urllib.request.build_opener(NoRedirect()).open(req,timeout=60) as r:
   b=r.read();return r.status,(json.loads(b.decode()) if b else {})
 except urllib.error.HTTPError as e: return e.code,e.read().decode(errors="replace")[:600]
def blob_sha(d): return hashlib.sha1(b"blob "+str(len(d)).encode()+b"\x00"+d).hexdigest()
st,main=call("GET",f"/repos/{R}/commits/main"); assert st==200
MAIN=main["sha"]; print("main",MAIN[:8],flush=True)
edits={
 "src/components/views/DexView.tsx":[
  ('className="game-button px-4 py-2"','className="game-button px-4 py-2 min-h-[48px]"',10),
  ('className="game-button px-4 py-2 mt-4"','className="game-button px-4 py-2 mt-4 min-h-[48px]"',1),
 ],
 "src/components/views/CheatConsoleView.tsx":[
  ('className="game-button px-4 py-2"','className="game-button px-4 py-2 min-h-[48px]"',1),
 ],
 "src/components/game/CheatCodesPanel.tsx":[
  ('className="game-button px-4 py-2 font-bold"','className="game-button px-4 py-2 font-bold min-h-[48px]"',1),
 ],
 "src/components/MochiiMindUI.tsx":[
  ('className="text-teal-500 hover:text-white transition-colors"','className="text-teal-500 hover:text-white transition-colors min-h-[48px] min-w-[48px]"',1),
  ('className="flex-1 bg-transparent px-3 py-2 focus:outline-none"','className="flex-1 bg-transparent px-3 py-2 focus:outline-none min-h-[48px]"',1),
  ('className="bg-slate-800 hover:bg-slate-700 px-4 font-bold text-teal-500 uppercase tracking-widest disabled:opacity-50 transition-colors"','className="bg-slate-800 hover:bg-slate-700 px-4 font-bold text-teal-500 uppercase tracking-widest disabled:opacity-50 transition-colors min-h-[48px]"',1),
 ],
}
tree_items=[]; expected={}
for path,repls in edits.items():
 st,f=call("GET",f"/repos/{R}/contents/{path}?ref=main"); assert st==200,(path,st)
 txt=base64.b64decode(f["content"]).decode()
 for old,new,n in repls:
  assert txt.count(old)==n,(path,old,txt.count(old))
  txt=txt.replace(old,new)
 data=txt.encode(); expected[path]=(blob_sha(data),len(data))
 print(path,"old",f["sha"][:8],f["size"],"new",blob_sha(data)[:8],len(data),flush=True)
 st,blob=call("POST",f"/repos/{R}/git/blobs",{"content":base64.b64encode(data).decode(),"encoding":"base64"})
 assert st==201 and blob["sha"]==blob_sha(data),(st,blob)
 tree_items.append({"path":path,"mode":"100644","type":"blob","sha":blob["sha"]})
st,ref=call("POST",f"/repos/{R}/git/refs",{"ref":f"refs/heads/{BRANCH}","sha":MAIN}); print("branch",st,flush=True); assert st in (201,422),ref
st,head=call("GET",f"/repos/{R}/commits/{BRANCH}"); assert st==200 and head["sha"]==MAIN,head.get("sha")
st,tree=call("POST",f"/repos/{R}/git/trees",{"base_tree":head["commit"]["tree"]["sha"],"tree":tree_items}); assert st==201,(st,tree)
msg='Dex/cheat/MochiiMind: 48px touch targets for phone play\n\nContinuing the static phone-risk audit (PR #455-#461; phone playtest still owed, no device emulation). Remaining player-facing buttons under 48px: DexView Close/DATA/CRY/AREA/QUIT/PAGE (11), CheatConsole Close, CheatCodesPanel Run, MochiiMind close/input/send. All raised to min-h-[48px] (close also min-w-[48px]). 4 files, 0 file deletions. Editor/dev screens left for a later sweep.\n'
st,commit=call("POST",f"/repos/{R}/git/commits",{"message":msg,"tree":tree["sha"],"parents":[MAIN]}); assert st==201,(st,commit)
st,ref=call("PATCH",f"/repos/{R}/git/refs/heads/{BRANCH}",{"sha":commit["sha"],"force":False}); assert st==200,(st,ref)
st,pr=call("POST",f"/repos/{R}/pulls",{"title":"Dex/cheat/MochiiMind: 48px touch targets for phone play","head":BRANCH,"base":"main","body":"Static phone-risk fix, same audit as PR #455-#461 (phone playtest still owed). DexView (11 buttons), CheatConsole Close, CheatCodesPanel Run, MochiiMind close/input/send raised to min-h-[48px]. 4 files, 0 file deletions."})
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
print("DONE pr",num,flush=True)
