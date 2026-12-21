import base64,hashlib,json,sys,time,urllib.request,urllib.error
sys.path.insert(0,"/opt/muse/skills/custom-connector-setup/bin")
from dynamic_credentials import add_surrogate_to_request
R="mhvnsnt/Mochiichao-Diamond-Version-2d-fresh-start"; BRANCH="muse/bag-sparkle-svg-20261212"
class NoRedirect(urllib.request.HTTPRedirectHandler):
 def redirect_request(self,*a): raise RuntimeError("redirect refused")
def call(method,path,payload=None):
 data=json.dumps(payload).encode() if payload is not None else None
 req=urllib.request.Request("https://api.github.com"+path,data=data,method=method)
 req.add_header("Accept","application/vnd.github+json");req.add_header("X-GitHub-Api-Version","2022-11-28");req.add_header("User-Agent","Muse-GitHub-Api-autonomous-20261212-0236")
 if data: req.add_header("Content-Type","application/json")
 add_surrogate_to_request(req,"custom.github-api",allowed_hosts=["api.github.com"])
 try:
  with urllib.request.build_opener(NoRedirect()).open(req,timeout=60) as r:
   b=r.read();return r.status,(json.loads(b.decode()) if b else {})
 except urllib.error.HTTPError as e: return e.code,e.read().decode(errors="replace")[:600]
def blob_sha(d): return hashlib.sha1(b"blob "+str(len(d)).encode()+b"\x00"+d).hexdigest()
st,main=call("GET",f"/repos/{R}/commits/main"); assert st==200
MAIN=main["sha"]; print("main",MAIN[:8],flush=True)
path="src/components/views/BagView.tsx"
st,f=call("GET",f"/repos/{R}/contents/{path}?ref=main"); assert st==200
txt=base64.b64decode(f["content"]).decode()
# Sparkle component: same 4-point star the text glyph drew, as SVG so
# it renders in every font choice (same approach as PR #438 stars).
anchor="function ItemIcon({ id }: { id: string }) {"
sparkle="""// Playtest 2026-12-12: the two corner sparkles were the text glyph
// U+2726, which the player's chosen display font does not carry -
// both rendered as empty tofu boxes on the live Bag screen (the
// heart and star corners, U+2665/U+2605, render fine and stay as
// text). Draw the sparkle as inline SVG instead, same 4-point
// shape, colour, size and corner positions; font-independent.
function CornerSparkle({ className }: { className: string }) {
  return (
    <svg aria-hidden="true" viewBox="0 0 24 24" fill="currentColor" className={`pointer-events-none select-none absolute w-[18px] h-[18px] ${className}`}>
      <path d="M12 0c1.2 6.8 5.2 10.8 12 12-6.8 1.2-10.8 5.2-12 12-1.2-6.8-5.2-10.8-12-12C6.8 10.8 10.8 6.8 12 0z" />
    </svg>
  );
}

"""
assert txt.count(anchor)==1; txt=txt.replace(anchor,sparkle+anchor)
old1='<span aria-hidden="true" className="pointer-events-none select-none absolute top-2 left-3 text-lime-200 text-lg">✦</span>'
new1='<CornerSparkle className="top-2 left-3 text-lime-200" />'
assert txt.count(old1)==1; txt=txt.replace(old1,new1)
old2='<span aria-hidden="true" className="pointer-events-none select-none absolute bottom-2 right-3 text-lime-300 text-base">✦</span>'
new2='<CornerSparkle className="bottom-2 right-3 text-lime-300" />'
assert txt.count(old2)==1; txt=txt.replace(old2,new2)
data=txt.encode(); print(path,"old",f["sha"],f["size"],"new",blob_sha(data),len(data),flush=True)
st,blob=call("POST",f"/repos/{R}/git/blobs",{"content":base64.b64encode(data).decode(),"encoding":"base64"})
assert st==201 and blob["sha"]==blob_sha(data),(st,blob)
st,ref=call("POST",f"/repos/{R}/git/refs",{"ref":f"refs/heads/{BRANCH}","sha":MAIN}); print("branch",st,flush=True); assert st in (201,422),ref
st,head=call("GET",f"/repos/{R}/commits/{BRANCH}"); assert st==200 and head["sha"]==MAIN,head.get("sha")
st,tree=call("POST",f"/repos/{R}/git/trees",{"base_tree":head["commit"]["tree"]["sha"],"tree":[{"path":path,"mode":"100644","type":"blob","sha":blob["sha"]}]}); assert st==201,(st,tree)
msg="Bag: draw corner sparkles as SVG instead of tofu glyph\n\nPlaytest 2026-12-12 (live Pages, main a902956e, 1920x959): BAG header fully visible, no clipping; but 2 of 4 decorative corner marks render as empty tofu boxes - the top-left and bottom-right sparkles (U+2726), which the player's chosen display font does not carry. The heart (U+2665) and star (U+2605) corners render fine. Replace just the two sparkle text glyphs with an inline SVG 4-point sparkle, same colour/size/corner positions, font-independent (same approach as the PR #438 subtitle stars). Heart/star corners, layout, items and behaviour untouched. 1 file, 0 file deletions.\n"
st,commit=call("POST",f"/repos/{R}/git/commits",{"message":msg,"tree":tree["sha"],"parents":[MAIN]}); assert st==201,(st,commit)
st,ref=call("PATCH",f"/repos/{R}/git/refs/heads/{BRANCH}",{"sha":commit["sha"],"force":False}); assert st==200,(st,ref)
st,pr=call("POST",f"/repos/{R}/pulls",{"title":"Bag: draw corner sparkles as SVG instead of tofu glyph","head":BRANCH,"base":"main","body":"Playtest defect (2026-12-12, live Pages main a902956e): BAG header PASS (no clipping), but 2/4 corner marks are tofu boxes - top-left and bottom-right sparkles (U+2726 missing from the chosen display font). Heart/star corners render fine and stay as text.\n\nFix (`src/components/views/BagView.tsx` only): inline SVG 4-point sparkle component, same colour/size/positions, font-independent (PR #438 pattern).\n\n1 file, 0 file deletions."})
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
