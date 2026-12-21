#!/usr/bin/env python3
import sys, json, base64, urllib.request
sys.path.insert(0, "/opt/muse/skills/custom-connector-setup/bin")
from dynamic_credentials import add_surrogate_to_request
REPO="mhvnsnt/Mochiichao-Diamond-Version-2d-fresh-start"
def get(path):
    req=urllib.request.Request("https://api.github.com"+path)
    req.add_header("Accept","application/vnd.github+json")
    req.add_header("User-Agent","Muse-GitHub-Api")
    add_surrogate_to_request(req,"custom.github-api",allowed_hosts=["api.github.com"])
    with urllib.request.urlopen(req,timeout=60) as r:
        return json.loads(r.read().decode())
def fetch_file(path, ref="main"):
    d=get(f"/repos/{REPO}/contents/{path}?ref={ref}")
    return base64.b64decode(d["content"]).decode("utf-8","replace"), d["sha"], d["size"]
if __name__=="__main__":
    text,sha,size=fetch_file(sys.argv[1])
    open(sys.argv[2],"w").write(text)
    print(sys.argv[1],sha,size)
