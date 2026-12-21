import base64,hashlib,json,sys,time,urllib.request,urllib.error
sys.path.insert(0,"/opt/muse/skills/custom-connector-setup/bin")
from dynamic_credentials import add_surrogate_to_request
R="mhvnsnt/Mochiichao-Diamond-Version-2d-fresh-start"; BRANCH="muse/phone-touch-views2-20261212"
class NoRedirect(urllib.request.HTTPRedirectHandler):
 def redirect_request(self,*a): raise RuntimeError("redirect refused")
def call(method,path,payload=None):
 data=json.dumps(payload).encode() if payload is not None else None
 req=urllib.request.Request("https://api.github.com"+path,data=data,method=method)
 req.add_header("Accept","application/vnd.github+json");req.add_header("X-GitHub-Api-Version","2022-11-28");req.add_header("User-Agent","Muse-GitHub-Api-autonomous-20261212-0940")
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
 "src/components/game/GbaBattleScene.tsx":[
  ('className="gba-text text-left font-bold uppercase whitespace-nowrap overflow-hidden text-ellipsis"',
   'className="gba-text text-left font-bold uppercase whitespace-nowrap overflow-hidden text-ellipsis min-h-[48px]"',1),
  ('<button onClick={onFinish} className="gba-text text-right text-[16px] font-black animate-pulse">',
   '<button onClick={onFinish} className="gba-text text-right text-[16px] font-black animate-pulse min-h-[48px] min-w-[48px]">',1),
  ('className="gba-text text-left font-black py-0.5 whitespace-nowrap"',
   'className="gba-text text-left font-black py-0.5 whitespace-nowrap min-h-[48px]"',1),
  ('className="gba-text text-left font-black" style={{ fontSize: \'clamp(13px,2.2vh,18px)\', opacity: bs.canCatch ? 1 : 0.45 }}',
   'className="gba-text text-left font-black min-h-[48px]" style={{ fontSize: \'clamp(13px,2.2vh,18px)\', opacity: bs.canCatch ? 1 : 0.45 }}',1),
  ('className="gba-text text-left font-black" style={{ fontSize: \'clamp(13px,2.2vh,18px)\' }} onClick={() => { onAction({ type: \'item\', item: \'mend_patch\' })',
   'className="gba-text text-left font-black min-h-[48px]" style={{ fontSize: \'clamp(13px,2.2vh,18px)\' }} onClick={() => { onAction({ type: \'item\', item: \'mend_patch\' })',1),
  ('className="font-black rounded-full px-3 py-1 shrink-0"',
   'className="font-black rounded-full px-3 py-1 shrink-0 min-h-[48px]"',1),
 ],
 "src/components/views/ArenaBattleView.tsx":[
  ('className="game-button px-4 py-2"','className="game-button px-4 py-2 min-h-[48px]"',2),
  ('className="game-button px-3 py-2 text-left"','className="game-button px-3 py-2 text-left min-h-[48px]"',1),
 ],
 "src/components/views/RosterView.tsx":[
  ('<button onClick={onBack} className="game-button px-4 py-2">Close</button>',
   '<button onClick={onBack} className="game-button px-4 py-2 min-h-[48px]">Close</button>',1),
  ('className="game-button px-2 py-1 text-sm"','className="game-button px-2 py-1 text-sm min-h-[48px]"',2),
  ('className="game-button px-3 py-1 text-sm"','className="game-button px-3 py-1 text-sm min-h-[48px]"',1),
 ],
 "src/components/views/RingCaptureView.tsx":[
  ('<button onClick={onBack} className="game-button px-4 py-2">Close</button>',
   '<button onClick={onBack} className="game-button px-4 py-2 min-h-[48px]">Close</button>',1),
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
msg="Arena + Roster + Ringcade + GBA battle: 48px touch targets for phone play\n\nContinuing the static phone-risk audit (PR #455/#456/#458/#459; phone playtest still owed, no device emulation in the browser toolset). Shop and PC views already pass. Remaining player-facing small targets raised to min-h-[48px]: GBA battle command/move/bag buttons (were about 24-28px tall) and its Back pill and finish arrow, Arena Back/Leave/move buttons, Roster Close plus variant selects and Set Variant, Ringcade Close. Layout containers already size by percentage/flex, so rows grow inside their boxes. 4 files, 0 file deletions.\n"
st,commit=call("POST",f"/repos/{R}/git/commits",{"message":msg,"tree":tree["sha"],"parents":[MAIN]}); assert st==201,(st,commit)
st,ref=call("PATCH",f"/repos/{R}/git/refs/heads/{BRANCH}",{"sha":commit["sha"],"force":False}); assert st==200,(st,ref)
st,pr=call("POST",f"/repos/{R}/pulls",{"title":"Arena + Roster + Ringcade + GBA battle: 48px touch targets for phone play","head":BRANCH,"base":"main","body":"Static phone-risk fix, same audit as PR #455/#456/#458/#459 (phone playtest still owed — no device emulation available). Shop/PC already pass.\n\n- GBA battle: command, move and bag buttons were ~24-28px tall -> min-h-[48px]; Back pill and finish arrow too\n- Arena: Back / Leave Arena / move buttons -> min-h-[48px]\n- Roster: Close, variant selects, Set Variant -> min-h-[48px]\n- Ringcade: Close -> min-h-[48px] (hold button already ~56px)\n\n4 files, 0 file deletions."})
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
