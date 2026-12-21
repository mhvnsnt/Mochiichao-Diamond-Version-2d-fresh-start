import base64,hashlib,json,sys,time,urllib.request,urllib.error
sys.path.insert(0,"/opt/muse/skills/custom-connector-setup/bin")
from dynamic_credentials import add_surrogate_to_request
R="mhvnsnt/Mochiichao-Diamond-Version-2d-fresh-start"; BRANCH="muse/battle-touch-size-20261212"
class NoRedirect(urllib.request.HTTPRedirectHandler):
 def redirect_request(self,*a): raise RuntimeError("redirect refused")
def call(method,path,payload=None):
 data=json.dumps(payload).encode() if payload is not None else None
 req=urllib.request.Request("https://api.github.com"+path,data=data,method=method)
 req.add_header("Accept","application/vnd.github+json");req.add_header("X-GitHub-Api-Version","2022-11-28");req.add_header("User-Agent","Muse-GitHub-Api-autonomous-20261212-0850")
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
 "src/world/WorldEngine.tsx":[
  # battle bottom bar: taller on small screens only, desktop sm:h-48 unchanged
  ('<div className="h-48 bg-black border-t-4 border-teal-500 flex z-30 shrink-0">',
   '<div className="h-56 sm:h-48 bg-black border-t-4 border-teal-500 flex z-30 shrink-0">',1),
  # catch/flee row 40px -> 48px, bag/party row 36px -> 48px
  ('<div className="flex gap-1.5 sm:gap-2 h-10 mt-2 shrink-0">',
   '<div className="flex gap-1.5 sm:gap-2 h-12 mt-2 shrink-0">',1),
  ('<div className="flex gap-1.5 sm:gap-2 h-9 shrink-0">',
   '<div className="flex gap-1.5 sm:gap-2 h-12 shrink-0">',1),
  # battle submenu BACK buttons ~36px -> 48px min height (3 sites)
  ('rounded px-3 py-1.5">◄ BACK</button>',
   'rounded px-3 py-1.5 min-h-[48px]">◄ BACK</button>',3),
 ],
 "src/components/game/MenuList.tsx":[
  # pause menu rows: guarantee the 48px touch size index.css sets
  ('className={`game-button px-4 py-2.5 font-bold text-left flex items-center gap-2 ${',
   'className={`game-button px-4 py-2.5 min-h-[48px] font-bold text-left flex items-center gap-2 ${',1),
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
msg="Battle + pause menu: 48px touch targets for phone play\n\nContinuing the static phone-risk audit from PR #455 (phone playtest still owed, no device emulation in the browser toolset): battle catch/flee row was h-10 (40px), bag/party row h-9 (36px), battle submenu BACK buttons about 36px, and pause MenuList rows had no minimum height against the 48px touch size index.css sets as --menu-touch-size. Rows and BACK buttons now 48px; pause rows min-h-[48px] (panel already max-h-[92dvh] overflow-y-auto). The battle bottom bar grows h-48 -> h-56 on small screens only (sm:h-48 keeps desktop identical) so the taller rows do not squeeze the move buttons, which gain height too. D-pad (56px) and A/B (64px) already pass, untouched. 2 files, 0 file deletions.\n"
st,commit=call("POST",f"/repos/{R}/git/commits",{"message":msg,"tree":tree["sha"],"parents":[MAIN]}); assert st==201,(st,commit)
st,ref=call("PATCH",f"/repos/{R}/git/refs/heads/{BRANCH}",{"sha":commit["sha"],"force":False}); assert st==200,(st,ref)
st,pr=call("POST",f"/repos/{R}/pulls",{"title":"Battle + pause menu: 48px touch targets for phone play","head":BRANCH,"base":"main","body":"Static phone-risk fix, same audit as PR #455 (phone playtest still owed — no device emulation available):\n\n- Battle catch/flee row h-10 (40px) and bag/party row h-9 (36px) -> h-12 (48px)\n- Battle submenu BACK buttons (~36px) -> min-h-[48px] (3 sites)\n- Pause MenuList rows -> min-h-[48px] (panel already scrolls at max-h-[92dvh])\n- Battle bottom bar h-48 -> h-56 on small screens only; sm:h-48 keeps desktop identical, so move buttons gain height instead of being squeezed\n- D-pad 56px / A-B 64px already pass, untouched\n\n2 files, 0 file deletions."})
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
for path,(sha,size) in expected.items():
 st,f2=call("GET",f"/repos/{R}/contents/{path}?ref=main")
 print("blob on main",path,f2["sha"][:8],f2["size"],"expected",sha[:8],size,flush=True)
 assert f2["sha"]==sha and f2["size"]==size
print(json.dumps({"pr":num,"main":main2["sha"],"files":expected}))
