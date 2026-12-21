#!/usr/bin/env python3
import json, sys, urllib.request
sys.path.insert(0,"/opt/muse/skills/custom-connector-setup/bin")
from dynamic_credentials import add_surrogate_to_request
R="mhvnsnt/Mochiichao-Diamond-Version-2d-fresh-start"
class NoRedirect(urllib.request.HTTPRedirectHandler):
    def redirect_request(self,*a): raise RuntimeError("redirect refused")
def call(path):
    req=urllib.request.Request("https://api.github.com"+path)
    req.add_header("Accept","application/vnd.github+json");req.add_header("X-GitHub-Api-Version","2022-11-28")
    req.add_header("User-Agent","Muse-SpriteArt-20261212-1826")
    add_surrogate_to_request(req,"custom.github-api",allowed_hosts=["api.github.com"])
    with urllib.request.build_opener(NoRedirect()).open(req,timeout=60) as r:
        return json.loads(r.read().decode())
main=call(f"/repos/{R}/commits/main")
print("main",main["sha"],main["commit"]["committer"]["date"],main["commit"]["message"][:160].replace("\n"," | "))
pulls=call(f"/repos/{R}/pulls?state=open&per_page=100")
print("open",len(pulls),[p["number"] for p in pulls])
recent=call(f"/repos/{R}/pulls?state=all&sort=updated&direction=desc&per_page=10")
for p in recent:
    print("recent",p["number"],p["state"],"merged_at",p.get("merged_at"),"updated",p["updated_at"],p["title"][:110])
for n in (482,483,484,485,486,487,488,489,490,491,492,493,494,495):
    try:
        pr=call(f"/repos/{R}/pulls/{n}")
        print(f"pr{n}",pr["state"],"merged",pr["merged"],"merged_at",pr.get("merged_at"),"merge_sha",pr.get("merge_commit_sha"),"files",pr.get("changed_files"),"+",pr.get("additions"),"-",pr.get("deletions"),pr["title"][:110])
        if pr["merged"]:
            files=call(f"/repos/{R}/pulls/{n}/files?per_page=100")
            for f in files: print(" file",f["status"],f["filename"],"+",f["additions"],"-",f["deletions"])
    except Exception as e:
        print(f"pr{n} error",e)
