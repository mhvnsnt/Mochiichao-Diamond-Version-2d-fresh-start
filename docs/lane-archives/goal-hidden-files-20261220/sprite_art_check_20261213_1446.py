import sys, json, urllib.request, urllib.error, os, glob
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
s,main=get(f"/repos/{REPO}/branches/main"); print("main",s,main["commit"]["sha"] if main else None, main["commit"]["commit"]["message"].splitlines()[0] if main else "")
s,prs=get(f"/repos/{REPO}/pulls?state=open&per_page=100"); print("open",s,len(prs) if prs else None,sorted([p["number"] for p in prs],reverse=True) if prs else None)
for n in range(550,585):
    s,p=get(f"/repos/{REPO}/pulls/{n}")
    if p:
        print("pr",n,p["state"],"merged_at",p.get("merged_at"),"merge_sha",(p.get("merge_commit_sha") or "")[:8],"title",p["title"],"changed",p.get("changed_files"),"+",p.get("additions"),"-",p.get("deletions"))
        s2,files=get(f"/repos/{REPO}/pulls/{n}/files?per_page=100")
        if files: print(" files",[f["filename"] for f in files])
    else: print("pr",n,"status",s)
# bake counts + new files since 2026-12-13 11:56 UTC
import datetime
cut=datetime.datetime(2026,12,13,14,56,tzinfo=datetime.timezone.utc).timestamp()
for d in ["renders-v2","sheets-v2","sheets-rigged","rigged"]:
    base=os.path.expanduser(f"~/workspace/mochiichao-work/sprites-bake/{d}")
    cnt=sum(len(files) for _,_,files in os.walk(base)) if os.path.isdir(base) else -1
    print("bake",d,cnt)
new=[]
for base in ["~/workspace/mochiichao-work/sprite-art","~/workspace/mochiichao-work/sprites-bake"]:
    base=os.path.expanduser(base)
    for root,dirs,files in os.walk(base):
        for f in files:
            p=os.path.join(root,f)
            try:
                if os.path.getmtime(p)>cut: new.append(p)
            except: pass
print("new_sprite_bake_files_since_0856CST",len(new),new[:20])
for p in ["~/workspace/mochiichao-work/sprite-art-lane-log.md","~/workspace/mochiichao-work/sprites-bake/rigged/CHECKPOINT-V2-VERIFICATION.md","~/workspace/mochiichao-work/sprite-art/CHECKPOINT-COORDINATOR.md","~/MEMORY.md"]:
    p=os.path.expanduser(p); print("mtime",p,datetime.datetime.fromtimestamp(os.path.getmtime(p),datetime.timezone.utc).isoformat(),os.path.getsize(p))
