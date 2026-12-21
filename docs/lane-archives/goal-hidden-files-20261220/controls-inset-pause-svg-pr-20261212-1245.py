import base64,hashlib,json,sys,time,urllib.request,urllib.error
sys.path.insert(0,"/opt/muse/skills/custom-connector-setup/bin")
from dynamic_credentials import add_surrogate_to_request
R="mhvnsnt/Mochiichao-Diamond-Version-2d-fresh-start"; BRANCH="muse/controls-inset-pause-svg-20261212"
class NoRedirect(urllib.request.HTTPRedirectHandler):
 def redirect_request(self,*a): raise RuntimeError("redirect refused")
def call(method,path,payload=None):
 data=json.dumps(payload).encode() if payload is not None else None
 req=urllib.request.Request("https://api.github.com"+path,data=data,method=method)
 req.add_header("Accept","application/vnd.github+json");req.add_header("X-GitHub-Api-Version","2022-11-28");req.add_header("User-Agent","Muse-autonomous-20261212-1245")
 if data: req.add_header("Content-Type","application/json")
 add_surrogate_to_request(req,"custom.github-api",allowed_hosts=["api.github.com"])
 try:
  with urllib.request.build_opener(NoRedirect()).open(req,timeout=60) as r:
   b=r.read();return r.status,(json.loads(b.decode()) if b else {})
 except urllib.error.HTTPError as e: return e.code,e.read().decode(errors="replace")[:600]
def blob_sha(d): return hashlib.sha1(b"blob "+str(len(d)).encode()+b"\x00"+d).hexdigest()
st,main=call("GET",f"/repos/{R}/commits/main"); assert st==200
MAIN=main["sha"]; print("main",MAIN[:8],flush=True)
assert MAIN.startswith("5ad4021d"), MAIN
SPARK="M12 2l2.4 7.6L22 12l-7.6 2.4L12 22l-2.4-7.6L2 12l7.6-2.4z"
HEART="M12 21.35l-1.45-1.32C5.4 15.36 2 12.28 2 8.5 2 5.42 4.42 3 7.5 3c1.74 0 3.41.81 4.5 2.09C13.09 3.81 14.76 3 16.5 3 19.58 3 22 5.42 22 8.5c0 3.78-3.4 6.86-8.55 11.54L12 21.35z"
STAR="M12 2l3 6.6 7 .8-5.2 4.8 1.4 6.8L12 17.3 5.8 21l1.4-6.8L2 9.4l7-.8z"
def svg(path,size): return f'<svg width="{size}" height="{size}" viewBox="0 0 24 24" fill="currentColor" aria-hidden="true"><path d="{path}"/></svg>'
edits={
 "src/components/game/GameShell.tsx":[
  ('<span aria-hidden="true" className="pointer-events-none select-none absolute top-2 left-3 text-pink-300 text-lg">✦</span>',
   f'<span aria-hidden="true" className="pointer-events-none select-none absolute top-2 left-3 text-pink-300">{svg(SPARK,18)}</span>',1),
  ('<span aria-hidden="true" className="pointer-events-none select-none absolute top-2 right-3 text-yellow-300 text-lg">♥</span>',
   f'<span aria-hidden="true" className="pointer-events-none select-none absolute top-2 right-3 text-yellow-300">{svg(HEART,18)}</span>',1),
  ('<span aria-hidden="true" className="pointer-events-none select-none absolute bottom-2 left-3 text-cyan-200 text-base">★</span>',
   f'<span aria-hidden="true" className="pointer-events-none select-none absolute bottom-2 left-3 text-cyan-200">{svg(STAR,16)}</span>',1),
  ('<span aria-hidden="true" className="pointer-events-none select-none absolute bottom-2 right-3 text-pink-300 text-base">✦</span>',
   f'<span aria-hidden="true" className="pointer-events-none select-none absolute bottom-2 right-3 text-pink-300">{svg(SPARK,16)}</span>',1),
 ],
 "src/world/WorldEngine.tsx":[
  ("style={{ bottom: 'max(1rem, env(safe-area-inset-bottom))', left: 'max(0.75rem, env(safe-area-inset-left))', touchAction: 'none' }}",
   "style={{ bottom: 'max(1.5rem, calc(env(safe-area-inset-bottom) + 0.5rem))', left: 'max(1.25rem, calc(env(safe-area-inset-left) + 0.5rem))', touchAction: 'none' }}",1),
  ("style={{ bottom: 'max(1rem, env(safe-area-inset-bottom))', right: 'max(0.75rem, env(safe-area-inset-right))', touchAction: 'none' }}",
   "style={{ bottom: 'max(1.5rem, calc(env(safe-area-inset-bottom) + 0.5rem))', right: 'max(1.25rem, calc(env(safe-area-inset-right) + 0.5rem))', touchAction: 'none' }}",1),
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
msg="Controls inset + pause sparkles as SVG (no tofu glyphs)\n\nDesktop playtest 2026-12-12 of PR #473 build passed 5/5 but noted tofu boxes at pause-menu corners (sparkle/heart/star glyphs missing from the display font) and on-screen A/B buttons clipped at right/bottom edges with D-pad tight to left/bottom. Pause corner sparkles become inline SVG shapes (same positions/colours/sizes, fill currentColor, no font dependence). D-pad and A/B cluster insets deepen: bottom 1rem -> 1.5rem, side 0.75rem -> 1.25rem, safe-area still honoured (+0.5rem). 2 files, 0 file deletions. Phone-size playtest still owed.\n"
st,commit=call("POST",f"/repos/{R}/git/commits",{"message":msg,"tree":tree["sha"],"parents":[MAIN]}); assert st==201,(st,commit)
st,ref=call("PATCH",f"/repos/{R}/git/refs/heads/{BRANCH}",{"sha":commit["sha"],"force":False}); assert st==200,(st,ref)
st,pr=call("POST",f"/repos/{R}/pulls",{"title":"Controls inset + pause sparkles as SVG (no tofu glyphs)","head":BRANCH,"base":"main","body":"Playtest of PR #473 build (PASS 5/5) noted tofu boxes at pause corners and A/B buttons clipped at edges, D-pad tight. Pause sparkles become inline SVG (same spot/colour/size); D-pad + A/B insets deepen (bottom 1.5rem, sides 1.25rem, safe-area +0.5rem). 2 files, 0 file deletions. Phone-size playtest still owed."})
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
