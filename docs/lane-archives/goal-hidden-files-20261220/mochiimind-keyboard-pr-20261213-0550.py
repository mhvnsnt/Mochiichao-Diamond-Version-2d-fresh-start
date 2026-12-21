import base64,hashlib,json,sys,time,urllib.request,urllib.error,re
sys.path.insert(0,"/opt/muse/skills/custom-connector-setup/bin")
from dynamic_credentials import add_surrogate_to_request
R="mhvnsnt/Mochiichao-Diamond-Version-2d-fresh-start"; BRANCH="muse/mochiimind-keyboard-toggle-20261213"
FILES=[("src/App.tsx","/tmp/mochi-0550/App.new.tsx","4a78b8c1"),("src/components/MochiiMindUI.tsx","/tmp/mochi-0550/MochiiMindUI.new.tsx","8cf5702b")]
class NoRedirect(urllib.request.HTTPRedirectHandler):
 def redirect_request(self,*a): raise RuntimeError("redirect refused")
def call(method,path,payload=None):
 data=json.dumps(payload).encode() if payload is not None else None
 req=urllib.request.Request("https://api.github.com"+path,data=data,method=method)
 req.add_header("Accept","application/vnd.github+json");req.add_header("X-GitHub-Api-Version","2022-11-28");req.add_header("User-Agent","Muse-autonomous-20261213-0550")
 if data: req.add_header("Content-Type","application/json")
 add_surrogate_to_request(req,"custom.github-api",allowed_hosts=["api.github.com"])
 try:
  with urllib.request.build_opener(NoRedirect()).open(req,timeout=60) as r:
   b=r.read();return r.status,(json.loads(b.decode()) if b else {})
 except urllib.error.HTTPError as e: return e.code,e.read().decode(errors="replace")[:800]
def blob_sha(d): return hashlib.sha1(b"blob "+str(len(d)).encode()+b"\x00"+d).hexdigest()
st,main=call("GET",f"/repos/{R}/commits/main"); assert st==200
MAIN=main["sha"]; print("main",MAIN[:8],flush=True); assert MAIN.startswith("7ff2109b"),MAIN
tree_entries=[]; expected={}
for p,local,old in FILES:
 st,f=call("GET",f"/repos/{R}/contents/{p}?ref=main"); assert st==200 and f["sha"].startswith(old),(p,f.get("sha"))
 data=open(local,"rb").read(); expected[p]=(blob_sha(data),len(data))
 st,blob=call("POST",f"/repos/{R}/git/blobs",{"content":base64.b64encode(data).decode(),"encoding":"base64"})
 assert st==201 and blob["sha"]==blob_sha(data),(st,blob)
 tree_entries.append({"path":p,"mode":"100644","type":"blob","sha":blob["sha"]})
 print(p,"new blob",blob_sha(data)[:8],len(data),flush=True)
st,ref=call("POST",f"/repos/{R}/git/refs",{"ref":f"refs/heads/{BRANCH}","sha":MAIN}); assert st in (201,422),(st,ref)
st,tree=call("POST",f"/repos/{R}/git/trees",{"base_tree":main["commit"]["tree"]["sha"],"tree":tree_entries}); assert st==201,(st,tree)
msg="MochiiMind (?all): M toggles panel, Escape closes, query field auto-focuses\n\nKeyboard audit: toggle was mouse-only, Escape did not close, opening left focus on the game. M has no game binding; typing in a field never toggles; Escape while open is capture-phase so it does not also toggle pause underneath.\n"
st,commit=call("POST",f"/repos/{R}/git/commits",{"message":msg,"tree":tree["sha"],"parents":[MAIN]}); assert st==201,(st,commit)
st,ref=call("PATCH",f"/repos/{R}/git/refs/heads/{BRANCH}",{"sha":commit["sha"],"force":False}); assert st==200,(st,ref)
print("head",commit["sha"][:8],flush=True)
st,pr=call("POST",f"/repos/{R}/pulls",{"title":"MochiiMind (?all): M toggles, Escape closes, field auto-focuses","head":BRANCH,"base":"main","body":"Keyboard audit fix. 2 files, 0 file deletions."})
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
  assert all(c in ("success","neutral","skipped") for _,_,c in runs),runs; break
else: raise SystemExit("checks timeout")
st,p2=call("GET",f"/repos/{R}/pulls/{NUM}"); assert p2["mergeable"],p2["mergeable_state"]
st,fl=call("GET",f"/repos/{R}/pulls/{NUM}/files?per_page=100")
print("files",[(x["filename"],x["status"],x["additions"],x["deletions"]) for x in fl],flush=True)
assert all(x["status"]!="removed" for x in fl) and len(fl)==2
st,m=call("PUT",f"/repos/{R}/pulls/{NUM}/merge",{"merge_method":"merge"}); print("merge",st,m,flush=True); assert st==200,m
st,main2=call("GET",f"/repos/{R}/commits/main"); print("new main",main2["sha"][:8],flush=True)
for p,(sha,size) in expected.items():
 st,f2=call("GET",f"/repos/{R}/contents/{p}?ref=main")
 print("blob on main",p,f2["sha"][:8],f2["size"],"expected",sha[:8],size,flush=True)
 assert f2["sha"]==sha and f2["size"]==size
for i in range(40):
 time.sleep(15)
 try:
  html=urllib.request.urlopen("https://mhvnsnt.github.io/Mochiichao-Diamond-Version-2d-fresh-start/",timeout=30).read().decode(errors="replace")
  js=re.findall(r'assets/index-[^"]+\.js',html); print("pages",js,flush=True)
  if js and "lYMIGroD" not in js[0]:
   bundle=urllib.request.urlopen("https://mhvnsnt.github.io/Mochiichao-Diamond-Version-2d-fresh-start/"+js[0],timeout=60).read().decode(errors="replace")
   print("bundle has MochiiMind (M):",bundle.count("MochiiMind (M)"),flush=True); break
 except Exception as e: print("pages wait",e,flush=True)
print(json.dumps({"pr":NUM,"main":main2["sha"]}))
