import base64,hashlib,json,sys,urllib.request,urllib.error
sys.path.insert(0,"/opt/muse/skills/custom-connector-setup/bin")
from dynamic_credentials import add_surrogate_to_request
R="mhvnsnt/Mochiichao-Diamond-Version-2d-fresh-start"; BRANCH="muse/team-stat-labels-name-fallback-20261212"; MAIN="2924bab4435a550c49ae3e4814584b7332c2073e"; P="src/components/views/RosterView.tsx"
class NoRedirect(urllib.request.HTTPRedirectHandler):
 def redirect_request(self,*a): raise RuntimeError("redirect refused")
def call(method,path,payload=None):
 data=json.dumps(payload).encode() if payload is not None else None
 req=urllib.request.Request("https://api.github.com"+path,data=data,method=method)
 req.add_header("Accept","application/vnd.github+json");req.add_header("X-GitHub-Api-Version","2022-11-28");req.add_header("User-Agent","Muse-GitHub-Api-autonomous-20261212-0115")
 if data: req.add_header("Content-Type","application/json")
 add_surrogate_to_request(req,"custom.github-api",allowed_hosts=["api.github.com"])
 try:
  with urllib.request.build_opener(NoRedirect()).open(req,timeout=60) as r:
   b=r.read();return r.status,(json.loads(b.decode()) if b else {})
 except urllib.error.HTTPError as e: return e.code,e.read().decode(errors="replace")[:600]
st,main=call("GET",f"/repos/{R}/commits/main"); assert st==200 and main["sha"]==MAIN,(st,main.get("sha"))
st,f=call("GET",f"/repos/{R}/contents/{P}?ref=main"); assert st==200
txt=base64.b64decode(f["content"]).decode()
edits=[
 ('<div className="text-slate-400 text-[11px]">SPD</div><div className="text-white font-bold">{statVal(current, \'spe\', \'spd\')}</div>',
  '<div className="text-slate-400 text-[11px]">SPE</div><div className="text-white font-bold">{statVal(current, \'spe\', \'spd\')}</div>'),
 ('<div className="text-slate-400 text-[11px]">SPA</div><div className="text-white font-bold">{statVal(current, \'spa\')}</div>',
  '<div className="text-slate-400 text-[11px]">SP. ATK</div><div className="text-white font-bold">{statVal(current, \'spa\')}</div>'),
 ('<div className="text-slate-400 text-[11px]">SPD</div><div className="text-white font-bold">{statVal(current, \'spd\')}</div>',
  '<div className="text-slate-400 text-[11px]">SP. DEF</div><div className="text-white font-bold">{statVal(current, \'spd\')}</div>'),
 ("{i === selected ? '► ' : ''}{mochii.nickname}",
  "{i === selected ? '► ' : ''}{mochii.nickname || sp?.name || 'Mochiichao'}"),
]
for old,new in edits:
 assert txt.count(old)==1,(old,txt.count(old)); txt=txt.replace(old,new)
# detail heading nickname (standalone line) - replace first remaining bare occurrence in heading context
old="                    {current.nickname}\n"
assert txt.count(old)==1,txt.count(old)
txt=txt.replace(old,"                    {current.nickname || species?.name || 'Mochiichao'}\n")
data=txt.encode()
def blob_sha(d): return hashlib.sha1(b"blob "+str(len(d)).encode()+b"\x00"+d).hexdigest()
print(P,"old",f["sha"],f["size"],"new",blob_sha(data),len(data))
st,ref=call("POST",f"/repos/{R}/git/refs",{"ref":f"refs/heads/{BRANCH}","sha":MAIN}); print("branch",st); assert st in (201,422),ref
st,blob=call("POST",f"/repos/{R}/git/blobs",{"content":base64.b64encode(data).decode(),"encoding":"base64"})
assert st==201 and blob["sha"]==blob_sha(data)
st,head=call("GET",f"/repos/{R}/commits/{BRANCH}"); assert st==200
st,tree=call("POST",f"/repos/{R}/git/trees",{"base_tree":head["commit"]["tree"]["sha"],"tree":[{"path":P,"mode":"100644","type":"blob","sha":blob["sha"]}]}); assert st==201,(st,tree)
msg="Team screen: SPE/SP. ATK/SP. DEF labels + species-name fallback\n\nDeeper playtest 2026-12-12 (live Pages, main 2924bab4): the Team detail grid listed SPD twice (stats.spe and stats.spd both labelled SPD, with SPA beside them), and a party member with an empty nickname showed no name. Fix labels to the standard six-stat set ATK/DEF/SPE/SP. ATK/SP. DEF (values unchanged) and fall back to the species name when nickname is empty, in both the party list and the detail heading. 1 file, 0 file deletions.\n"
st,commit=call("POST",f"/repos/{R}/git/commits",{"message":msg,"tree":tree["sha"],"parents":[head["sha"]]}); assert st==201,(st,commit)
st,ref=call("PATCH",f"/repos/{R}/git/refs/heads/{BRANCH}",{"sha":commit["sha"],"force":False}); assert st==200,(st,ref)
st,pr=call("POST",f"/repos/{R}/pulls",{"title":"Team screen: fix duplicate SPD label + missing name fallback","head":BRANCH,"base":"main","body":"Playtest defect (2026-12-12, live Pages main 2924bab4): Team detail grid showed SPD twice — `stats.spe` and `stats.spd` were both labelled SPD (SPA beside them) — and a member with an empty nickname showed no name. Fix: labels become ATK / DEF / SPE / SP. ATK / SP. DEF (stat values unchanged), and the party list + detail heading fall back to the species name when nickname is empty. 1 file, 0 deletions."})
print("pr",st,pr.get("number"),pr.get("html_url"))
print(json.dumps({"head":commit["sha"],"blob":blob_sha(data),"size":len(data),"pr":pr.get("number")}))
