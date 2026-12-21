import json, sys, urllib.request, urllib.error
sys.path.insert(0, "/opt/muse/skills/custom-connector-setup/bin")
from dynamic_credentials import add_surrogate_to_request

class NoRedirect(urllib.request.HTTPRedirectHandler):
    def redirect_request(self, *args):
        raise RuntimeError("redirect refused")

def get(path):
    req = urllib.request.Request("https://api.github.com" + path)
    req.add_header("Accept", "application/vnd.github+json")
    req.add_header("X-GitHub-Api-Version", "2022-11-28")
    req.add_header("User-Agent", "Muse-GitHub-Api")
    add_surrogate_to_request(req, "custom.github-api", allowed_hosts=["api.github.com"])
    with urllib.request.build_opener(NoRedirect()).open(req, timeout=30) as r:
        return json.loads(r.read().decode())

repo = "mhvnsnt/Mochiichao-Diamond-Version-2d-fresh-start"
try:
    main = get(f"/repos/{repo}/commits/main")
    print("MAIN_HEAD_SHA:", main["sha"])
    print("MAIN_HEAD_MSG:", main["commit"]["message"].splitlines()[0])
    print("MAIN_HEAD_DATE:", main["commit"]["committer"]["date"])
except Exception as e:
    print("MAIN_HEAD_ERROR:", repr(e))

try:
    prs = get(f"/repos/{repo}/pulls?state=open&per_page=100")
    print("OPEN_PRS:", len(prs))
    for p in prs:
        print(f"  PR #{p['number']} | {p['title']} | created {p['created_at']} | mergeable_state={p.get('mergeable_state')}")
except Exception as e:
    print("OPEN_PRS_ERROR:", repr(e))

try:
    pages = get(f"/repos/{repo}/pages")
    print("PAGES:", json.dumps(pages))
except Exception as e:
    print("PAGES_ERROR:", repr(e))

try:
    branches = get(f"/repos/{repo}/branches?per_page=100")
    print("BRANCHES:", len(branches))
except Exception as e:
    print("BRANCHES_ERROR:", repr(e))
