#!/usr/bin/env python3
"""R3-5 NPC wiring — GitHub write helper (branch create, Contents API upload, PR create).
Pattern: dynamic_credentials + api.github.com, no redirects. Usage:
  python3 gh-write.py branch            # create branch feature/regions3-5-npc-wiring-20261113 from main
  python3 gh-write.py upload <local> <repo-path> "<msg>"   # PUT contents (creates or updates; fetches sha if exists)
  python3 gh-write.py pr "<title>" <body-file>   # open PR branch->main, leave OPEN
  python3 gh-write.py verify <repo-path>        # GET blob sha/size on branch
"""
import base64, json, sys, urllib.request, urllib.error
sys.path.insert(0, "/opt/muse/skills/custom-connector-setup/bin")
from dynamic_credentials import add_surrogate_to_request
OWNER = "mhvnsnt"
REPO = "Mochiichao-Diamond-Version-2d-fresh-start"
BRANCH = "feature/regions3-5-npc-wiring-20261113"
MAIN_SHA = "f34e2a93501e6f68bdcf725717dfda3f92445131"

class NoRedirect(urllib.request.HTTPRedirectHandler):
    def redirect_request(self, *args):
        raise RuntimeError("redirect refused")

def call(method, path, payload=None):
    data = json.dumps(payload).encode() if payload is not None else None
    req = urllib.request.Request("https://api.github.com" + path, data=data, method=method)
    req.add_header("Accept", "application/vnd.github+json")
    req.add_header("X-GitHub-Api-Version", "2022-11-28")
    req.add_header("User-Agent", "Muse-GitHub-Api")
    if data:
        req.add_header("Content-Type", "application/json")
    add_surrogate_to_request(req, "custom.github-api", allowed_hosts=["api.github.com"])
    try:
        with urllib.request.build_opener(NoRedirect()).open(req, timeout=180) as resp:
            body = resp.read().decode()
            return resp.status, json.loads(body) if body else {}
    except urllib.error.HTTPError as e:
        print("HTTP", e.code, e.read().decode()[:500], file=sys.stderr)
        raise

def create_branch():
    st, out = call("POST", f"/repos/{OWNER}/{REPO}/git/refs",
                   {"ref": f"refs/heads/{BRANCH}", "sha": MAIN_SHA})
    print("BRANCH CREATED:", st, out.get("ref"), out["object"]["sha"])

def upload(local, repo_path, msg):
    with open(local, "rb") as f:
        content = base64.b64encode(f.read()).decode()
    payload = {"message": msg, "content": content, "branch": BRANCH}
    try:
        st, cur = call("GET", f"/repos/{OWNER}/{REPO}/contents/{repo_path}?ref={BRANCH}")
        payload["sha"] = cur["sha"]
        print("EXISTS on branch, updating sha", cur["sha"][:8])
    except urllib.error.HTTPError as e:
        if e.code != 404:
            raise
        print("NEW file on branch")
    st, out = call("PUT", f"/repos/{OWNER}/{REPO}/contents/{repo_path}", payload)
    print("UPLOADED:", st, repo_path, "| commit", out["commit"]["sha"], "| blob", out["content"]["sha"][:12], "| size", out["content"]["size"])

def create_pr(title, body_file):
    with open(body_file) as f:
        body = f.read()
    st, out = call("POST", f"/repos/{OWNER}/{REPO}/pulls",
                   {"title": title, "head": BRANCH, "base": "main", "body": body})
    print("PR CREATED:", st, "#", out["number"], out["html_url"], "| mergeable_state:", out.get("mergeable_state"))

def verify(repo_path):
    st, out = call("GET", f"/repos/{OWNER}/{REPO}/contents/{repo_path}?ref={BRANCH}")
    print("VERIFY:", repo_path, "| sha", out["sha"][:12], "| size", out["size"])

if __name__ == "__main__":
    cmd = sys.argv[1]
    if cmd == "branch":
        create_branch()
    elif cmd == "upload":
        upload(sys.argv[2], sys.argv[3], sys.argv[4])
    elif cmd == "pr":
        create_pr(sys.argv[2], sys.argv[3])
    elif cmd == "verify":
        verify(sys.argv[2])
