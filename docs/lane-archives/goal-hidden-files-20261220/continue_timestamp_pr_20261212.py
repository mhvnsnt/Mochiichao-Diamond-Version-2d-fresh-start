import base64,hashlib,json,sys,time,urllib.request,urllib.error
sys.path.insert(0,"/opt/muse/skills/custom-connector-setup/bin")
from dynamic_credentials import add_surrogate_to_request
R="mhvnsnt/Mochiichao-Diamond-Version-2d-fresh-start"; BRANCH="muse/continue-timestamp-nowrap-20261212"
class NoRedirect(urllib.request.HTTPRedirectHandler):
 def redirect_request(self,*a): raise RuntimeError("redirect refused")
def call(method,path,payload=None):
 data=json.dumps(payload).encode() if payload is not None else None
 req=urllib.request.Request("https://api.github.com"+path,data=data,method=method)
 req.add_header("Accept","application/vnd.github+json");req.add_header("X-GitHub-Api-Version","2022-11-28");req.add_header("User-Agent","Muse-GitHub-Api-autonomous-20261212-0155")
 if data: req.add_header("Content-Type","application/json")
 add_surrogate_to_request(req,"custom.github-api",allowed_hosts=["api.github.com"])
 try:
  with urllib.request.build_opener(NoRedirect()).open(req,timeout=60) as r:
   b=r.read();return r.status,(json.loads(b.decode()) if b else {})
 except urllib.error.HTTPError as e: return e.code,e.read().decode(errors="replace")[:600]
def blob_sha(d): return hashlib.sha1(b"blob "+str(len(d)).encode()+b"\x00"+d).hexdigest()

st,main=call("GET",f"/repos/{R}/commits/main"); assert st==200
MAIN=main["sha"]; print("main",MAIN[:8])
path="src/components/IntroSequence.tsx"
st,f=call("GET",f"/repos/{R}/contents/{path}?ref=main"); assert st==200
txt=base64.b64decode(f["content"]).decode()
# 1) compact timestamp so the Map/Saved sublabel fits one line in the
#    locked 600x110 CONTINUE panel (label 35px + 2 sublabels 26px).
old="Map: {latestData.currentMap || '—'} · Saved: {latestSave ? new Date(latestSave.timestamp).toLocaleString() : '—'}"
new="Map: {latestData.currentMap || '—'} · Saved: {latestSave ? new Date(latestSave.timestamp).toLocaleString(undefined, { month: 'numeric', day: 'numeric', year: '2-digit', hour: 'numeric', minute: '2-digit' }) : '—'}"
assert txt.count(old)==1, txt.count(old); txt=txt.replace(old,new)
# 2) sublabels never wrap: a wrapped third line spilled below the
#    fixed-height pink panel in playtests 2026-12-12. Ellipsis instead.
old2="textAlign: 'left', width: '100%', marginLeft: LOCKED_V32_MENU.panelLabel.sublabelMargin - panelByKey('CONTINUE').labelMargin, textShadow: halo(LOCKED_V32_MENU.panelLabel.sublabelStrokePx, \"#000\")"
new2="textAlign: 'left', width: '100%', whiteSpace: 'nowrap', overflow: 'hidden', textOverflow: 'ellipsis', marginLeft: LOCKED_V32_MENU.panelLabel.sublabelMargin - panelByKey('CONTINUE').labelMargin, textShadow: halo(LOCKED_V32_MENU.panelLabel.sublabelStrokePx, \"#000\")"
n=txt.count(old2); print("sublabel style occurrences",n); assert n==3,n; txt=txt.replace(old2,new2)
data=txt.encode(); print(path,"old",f["sha"],f["size"],"new",blob_sha(data),len(data))
st,blob=call("POST",f"/repos/{R}/git/blobs",{"content":base64.b64encode(data).decode(),"encoding":"base64"})
assert st==201 and blob["sha"]==blob_sha(data),(st,blob)
st,ref=call("POST",f"/repos/{R}/git/refs",{"ref":f"refs/heads/{BRANCH}","sha":MAIN}); print("branch",st); assert st in (201,422),ref
st,head=call("GET",f"/repos/{R}/commits/{BRANCH}"); assert st==200 and head["sha"]==MAIN,head.get("sha")
st,tree=call("POST",f"/repos/{R}/git/trees",{"base_tree":head["commit"]["tree"]["sha"],"tree":[{"path":path,"mode":"100644","type":"blob","sha":blob["sha"]}]}); assert st==201,(st,tree)
msg="CONTINUE panel: compact saved timestamp, sublabels never wrap\n\nPlaytest 2026-12-12 (live Pages, main 89ff836f): the CONTINUE panel's second sublabel wrapped to a third line (full toLocaleString timestamp) and spilled below the locked 600x110 pink panel into the gap above NEW GAME. Format the saved time compactly (M/D/YY, h:mm AM/PM) and give all three CONTINUE sublabel divs nowrap + hidden overflow + ellipsis so a long map name can never push text outside the fixed-height panel. Panel geometry, labels and save data untouched. 1 file, 0 file deletions.\n"
st,commit=call("POST",f"/repos/{R}/git/commits",{"message":msg,"tree":tree["sha"],"parents":[MAIN]}); assert st==201,(st,commit)
st,ref=call("PATCH",f"/repos/{R}/git/refs/heads/{BRANCH}",{"sha":commit["sha"],"force":False}); assert st==200,(st,ref)
st,pr=call("POST",f"/repos/{R}/pulls",{"title":"CONTINUE panel: compact timestamp + nowrap sublabels (no spill)","head":BRANCH,"base":"main","body":"Playtest defect (2026-12-12, live Pages main 89ff836f): the CONTINUE panel's `Map: ... · Saved: <full timestamp>` sublabel wrapped to a third line and spilled below the locked 600x110 pink panel, into the gap above NEW GAME.\n\nFix (`src/components/IntroSequence.tsx` only):\n- Saved time formatted compactly: `M/D/YY, h:mm AM/PM` instead of full `toLocaleString()`.\n- All three CONTINUE sublabel divs get `whiteSpace: nowrap`, `overflow: hidden`, `textOverflow: ellipsis`, so no map name/timestamp can wrap outside the fixed-height panel.\n\nPanel geometry, labels, save data untouched. 1 file, 0 file deletions."})
print("pr",st,pr.get("number"),pr.get("html_url")); assert st==201,pr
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
print("files",[(x["filename"],x["status"],x["additions"],x["deletions"]) for x in files])
assert all(x["status"]!="removed" for x in files)
st,m=call("PUT",f"/repos/{R}/pulls/{num}/merge",{"merge_method":"merge"}); print("merge",st,m); assert st==200,m
st,main2=call("GET",f"/repos/{R}/commits/main"); print("new main",main2["sha"][:8],main2["commit"]["message"].splitlines()[0])
st,f2=call("GET",f"/repos/{R}/contents/{path}?ref=main")
print("blob on main",f2["sha"],f2["size"],"expected",blob_sha(data),len(data)); assert f2["sha"]==blob_sha(data) and f2["size"]==len(data)
print(json.dumps({"pr":num,"main":main2["sha"],"blob":f2["sha"],"size":f2["size"]}))
