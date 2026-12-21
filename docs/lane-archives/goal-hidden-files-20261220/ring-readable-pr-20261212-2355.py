import base64,hashlib,json,sys,time,urllib.request,urllib.error
sys.path.insert(0,"/opt/muse/skills/custom-connector-setup/bin")
from dynamic_credentials import add_surrogate_to_request
R="mhvnsnt/Mochiichao-Diamond-Version-2d-fresh-start"; BRANCH="muse/ring-target-readable-20261212"
class NoRedirect(urllib.request.HTTPRedirectHandler):
 def redirect_request(self,*a): raise RuntimeError("redirect refused")
def call(method,path,payload=None):
 data=json.dumps(payload).encode() if payload is not None else None
 req=urllib.request.Request("https://api.github.com"+path,data=data,method=method)
 req.add_header("Accept","application/vnd.github+json");req.add_header("X-GitHub-Api-Version","2022-11-28");req.add_header("User-Agent","Muse-GitHub-Api-autonomous-20261212-2355")
 if data: req.add_header("Content-Type","application/json")
 add_surrogate_to_request(req,"custom.github-api",allowed_hosts=["api.github.com"])
 try:
  with urllib.request.build_opener(NoRedirect()).open(req,timeout=60) as r:
   b=r.read();return r.status,(json.loads(b.decode()) if b else {})
 except urllib.error.HTTPError as e: return e.code,e.read().decode(errors="replace")[:800]
def blob_sha(d): return hashlib.sha1(b"blob "+str(len(d)).encode()+b"\x00"+d).hexdigest()
st,main=call("GET",f"/repos/{R}/commits/main"); assert st==200
MAIN=main["sha"]; print("main",MAIN[:8],flush=True)
p="src/components/views/RingCaptureView.tsx"
st,f=call("GET",f"/repos/{R}/contents/{p}?ref=main"); assert st==200
txt=base64.b64decode(f["content"]).decode()


old="import { ringCaptureChance } from '../../lib/mochiichao-systems';"
new=old+"\nimport { PINNED_SUBTITLE_FONT } from '../../lib/fonts';"
assert txt.count(old)==1; txt=txt.replace(old,new)
old='<div className="text-slate-300 text-sm">Target {(targetIdx % TARGETS.length) + 1}/{TARGETS.length}: {SPECIES_DB[targetId].name} \u00b7 Lv. 5 \u00b7 Loops: {loops} \u00b7 Breaks: {breaks}</div>'
# build exact from file line
line=[l for l in txt.splitlines() if 'Target {(targetIdx' in l][0].strip()
new=line.replace('<div className="text-slate-300 text-sm">','<div className="text-slate-300 text-sm" style={{ fontFamily: PINNED_SUBTITLE_FONT }}>')
assert new!=line
# add comment above
txt=txt.replace(line, "{/* Playtest 2026-12-12: display-font digits tiny/illegible in this line (same family as HUD fix PR #503); pin readable stack, numbers only line. */}\n        "+new)

files={p:txt.encode()}
for p2,d in files.items(): print(p2,"new blob",blob_sha(d),len(d),flush=True)
st,ref=call("POST",f"/repos/{R}/git/refs",{"ref":f"refs/heads/{BRANCH}","sha":MAIN})
assert st in (201,422),(st,ref)
tree_items=[]
for p2,d in files.items():
 st,blob=call("POST",f"/repos/{R}/git/blobs",{"content":base64.b64encode(d).decode(),"encoding":"base64"})
 assert st==201 and blob["sha"]==blob_sha(d),(st,blob)
 tree_items.append({"path":p2,"mode":"100644","type":"blob","sha":blob["sha"]})
st,tree=call("POST",f"/repos/{R}/git/trees",{"base_tree":main["commit"]["tree"]["sha"],"tree":tree_items})
assert st==201,(st,tree)
msg="Ring Capture: readable font for target line digits\n\nPlaytest 2026-12-12: display-font digits tiny in target counter/level/loops/breaks line. Pin PINNED_SUBTITLE_FONT like HUD PR #503. No behaviour change.\n"
st,commit=call("POST",f"/repos/{R}/git/commits",{"message":msg,"tree":tree["sha"],"parents":[MAIN]}); assert st==201,(st,commit)
st,ref=call("PATCH",f"/repos/{R}/git/refs/heads/{BRANCH}",{"sha":commit["sha"],"force":False}); assert st==200,(st,ref)
print("head",commit["sha"][:8],flush=True)
st,pr=call("POST",f"/repos/{R}/pulls",{"title":"Ring Capture: readable target-line digits","head":BRANCH,"base":"main","body":"Playtest queue: target line digits illegible in display font. Pin readable stack (PINNED_SUBTITLE_FONT, same as HUD PR #503) on that line only. 1 file, 0 deletions."})
assert st in (201,422),(st,pr)
if st==422:
 st,prs=call("GET",f"/repos/{R}/pulls?state=open&head=mhvnsnt:{BRANCH}"); pr=prs[0]
NUM=pr["number"]; print("PR",NUM,flush=True)
for i in range(80):
 time.sleep(15)
 st,p2=call("GET",f"/repos/{R}/pulls/{NUM}")
 st,checks=call("GET",f"/repos/{R}/commits/{commit['sha']}/check-runs?per_page=100")
 runs=[(c["name"],c["status"],c["conclusion"]) for c in checks.get("check_runs",[])]
 print(i,"mergeable",p2.get("mergeable"),p2.get("mergeable_state"),runs,flush=True)
 if runs and all(s=="completed" for _,s,_ in runs):
  assert all(c in ("success","neutral","skipped") for _,_,c in runs),runs
  break
else: raise SystemExit("checks timeout")
st,p2=call("GET",f"/repos/{R}/pulls/{NUM}"); assert p2["mergeable"] and p2["mergeable_state"]=="clean",p2["mergeable_state"]
st,fl=call("GET",f"/repos/{R}/pulls/{NUM}/files?per_page=100")
print("files",[(x["filename"],x["status"],x["additions"],x["deletions"]) for x in fl],flush=True)
assert all(x["status"]!="removed" for x in fl) and len(fl)==1
st,m=call("PUT",f"/repos/{R}/pulls/{NUM}/merge",{"merge_method":"merge"}); print("merge",st,m,flush=True); assert st==200,m
st,main2=call("GET",f"/repos/{R}/commits/main"); print("new main",main2["sha"][:8],flush=True)
for p2,d in files.items():
 st,f2=call("GET",f"/repos/{R}/contents/{p2}?ref=main")
 print("blob on main",p2,f2["sha"],f2["size"],"expected",blob_sha(d),len(d),flush=True)
 assert f2["sha"]==blob_sha(d) and f2["size"]==len(d)
print(json.dumps({"pr":NUM,"main":main2["sha"]}))
