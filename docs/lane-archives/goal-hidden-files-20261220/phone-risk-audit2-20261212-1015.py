import base64,json,sys,urllib.request,re,collections
sys.path.insert(0,"/opt/muse/skills/custom-connector-setup/bin")
from dynamic_credentials import add_surrogate_to_request
R="mhvnsnt/Mochiichao-Diamond-Version-2d-fresh-start"
class NoRedirect(urllib.request.HTTPRedirectHandler):
 def redirect_request(self,*a): raise RuntimeError("redirect refused")
def call(path):
 req=urllib.request.Request("https://api.github.com"+path,method="GET")
 req.add_header("Accept","application/vnd.github+json");req.add_header("X-GitHub-Api-Version","2022-11-28");req.add_header("User-Agent","Muse-autonomous-20261212-1015")
 add_surrogate_to_request(req,"custom.github-api",allowed_hosts=["api.github.com"])
 with urllib.request.build_opener(NoRedirect()).open(req,timeout=60) as r: return json.loads(r.read().decode())
tree=call(f"/repos/{R}/git/trees/main?recursive=1")
paths=[t["path"] for t in tree["tree"] if t["type"]=="blob"]
print("tree blobs",len(paths),"truncated",tree.get("truncated"))
src=[p for p in paths if p.startswith("src/") and p.endswith((".tsx",".ts",".css"))]
print("src files",len(src))
print("root html/css",[p for p in paths if p in ("index.html",) or p.endswith(".css")][:20])
# fetch index.html + css files
for p in ["index.html"]+[x for x in paths if x.endswith(".css") and x.startswith("src/")][:5]:
 f=call(f"/repos/{R}/contents/{p}?ref=main"); txt=base64.b64decode(f["content"]).decode(errors="replace")
 print("\n==",p,f["size"])
 if p=="index.html": print(txt[:2000])
 else:
  for kw in ["safe-area","100dvh","100vh","overflow","touch-action","user-select","-webkit-tap","overscroll"]:
   print(kw,txt.count(kw))
# scan tsx for tiny text + hover-only + vh units (sample via contents; limit)
tiny=collections.Counter(); hoveronly=[]; vh=collections.Counter(); scanned=0
for p in src:
 if not p.endswith(".tsx"): continue
 f=call(f"/repos/{R}/contents/{p}?ref=main"); txt=base64.b64decode(f["content"]).decode(errors="replace"); scanned+=1
 for m in re.findall(r'text-\[(\d+)px\]',txt):
  if int(m)<11: tiny[(p,m)]+=1
 for m in re.findall(r'\bh-screen\b|\b100vh\b|\bh-\[100vh\]',txt): vh[p]+=1
print("\nscanned tsx",scanned)
print("tiny text <11px occurrences",sum(tiny.values()),"files",len(set(k[0] for k in tiny)))
for k,v in sorted(tiny.items(),key=lambda x:-x[1])[:25]: print(" tiny",k,v)
print("h-screen/100vh files",dict(vh))
