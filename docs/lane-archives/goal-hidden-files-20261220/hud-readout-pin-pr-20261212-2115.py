import base64,hashlib,json,sys,time,urllib.request,urllib.error
sys.path.insert(0,"/opt/muse/skills/custom-connector-setup/bin")
from dynamic_credentials import add_surrogate_to_request
R="mhvnsnt/Mochiichao-Diamond-Version-2d-fresh-start"; BRANCH="muse/hud-readout-readable-20261212"
class NoRedirect(urllib.request.HTTPRedirectHandler):
 def redirect_request(self,*a): raise RuntimeError("redirect refused")
def call(method,path,payload=None):
 data=json.dumps(payload).encode() if payload is not None else None
 req=urllib.request.Request("https://api.github.com"+path,data=data,method=method)
 req.add_header("Accept","application/vnd.github+json");req.add_header("X-GitHub-Api-Version","2022-11-28");req.add_header("User-Agent","Muse-GitHub-Api-autonomous-20261212-2115")
 if data: req.add_header("Content-Type","application/json")
 add_surrogate_to_request(req,"custom.github-api",allowed_hosts=["api.github.com"])
 try:
  with urllib.request.build_opener(NoRedirect()).open(req,timeout=60) as r:
   b=r.read();return r.status,(json.loads(b.decode()) if b else {})
 except urllib.error.HTTPError as e: return e.code,e.read().decode(errors="replace")[:600]
def blob_sha(d): return hashlib.sha1(b"blob "+str(len(d)).encode()+b"\x00"+d).hexdigest()
st,main=call("GET",f"/repos/{R}/commits/main"); assert st==200
MAIN=main["sha"]; print("main",MAIN[:8],flush=True)
assert MAIN.startswith("8d915f7a"), MAIN

edits={}
# 1 GameShell WorldHud
path="src/components/game/GameShell.tsx"
st,f=call("GET",f"/repos/{R}/contents/{path}?ref=main"); assert st==200
txt=base64.b64decode(f["content"]).decode()
old="import { deriveWorldState } from '../../lib/worldClock';"
assert txt.count(old)==1
txt=txt.replace(old, old+"\nimport { PINNED_SUBTITLE_FONT } from '../../lib/fonts';")
old='      <div className="game-panel px-3 py-2 pointer-events-auto">'
new="""      {/* Playtest 2026-12-12: HUD layout is fine at desktop size
          (no clipping/overlap), but in a saved display font the
          readout digits (sector number, clock, team count, route
          number, wallet amount) collapse into tiny dotted marks.
          Status readouts are functional text, not display text:
          pin the left panel + wallet to the readable stack (same
          pin as the subtitle and A/B key letters). Team/Menu
          buttons and every font-row choice keep the chosen font. */}
      <div className="game-panel px-3 py-2 pointer-events-auto" style={{ fontFamily: PINNED_SUBTITLE_FONT }}>"""
assert txt.count(old)==1; txt=txt.replace(old,new)
old='<div className="game-panel px-3 py-2 font-bold text-yellow-300 text-sm min-h-[48px] flex items-center">{wallet} CR</div>'
new='<div className="game-panel px-3 py-2 font-bold text-yellow-300 text-sm min-h-[48px] flex items-center" style={{ fontFamily: PINNED_SUBTITLE_FONT }}>{wallet} CR</div>'
assert txt.count(old)==1; txt=txt.replace(old,new)
edits[path]=txt.encode()

# 2 IntroSequence STEP header (PINNED already imported)
path="src/components/IntroSequence.tsx"
st,f=call("GET",f"/repos/{R}/contents/{path}?ref=main"); assert st==200
txt=base64.b64decode(f["content"]).decode()
assert "PINNED_SUBTITLE_FONT" in txt
old='<div className="text-teal-300 text-xs tracking-[0.3em] mb-4">INTRO MOVIE — STEP {introScene + 1} / 4 · ANY KEY SKIPS</div>'
new='<div className="text-teal-300 text-xs tracking-[0.3em] mb-4" style={{ fontFamily: PINNED_SUBTITLE_FONT }}>INTRO MOVIE — STEP {introScene + 1} / 4 · ANY KEY SKIPS</div>'
assert txt.count(old)==1; txt=txt.replace(old,new)
edits[path]=txt.encode()

tree_items=[]
for path,data in edits.items():
 print(path,"new",blob_sha(data),len(data),flush=True)
 st,blob=call("POST",f"/repos/{R}/git/blobs",{"content":base64.b64encode(data).decode(),"encoding":"base64"})
 assert st==201 and blob["sha"]==blob_sha(data),(st,blob)
 tree_items.append({"path":path,"mode":"100644","type":"blob","sha":blob["sha"]})
st,ref=call("POST",f"/repos/{R}/git/refs",{"ref":f"refs/heads/{BRANCH}","sha":MAIN}); print("branch",st,flush=True); assert st in (201,422),ref
st,head=call("GET",f"/repos/{R}/commits/{BRANCH}"); assert st==200 and head["sha"]==MAIN,head.get("sha")
st,tree=call("POST",f"/repos/{R}/git/trees",{"base_tree":head["commit"]["tree"]["sha"],"tree":tree_items}); assert st==201,(st,tree)
msg="HUD + intro STEP: pin functional readouts to readable font stack\n\nPlaytest 2026-12-12 (live Pages, main 8d915f7a, 1920x959): world HUD layout is NOT clipped or crowded (left panel ~46% width, ~31% gap, goal on one line, all borders inside viewport), but in the saved display font the readout digits - sector number, clock, team count, Route 1.0, wallet 1200 CR - collapse into tiny dotted, illegible marks and lettering is vertically flattened. Same defect class as the intro STEP numerals and the A/B key letters pinned earlier today. Status readouts are functional text: pin WorldHud left panel + wallet and the intro STEP header to PINNED_SUBTITLE_FONT. Team/Menu buttons, titles and every font-row choice keep the chosen font. Default dialogue-font path unaffected. 2 files, 0 file deletions.\n"
st,commit=call("POST",f"/repos/{R}/git/commits",{"message":msg,"tree":tree["sha"],"parents":[MAIN]}); assert st==201,(st,commit)
st,ref=call("PATCH",f"/repos/{R}/git/refs/heads/{BRANCH}",{"sha":commit["sha"],"force":False}); assert st==200,(st,ref)
st,pr=call("POST",f"/repos/{R}/pulls",{"title":"HUD + intro STEP: pin functional readouts to readable font stack","head":BRANCH,"base":"main","body":"Playtest defect (2026-12-12, live Pages main 8d915f7a, 1920x959): HUD layout passes (no clipping/overlap, goal one line), but readout digits (sector, clock, team count, Route 1.0, 1200 CR) are tiny dotted illegible marks in the saved display font; intro STEP numerals same.\n\nFix: pin WorldHud left panel + wallet (`GameShell.tsx`) and intro STEP header (`IntroSequence.tsx`) to `PINNED_SUBTITLE_FONT`, same pin as subtitle/A-B key letters. Buttons/titles/font choices untouched.\n\n2 files, 0 file deletions."})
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
for path,data in edits.items():
 st,f2=call("GET",f"/repos/{R}/contents/{path}?ref=main")
 print("blob on main",path,f2["sha"],f2["size"],"expected",blob_sha(data),len(data),flush=True)
 assert f2["sha"]==blob_sha(data) and f2["size"]==len(data)
print(json.dumps({"pr":num,"main":main2["sha"]}))
