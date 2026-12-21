import base64,hashlib,json,sys,time,urllib.request,urllib.error
sys.path.insert(0,"/opt/muse/skills/custom-connector-setup/bin")
from dynamic_credentials import add_surrogate_to_request
R="mhvnsnt/Mochiichao-Diamond-Version-2d-fresh-start"; BRANCH="muse/phone-overflow-gate-20261212"; NUM=504
class NoRedirect(urllib.request.HTTPRedirectHandler):
 def redirect_request(self,*a): raise RuntimeError("redirect refused")
def call(method,path,payload=None):
 data=json.dumps(payload).encode() if payload is not None else None
 req=urllib.request.Request("https://api.github.com"+path,data=data,method=method)
 req.add_header("Accept","application/vnd.github+json");req.add_header("X-GitHub-Api-Version","2022-11-28");req.add_header("User-Agent","Muse-GitHub-Api-autonomous-20261212-2130")
 if data: req.add_header("Content-Type","application/json")
 add_surrogate_to_request(req,"custom.github-api",allowed_hosts=["api.github.com"])
 try:
  with urllib.request.build_opener(NoRedirect()).open(req,timeout=60) as r:
   b=r.read();return r.status,(json.loads(b.decode()) if b else {})
 except urllib.error.HTTPError as e: return e.code,e.read().decode(errors="replace")[:600]
def blob_sha(d): return hashlib.sha1(b"blob "+str(len(d)).encode()+b"\x00"+d).hexdigest()
st,pr=call("GET",f"/repos/{R}/pulls/{NUM}"); assert st==200 and pr["state"]=="open",pr.get("state")
HEAD=pr["head"]["sha"]; print("pr head",HEAD[:8],flush=True)
path="tests/e2e/gates.spec.ts"
st,f=call("GET",f"/repos/{R}/contents/{path}?ref={BRANCH}"); assert st==200
txt=base64.b64decode(f["content"]).decode()
old='''  // Un-skipped 2026-12-12: no horizontal overflow was proven
  // 2026-10-27 via VM CDP against the local dist build, the RESET
  // TITLE button's aria-label is verified in TitleStartScreen.tsx
  // ("Reset title screen to locked default"), and ci-playwright
  // already runs this spec on the phone project — this turns the
  // manual phone-size check into a repeatable gate. The desktop
  // project skips it: 390px assertions do not apply at 1280x720.'''
new='''  // Un-skipped 2026-12-12: no horizontal overflow was proven
  // 2026-10-27 via VM CDP against the local dist build, and
  // ci-playwright already runs this spec on the phone project —
  // this turns the manual phone-size check into a repeatable
  // gate. The desktop project skips it: 390px assertions do not
  // apply at 1280x720. First CI run (PR #504): the overflow
  // assertion passed, but the RESET TITLE button does not exist
  // on a fresh profile (locked default title; RESET is preset-
  // only in TitleStartScreen.tsx), so the in-viewport element
  // check uses the MOCHIICHAO logo image, present on both the
  // locked default and preset title paths.'''
assert txt.count(old)==1; txt=txt.replace(old,new)
old='''  const reset = page.getByRole("button", {
    name: "Reset title screen to locked default",
  });
  await expect(reset).toBeVisible();
  const box = await reset.boundingBox();'''
new='''  const logo = page.getByAltText("MOCHIICHAO");
  await expect(logo).toBeVisible();
  const box = await logo.boundingBox();'''
assert txt.count(old)==1; txt=txt.replace(old,new)
data=txt.encode()
print(path,"new",blob_sha(data),len(data),flush=True)
st,blob=call("POST",f"/repos/{R}/git/blobs",{"content":base64.b64encode(data).decode(),"encoding":"base64"})
assert st==201 and blob["sha"]==blob_sha(data),(st,blob)
st,head=call("GET",f"/repos/{R}/commits/{BRANCH}"); assert st==200 and head["sha"]==HEAD
st,tree=call("POST",f"/repos/{R}/git/trees",{"base_tree":head["commit"]["tree"]["sha"],"tree":[{"path":path,"mode":"100644","type":"blob","sha":blob["sha"]}]})
assert st==201,(st,tree)
msg="Playwright gates: phone overflow check uses logo, not preset-only RESET\n\nPR #504 first CI run: phone overflow assertion passed (scrollWidth <= innerWidth at 390x844), but the RESET TITLE button is preset-only (TitleStartScreen.tsx) and absent on a fresh profile's locked default title, so that locator timed out. Assert the MOCHIICHAO logo image (alt text present on locked default in IntroSequence.tsx and on preset screens) is visible and fully inside the 390px width instead.\n"
st,commit=call("POST",f"/repos/{R}/git/commits",{"message":msg,"tree":tree["sha"],"parents":[HEAD]}); assert st==201,(st,commit)
st,ref=call("PATCH",f"/repos/{R}/git/refs/heads/{BRANCH}",{"sha":commit["sha"],"force":False}); assert st==200,(st,ref)
print("new head",commit["sha"][:8],flush=True)
for i in range(60):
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
st,main2=call("GET",f"/repos/{R}/commits/main"); print("new main",main2["sha"][:8],main2["commit"]["message"].splitlines()[0],flush=True)
st,f2=call("GET",f"/repos/{R}/contents/{path}?ref=main")
print("blob on main",path,f2["sha"],f2["size"],"expected",blob_sha(data),len(data),flush=True)
assert f2["sha"]==blob_sha(data) and f2["size"]==len(data)
print(json.dumps({"pr":NUM,"main":main2["sha"]}))
