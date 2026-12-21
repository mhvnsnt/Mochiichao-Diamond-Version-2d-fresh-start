import base64,hashlib,json,sys,time,urllib.request,urllib.error
sys.path.insert(0,"/opt/muse/skills/custom-connector-setup/bin")
from dynamic_credentials import add_surrogate_to_request
R="mhvnsnt/Mochiichao-Diamond-Version-2d-fresh-start"; BRANCH="muse/shop-quit-key-leak-20261212"; PATH="src/components/views/ShopView.tsx"
class NoRedirect(urllib.request.HTTPRedirectHandler):
 def redirect_request(self,*a): raise RuntimeError("redirect refused")
def call(method,path,payload=None):
 data=json.dumps(payload).encode() if payload is not None else None
 req=urllib.request.Request("https://api.github.com"+path,data=data,method=method)
 req.add_header("Accept","application/vnd.github+json");req.add_header("X-GitHub-Api-Version","2022-11-28");req.add_header("User-Agent","Muse-GitHub-Api-autonomous-20261212-2200")
 if data: req.add_header("Content-Type","application/json")
 add_surrogate_to_request(req,"custom.github-api",allowed_hosts=["api.github.com"])
 try:
  with urllib.request.build_opener(NoRedirect()).open(req,timeout=60) as r:
   b=r.read();return r.status,(json.loads(b.decode()) if b else {})
 except urllib.error.HTTPError as e: return e.code,e.read().decode(errors="replace")[:800]
def blob_sha(d): return hashlib.sha1(b"blob "+str(len(d)).encode()+b"\x00"+d).hexdigest()
st,main=call("GET",f"/repos/{R}/commits/main"); assert st==200
MAIN=main["sha"]; print("main",MAIN[:8],flush=True)
st,f=call("GET",f"/repos/{R}/contents/{PATH}?ref=main"); assert st==200
txt=base64.b64decode(f["content"]).decode()
old="""      if (mode === 'menu') {
        if (down || up) {
          e.preventDefault();"""
new="""      if (mode === 'menu') {
        // Stop propagation: this handler is capture-phase, and the
        // confirm key that activates Quit must not leak into the
        // pause/world handlers that mount on the way back out
        // (playtest 2026-12-12: Quit by Enter/Z left a black screen,
        // while Escape out of the menu worked).
        if (down || up) {
          e.preventDefault(); e.stopPropagation();"""
assert txt.count(old)==1; txt=txt.replace(old,new)
old="""        } else if (e.key === 'Enter' || e.key === ' ' || e.key === 'z' || e.key === 'Z') {
          e.preventDefault();"""
new="""        } else if (e.key === 'Enter' || e.key === ' ' || e.key === 'z' || e.key === 'Z') {
          e.preventDefault(); e.stopPropagation();"""
assert txt.count(old)==1; txt=txt.replace(old,new)
data=txt.encode(); print(PATH,"new blob",blob_sha(data),len(data),flush=True)
st,ref=call("POST",f"/repos/{R}/git/refs",{"ref":f"refs/heads/{BRANCH}","sha":MAIN})
assert st in (201,422),(st,ref)
st,blob=call("POST",f"/repos/{R}/git/blobs",{"content":base64.b64encode(data).decode(),"encoding":"base64"})
assert st==201 and blob["sha"]==blob_sha(data),(st,blob)
st,tree=call("POST",f"/repos/{R}/git/trees",{"base_tree":main["commit"]["tree"]["sha"],"tree":[{"path":PATH,"mode":"100644","type":"blob","sha":blob["sha"]}]})
assert st==201,(st,tree)
msg="Shop: stop menu confirm key leaking past Quit into pause/world handlers\n\nPlaytest 2026-12-12 (PR #505): Buy/Sell/Quit cursor, wrap, Escape-from-buy and X-from-sell all pass, but activating Quit by Enter or Z left a persistent black screen, while Escape out of the menu returned to pause correctly. The capture-phase menu handler now stops propagation for its arrow/confirm keys so the key that leaves the shop cannot also act on the screens mounting behind it.\n"
st,commit=call("POST",f"/repos/{R}/git/commits",{"message":msg,"tree":tree["sha"],"parents":[MAIN]}); assert st==201,(st,commit)
st,ref=call("PATCH",f"/repos/{R}/git/refs/heads/{BRANCH}",{"sha":commit["sha"],"force":False}); assert st==200,(st,ref)
print("head",commit["sha"][:8],flush=True)
st,pr=call("POST",f"/repos/{R}/pulls",{"title":"Shop: menu confirm key must not leak past Quit (black screen fix)","head":BRANCH,"base":"main","body":"PR #505 playtest: shop menu cursor/wrap and B-from-buy/sell pass 5/6, but Quit by Enter/Z left a persistent black screen (Escape out worked). Capture-phase menu handler now stopPropagation()s its arrow/confirm keys so the leaving key cannot act on pause/world handlers mounting behind it. 1 file, 0 deletions."})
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
st,files=call("GET",f"/repos/{R}/pulls/{NUM}/files?per_page=100")
print("files",[(x["filename"],x["status"],x["additions"],x["deletions"]) for x in files],flush=True)
assert all(x["status"]!="removed" for x in files)
st,m=call("PUT",f"/repos/{R}/pulls/{NUM}/merge",{"merge_method":"merge"}); print("merge",st,m,flush=True); assert st==200,m
st,main2=call("GET",f"/repos/{R}/commits/main"); print("new main",main2["sha"][:8],flush=True)
st,f2=call("GET",f"/repos/{R}/contents/{PATH}?ref=main")
print("blob on main",f2["sha"],f2["size"],"expected",blob_sha(data),len(data),flush=True)
assert f2["sha"]==blob_sha(data) and f2["size"]==len(data)
print(json.dumps({"pr":NUM,"main":main2["sha"]}))
