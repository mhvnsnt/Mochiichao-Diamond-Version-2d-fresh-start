import json, sys, urllib.request, urllib.error, zipfile, io
sys.path.insert(0, "/opt/muse/skills/custom-connector-setup/bin")
from dynamic_credentials import add_surrogate_to_request
OWNER="mhvnsnt"; REPO="Mochiichao-Diamond-Version-2d-fresh-start"
req=urllib.request.Request(f"https://api.github.com/repos/{OWNER}/{REPO}/actions/jobs/131600191842/logs", method="GET")
req.add_header("Accept","application/vnd.github+json")
req.add_header("X-GitHub-Api-Version","2022-11-28")
req.add_header("User-Agent","Muse-GitHub-Api")
add_surrogate_to_request(req,"custom.github-api",allowed_hosts=["api.github.com"])
try:
    with urllib.request.urlopen(req,timeout=120) as r:
        data=r.read()
    print("bytes:",len(data))
    z=zipfile.ZipFile(io.BytesIO(data))
    print("names:",z.namelist())
    for name in z.namelist():
        txt=z.read(name).decode("utf-8","replace")
        # print last 60 lines of the typecheck step log
        lines=txt.splitlines()
        print("----",name,"lines:",len(lines))
        print("\n".join(lines[-60:]))
except Exception as e:
    print("FAILED:",type(e).__name__,e)
