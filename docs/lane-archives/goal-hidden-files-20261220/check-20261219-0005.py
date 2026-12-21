import sys, json, urllib.request, urllib.error, base64, re
sys.path.insert(0, "/opt/muse/skills/custom-connector-setup/bin")
from dynamic_credentials import add_surrogate_to_request
REPO="mhvnsnt/Mochiichao-Diamond-Version-2d-fresh-start"
def get(path):
    req=urllib.request.Request("https://api.github.com"+path)
    req.add_header("Accept","application/vnd.github+json"); req.add_header("User-Agent","Muse-GitHub-Api")
    add_surrogate_to_request(req,"custom.github-api",allowed_hosts=["api.github.com"])
    try:
        with urllib.request.urlopen(req,timeout=60) as r: return r.status, json.loads(r.read().decode())
    except urllib.error.HTTPError as e: return e.code, None
s,main=get(f"/repos/{REPO}/branches/main")
print("main",s,main["commit"]["sha"][:8] if main else None, main["commit"]["commit"]["message"].splitlines()[0] if main else "")
s,prs=get(f"/repos/{REPO}/pulls?state=open&per_page=100")
print("open",s,len(prs) if prs else None,sorted([p["number"] for p in prs],reverse=True) if prs else None)
s,f=get(f"/repos/{REPO}/contents/MUSE_PAUSE.md?ref=main")
print("pause",s, f.get("size") if f else None, f.get("sha","")[:8] if f else None)
if f and f.get("content"):
    print(base64.b64decode(f["content"]).decode()[:2000])
# Pages (public, no auth)
try:
    with urllib.request.urlopen("https://mhvnsnt.github.io/Mochiichao-Diamond-Version-2d-fresh-start/",timeout=60) as r:
        html=r.read().decode(errors="replace"); print("pages",r.status,re.findall(r'assets/index-[^"]+\.js',html))
except Exception as e: print("pages error",e)
