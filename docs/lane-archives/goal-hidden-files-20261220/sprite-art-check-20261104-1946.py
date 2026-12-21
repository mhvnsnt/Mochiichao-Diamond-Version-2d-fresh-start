#!/usr/bin/env python3
import json, sys, urllib.request, urllib.error
sys.path.insert(0, "/opt/muse/skills/custom-connector-setup/bin")
from dynamic_credentials import add_surrogate_to_request

def get(path):
    req = urllib.request.Request("https://api.github.com" + path)
    req.add_header("Accept", "application/vnd.github+json")
    req.add_header("X-GitHub-Api-Version", "2022-11-28")
    req.add_header("User-Agent", "Muse-GitHub-Api")
    add_surrogate_to_request(req, "custom.github-api", allowed_hosts=["api.github.com"])
    try:
        with urllib.request.urlopen(req, timeout=30) as resp:
            return json.loads(resp.read().decode("utf-8"))
    except urllib.error.HTTPError as e:
        print(json.dumps({"error": e.code, "body": e.read().decode("utf-8", errors="replace")}))
        sys.exit(1)

repo = "mhvnsnt/Mochiichao-Diamond-Version-2d-fresh-start"
main = get(f"/repos/{repo}/commits/main")
prs = get(f"/repos/{repo}/pulls?state=open&per_page=100")
print(json.dumps({
    "main_sha": main["sha"],
    "main_message": main["commit"]["message"].split("\n")[0],
    "main_date": main["commit"]["committer"]["date"],
    "open_pr_numbers": sorted(p["number"] for p in prs),
    "open_pr_count": len(prs),
}))
