#!/usr/bin/env python3
"""Read-only GitHub check for the 10:10 autonomous-continue run.
Main head, open PRs, and the 4th-attempt NPC-wiring branch state."""
import json, sys, urllib.request, urllib.error
sys.path.insert(0, "/opt/muse/skills/custom-connector-setup/bin")
from dynamic_credentials import add_surrogate_to_request
OWNER = "mhvnsnt"
REPO = "Mochiichao-Diamond-Version-2d-fresh-start"
BRANCH = "feature/regions3-5-npc-wiring-20261113"

class NoRedirect(urllib.request.HTTPRedirectHandler):
    def redirect_request(self, *args):
        raise RuntimeError("redirect refused")

def call(method, path):
    req = urllib.request.Request("https://api.github.com" + path, method=method)
    req.add_header("Accept", "application/vnd.github+json")
    req.add_header("X-GitHub-Api-Version", "2022-11-28")
    req.add_header("User-Agent", "Muse-GitHub-Api")
    add_surrogate_to_request(req, "custom.github-api", allowed_hosts=["api.github.com"])
    try:
        with urllib.request.build_opener(NoRedirect()).open(req, timeout=60) as resp:
            body = resp.read().decode()
            return resp.status, json.loads(body) if body else {}
    except urllib.error.HTTPError as e:
        return e.code, {"error": e.read().decode()[:400]}

st, main = call("GET", f"/repos/{OWNER}/{REPO}/git/ref/heads/main")
print("MAIN:", st, main.get("object", {}).get("sha") if isinstance(main, dict) else main)

st, pulls = call("GET", f"/repos/{OWNER}/{REPO}/pulls?state=open&per_page=100")
if isinstance(pulls, list):
    print("OPEN PRs:", len(pulls))
    for p in pulls:
        print("  #%-4d %-70s %s head=%s mergeable=%s" % (p["number"], p["title"][:70], p["state"], p["head"]["sha"][:8], p.get("mergeable_state")))
else:
    print("PULLS ERROR:", st, pulls)

st, br = call("GET", f"/repos/{OWNER}/{REPO}/branches/{BRANCH}")
if st == 200:
    print("BRANCH:", BRANCH, "head=", br["commit"]["sha"])
    st2, cmp_ = call("GET", f"/repos/{OWNER}/{REPO}/compare/main...{BRANCH}")
    if st2 == 200:
        print("COMPARE vs main: ahead=%d behind=%d files=%d" % (cmp_.get("ahead_by", -1), cmp_.get("behind_by", -1), len(cmp_.get("files", []))))
        for f in cmp_.get("files", [])[:20]:
            print("   ", f["status"], f["filename"], "+%d/-%d" % (f["additions"], f["deletions"]))
else:
    print("BRANCH MISSING/ERROR:", st, br)
