#!/usr/bin/env python3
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
    try:
        with urllib.request.build_opener(NoRedirect()).open(req, timeout=30) as resp:
            return json.loads(resp.read().decode("utf-8"))
    except urllib.error.HTTPError as e:
        print(json.dumps({"error": e.code, "body": e.read().decode("utf-8", errors="replace")}))
        sys.exit(1)

repo = "mhvnsnt/Mochiichao-Diamond-Version-2d-fresh-start"
main = get(f"/repos/{repo}/branches/main")
print("MAIN:", main["commit"]["sha"], main["commit"]["commit"]["message"], main["commit"]["commit"]["committer"]["date"])
base = "e3c6aae7de4a3efcf8a35f29b91b1cfdde3a076d"
cmp_ = get(f"/repos/{repo}/compare/{base}...main")
print("COMPARE:", cmp_.get("total_commits"), "commits,", len(cmp_.get("files", [])), "files")
for c in cmp_.get("commits", []):
    print(" COMMIT:", c["sha"][:8], c["commit"]["message"].split("\n")[0])
paths = sorted({f["filename"] for f in cmp_.get("files", [])})
print("PATHS:", json.dumps(paths))
prs = get(f"/repos/{repo}/pulls?state=open&per_page=100")
print("OPEN_PRS:", len(prs))
for p in prs:
    print(" PR:", p["number"], p["title"])
