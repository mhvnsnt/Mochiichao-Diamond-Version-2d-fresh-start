import base64,hashlib,json,sys,time,urllib.request,urllib.error
sys.path.insert(0,"/opt/muse/skills/custom-connector-setup/bin")
from dynamic_credentials import add_surrogate_to_request
R="mhvnsnt/Mochiichao-Diamond-Version-2d-fresh-start"; BRANCH="muse/ring-target-select-20261212"
class NoRedirect(urllib.request.HTTPRedirectHandler):
 def redirect_request(self,*a): raise RuntimeError("redirect refused")
def call(method,path,payload=None):
 data=json.dumps(payload).encode() if payload is not None else None
 req=urllib.request.Request("https://api.github.com"+path,data=data,method=method)
 req.add_header("Accept","application/vnd.github+json");req.add_header("X-GitHub-Api-Version","2022-11-28");req.add_header("User-Agent","Muse-GitHub-Api-autonomous-20261212-2345")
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

# 1. target cycling helper after endHold definition anchor: insert before return (
old="""  return (
    <div className="game-screen flex flex-col p-4 sm:p-6 items-center bg-[#0b1526] overflow-y-auto">"""
new="""  // Target select (queued 2026-12-12): the target only advanced
  // after a catch, so there was no way to choose who to ring.
  // Left/Right (A/D) or the Prev/Next buttons cycle the pool with
  // wrap; switching resets loops/breaks/progress so a fresh target
  // starts a fresh score. Held off while a ring is being drawn.
  const cycleTarget = (dir: 1 | -1) => {
    if (holding) return;
    setTargetIdx(i => (i + dir + TARGETS.length) % TARGETS.length);
    setLoops(0); setBreaks(0); setProgress(0);
    setMessage('Hold the ring to draw loops. Fill it before it breaks!');
  };

  return (
    <div className="game-screen flex flex-col p-4 sm:p-6 items-center bg-[#0b1526] overflow-y-auto">"""
assert txt.count(old)==1; txt=txt.replace(old,new)

# 2. keyboard: arrows/A/D in down handler
old="""      } else if (e.key === 'Escape' || e.key === 'x' || e.key === 'X') {"""
new="""      } else if (e.key === 'ArrowRight' || e.key === 'd' || e.key === 'D') {
        e.preventDefault();
        if (!e.repeat) cycleTarget(1);
      } else if (e.key === 'ArrowLeft' || e.key === 'a' || e.key === 'A') {
        e.preventDefault();
        if (!e.repeat) cycleTarget(-1);
      } else if (e.key === 'Escape' || e.key === 'x' || e.key === 'X') {"""
assert txt.count(old)==1; txt=txt.replace(old,new)

# 3. Prev/Next buttons + counter around target line
old="""        <div className="text-slate-300 text-sm">Target: {SPECIES_DB[targetId].name} · Lv. 5 · Loops: {loops} · Breaks: {breaks}</div>"""
new="""        <div className="text-slate-300 text-sm">Target {(targetIdx % TARGETS.length) + 1}/{TARGETS.length}: {SPECIES_DB[targetId].name} · Lv. 5 · Loops: {loops} · Breaks: {breaks}</div>
        <div className="flex gap-2 mt-3">
          <button onClick={() => cycleTarget(-1)} disabled={holding} className="game-button flex-1 px-3 py-2 min-h-[48px] text-sm" aria-label="Previous target">◄ Prev target</button>
          <button onClick={() => cycleTarget(1)} disabled={holding} className="game-button flex-1 px-3 py-2 min-h-[48px] text-sm" aria-label="Next target">Next target ►</button>
        </div>"""
assert txt.count(old)==1; txt=txt.replace(old,new)

# 4. help line
old="""Hold the button — or hold Space / Enter / Z — to fill the ring. Esc / X closes."""
new="""Hold the button — or hold Space / Enter / Z — to fill the ring. Left/Right (A/D) picks the target. Esc / X closes."""
assert txt.count(old)==1; txt=txt.replace(old,new)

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
msg="Ring Capture: target select with Left/Right (A/D) and Prev/Next\n\nQueued 2026-12-12: target only advanced after a catch, no way to choose. Arrows/A/D or Prev/Next buttons cycle the pool with wrap, counter shown, loops/breaks/progress reset on switch, held off while drawing. Hold/Escape behaviour unchanged.\n"
st,commit=call("POST",f"/repos/{R}/git/commits",{"message":msg,"tree":tree["sha"],"parents":[MAIN]}); assert st==201,(st,commit)
st,ref=call("PATCH",f"/repos/{R}/git/refs/heads/{BRANCH}",{"sha":commit["sha"],"force":False}); assert st==200,(st,ref)
print("head",commit["sha"][:8],flush=True)
st,pr=call("POST",f"/repos/{R}/pulls",{"title":"Ring Capture: target select (Left/Right, A/D, Prev/Next)","head":BRANCH,"base":"main","body":"Queued 2026-12-12: Ring target only advanced after a catch. Left/Right (A/D) + Prev/Next cycle pool with wrap, counter, score reset on switch, held off while drawing. 1 file, 0 deletions."})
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
