import base64,json,re,sys,urllib.request,urllib.error
sys.path.insert(0,"/opt/muse/skills/custom-connector-setup/bin")
from dynamic_credentials import add_surrogate_to_request
R="mhvnsnt/Mochiichao-Diamond-Version-2d-fresh-start"
class NoRedirect(urllib.request.HTTPRedirectHandler):
 def redirect_request(self,*a): raise RuntimeError("redirect refused")
def call(path):
 req=urllib.request.Request("https://api.github.com"+path,method="GET")
 req.add_header("Accept","application/vnd.github+json");req.add_header("X-GitHub-Api-Version","2022-11-28");req.add_header("User-Agent","Muse-GitHub-Api-autonomous-20261212-0955")
 add_surrogate_to_request(req,"custom.github-api",allowed_hosts=["api.github.com"])
 with urllib.request.build_opener(NoRedirect()).open(req,timeout=60) as r:
  return r.status,json.loads(r.read().decode())
st,main=call(f"/repos/{R}/commits/main"); print("main",main["sha"][:8],main["commit"]["message"].splitlines()[0])
st,prs=call(f"/repos/{R}/pulls?state=open&per_page=100"); print("open PRs",len(prs),[p["number"] for p in prs])
st,tree=call(f"/repos/{R}/git/trees/{main['commit']['tree']['sha']}?recursive=1")
paths=[t["path"] for t in tree["tree"] if t["path"].startswith("src/") and t["path"].endswith((".tsx",))]
print("tsx files",len(paths))
# fetch each tsx, flag button/select/input classNames without min-h / h-12+ / p-3+ / py-2.5+
for path in paths:
 st,f=call(f"/repos/{R}/contents/{path}?ref=main")
 if st!=200: continue
 txt=base64.b64decode(f["content"]).decode(errors="replace")
 for m in re.finditer(r'<(button|select|input)[^>]*?className=(?:"([^"]*)"|\{`([^`]*)`\}|\{"([^"]*)"\})',txt,re.S):
  cls=m.group(2) or m.group(3) or m.group(4) or ""
  if re.search(r'min-h-\[(4[8-9]|[5-9]\d|\d{3})px\]|min-h-1[2-9]|h-1[2-9]\b|h-\[(4[8-9]|[5-9]\d)px\]|py-[3-9]\b|p-[4-9]\b|game-button.*min-h',cls): continue
  if 'hidden' in cls or 'sr-only' in cls: continue
  line=txt[:m.start()].count("\n")+1
  print(f"{path}:{line} <{m.group(1)}> {cls[:160]}")
print("AUDIT DONE")
