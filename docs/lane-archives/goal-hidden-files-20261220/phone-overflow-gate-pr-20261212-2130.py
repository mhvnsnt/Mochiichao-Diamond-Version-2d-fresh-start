import base64,hashlib,json,sys,time,urllib.request,urllib.error
sys.path.insert(0,"/opt/muse/skills/custom-connector-setup/bin")
from dynamic_credentials import add_surrogate_to_request
R="mhvnsnt/Mochiichao-Diamond-Version-2d-fresh-start"; BRANCH="muse/phone-overflow-gate-20261212"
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
st,main=call("GET",f"/repos/{R}/commits/main"); assert st==200
MAIN=main["sha"]; print("main",MAIN[:8],flush=True)
assert MAIN.startswith("d4e111d4"), MAIN

path="tests/e2e/gates.spec.ts"
st,f=call("GET",f"/repos/{R}/contents/{path}?ref=main"); assert st==200
txt=base64.b64decode(f["content"]).decode()
old='''test.skip("phone viewport has no horizontal overflow (needs 390x844 live run)", async ({ page }) => {
  // TODO (parent playtest): set viewport 390x844, load the title, and assert
  // document scrollWidth <= 390 and the RESET TITLE button is inside the
  // viewport. Proven 2026-10-27 via VM CDP against the local dist build;
  // this spec makes it a live gate.
  await page.goto(BASE);
});'''
new='''test("phone viewport has no horizontal overflow", async ({ page }, testInfo) => {
  // Phone project only (playwright.config.ts: Pixel 7, 390x844).
  // Un-skipped 2026-12-12: no horizontal overflow was proven
  // 2026-10-27 via VM CDP against the local dist build, the RESET
  // TITLE button's aria-label is verified in TitleStartScreen.tsx
  // ("Reset title screen to locked default"), and ci-playwright
  // already runs this spec on the phone project — this turns the
  // manual phone-size check into a repeatable gate. The desktop
  // project skips it: 390px assertions do not apply at 1280x720.
  test.skip(testInfo.project.name !== "phone", "phone project only (390x844)");
  await page.goto(BASE);
  await expect(page.getByText("DIAMOND VERSION")).toBeVisible();
  const widths = await page.evaluate(() => ({
    scrollWidth: document.documentElement.scrollWidth,
    innerWidth: window.innerWidth,
  }));
  expect(widths.scrollWidth).toBeLessThanOrEqual(widths.innerWidth);
  const reset = page.getByRole("button", {
    name: "Reset title screen to locked default",
  });
  await expect(reset).toBeVisible();
  const box = await reset.boundingBox();
  expect(box).not.toBeNull();
  if (box) {
    expect(box.x).toBeGreaterThanOrEqual(0);
    expect(box.x + box.width).toBeLessThanOrEqual(390);
  }
});'''
assert txt.count(old)==1, txt.count(old)
txt=txt.replace(old,new)
edits={path:txt.encode()}

tree_items=[]
for path,data in edits.items():
 print(path,"new",blob_sha(data),len(data),flush=True)
 st,blob=call("POST",f"/repos/{R}/git/blobs",{"content":base64.b64encode(data).decode(),"encoding":"base64"})
 assert st==201 and blob["sha"]==blob_sha(data),(st,blob)
 tree_items.append({"path":path,"mode":"100644","type":"blob","sha":blob["sha"]})
st,ref=call("POST",f"/repos/{R}/git/refs",{"ref":f"refs/heads/{BRANCH}","sha":MAIN}); print("branch",st,flush=True); assert st in (201,422),ref
st,head=call("GET",f"/repos/{R}/commits/{BRANCH}"); assert st==200 and head["sha"]==MAIN,head.get("sha")
st,tree=call("POST",f"/repos/{R}/git/trees",{"base_tree":head["commit"]["tree"]["sha"],"tree":tree_items}); assert st==201,(st,tree)
msg="Playwright gates: un-skip phone viewport overflow check (390x844)\n\nPhone-size playtest has been owed because the browser window is not resizable, but ci-playwright already runs tests/e2e/gates.spec.ts on the phone project (Pixel 7, 390x844 in playwright.config.ts) and the overflow check was proven 2026-10-27 via VM CDP. Un-skip it as a phone-project-only test: title renders, document scrollWidth <= innerWidth, and the RESET TITLE button (aria-label verified in TitleStartScreen.tsx) sits fully inside the 390px width. Desktop project skips it. 1 file, 0 file deletions.\n"
st,commit=call("POST",f"/repos/{R}/git/commits",{"message":msg,"tree":tree["sha"],"parents":[MAIN]}); assert st==201,(st,commit)
st,ref=call("PATCH",f"/repos/{R}/git/refs/heads/{BRANCH}",{"sha":commit["sha"],"force":False}); assert st==200,(st,ref)
st,pr=call("POST",f"/repos/{R}/pulls",{"title":"Playwright gates: un-skip phone viewport overflow check (390x844)","head":BRANCH,"base":"main","body":"Phone-size check owed (browser window not resizable), but ci-playwright already runs the gates spec on the phone project (390x844) and no-overflow was proven 2026-10-27 via VM CDP.\n\nUn-skip the phone test as phone-project-only: title renders (DIAMOND VERSION), `scrollWidth <= innerWidth`, RESET TITLE button fully inside 390px. Desktop project skips it.\n\n1 file, 0 file deletions."})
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
for path,data in edits.items():
 st,f2=call("GET",f"/repos/{R}/contents/{path}?ref=main")
 print("blob on main",path,f2["sha"],f2["size"],"expected",blob_sha(data),len(data),flush=True)
 assert f2["sha"]==blob_sha(data) and f2["size"]==len(data)
print(json.dumps({"pr":num,"main":main2["sha"]}))
