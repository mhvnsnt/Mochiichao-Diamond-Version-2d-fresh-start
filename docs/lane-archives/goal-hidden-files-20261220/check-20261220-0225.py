import sys, json, urllib.request, urllib.error
sys.path.insert(0, "/opt/muse/skills/custom-connector-setup/bin")
from dynamic_credentials import add_surrogate_to_request
REPO="mhvnsnt/Mochiichao-Diamond-Version-2d-fresh-start"
req=urllib.request.Request(f"https://api.github.com/repos/{REPO}/branches/main")
req.add_header("Accept","application/vnd.github+json"); req.add_header("User-Agent","Muse-GitHub-Api")
add_surrogate_to_request(req,"custom.github-api",allowed_hosts=["api.github.com"])
try:
    with urllib.request.urlopen(req,timeout=60) as r:
        d=json.loads(r.read().decode()); print("main",r.status,d["commit"]["sha"],d["commit"]["commit"]["message"].splitlines()[0])
except urllib.error.HTTPError as e: print("main error",e.code)
