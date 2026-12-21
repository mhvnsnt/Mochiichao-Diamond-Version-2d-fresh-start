import base64,hashlib,json,sys,time,urllib.request,urllib.error
sys.path.insert(0,"/opt/muse/skills/custom-connector-setup/bin")
from dynamic_credentials import add_surrogate_to_request
R="mhvnsnt/Mochiichao-Diamond-Version-2d-fresh-start"; BRANCH="muse/pause-cursor-memory-20261212"
class NoRedirect(urllib.request.HTTPRedirectHandler):
 def redirect_request(self,*a): raise RuntimeError("redirect refused")
def call(method,path,payload=None):
 data=json.dumps(payload).encode() if payload is not None else None
 req=urllib.request.Request("https://api.github.com"+path,data=data,method=method)
 req.add_header("Accept","application/vnd.github+json");req.add_header("X-GitHub-Api-Version","2022-11-28");req.add_header("User-Agent","Muse-GitHub-Api-autonomous-20261212-2255")
 if data: req.add_header("Content-Type","application/json")
 add_surrogate_to_request(req,"custom.github-api",allowed_hosts=["api.github.com"])
 try:
  with urllib.request.build_opener(NoRedirect()).open(req,timeout=60) as r:
   b=r.read();return r.status,(json.loads(b.decode()) if b else {})
 except urllib.error.HTTPError as e: return e.code,e.read().decode(errors="replace")[:800]
def blob_sha(d): return hashlib.sha1(b"blob "+str(len(d)).encode()+b"\x00"+d).hexdigest()
st,main=call("GET",f"/repos/{R}/commits/main"); assert st==200
MAIN=main["sha"]; print("main",MAIN[:8],flush=True)
def fetch(p):
 st,f=call("GET",f"/repos/{R}/contents/{p}?ref=main"); assert st==200,(p,st)
 return base64.b64decode(f["content"]).decode()
files={}
p="src/components/game/GameShell.tsx"; txt=fetch(p)
old="/** In-game pause menu (X / Esc / Menu button). Real game buttons, no brackets. */"
new="""// Playtest 2026-12-12: returning from a pause sub-screen reset
// the pause cursor to Team (index 0), so backing out of e.g.
// Gardens lost your place. Menu cursor memory: the last pause
// row stays selected across unmount/remount for the session
// (sub-screen return and reopening pause alike). safeSelected
// below clamps it if the visible row count ever shrinks.
let rememberedPauseCursor = 0;

/** In-game pause menu (X / Esc / Menu button). Real game buttons, no brackets. */"""
assert txt.count(old)==1; txt=txt.replace(old,new)
old="  const [selected, setSelected] = React.useState(0);"
new="""  const [selected, setSelectedState] = React.useState(rememberedPauseCursor);
  const setSelected = (i: number) => { rememberedPauseCursor = i; setSelectedState(i); };"""
assert txt.count(old)==1; txt=txt.replace(old,new)
files[p]=txt.encode()
for p,d in files.items(): print(p,"new blob",blob_sha(d),len(d),flush=True)
st,ref=call("POST",f"/repos/{R}/git/refs",{"ref":f"refs/heads/{BRANCH}","sha":MAIN})
assert st in (201,422),(st,ref)
tree_items=[]
for p,d in files.items():
 st,blob=call("POST",f"/repos/{R}/git/blobs",{"content":base64.b64encode(d).decode(),"encoding":"base64"})
 assert st==201 and blob["sha"]==blob_sha(d),(st,blob)
 tree_items.append({"path":p,"mode":"100644","type":"blob","sha":blob["sha"]})
st,tree=call("POST",f"/repos/{R}/git/trees",{"base_tree":main["commit"]["tree"]["sha"],"tree":tree_items})
assert st==201,(st,tree)
msg="Pause menu: remember cursor row across sub-screen returns\n\nKeyboard playtest 2026-12-12 (PR #508 retest): backing out of Gardens/Ring/Cheat/Save-Load/Creature to pause reset the cursor to Team every time. PauseMenu now keeps the last selected row in a module-level cursor memory, restored on remount; safeSelected clamps if visible rows shrink.\n"
st,commit=call("POST",f"/repos/{R}/git/commits",{"message":msg,"tree":tree["sha"],"parents":[MAIN]}); assert st==201,(st,commit)
st,ref=call("PATCH",f"/repos/{R}/git/refs/heads/{BRANCH}",{"sha":commit["sha"],"force":False}); assert st==200,(st,ref)
print("head",commit["sha"][:8],flush=True)
st,pr=call("POST",f"/repos/{R}/pulls",{"title":"Pause menu: remember cursor row across sub-screen returns","head":BRANCH,"base":"main","body":"PR #508 retest: returning to pause from a sub-screen reset cursor to Team. Module-level cursor memory in GameShell restores last row on remount. 1 file, 0 deletions."})
assert st in (201,422),(st,pr)
if st==422:
 st,prs=call("GET",f"/repos/{R}/pulls?state=open&head=mhvnsnt:{BRANCH}"); pr=prs[0]
NUM=pr["number"]; print("PR",NUM,flush=True)
for i in range(80):
 time.sleep(15)
 st,p=call("GET",f"/repos/{R}/pulls/{NUM}")
 st,checks=call("GET",f"/repos/{R}/commits/{commit['sha']}/check-runs?per_page=100")
 runs=[(c["name"],c["status"],c["conclusion"]) for c in checks.get("check_runs",[])]
 print(i,"mergeable",p.get("mergeable"),p.get("mergeable_state"),runs,flush=True)
 if runs and all(s=="completed" for _,s,_ in runs):
  assert all(c in ("success","neutral","skipped") for _,_,c in runs),runs
  break
else: raise SystemExit("checks timeout")
st,p=call("GET",f"/repos/{R}/pulls/{NUM}"); assert p["mergeable"] and p["mergeable_state"]=="clean",p["mergeable_state"]
st,fl=call("GET",f"/repos/{R}/pulls/{NUM}/files?per_page=100")
print("files",[(x["filename"],x["status"],x["additions"],x["deletions"]) for x in fl],flush=True)
assert all(x["status"]!="removed" for x in fl) and len(fl)==1
st,m=call("PUT",f"/repos/{R}/pulls/{NUM}/merge",{"merge_method":"merge"}); print("merge",st,m,flush=True); assert st==200,m
st,main2=call("GET",f"/repos/{R}/commits/main"); print("new main",main2["sha"][:8],flush=True)
for p,d in files.items():
 st,f2=call("GET",f"/repos/{R}/contents/{p}?ref=main")
 print("blob on main",p,f2["sha"],f2["size"],"expected",blob_sha(d),len(d),flush=True)
 assert f2["sha"]==blob_sha(d) and f2["size"]==len(d)
print(json.dumps({"pr":NUM,"main":main2["sha"]}))
