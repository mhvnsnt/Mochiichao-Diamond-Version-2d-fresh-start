#!/usr/bin/env python3
import json, sys, urllib.request, urllib.parse
sys.path.insert(0,"/opt/muse/skills/custom-connector-setup/bin")
from dynamic_credentials import add_surrogate_to_request
R="mhvnsnt/Mochiichao-Diamond-Version-2d-fresh-start"
class NoRedirect(urllib.request.HTTPRedirectHandler):
    def redirect_request(self,*a): raise RuntimeError("redirect refused")
def call(path):
    req=urllib.request.Request("https://api.github.com"+path)
    req.add_header("Accept","application/vnd.github+json");req.add_header("X-GitHub-Api-Version","2022-11-28")
    req.add_header("User-Agent","Muse-Autonomous-20261212-0835")
    add_surrogate_to_request(req,"custom.github-api",allowed_hosts=["api.github.com"])
    with urllib.request.build_opener(NoRedirect()).open(req,timeout=60) as r:
        return json.loads(r.read().decode())
for q in ["384px","w-96","max-w-sm","11px","text-[11px]"]:
    try:
        d=call("/search/code?q="+urllib.parse.quote(f"{q} repo:{R}"))
        print(q, d.get("total_count"), [i["path"] for i in d.get("items",[])][:10])
    except Exception as e:
        print(q,"ERR",e)
# recent merged PRs for context
prs=call(f"/repos/{R}/pulls?state=closed&sort=updated&direction=desc&per_page=15")
for p in prs: print(p["number"], p.get("merged_at"), p["title"][:90])
