#!/usr/bin/env python3
import sys, json, urllib.request, urllib.error
sys.path.insert(0, "/opt/muse/skills/custom-connector-setup/bin")
from dynamic_credentials import add_surrogate_to_request
REPO="mhvnsnt/Mochiichao-Diamond-Version-2d-fresh-start"
def get(path):
    req=urllib.request.Request("https://api.github.com"+path)
    req.add_header("Accept","application/vnd.github+json")
    req.add_header("User-Agent","Muse-GitHub-Api")
    add_surrogate_to_request(req,"custom.github-api",allowed_hosts=["api.github.com"])
    try:
        with urllib.request.urlopen(req,timeout=60) as r:
            return r.status, json.loads(r.read().decode())
    except urllib.error.HTTPError as e:
        return e.code, None
s,main=get(f"/repos/{REPO}/branches/main")
print("main_status",s,"sha",main["commit"]["sha"] if main else None)
s,prs=get(f"/repos/{REPO}/pulls?state=open&per_page=100")
print("open_status",s,"open_count",len(prs) if prs else None,"open",sorted([p["number"] for p in prs],reverse=True) if prs else None)
for n in range(504,513):
    s,p=get(f"/repos/{REPO}/pulls/{n}")
    if p:
        print("pr",n,p["state"],"merged_at",p.get("merged_at"),"merge_sha",p.get("merge_commit_sha"),"title",p["title"],"changed",p.get("changed_files"),"+",p.get("additions"),"-",p.get("deletions"))
        s2,files=get(f"/repos/{REPO}/pulls/{n}/files?per_page=100")
        if files:
            for f in files: print(" file",f["filename"],f["status"],"+",f["additions"],"-",f["deletions"])
    else:
        print("pr",n,"status",s)
